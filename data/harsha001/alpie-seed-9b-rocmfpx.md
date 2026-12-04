# Harsha001/Alpie-Seed-9B-ROCmFPX

## Resumen

Alpie Seed 9B es un modelo de lenguaje y visión de 9.000 millones de parámetros desarrollado por 169Pi AI, post-entrenado mediante SFT y GRPO a partir de Qwen3.5-9B. Está diseñado para razonamiento, generación de código y comprensión de imágenes en inglés y diez lenguas de la India (hindi, bengalí, maratí, guyaratí, telugu, malabar, punyabí, canarés, oriya y tamil). Esta ficha cubre la variante ROCmFPX publicada por el usuario Harsha001, una cuantización GGUF de 8 y 6 bits optimizada para GPUs AMD mediante un fork de llama.cpp.

El modelo resuelve el problema de desplegar un VLM de ~9B con capacidades de razonamiento y visión en hardware AMD de consumo y gama profesional, incluyendo los APU Strix Halo, usando tipos de peso de bajo bit con menor deriva que las cuantizaciones estándar de llama.cpp. La arquitectura combina atención con compuertas y capas DeltaNet con estado (SSM híbrido), lo que exige soporte específico en el runtime.

Es relevante ahora porque demuestra una ruta de cuantización de bajo bit con corrección de escala por tensor (`LLAMA_ROCMFPX_TENSOR_SCALE=1`) que reduce sustancialmente la divergencia KL respecto a BF16 en comparación con los formatos stock, y porque el modelo base cubre diez idiomas indios poco representados en la oferta abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas DeltaNet con compuertas (gated DeltaNet), derivado de Qwen3.5-9B |
| Parametros totales | 8.953.803.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (soporte del modelo); `-c` controla la reserva de memoria en llama.cpp |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, publicado con nombre Q6_K_ROCMFPX); encoder de visión F16 |
| Idiomas soportados | en, hi, bn, mr, gu, te, ml, pa, kn, or, ta |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base 169Pi/Alpie_seed es un VLM de ~9B construido sobre Qwen3.5-9B, con una arquitectura híbrida que combina atención con compuertas y proyecciones DeltaNet con estado (`attn_gate`, `ssm_out`, `ssm_alpha`, `ssm_beta`), más un encoder de visión separado que en esta variante se distribuye como `mmproj-Alpie-Seed-9B-F16.gguf`. El post-entrenamiento del modelo original se realizó con SFT seguido de GRPO (optimización de política con recompensas grupales), orientado a razonamiento, código y comprensión de imágenes.

Esta variante ROCmFPX no modifica el modelo: solo recuantiza los pesos BF16 originales a GGUF con tipos de bajo bit del fork de llama.cpp. El proceso usa una importance matrix calculada sobre texto de calibración general en fragmentos de 512 tokens y cuantización con `llama-quantize --imatrix`. La innovación técnica clave es la corrección de escala por tensor: con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, cada matriz de pesos se multiplica por una potencia de dos y se almacena la inversa como `<name>.scale`, que el fork vuelve a aplicar tras el producto matricial. Desde el 7 de noviembre de 2026 (commit `abdbcde56`), esta corrección también se aplica a las proyecciones DeltaNet con compuertas, que antes quedaban imprecisas incluso en 8 bits. El tokenizador y la plantilla de chat se heredan sin cambios de los ficheros de 169Pi.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto (etiquetas think) y desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Comprensión de imágenes (pipeline image-text-to-text): descripción de escenas y objetos a partir de entrada visual, usando el encoder `mmproj` en F16.
- Generación y razonamiento sobre código, heredado del post-entrenamiento del modelo base.
- Capacidades multilingües en inglés y diez lenguas de la India: hindi, bengalí, maratí, guyaratí, telugu, malabar, punyabí, canarés, oriya y tamil.
- Conversación multi-turno con plantilla de chat compatible con `--jinja`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Entrada de vídeo: no soportada en esta implementación (llama.cpp acepta solo texto e imágenes).

## Casos de uso

- Razonamiento asistido con traza de pensamiento: el modelo genera un bloque de pensamiento antes de responder por defecto, útil en tareas de análisis que requieren justificación explícita; se puede desactivar para respuestas directas de baja latencia.
- Descripción y análisis de imágenes en local: con el encoder `mmproj` en F16 se pueden procesar fotografías o capturas y obtener descripciones textuales, adecuado para catalogación de imágenes o accesibilidad sin depender de servicios en la nube.
- Atención multilingüe para el mercado indio: cubre diez idiomas del subcontinente, lo que permite construir asistentes de atención al cliente o traducción en hindi, tamil, telugu y otras lenguas con un único modelo.
- Despliegue en hardware AMD: gracias a los tipos ROCmFPX y al soporte Vulkan/HIP del fork, se puede ejecutar en GPUs AMD y APUs Strix Halo (gfx1151) o RX 7900 (gfx1100), escenario donde las cuantizaciones stock rinden peor.
- Generación de código en pipelines locales: el modelo hereda capacidades de código de Qwen3.5-9B y puede integrarse en entornos de desarrollo con llama.cpp como servidor (`llama-server`), aunque el soporte de tool calling no está documentado en esta variante.
- Experimentación con cuantización de bajo bit: los ficheros sirven como referencia para evaluar la deriva KL de formatos ROCmFPX frente a Q8_0 y Q6_K estándar en tareas de investigación sobre compresión de modelos.
- Procesamiento de documentos largos: con hasta 262.144 tokens de contexto (limitado por la memoria reservada con `-c`), permite resumir o extraer información de documentos extensos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` frente a un GGUF BF16, sobre 40 fragmentos de 512 tokens de wikitext-2:

| Fichero | Tamano | KL a BF16 | Mismo token superior |
|---|---:|---:|---:|
| Q8_0_ROCMFPX | 9,3 GB | 0,00039 | 99,5% |
| Q6_0_ROCMFPX (publicado como Q6_K) | 7,4 GB | 0,0025 | 97,7% |
| Stock Q8_0 | 9,6 GB | 0,00042 | 99,2% |
| Stock Q6_K | 7,4 GB | 0,0045 | 97,8% |
| Stock Q4_K_M | 5,7 GB | 0,0185 | 94,4% |

Efecto de la corrección de escala por tensor en las proyecciones DeltaNet (commit del 7 de noviembre de 2026):

| KL a BF16 | Antes | Después |
|---|---:|---:|
| 8 bits | 0,0024 | 0,00039 |
| 6 bits | 0,0064 | 0,0025 |

No hay datos de latencia ni throughput. El autor indica que los ficheros no se han probado todavía en hardware AMD real.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB para el fichero de 8 bits más 0,9 GB del encoder de visión; unos 7,4 GB para el de 6 bits más el encoder. Hay que sumar la memoria de la caché KV según el contexto reservado con `-c` (por ejemplo, 32.768 tokens en el ejemplo de la model card).
- GPU recomendadas: el fork soporta Vulkan y HIP/ROCm; objetivos documentados gfx1151 (APU Strix Halo) y gfx1100 (RX 7900). No se especifican modelos A100 o H100, que quedan fuera del objetivo del fork.
- Cabe en GPU de consumo: sí, en GPUs AMD con al menos 10-11 GB de VRAM para el fichero de 8 bits con contexto moderado, y en APUs Strix Halo con memoria unificada.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX compilado desde el 7 de noviembre de 2026 o posterior, con `llama-server`. Los ficheros no cargan en llama.cpp stock, LM Studio, Ollama ni otras compilaciones de ROCmFPX.
- Latencia y throughput: no disponibles; el autor pide a la comunidad que reporte velocidad y calidad en la pestaña Community.
- Para 4 bits, la model card recomienda usar los ficheros stock de 169Pi/Alpie_Seed_GGUF, ya que la mejor receta de 4 bits propia (6,6 GB, KL 0,0153) resultaba mayor que un Q4_K_M stock con apenas menos deriva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---:|---|---|---|---|
| Alpie Seed 9B (esta variante ROCmFPX) | 8,95B | 262.144 | en + 10 idiomas de la India | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| Alpie Seed 9B (stock de 169Pi) | 8,95B | 262.144 | en + 10 idiomas de la India | Apache-2.0 | GGUF stock 2/3/4 bits, Ollama |
| Qwen3.5-9B (modelo base del que deriva) | ~9B | no disponible en la información | no disponible en la información | no disponible en la información | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros no se han probado en hardware AMD real según el autor; el rendimiento y la calidad en producción están sin verificar.
- Requieren una compilación específica del fork ROCmFPX posterior al 7 de noviembre de 2026; no funcionan en llama.cpp stock, LM Studio, Ollama ni otras builds, lo que limita la portabilidad.
- Las métricas KL se midieron sobre texto general en inglés (wikitext-2), no sobre razonamiento, código ni lenguas indias, por lo que la fidelidad en esos dominios no está caracterizada.
- El modo de pensamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- No hay fichero de 4 bits en esta variante; para ese nivel hay que recurrir a los ficheros stock de 169Pi.
- La entrada de vídeo del modelo original no está soportada en llama.cpp.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se aplican los del modelo base Qwen3.5-9B, no caracterizados aquí.
- Licencia Apache-2.0, que permite uso comercial, pero el autor declara que esta no es una release oficial de Alpie Seed y que todo el crédito del modelo corresponde a 169Pi AI.
- La corrección de escala por tensor depende de la variable de entorno `LLAMA_ROCMFPX_TENSOR_SCALE=1` en el momento de la cuantización; los pesos ya publicados la incorporan, pero cualquier recuantización debe replicarla.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/Harsha001/Alpie-Seed-9B-ROCmFPX
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- GGUF stock de 169Pi: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Versión en Ollama: https://ollama.com/169pi/alpie-seed
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Commit de la corrección DeltaNet: https://github.com/HarshaVardhan3002/ROCmFPX/commit/abdbcde56
- Modelo Qwen3.5-9B del que deriva: https://huggingface.co/Qwen/Qwen3.5-9B
