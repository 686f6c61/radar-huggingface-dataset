# mavis-ai/Qwen3.6-35B-MoE-Q5T

## Resumen

mavis-ai/Qwen3.6-35B-MoE-Q5T es una compilación cuantizada del modelo multimodal Qwen3.6-35B-A3B (Qwen, familia Qwen3.6), publicada por mavis-ai para su plataforma R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Apple Silicon. No es un ajuste fino: se trata de un derivado cuantizado sin datos (data-free) del checkpoint oficial, redistribuido bajo licencia Apache 2.0. El problema que resuelve es permitir ejecutar un MoE multimodal de 35B parámetros totales en hardware de consumo Mac con un formato de pesos poco convencional (trellis) y decodificación especulativa integrada.

La arquitectura subyacente es un transformer MoE multimodal con 40 capas, tamaño oculto 2048, 256 expertos enrutados (8 activos más un experto compartido) y una longitud de contexto de 262.144 tokens. El paquete incluye el modelo principal más tres drafters de decodificación especulativa (MTP y DFlash) en 8 bits. Su relevancia actual radica en que demuestra una ruta de cuantización agresiva (5 bits en expertos) sobre un MoE grande manteniendo capacidades multimodales, aunque con una dependencia total del motor de inferencia propietario de R.E.V.I.S.

El dato de parámetros reportado en safetensors (13.039.900.016, unos 13B) no coincide con el nombre comercial "35B"; esta discrepancia es habitual en repositorios cuantizados donde se excluyen o empaquetan tensores de forma distinta, y debe tenerse en cuenta al planificar recursos. El tamaño del repositorio es de 25,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe), 40 capas, hidden size 2048, 256 expertos enrutados con 8 activos + 1 experto compartido |
| Parametros totales | 13.039.900.016 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible con precision (el sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T (expertos enrutados K5 trellis 5 bits; denso/atención/shared/embeddings/LM head 8 bits affine g64); routers y vision tower en BF16; KV cache runtime 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis-coded para expertos: `.trellis`, `.suh`, `.svh`) + drafters en safetensors 8-bit affine |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE multimodal que acepta texto, imágenes y vídeo, con 40 capas, dimensión oculta 2048 y 256 expertos enrutados de los cuales se activan 8 por token, más un experto compartido. Incluye proyecciones de atención lineal (linear-attention) con parámetros `in_proj_a`/`in_proj_b` que se mantienen en BF16, y un router (`mlp.gate`) también en BF16 porque la selección top-k es una decisión discontinua que no debe cuantizarse.

Esta compilación Q5T no aplica entrenamiento alguno: es una receta fija y data-free de una anchura por clase de módulo. Los expertos enrutados se almacenan como códigos trellis por mosaicos de 16x16 (5 bits por peso, codebook MCG) con rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`), minimizando el MSE sobre pesos rotados sin conjunto de calibración, sin redondeo Hessiano ni entrenamiento consciente de cuantización. El resto de proyecciones lineales, el experto compartido, los embeddings y el LM head usan cuantización affine de 8 bits con group size 64 (`mx.quantize`, redondeo al más cercano). El vision tower se conserva íntegro en BF16. La innovación destacable es el empaquetado de drafters de decodificación especulativa (MTP `Draft-Q8` con `ProposalHead` y `DFlash-Q8`, 1,60 GB en total) para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 262.144 tokens.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), gracias al vision tower en BF16.
- Generación de código y razonamiento matemático, heredados del modelo base Qwen3.6.
- Decodificación especulativa integrada mediante drafters MTP y DFlash, orientada a reducir latencia en Apple Silicon.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el modelo está empaquetado para R.E.V.I.S., un sistema multiagente, lo que sugiere uso agéntico, aunque la model card no detalla capacidades específicas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede procesar capturas de pantalla, documentos escaneados o fotogramas de vídeo junto con texto, todo en local, aprovechando el vision tower en BF16 y el contexto de 262.144 tokens para conversaciones largas con historial visual.
- Automatización multiagente en R.E.V.I.S.: al estar empaquetado con drafters de decodificación especulativa, encaja como motor de un agente que encadena llamadas a herramientas y pasos de razonamiento con baja latencia percibida en Apple Silicon.
- Análisis de documentos técnicos extensos: con 262.144 tokens de contexto puede ingerir manuales, informes o bases de código completas y responder preguntas cruzadas sin trocear el contenido.
- Generación y revisión de código en local: útil para desarrolladores que necesitan un asistente de programación sin enviar código a la nube, aunque la ausencia de soporte en vLLM/transformers limita su integración en CI/CD a través del motor R.E.V.I.S.
- Prototipado de aplicaciones de visión-lenguaje: investigadores pueden evaluar un MoE multimodal cuantizado a 5 bits en expertos sin necesidad de GPUs de datacenter, usando el ecosistema R.E.V.I.S. en Mac.
- Transcripción y resumen de vídeo: el preprocesador de vídeo incluido permite extraer y razonar sobre contenido audiovisual para resúmenes o indexación, con la ventaja de que los pesos caben en 25,4 GB de disco y se ejecutan en memoria unificada.
- Experimentación con decodificación especulativa: los drafters MTP y DFlash incluidos permiten estudiar el impacto de la decodificación especulativa en latencia y calidad sobre un MoE cuantizado.

## Benchmarks y rendimiento

La model card incluye una sección de benchmarks que compara cada variante con el modelo en BF16 sobre las mismas entradas, usando arneses de investigación en GPU que decodifican exactamente los códigos de pesos, no el motor R.E.V.I.S. Se reporta una medición de distancia de distribución de siguiente token (KLD frente a BF16) sobre 48 documentos, 17.877 posiciones puntuadas en tres estratos (WikiText-2, documentos técnicos y respuestas propias del modelo), vocabulario completo y KV cache emulada a 8 bits. La información proporcionada se corta antes de incluir los valores numéricos de la tabla, por lo que no es posible reproducir cifras concretas.

| Benchmark | Resultado |
|---|---|
| KLD vs BF16 (48 documentos, 17.877 posiciones) | Valores no incluidos en la información disponible |
| Top-1 agreement vs BF16 | Valores no incluidos en la información disponible |
| MMLU, HumanEval, GSM8K u otros | No publicados en la información disponible |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 23,81 GB decimales (22,2 GiB) más 1,60 GB de drafters; en memoria unificada de Apple Silicon se necesita al menos un Mac con 32 GB para margen de KV cache y overhead, y 48-64 GB para contextos largos.
- GPU recomendadas: el modelo está diseñado para Apple Silicon (memoria unificada); no se indica soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el formato trellis requiere kernels específicos del motor R.E.V.I.S. v1.3.4 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4+. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM según la model card.
- Latencia y throughput: no disponibles; la inclusión de drafters MTP y DFlash sugiere una optimización de latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen3.6-35B-MoE-Q5T | 13,04B en safetensors (nombre 35B-A3B) | 262.144 | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | 262.144 | Apache 2.0 | transformers, vLLM, mlx (formato original) |
| Otras variantes Q4T/Q3T de la familia T | Igual base, expertos K4/K3 | 262.144 | Apache 2.0 | Solo R.E.V.I.S. |

La comparación con cuantizaciones affine estándar (por ejemplo, builds GGUF o MLX de la comunidad) no está disponible en la información proporcionada; la propia model card indica que esas comparaciones se añadirán tras una remedición con builds estándar.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.4 o superior, lo que limita su uso en pipelines convencionales.
- Cuantización data-free sin calibración: no se usó conjunto de calibración, redondeo Hessiano ni entrenamiento consciente de cuantización, por lo que la degradación en tareas específicas no está caracterizada más allá de la KLD reportada.
- Discrepancia de parámetros: el repositorio reporta 13,04B en safetensors frente al nombre comercial 35B-A3B; conviene verificar el conteo real antes de dimensionar hardware.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan evaluaciones de fidelidad ni de sesgo.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero mavis-ai declara no poseer derechos sobre el modelo y remite a la licencia del modelo base; conviene revisar la licencia de Qwen3.6-35B-A3B.
- Verificación de forward: el manifiesto del conversor indica `runtime_forward_verified: false`, es decir, la conversión verificó los pesos efectivos pero no una pasada forward completa en el motor.
- Los archivos del manifiesto incluyen entradas de caché local (`.cache/…`) que no forman parte del repositorio; no deben confundirse con artefactos distribuidos.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen3.6-35B-MoE-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv): arxiv:2602.06036 (no se dispone de URL directa en la información proporcionada)
