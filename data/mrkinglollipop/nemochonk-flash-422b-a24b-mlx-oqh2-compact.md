# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact

## Resumen
NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact es una conversión a formato MLX del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario MrKingLollipop. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos, derivado de la familia Mistral Large 5 y adaptado para ejecutarse íntegramente en memoria unificada de Apple Silicon de 128 GB mediante cuantización compacta de 2 bits con bloques de 128 neuronas y kernels Metal personalizados (oQh2).

La aportación principal de esta versión es la compactación sin pérdida de neuronas muertas (valores exactamente cero) en las capas MoE con activación squared_relu, lo que reduce el checkpoint de 106,4 GiB a unos 93,4 GiB y permite mantener los 512 expertos en RAM sin poda de expertos ni descarga a SSD. Incluye además una cabeza de decodificación especulativa MTP de profundidad 3 integrada y routers en FP32/BF16, lo que facilita la generación con verificación especulativa en hardware Apple.

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de escala frontera en equipos de consumo (Mac con 128 GB), un escenario históricamente limitado por la memoria y el ancho de banda. El modelo está etiquetado como text-generation, con licencia Mistral 5 Ecosystem Open-Weight License, y su repo ocupa 100,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral Large 5), con atención lineal GDP, capas MoE squared_relu con expertos enrutados y expertos compartidos, y cabeza MTP de profundidad 3 |
| Parametros totales | 422B (según nombre y model card; recuento no verificado) |
| Parametros activos | 24B (según nombre y model card; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh2 (2 bits con bloques de 128 neuronas, FWHT<128> y escalado Hadamard por bloque); tronco compartido en 4 bits (gs=64); routers, normas y compuertas WideResidual en FP32/BF16; base MXFP4 disponible en el modelo padre |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (MLX); repo de 100,3 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE de la familia Mistral Large 5 con 512 expertos enrutados por capa y expertos compartidos. Las capas MoE emplean activación squared_relu y proyecciones latentes down/up; el tronco de atención combina atención estándar con atención lineal GDP. Los routers, las normas y las compuertas WideResidual se conservan en FP32/BF16, mientras que el tronco compartido (atención, GDP, expertos compartidos, proyecciones latentes, embeddings y lm_head) se cuantiza a 4 bits con group size 64.

La innovación técnica de esta conversión es doble. Primero, la compactación exacta de neuronas muertas: se detectan unos 22,15 millones de neuronas FFN con valor exactamente cero (16,31 % del total en capas MoE, hasta un 75 % en capas tempranas) y se eliminan sin alterar la función previa a la cuantización (coseno = 1,000000). Segundo, el empaquetado en bloques de 128 neuronas ordenadas por norma L2 descendente, con transformada rápida de Walsh-Hadamard FWHT<128> y escalado Lloyd-Max por bloque (bscale en w2, rscale en w1 a 256), lo que garantiza invariancia de lote bit a bit (0,000000) entre decodificación T=1, verificación MTP-3 con T=4 y prefill ordenado R=8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La cabeza MTP de profundidad 3 está integrada de serie para decodificación especulativa. Los kernels oQh2 de 128 tiles se implementan como kernels Metal personalizados (mx.fast.metal_kernel) y no están incluidos en oMLX 0.8.8/0.8.9 de serie, por lo que el repo incluye un parche reversible y un runner independiente.

## Capacidades
- Generación de texto autoregresiva con modo de razonamiento configurable mediante reasoning_effort ("low", "high", "max").
- Decodificación especulativa nativa con cabeza MTP de profundidad 3, que acelera la generación en Apple Silicon.
- Ejecución en memoria unificada de Apple Silicon con MLX y oMLX, con caché de prefijos y batching en oMLX.
- Compatibilidad con plantillas de chat mediante el tokenizador tekken.json incluido.
- Servidor local compatible con la API de OpenAI (puerto 8080) para integración con clientes como OpenCode, Cursor o curl.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la información).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente; el modo de razonamiento y la decodificación especulativa están presentes, pero no se documentan flujos de agente.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso
- Asistencia de código en local en un Mac de 128 GB: el modelo puede generar funciones y parches (por ejemplo, merge_intervals en Python) mediante el runner CLI o el servidor OpenAI-compatible, sin salida a la nube y con 28-30 tok/s de decodificación en M5 Max.
- Desarrollo integrado en IDE: el servidor local en :8080 es compatible con clientes como Cursor u OpenCode, de modo que se puede usar como backend de autocompletado y chat con contexto de prefijo cacheado.
- Evaluación de modelos MoE de gran escala en investigación: permite estudiar el comportamiento de un MoE de 422B/24B activos con 512 expertos por capa en hardware de consumo, sin poda de expertos, gracias a la compactación sin pérdida.
- Pruebas de decodificación especulativa: la cabeza MTP de profundidad 3 integrada permite medir ganancias de throughput con verificación T=4 frente a decodificación T=1, con invariancia de lote verificada (0,000000).
- Generación por lotes con prefill cacheado: oMLX ofrece caché de prefijos y batching; el prefill a 8K alcanza 312,7 tok/s, adecuado para tareas de resumen o extracción sobre documentos largos.
- Experimentación con cuantización extrema: el formato oQh2 de 2 bits con FWHT<128> sirve como banco de pruebas para evaluar el impacto de la cuantización de 2 bits en un MoE de gran tamaño frente al tronco en 4 bits.
- Despliegue sin conexión en entornos con requisitos de privacidad: al ejecutarse 100 % en RAM local (93,8 GiB pico, sin swap ni descarga a NVMe), es apto para procesar datos sensibles que no deben salir del equipo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta métricas de rendimiento de inferencia verificadas en un Apple M5 Max de 128 GB con oMLX parcheado y MTP de profundidad 3, sin descarga a NVMe:

| Modelo | Disco | RAM pico | Decode 1K | Decode 8K | Prefill 8K |
|---|---:|---:|---:|---:|---:|
| NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact | 93,4 GiB | 93,8 GiB | 30,0 tok/s | 28,4 tok/s | 312,7 tok/s |

## Requisitos de hardware
- VRAM/RAM estimada: unos 93,4 GiB en disco y 93,8 GiB de pico en memoria unificada; requiere un Mac con 128 GB de memoria unificada para mantener los 512 expertos residentes sin swap.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (la medición se hizo en M5 Max); no aplica a A100, H100 ni RTX 4090, ya que el formato es MLX y está orientado a Apple Silicon.
- Cabe en GPU de consumo: solo en Mac con 128 GB de memoria unificada; no cabe en GPUs de consumo con 24 GB (RTX 4090) ni en configuraciones de 64 GB.
- Opciones de despliegue: oMLX 0.8.8/0.8.9 con el parche incluido omlx_088_patch_compact_oqh2.py (modo --launch-dmg-app para la app .dmg sin sudo, o --apply/--revert en instalaciones Homebrew/venv); alternativamente, mlx-lm estándar con el runner nemochonk_mlx_runner.py en modo CLI o servidor OpenAI-compatible en :8080.
- Latencia y throughput: 30,0 tok/s en decodificación 1K, 28,4 tok/s en 8K y 312,7 tok/s en prefill 8K, medidos en M5 Max con MTP de profundidad 3.
- Muestreo recomendado: temperature=1.0, top_p=1.0, min_p=0.005, con reasoning_effort en "low", "high" o "max".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact | 422B totales / 24B activos (no verificado) | no disponible | 28-30 tok/s decode, 312,7 tok/s prefill 8K en M5 Max | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales / 24B activos (según nombre) | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4 (modelo padre MLX) | 422B totales / 24B activos (según nombre) | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento frente a modelos de la misma categoría (por ejemplo, otros MoE de escala frontera); los únicos datos comparables son la memoria y el throughput de la versión compacta frente a la no compactada (106,4 GiB frente a 93,4 GiB).

## Limitaciones y advertencias
- El recuento de parámetros (422B totales / 24B activos) procede del nombre y la model card y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La licencia es mistral-5-ecosystem-open-weight-license (license: other); es necesario revisar LICENSE.md para conocer las condiciones de uso comercial y las restricciones aplicables.
- Los idiomas soportados y la longitud de contexto no están declarados en la información disponible.
- El formato oQh2 de 2 bits con bloques de 128 neuronas requiere kernels Metal personalizados; oMLX 0.8.8 y 0.8.9 de serie no los incluyen (el PR upstream #6626 solo compacta MXFP4 de 4 bits) y su cargador mistral_large5 espera un envoltorio VLM con text_config anidado, lo que provoca KeyError: 'n_layers' en configuraciones planas MistralLarge5ForCausalLM. Es obligatorio aplicar el parche incluido o usar el runner independiente.
- La compactación de neuronas muertas es exacta respecto a la función previa a la cuantización, pero la cuantización a 2 bits del tronco de expertos introduce pérdida frente al modelo base en precisión completa; no se han publicado evaluaciones de calidad que cuantifiquen esa pérdida.
- Requiere 128 GB de memoria unificada para funcionar sin swap ni descarga a NVMe; en configuraciones inferiores el modelo no cabe íntegramente.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.
- El modelo está orientado a Apple Silicon (MLX); no es directamente desplegable en GPUs NVIDIA con vLLM, TGI o llama.cpp sin conversión adicional.

## Enlaces
- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo padre MLX MXFP4: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4
- Licencia: LICENSE.md (incluido en el repositorio)
- Parche de compatibilidad oMLX: omlx_088_patch_compact_oqh2.py (incluido en el repositorio)
- Runner MLX independiente: nemochonk_mlx_runner.py (incluido en el repositorio)
- Tokenizador: tekken.json (incluido en el repositorio)
