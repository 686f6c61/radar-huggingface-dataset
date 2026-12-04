# Grawnch/ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw-SM120

## Resumen

ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw-SM120 es una cuantización de precisión mixta extrema del modelo baidu/ERNIE-5.5-Flash-Preview-BF16, publicada por el usuario Grawnch en Hugging Face. El modelo base es un transformer MoE de 280.000 millones de parámetros totales con 14.000 millones activos por token, distribuidos en 43 capas (una densa y 42 de tipo Multi-Router Latent MoE con 512 expertos cada una), con atención híbrida compuesta por 37 bloques HCA y 6 bloques MLA-DSA, flujo mHC de 4 vías y activación SiTU-GLU.

El objetivo de esta publicación es reducir el peso del modelo hasta 2,891 bits por peso efectivos para que quepa íntegramente en una única GPU de 96 GB (Blackwell RTX PRO 6000), manteniendo los embeddings en BF16 sin pérdida en memoria fijada de CPU. El paquete completo ocupa 94,12 GiB (92,58 GiB en VRAM más 1,535 GiB en CPU) y se distribuye en formato de pesos para transformers con la librería ernie5_5_moe.

Es relevante porque demuestra una estrategia de cuantización post-entrenamiento (PTQ) muy agresiva con un esquema por capas en forma de U (mayor precisión en la capa densa de entrada, las capas MLA-DSA intermedias y el bloque final), evitando expertos por debajo de 2 bits y combinando VQ-4096 para expertos "hot" con VQ8 de 4 cosets para los "cold". La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (37x HCA + 6x MLA-DSA), flujo mHC de 4 vías, activación SiTU-GLU |
| Parametros totales | 280.000 millones (280B) |
| Parametros activos | 14.000 millones (14B) por token |
| Longitud de contexto | 128K (según la mención al KV cache HCA de 128K) |
| Tipos de cuantizacion | PTQ de precisión mixta: SWZ8_G32 (8,5 bpw), VQ-4096 (3,3125 bpw), 4-Coset VQ8 (2,25 bpw); 2,891 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards para transformers, librería ernie5_5_moe) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de 43 capas: una capa densa inicial (L00) seguida de 42 capas Multi-Router Latent MoE con 512 expertos cada una. La atención es híbrida, combinando 37 bloques HCA (atención con compresión de KV, con un KV cache de menos de 1 GiB para 128K de contexto según la model card) y 6 bloques MLA-DSA. Incorpora además un flujo mHC de 4 vías, activación SiTU-GLU y mecanismos multimax y VHA.

Esta publicación concreta no entrena el modelo desde cero: aplica una cuantización post-entrenamiento (PTQ) con un esquema de capas en forma de U. La capa densa L00 se mantiene en SWZ8_G32 (8,5 bpw); las capas L01-L07 usan 384 expertos hot en VQ-4096 y 128 cold en VQ8 de 4 cosets (3,047 bpw); las capas MLA-DSA L14, L21, L28 y L35 usan 224 hot y 288 cold (2,715 bpw); las capas HCA L08-L36 usan 128 hot y 384 cold (2,516 bpw); y el bloque final L37-L42 usa 256 hot y 256 cold (2,781 bpw). El stack de optimización incluye rotaciones FWHT-2048 con Snake y SplitMix32, Cholesky por lotes sobre [w1; w3], homotopía espectral WhH, Mahalanobis exacto MBCD, ratchet monótono, knapsack de 80 swaps, SVD rank-8 sobre w2 y proyecciones latentes fc2 en bucle cerrado. Los embeddings se mantienen en BF16 sin pérdida en CPU. Según la model card, el autor anuncia una fase posterior de co-destilación global de las 43 capas y verificación ciega con KLD/PPL/Top-1% sobre All_Val_32768, cuyos resultados finales aún no se han publicado.

## Capacidades

- Generación de texto autoregresiva con el pipeline text-generation de transformers.
- Razonamiento y matemáticas heredados del modelo base ERNIE-5.5-Flash-Preview (no verificados en esta cuantización).
- Generación de código (capacidad del modelo base, no validada en esta versión cuantizada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Contexto largo de hasta 128K tokens con KV cache HCA de menos de 1 GiB.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: el paquete cabe íntegramente en una RTX PRO 6000 Blackwell con más de 3 GiB de margen para el KV cache, lo que permite servir un modelo de 280B totales sin sharding multi-GPU.
- Investigación en cuantización extrema: sirve como referencia reproducible de PTQ a 2,891 bpw con esquema U-shaped, útil para estudiar el impacto de VQ-4096 y 4-Coset VQ8 en la calidad por capa.
- Procesamiento de documentos largos: con 128K de contexto y un KV cache HCA inferior a 1 GiB, se puede usar para resumir o extraer información de contratos, informes o expedientes extensos en una única GPU.
- Generación de código en pipelines internos: al heredar las capacidades del modelo base, puede integrarse en asistentes de programación o revisión de código, aunque requiere validación previa de calidad tras la cuantización.
- Prototipado de agentes con contexto largo: el bajo consumo de KV cache permite mantener sesiones multi-turno prolongadas en memoria sin fragmentar el modelo entre GPUs.
- Evaluación comparativa de cuantizaciones: útil para medir degradación de KLD, PPL y Top-1% frente al BF16 original una vez el autor publique las métricas finales.
- Servicio de inferencia de bajo coste por GPU: al evitar el sharding multi-GPU, reduce la infraestructura necesaria para servir un MoE de 280B en entornos con GPUs de 96 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las métricas finales de KLD, PPL y Top-1% sobre All_Val_32768 se publicarán tras completar la co-destilación global y la verificación ciega.

## Requisitos de hardware

- VRAM estimada: 92,58 GiB en GPU más 1,535 GiB en CPU fijada (94,12 GiB totales, 2,891 bpw efectivos).
- GPU recomendada: una única NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120); el autor menciona explícitamente esta configuración como objetivo residente.
- Cabe en GPU consumer: no, requiere una GPU de 96 GB; no cabe en RTX 4090 (24 GB) ni en configuraciones de 48 GB.
- Opciones de despliegue: transformers con la librería ernie5_5_moe; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw (esta ficha) | 280B / 14B | 128K | Apache 2.0 | Hugging Face, 7,3 GB de repo |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 280B / 14B | 128K | no disponible en la información | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base | 280B / 14B | 128K | Apache 2.0 (heredada) | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,891 bpw puede degradar la calidad respecto al BF16 original; el autor aún no ha publicado las métricas de verificación (KLD, PPL, Top-1%).
- El estado del repositorio es "Streaming Phase 1 PTQ"; la co-destilación global y la verificación final están pendientes, por lo que los pesos pueden no ser definitivos.
- Requiere hardware específico (GPU Blackwell SM120 de 96 GB); no es portable a GPUs consumer ni a arquitecturas anteriores sin adaptación.
- Depende de la librería ernie5_5_moe y de transformers; no se indica compatibilidad con otros motores de inferencia.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe de esta versión.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta publicación.
- Sesgos conocidos: no disponible en la información proporcionada.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base baidu/ERNIE-5.5-Flash-Preview-BF16 antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/ERNIE-5.5-Flash-Preview-WV-v6.4-2.89bpw-SM120
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
