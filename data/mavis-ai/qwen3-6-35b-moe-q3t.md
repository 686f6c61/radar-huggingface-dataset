# mavis-ai/Qwen3.6-35B-MoE-Q3T

## Resumen

mavis-ai/Qwen3.6-35B-MoE-Q3T es una cuantizacion derivada de Qwen3.6-35B-A3B, el modelo multimodal de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El repositorio lo publica mavis-ai como build Q3T especificamente optimizado para R.E.V.I.S., un sistema cognitivo local para IA multiagente sobre Apple silicon. No se trata de un fine-tune: no se ha aplicado entrenamiento de ningun tipo, sino una receta de cuantizacion sin datos (data-free) que preserva los pesos del checkpoint original bajo licencia Apache 2.0.

El modelo base es un transformer MoE multimodal con 40 capas, tamano oculto de 2048, 256 expertos enrutados con 8 activos mas un experto compartido, y una longitud de contexto de 262.144 tokens. Acepta texto, imagenes y video como entrada. La build Q3T aplica codificacion trellis de 3 bits a los expertos enrutados y cuantizacion afina de 6 bits al resto de proyecciones lineales, manteniendo en BF16 los routers, las puertas de seleccion, las proyecciones de attention lineal y el tower de vision.

La relevancia de esta ficha radica en que ilustra un caso poco habitual: una cuantizacion de 3 bits por peso en los expertos que solo es ejecutable en un motor de inferencia propietario (R.E.V.I.S. v1.3.4 o superior), con drafters de decodificacion especulativa empaquetados (MTP y DFlash). El resultado es un paquete de 15,15 GB que no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, lo que limita drasticamente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, hidden size 2048, 256 expertos enrutados con 8 activos + 1 compartido, attention lineal hibrida |
| Parametros totales | 9.013.368.176 (segun safetensors del repo); el modelo base declara 35B-A3B en su denominacion |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (A3B en el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados a 3 bits (trellis K3, codebook MCG, tile 16x16, rotacion Hadamard de 128 puntos); densas/attention/shared expert/embeddings/LM head a 6 bits afines (g64); routers y vision tower en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 archivo core + 8 archivos de expertos), con tensores trellis (.trellis, .suh, .svh) que requieren decodificador propio |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE multimodal con 40 capas y hidden size de 2048. Cada capa contiene 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido siempre activo. La arquitectura incorpora mecanismos de attention lineal hibridos (con proyecciones in_proj_a e in_proj_b que se mantienen en BF16) y un tower de vision completo tambien en BF16. El contexto alcanza los 262.144 tokens.

Esta build Q3T no entrena nada: es una conversion data-free del checkpoint oficial (revision 995ad96eacd98c81ed38be0c5b274b04031597b0). Los expertos enrutados se codifican con trellis de 3 bits por peso mediante minimizacion del MSE sobre pesos rotados, sin conjunto de calibracion, sin redondeo tipo Hessian, sin importance matrix y sin quantizacion-aware training. El resto de proyecciones lineales se cuantiza a 6 bits afines con grupo 64 usando mx.quantize (round to nearest). Los routers, las puertas de seleccion y las proyecciones de attention lineal se conservan en BF16 porque la seleccion top-k es una decision discontinua que no tolera cuantizacion. El paquete incluye ademas tres drafters para decodificacion especulativa: MTP Draft-Q8 (0,91 GB), su ProposalHead (0,22 GB) y DFlash-Q8 (0,44 GB).

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Entrada multimodal: texto, imagenes y video (pipeline image-text-to-text).
- Generacion de codigo y resolucion de problemas matematicos heredados del modelo base.
- Soporte de tool calling y function calling propio de la familia Qwen3.6.
- Razonamiento agente multi-paso, con modo thinking (etiquetas think) segun la model card del modelo base.
- Capacidades multilingues: no se detallan idiomas en la informacion disponible.
- Decodificacion especulativa integrada mediante drafters MTP y DFlash, que aceleran la generacion en el motor R.E.V.I.S.
- Vision tower en BF16, lo que preserva la calidad de percepcion visual sin degradacion por cuantizacion.

## Casos de uso

- Asistente cognitivo local en Mac: el paquete esta disenado para R.E.V.I.S. v1.3.4+, un sistema operativo cognitivo multiagente que corre integramente en Apple silicon; el modelo actua como nucleo de razonamiento y vision del sistema.
- Analisis de documentos tecnicos largos: con 262.144 tokens de contexto puede ingerir manuales, papers o bases de codigo completas en una sola pasada y responder preguntas cruzadas sobre ellos.
- Procesamiento de video e imagen en local: el tower de vision en BF16 permite describir, resumir o extraer informacion de fotogramas y capturas sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Agente de codigo en estaciones de trabajo Apple: integrado en flujos de edicion y refactorizacion mediante tool calling, con la decodificacion especulativa reduciendo la latencia percibida en autocompletado.
- Automatizacion de soporte tecnico multi-turno: la ventana larga permite mantener historiales extensos de incidencias y documentacion adjunta sin truncar contexto.
- Investigacion sobre cuantizacion extrema: el repo documenta KLD frente a BF16 sobre 17.877 posiciones, lo que lo convierte en material de estudio para evaluar el impacto de 3 bits en expertos MoE.
- Prototipado de sistemas multiagente: los drafters MTP y DFlash empaquetados permiten experimentar con decodificacion especulativa en pipelines de agentes que encadenan llamadas.

## Benchmarks y rendimiento

La model card incluye una evaluacion parcial de distancia de distribucion next-token (KLD frente a BF16) sobre 48 documentos y 17.877 posiciones puntuadas en tres estratos (WikiText-2, documentos tecnicos y respuestas propias del modelo), con vocabulario completo y KV cache emulado a 8 bits. El texto proporcionado se interrumpe antes de exponer los valores numericos de KLD, por lo que no es posible reproducir la tabla.

| Benchmark | Resultado | Notas |
|---|---|---|
| KLD vs BF16 (next-token) | no disponible (dato truncado en la informacion) | 48 documentos, 17.877 posiciones, 3 estratos |
| MMLU | no disponible | no publicado en la informacion |
| HumanEval | no disponible | no publicado en la informacion |
| GSM8K | no disponible | no publicado en la informacion |

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos ocupan 15,15 GB decimales (14,1 GiB); con drafters el paquete ronda los 16,7 GB de repo.
- Memoria unificada: disenado para Apple silicon; se recomienda un Mac con al menos 24-32 GB de memoria unificada para cargar pesos, KV cache a 8 bits y overhead del motor.
- GPU dedicadas: no hay soporte documentado para CUDA; el modelo no corre en vLLM, transformers, mlx-lm ni mlx-vlm.
- Consumer GPU: no aplica en el estado actual, al requerir los kernels trellis del motor R.E.V.I.S.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior en macOS sobre Apple silicon.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP y DFlash deberia reducir la latencia frente a decodificacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Portabilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.6-35B-MoE-Q3T | 9,01B en safetensors (base 35B-A3B) | 262.144 | Q3T trellis 3 bits + 6 bits afines | Apache 2.0 | Solo R.E.V.I.S. en Apple silicon |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | 262.144 | BF16 | Apache 2.0 | transformers, vLLM, mlx, etc. |
| Otras builds Q4T/Q5T de la familia | mismos parametros | 262.144 | K4+N6 / K5+N8 | Apache 2.0 | Solo R.E.V.I.S. |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de 30-40B con contexto largo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula fuera de R.E.V.I.S.: los expertos en trellis requieren kernels propios; mlx-lm, mlx-vlm, transformers y vLLM no pueden ejecutarlo.
- Cuantizacion extrema sin calibracion: 3 bits por peso en los expertos puede degradar tareas sensibles al detalle numerico o a la fidelidad de codigo; la propia model card solo reporta KLD, no benchmarks de tarea.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion; no se documentan evaluaciones de factualidad.
- Idiomas: no se especifican los idiomas soportados en esta build.
- Licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo subyacente siguen siendo de Qwen/Alibaba; mavis-ai declara no reclamar propiedad.
- Caveat de produccion: el flag runtime_forward_verified es false en el manifiesto del conversor, lo que indica que la verificacion cubre los pesos efectivos, no una pasada forward completa del motor.
- Integridad: los checksums de los drafters estan en drafts/SHA256SUMS; conviene verificarlos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen3.6-35B-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones en X: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
