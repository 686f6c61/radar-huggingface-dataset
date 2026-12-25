# gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-5bit-dynamic

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-5bit-dynamic es una versión cuantizada en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario gpustack. Se trata de una cuantización dinámica mixta de 5 bits (con override de precisión por módulo) pensada para ejecutarse en Apple Silicon con el motor de inferencia Genie, manteniendo el vision tower completo en BF16.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamaño (nombre 95B con 7B activos, indicando arquitectura MoE) en hardware Apple sin perder capacidades de visión. Al usar cuantización dinámica con precisión variable según el módulo (4 bits MXFP4 para algunas capas, 8 bits para otras, 5 bits por defecto y BF16 para el encoder visual y routers), busca un equilibrio entre huella de memoria (~54,42 GiB en 4 shards) y fidelidad.

Es relevante ahora porque permite inferencia local de un modelo tipo Mistral Large 5 multimodal en Macs con memoria unificada (UMA), mediante un motor nativo Metal como Genie, con soporte de cuantización MLX y sin dependencia de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral_large5 (multimodal, MoE segun el nombre del modelo base; detalles exactos no disponibles) |
| Parametros totales | 95B (segun el ID del modelo base; no verificado) |
| Parametros activos | 7B (segun el ID del modelo base; A7B indica activos; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit dynamic (group_size=64, method rtn); overrides: 4-bit OCP MXFP4 (G32) en 58 modulos, 8-bit Q8G64 en 217 modulos, BF16 preservado en vision_tower, normas, routers y varios parametros |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE.md) |
| Formato de pesos | safetensors (MLX, 4 shards, ~54,42 GiB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia mistral_large5 de Mistral AI, con arquitectura multimodal image-text-to-text. El nombre NemoChonk-Nano-95B-A7B sugiere una arquitectura MoE con 95B parametros totales y 7B activos por token, aunque la model card no detalla el número de expertos, la longitud de contexto ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO). No se dispone de información sobre innovaciones técnicas específicas más allá de las propias de la familia Mistral Large 5.

Esta versión concreta no reentrena el modelo, sino que aplica una cuantización dinámica en MLX. Los tensores cuantizados usan packing affine estándar de MLX con group_size=64 y método rtn, en safetensors alineados a cabeceras de 64 bytes sin claves de padding virtual. Las precisiones se asignan por módulo: 4-bit MXFP4 (G32, lossless) para w1 y w2 (58 overrides), 8-bit Q8G64 para lm_head, embed_tokens, w1, w2, o_proj, wqkv_gate y otros tipos (217 overrides), 5-bit Q5G64 por defecto en el resto de proyecciones cuantizadas, y BF16 preservado para vision_tower, normas, A_log, dt_bias, conv1d, parámetros wide-residual y routers MoE (mlp.gate, router_biases). Los overrides de precisión se almacenan en config.json.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Comprension de imagenes mediante vision tower en BF16 (capacidades vision basicas descritas en la model card como multimodal).
- Razonamiento y generacion de codigo (ejemplo de uso: "Write a Python Fibonacci function").
- Soporte de arquitectura MoE con routers preservados en BF16.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Tool calling, function calling, agentes, thinking mode, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: usar Genie para servir el modelo en un Mac con memoria unificada suficiente (~54,42 GiB de pesos), permitiendo conversaciones con imágenes sin GPU dedicada.
- Asistente de codigo en escritorio: integrado con Genie (genie serve / genie generate), el modelo puede generar funciones y scripts a partir de prompts de texto, aunque la longitud de contexto no está documentada.
- Analisis de documentos con imagenes: al ser image-text-to-text y preservar el vision tower en BF16, puede usarse para preguntas sobre diagramas, capturas o pantallas en flujos locales.
- Prototipado de agentes multimodales en macOS: el endpoint de Genie (genie serve) expone una API utilizable por herramientas locales para flujos de chat y visión.
- Evaluacion de cuantizaciones mixtas: este checkpoint sirve como caso de estudio para comparar precisión mixta (4/5/8 bits) frente al modelo original en tareas de texto y visión.
- Integracion con usuarios no tecnicos en Mac: la instalación simple (npm install -g @gpustack/genie) permite desplegar un modelo de 95B en hardware de escritorio para demostraciones o uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: ~54,42 GiB de pesos cuantizados en 4 shards; para inferencia real se necesita memoria unificada adicional para contexto y activaciones. No se especifica la cantidad total recomendada.
- Plataforma: Apple Silicon (Mac), con macOS 14.0+ compatible y macOS 26.0+ recomendado.
- GPUs dedicadas (A100, H100, RTX 4090): no compatibles, al ser un checkpoint MLX para Apple Silicon; no disponible soporte fuera de Metal.
- Consumer GPU: no aplica; sí cabe en Macs con memoria unificada suficiente (se requiere al menos ~55 GiB; el modelo no indica un mínimo oficial).
- Despliegue: Genie (https://github.com/gpustack/genie), motor binario único con kernels Metal/Metal 4, context sizing UMA automático y zero-copy radix prefix caching.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-5bit-dynamic (este) | 95B total / 7B activos (segun nombre) | no disponible | other | MLX safetensors, Apple Silicon | HF/Genie |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B total / 7B activos (segun nombre) | no disponible | other | safetensors, multiplataforma | HF |
| Otras cuantizaciones (GGUF/AWQ) de modelos 95B+ MoE | no disponible | no disponible | no disponible | dependiente | no disponible |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas del modelo original en la información proporcionada.

## Limitaciones y advertencias

- Esta es una cuantización (4/5/8 bits mixta) con pérdida potencial de calidad frente al modelo original; no hay benchmarks publicados que confirmen la fidelidad.
- No se disponen de idiomas soportados, longitud de contexto ni detalles de entrenamiento; pueden existir limitaciones no documentadas.
- Licencia "other": es obligatorio revisar LICENSE.md antes de uso comercial o redistribución; las condiciones no están resumidas.
- Requiere hardware Apple Silicon con memoria unificada elevada (~55 GiB para pesos), lo que limita a Macs de alta gama.
- Pensado para Genie (aunque MLX-VLM también aparece en tags); fuera de la plataforma MLX no se proporciona guía de despliegue.
- Riesgo de alucinación y sesgos: no evaluados en la model card; tratar con cautela en producción.
- La creación del repo es de 2026-12-25 con 0 descargas y 0 likes: no hay evidencia de uso o validación comunitaria.
- Los conteos de parámetros del nombre (95B/7B) no están verificados según la nota de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Genie: https://github.com/gpustack/genie
- Licencia: LICENSE.md dentro del repositorio HF
- Paquete npm: @gpustack/genie
