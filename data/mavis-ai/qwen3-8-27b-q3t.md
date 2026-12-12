# mavis-ai/Qwen3.8-27B-Q3T

## Resumen

mavis-ai/Qwen3.8-27B-Q3T es una compilación cuantizada del modelo multimodal denso Qwen3.8-27B, desarrollado originalmente por el equipo Qwen de Alibaba Group. La publica mavis-ai como derivado cuantizado sin datos de calibración y sin entrenamiento adicional, pensado para ejecutarse en silicio de Apple dentro de R.E.V.I.S., un "sistema operativo cognitivo" local orientado a IA multiagente. El paquete incluye además dos borradores de decodificación especulativa (DFlash 2 y MTP) para acelerar la inferencia.

El modelo base es un transformer multimodal de 64 capas que combina 48 capas de Gated DeltaNet con 16 capas de atención completa, tamaño oculto 5120, tamaño intermedio de MLP 17408 y vocabulario de 248.320 tokens, con una longitud de contexto de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada. Esta variante Q3T aplica un esquema de cuantización fijo y sin datos (MLP en trellis de 3 bits, proyecciones en 6 bits afines, embeddings y LM head en 8 bits) que reduce el peso a 15,99 GB decimales.

La relevancia de esta ficha es doble: por un lado ilustra una técnica de compresión poco habitual (codificación trellis EXL3 sobre las proyecciones MLP); por otro, advierte de una dependencia fuerte del motor de inferencia, ya que los tensores trellis requieren kernels específicos y el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Es, por tanto, un artefacto de despliegue cerrado a un runtime concreto, no un checkpoint de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso con capas híbridas: 48 Gated DeltaNet + 16 de atención completa; 64 capas; hidden size 5120; MLP intermedio 17408 |
| Parametros totales | 13.456.936.176 (según safetensors); el nombre del repo indica 27B, discrepancia no aclarada en la información disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: MLP en trellis K3 (3 bits, codebook EXL3 MCG, receta v3-gss115); proyecciones de atención y Gated DeltaNet en 6 bits afín (grupo 64); embeddings y LM head en 8 bits afín (grupo 64); tensores sensibles y torre de visión en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un fichero core de 9,56 GB y ocho ficheros trellis de 0,80 GB), más borradores en `drafts/` |
| Tamano de pesos | 15,99 GB decimales (14,9 GiB); repo completo 19,4 GB |
| Borradores incluidos | DFlash 2 Q8 (2,35 GB), MTP Draft-Q8 (0,50 GB) y ProposalHead (0,56 GB) |
| Libreria / runtime | Trellis; requiere R.E.V.I.S. v1.3.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso multimodal con una arquitectura híbrida: 48 de sus 64 capas usan Gated DeltaNet (una variante de atención lineal con estado recurrente) y las 16 restantes emplean atención completa. Esta mezcla busca reducir el coste de la atención en contextos largos manteniendo capacidad de recuperación exacta en ciertas capas. El vocabulario es de 248.320 tokens y el contexto alcanza 262.144 tokens. La entrada admite texto, imágenes y vídeo, con una torre de visión dedicada.

Esta compilación Q3T no entrena nada: es una cuantización sin datos (data-free) del checkpoint oficial, leída a través de la conversión BF16 de MLX (`mlx-community/Qwen3.8-27B-bf16`, revisión `6f265714824f3c38d4452baa1628aef3d9b9aae9`) y con revisión fuente `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. La innovación técnica está en el esquema de compresión: las 192 matrices MLP (gate, up y down de las 64 capas) se codifican como códigos trellis de 3 bits con rotación Hadamard de 128 puntos y vectores de signo por canal, minimizando el error cuadrático medio sobre pesos rotados; no hay conjunto de calibración, redondeo Hessiano, matriz de importancia ni entrenamiento consciente de cuantización. Una regla escrita (R1) eleva a 8 bits cualquier tensor cuyo error relativo de codificación supere 1,5 veces la mediana de su clase. El paquete incorpora además decodificación especulativa con un borrador por bloques DFlash 2 y un borrador MTP con cabeza de propuesta, ambos en 8 bits.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), heredada de la torre de visión en BF16.
- Capacidades multilingües del modelo base, aunque la lista concreta de idiomas no está disponible en la información proporcionada.
- Decodificación especulativa integrada mediante DFlash 2 y MTP, que acelera la generación al proponer varios tokens por paso.
- Uso previsto en entornos multiagente dentro de R.E.V.I.S. (orquestación de agentes locales en Mac).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente local multiagente en Mac: el modelo se integra en R.E.V.I.S. como motor cognitivo de agentes que coordinan tareas sobre ficheros, correo o calendario, aprovechando que todo el cómputo ocurre en el dispositivo y sin enviar datos a la nube.
- Análisis de documentos largos con imágenes: gracias a los 262.144 tokens de contexto y a la entrada multimodal, se pueden procesar informes extensos con gráficos o capturas y hacer preguntas cruzadas sobre todo el contenido en una sola pasada.
- Transcripción y descripción de vídeo: la entrada de vídeo permite generar resúmenes, descripciones por escena o extracción de acciones en flujos de posproducción o archivística.
- Automatización de atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno con historial extenso y material de referencia adjunto (manuales, capturas) sin truncar el contexto.
- Generación asistida de código en local: para equipos que no pueden enviar código a servicios externos, el modelo permite autocompletado, explicación y refactorización dentro de un IDE o pipeline local, siempre que se ejecute sobre R.E.V.I.S.
- Prototipado de investigación en cuantización: el paquete sirve para estudiar el comportamiento de la codificación trellis K3 frente a esquemas afines, ya que incluye manifiestos de conversión (`quantization_policy.json`, `q4t_manifest.json`) y sumas SHA-256 verificables.
- Despliegue en portátiles Apple de gama alta: con 14,9 GiB de pesos más 3,41 GB de borradores, cabe en equipos con 32 GB o 64 GB de memoria unificada, lo que habilita inferencia multimodal sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 14,9 GiB para los pesos principales más 3,41 GB de borradores; con caché KV en 8 bits y contexto largo, se recomienda un mínimo de 32 GB de memoria unificada y 64 GB para contextos extensos.
- Plataforma objetivo: Apple silicon (etiqueta `apple-silicon`); no hay soporte documentado para CUDA.
- GPU recomendadas: no disponible; el modelo está diseñado para memoria unificada de Mac, no para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No hay información que confirme ejecución en GPUs de consumo; el runtime requerido es R.E.V.I.S. v1.3.0 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.0 o superior. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; la presencia de decodificación especulativa (DFlash 2 y MTP) sugiere ganancias frente a decodificación autoregresiva pura, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Runtime |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.8-27B-Q3T | 13,46B (según safetensors) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. v1.3.0+ |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | transformers, mlx-vlm, vLLM (previsiblemente) |
| mlx-community/Qwen3.8-27B-bf16 | 27B (según nombre) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | mlx-lm / mlx-vlm |
| Otras variantes Q3T de mavis-ai | No disponible | No disponible | No disponible | Apache 2.0 | R.E.V.I.S. |

La comparación con alternativas de la misma categoría (modelos multimodales de ~27B con contexto de 256K) no está disponible en la información proporcionada más allá de las variantes del propio Qwen3.8-27B.

## Limitaciones y advertencias

- Dependencia total de R.E.V.I.S.: los tensores trellis (`.trellis`, `.suh`, `.svh`) requieren kernels propios y el modelo no carga en mlx-lm, mlx-vlm, transformers ni vLLM.
- Discrepancia de tamaño: el nombre del repositorio indica 27B, pero safetensors declara 13.456.936.176 parámetros; conviene verificar el recuento antes de planificar recursos.
- Cuantización sin calibración: al ser data-free, no hay garantía de que el error de cuantización sea óptimo para tareas concretas; la regla R1 solo protege tensores con error relativo alto.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad en la información disponible.
- Idiomas: la lista de idiomas soportados no está disponible, lo que impide garantizar calidad en castellano u otras lenguas distintas del inglés.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo subyacente permanecen en el equipo Qwen; el autor declara no reclamar propiedad.
- Verificación de integridad: el repo incluye `SHA256SUMS` y `drafts/SHA256SUMS`, pero la propia model card advierte que los hashes de los ficheros raíz corresponden al momento de la conversión y la card se ha revisado después.
- Producción: sin benchmarks publicados, sin soporte en frameworks estándar y con un único runtime, el riesgo de adopción en producción es alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Qwen3.8-27B-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Conversión BF16 de MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-bf16
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
- Paper de referencia citado en los tags: arxiv:2602.06036 (no verificado en la información disponible)
