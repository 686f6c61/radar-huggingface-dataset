# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es una compilación cuantizada en 8 bits del modelo Qwen4-35B-A3B, una arquitectura MoE (mezcla de expertos) con capacidades multimodales de imagen a texto, publicada por el usuario CreeJee. El modelo parte del esqueleto oficial `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` y le injerta pesos BF16 procedentes de `ukisai/Swift-Qwen4-35B-A3B`, además de fusionar dos LoRA de corrección multilingüe (una en el tronco y otra en la cabeza de salida) para mitigar fugas de idioma y mejorar la coherencia en lenguas no inglesas, con especial énfasis en coreano.

La relevancia de esta ficha radica en que es una de las pocas builds de Qwen4-35B-A3B optimizadas específicamente para el stack MLX de Apple Silicon, con decodificación especulativa nativa (MTP), soporte de offload del árbol N-gram PLE a SSD y un formato de cuantización híbrido (expertos en 8 bits, tronco en 8 bits con `group_size=64`) que reduce el peso residente en memoria a unos 36,3 GiB cuando se activa el offload. Está pensada para ejecutarse en Macs de 64 GB o superiores con el runtime oMLX y la extensión Splash.

El modelo declara licencia Apache 2.0, pipeline `image-text-to-text` y un total de 56.823.261.843 parámetros en safetensors, aunque la nomenclatura "35B-A3B" sugiere un MoE con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token; el recuento real de safetensors incluye también el draft MTP y las tablas PLE. No se dispone de model card oficial del modelo base en la información proporcionada, por lo que muchos datos de arquitectura y entrenamiento quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida (self_attn + DeltaNet/linear_attn), MTP nativo y PLE N-gram |
| Parametros totales | 56.823.261.843 (safetensors, incluye draft MTP y tablas PLE); nomenclatura comercial "35B-A3B" |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 131.072 tokens (configuración recomendada `max_context_window`) |
| Tipos de cuantizacion | 8 bits en expertos MoE enrutados (`group_size=64`), 8 bits en PLE (`group_size=32`), 8 bits en tronco y `lm_head` (`group_size=64`, affine); sin doble cuantización |
| Idiomas soportados | no disponible en la model card; se infiere multilingüe por los LoRA de corrección y pruebas en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, ~57,8 GiB), librería MLX |

## Arquitectura y entrenamiento

El modelo es una build cuantizada y fusionada, no un entrenamiento desde cero. La arquitectura subyacente es un transformer MoE de la familia Qwen4 con atención híbrida: combina capas de atención clásica (`self_attn.{q,k,v,o}_proj`) con capas DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`), e incorpora un draft MTP (multi-token prediction) nativo para decodificación especulativa, un índice disperso (sparse indexer), expertos compartidos y tablas PLE N-gram. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto.

El proceso de construcción descrito en la model card es una cirugía de pesos: se parte del esqueleto `oQ8e-mtp` ya cuantizado, se cargan 190 proyecciones del tronco y el `lm_head` en BF16 sin cuantizar procedentes de `ukisai/Swift-Qwen4-35B-A3B`, y se fusionan dos LoRA en `float32` antes de recuantizar en una sola pasada a 8 bits. La LoRA del tronco (`Baguvics`, r=16, alpha=16, escala 1.0) y la del `lm_head` (`LPFchan v3.2`, r=37, alpha=37, escala 0.80) están orientadas a corregir fugas de idioma y mejorar la coherencia multilingüe. La fidelidad de la fusión se documenta con métricas: similitud coseno media de 0,999946 en pesos del tronco y 0,998790 en filas activas del `lm_head`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (etiquetas think) y modo no-thinking.
- Razonamiento matemático y demostraciones formales (probado con una prueba matemática en coreano).
- Generación de código y soporte de tool calling / function calling (probado con `search_code` y `read_file`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Soporte multilingüe con corrección específica de fugas de idioma, con pruebas verificadas en coreano.
- Decodificación especulativa mediante draft MTP nativo.
- Modo agente con razonamiento multi-paso y llamadas a herramientas encadenadas.
- Offload del árbol N-gram PLE a SSD para reducir la huella residente en memoria.

## Casos de uso

- Asistente de razonamiento matemático en coreano o multilingüe: el modelo ha demostrado generar pruebas matemáticas completas con 1.441 tokens y 251 tok/s en Apple M5 Max, sin caracteres corruptos, lo que lo hace apto para tutoría o verificación formal en entornos Apple Silicon.
- Agente de código con tool calling: integrado en un pipeline de búsqueda y lectura de ficheros (`search_code`, `read_file`), puede orquestar tareas de revisión de código o refactorización en un IDE o CI/CD, con la ventaja de que el modo agente está verificado con 109 tok/s.
- Generación de documentación técnica multilingüe: con 131.072 tokens de contexto y corrección de fugas de idioma, es adecuado para redactar blogs técnicos o documentación larga en coreano y otras lenguas, como demuestra la prueba de blog con 2.649 tokens generados.
- Atención al cliente multilingüe: la ventana de contexto larga y el modo conversacional permiten gestionar hilos multi-turno con historial extenso, y los LoRA de corrección reducen respuestas en el idioma equivocado.
- Procesamiento de documentos con imagen y texto: al ser `image-text-to-text`, puede extraer y razonar sobre contenido de capturas, diagramas o PDFs escaneados en flujos de digitalización.
- Despliegue local en Mac de 64 GB: con el offload PLE activado, la huella residente baja a ~36,3 GiB, lo que permite ejecutar el modelo en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada, útil para prototipado offline y entornos con requisitos de privacidad.
- Investigación en eficiencia de inferencia: la combinación de MTP, PLE N-gram y offload SSD lo convierte en una plataforma para estudiar decodificación especulativa y gestión de memoria en MLX.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de throughput en Apple M5 Max de 64 GB con oMLX 0.8.6rc1 y Splash 1.7.6 + DFlash2, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K).

| Prueba | Finalización | Tokens | Throughput | Caracteres Han / U+FFFD |
|---|---|---|---|---|
| Prueba matemática en coreano (seed=42, max_tokens=4096) | stop | 1.441 (think=1.219 chars) | 251,20 tok/s | 0 / 0 |
| Llamada multi-herramienta (búsqueda + lectura de código, seed=45) | tool_calls | 112 | 109,25 tok/s | 0 / 0 |
| Blog en coreano con DeltaNet (seed=101, max_tokens=8192) | stop | 2.649 (think=1.908 chars, content=3.260 chars) | 118,03 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- Peso en disco: ~57,8 GiB repartidos en 13 shards safetensors; el repo completo ocupa 62,1 GB.
- RAM residente: ~36,3 GiB con `qwen4_ple_ssd_offload=true` (recomendado en Macs de 64 GB); ~57,8 GiB sin offload.
- Hardware verificado: Apple M5 Max de 64 GB. No hay datos de ejecución en GPU NVIDIA o AMD.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) sin cuantización adicional; la variante de 4 bits del mismo autor reduce el peso a ~33,0 GiB y la residente a ~20,9 GiB.
- Runtime: oMLX 0.8.6rc1 con Splash 1.7.6 y DFlash2; requiere `trust_remote_code: true`.
- Contexto recomendado: `max_context_window=131072` para dejar margen de memoria.
- Throughput medido: entre 109 y 251 tok/s según la tarea en M5 Max de 64 GB.
- Muestreo recomendado en modo thinking/agente: temperature 0,75, top_p 0,90, top_k 20, repetition_penalty 1,05, presence_penalty 0,7; en modo no-thinking: temperature 0,70, top_p 0,80, top_k 20, repetition_penalty 1,05, presence_penalty 1,2–1,5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (oQ8e-mtp) | 56,8B safetensors (35B-A3B nominal) | 131.072 | 8 bits expertos + tronco | ~57,8 GiB / ~36,3 GiB residente | Apache 2.0 | Hugging Face, MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | mismo esqueleto | 131.072 | 6 bits expertos + 8 bits tronco | ~45,4 GiB / ~28,7 GiB residente | Apache 2.0 | Hugging Face, MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | mismo esqueleto | 131.072 | 4 bits expertos + 8 bits tronco | ~33,0 GiB / ~20,9 GiB residente | Apache 2.0 | Hugging Face, MLX |
| ukisai/Swift-Qwen4-35B-A3B (base BF16) | 35B-A3B nominal | no disponible | BF16 | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Es una build comunitaria derivada de un modelo base no oficial; la model card del Qwen4-35B-A3B original no está incluida, por lo que se desconocen sesgos y datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking puede producir cadenas de razonamiento largas que no siempre convergen a una respuesta correcta.
- El modelo está optimizado exclusivamente para MLX y Apple Silicon; no hay garantías de funcionamiento en vLLM, llama.cpp, TGI u otros runtimes sin conversión adicional.
- El offload PLE a SSD introduce dependencia de la velocidad del disco y puede degradar la latencia en Macs con SSD lentos o con poca RAM libre.
- Los LoRA de corrección multilingüe se han validado principalmente en coreano; el comportamiento en otros idiomas (castellano incluido) no está verificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una fusión de múltiples modelos base y LoRA conviene verificar las licencias de cada componente upstream (`ukisai`, `Baguvics`, `LPFchan`, `mlx-community`).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- Requiere `trust_remote_code: true`, lo que implica ejecutar código del autor; revisar los scripts antes de usarlo en producción.
- La cuantización a 8 bits con `group_size=64` puede introducir degradación sutil en tareas de precisión numérica; las métricas de fidelidad publicadas son de similitud de pesos, no de rendimiento downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Pesos BF16 de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección del tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección del `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante 4 bits: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante 6 bits: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Script de construcción híbrida: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp/blob/main/scripts/build_swift_oq4e_hybrid.py
- Métricas de fidelidad de fusión: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp/blob/main/merged-hybrid.json
