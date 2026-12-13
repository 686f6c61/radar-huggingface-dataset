# Harsha001/Alpie-Seed-9B-ROCmFPX

## Resumen

Alpie Seed 9B ROCmFPX es una cuantización en formato GGUF del modelo Alpie Seed 9B, un modelo de visión-lenguaje de 9.000 millones de parámetros desarrollado por 169Pi AI. El modelo original deriva de Qwen3.5-9B mediante post-entrenamiento con SFT y GRPO, y está orientado a razonamiento, generación de código y comprensión de imágenes en inglés y diez lenguas de la India. Esta variante concreta no es un modelo nuevo, sino una redistribución cuantizada publicada por el usuario Harsha001.

La particularidad de esta ficha es el formato de pesos: ROCmFPX, un fork de llama.cpp con tipos de cuantización de bajo bit pensados específicamente para GPUs AMD (Vulkan y HIP/ROCm), con especial atención al hardware Strix Halo. Se ofrecen dos archivos, uno de 8 bits y otro de 6 bits, más un codificador visual en F16 para el procesamiento de imágenes.

Es relevante ahora porque llena un hueco práctico: permite ejecutar un modelo multimodal de 9B con contexto largo en GPUs AMD de consumo, un ecosistema tradicionalmente peor atendido que el de NVIDIA. La contrapartida es que exige un fork concreto de llama.cpp y que, en el momento de la publicación, los archivos no habían sido probados en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con proyecciones gated DeltaNet (según referencias del cuantizador a `attn_gate`, `ssm_out`, `ssm_alpha`, `ssm_beta`); derivado de Qwen3.5-9B |
| Parametros totales | 8.953.803.512 (8,95 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (según la model card); el ejemplo de ejecución usa 32.768 |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits, 9,3 GB) y Q6_0_ROCMFPX (6 bits, 7,4 GB); codificador visual en F16 (0,9 GB) |
| Idiomas soportados | Inglés, hindi, bengalí, maratí, guyaratí, telugu, malabar, punyabí, canarés, oriya y tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Alpie Seed 9B, un vision-language model de 169Pi AI post-entrenado a partir de Qwen3.5-9B mediante SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo. La arquitectura subyacente es un transformer híbrido: la model card del cuantizador menciona explícitamente proyecciones gated DeltaNet (`attn_gate`, `ssm_out`, `ssm_alpha`, `ssm_beta`), lo que indica la presencia de componentes de atención lineal o de estado recurrente junto a la atención clásica. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

La innovación técnica de esta ficha no está en el modelo, sino en la cuantización. ROCmFPX almacena una escala por bloque de pesos como float de 8 bits con paso mínimo fijo, lo que penaliza los bloques de pesos pequeños. La solución aplicada es multiplicar cada matriz de pesos por una potencia de dos antes de cuantizar y guardar la inversa como `<name>.scale`, que el fork vuelve a aplicar tras el producto matricial. Hasta el 7 de noviembre de 2026 el cuantizador omitía las proyecciones gated DeltaNet, dejándolas imprecisas incluso en 8 bits; el commit `abdbcde56` corrige ese comportamiento y reduce la divergencia KL de 0,0024 a 0,00039 en 8 bits y de 0,0064 a 0,0025 en 6 bits. La cuantización se realizó con importance matrix (`llama-quantize --imatrix`) y `LLAMA_ROCMFPX_TENSOR_SCALE=1`; el tokenizador y la plantilla de chat se mantienen sin cambios respecto a los archivos originales de 169Pi.

## Capacidades

- Generación de texto y razonamiento multi-paso: el modelo piensa antes de responder por defecto, mostrando un bloque de razonamiento previo a la respuesta final.
- Comprensión de imágenes: pipeline image-text-to-text, con codificador visual F16 separado; la model card reporta descripciones correctas de dos imágenes de prueba (una figura de zorro y un casco de bicicleta).
- Generación de código: el modelo base está post-entrenado para tareas de programación.
- Capacidades multilingües en once idiomas: inglés y diez lenguas de la India (hindi, bengalí, maratí, guyaratí, telugu, malabar, punyabí, canarés, oriya y tamil).
- Modo de razonamiento conmutable: se puede desactivar el bloque de pensamiento con `--chat-template-kwargs '{"enable_thinking":false}'` para obtener respuestas directas.
- Conversación multi-turno con contexto muy largo (hasta 262.144 tokens).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción y análisis de imágenes en local sobre GPU AMD: el modelo acepta imagen y texto y genera descripciones o respuestas sobre el contenido visual, usando el archivo `mmproj-Alpie-Seed-9B-F16.gguf` junto al GGUF principal. Adecuado para entornos donde no se quiere enviar imágenes a una API externa.
- Procesamiento de documentos largos en inglés o lenguas de la India: con hasta 262.144 tokens de contexto, se pueden ingestar informes, contratos o expedientes completos y formular preguntas sobre ellos en una sola pasada, sin trocear el texto.
- Asistencia a desarrolladores en GPUs AMD: la variante de 8 bits mantiene el 99,5 % de coincidencia en el token más probable respecto a BF16, lo que la hace apta para generación de código donde pequeñas desviaciones de precisión degradan la sintaxis.
- Atención al cliente multilingüe en el mercado indio: el modelo cubre once idiomas, de modo que un mismo despliegue puede atender consultas en hindi, tamil o bengalí sin modelos separados.
- Razonamiento con verificación intermedia: al exponer el bloque de pensamiento, resulta útil en tareas donde se quiere auditar el razonamiento (cálculo, lógica, análisis de datos) antes de aceptar la respuesta; en producción se puede desactivar el modo para reducir latencia.
- Prototipado en estaciones de trabajo con Strix Halo o RX 7900: el formato ROCmFPX está diseñado para Vulkan y HIP/ROCm, lo que permite montar un servidor de inferencia con `llama-server` en hardware AMD de consumo sin depender de CUDA.
- Evaluación comparativa de cuantizaciones: los archivos incluyen métricas de divergencia KL frente a BF16, lo que los convierte en un material útil para estudiar el impacto de la cuantización de bajo bit en modelos híbridos con componentes de estado recurrente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Lo que sí aporta son métricas de fidelidad de la cuantización frente al modelo en BF16, medidas con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en inglés:

| Archivo | Tamano | KL a BF16 | Mismo token superior |
|---|---:|---:|---:|
| ROCmFPX Q8_0 | 9,3 GB | 0,00039 | 99,5 % |
| ROCmFPX Q6 (Q6_0_ROCMFPX) | 7,4 GB | 0,0025 | 97,7 % |
| Stock llama.cpp Q8_0 | 9,6 GB | 0,00042 | 99,2 % |
| Stock llama.cpp Q6_K | 7,4 GB | 0,0045 | 97,8 % |
| Stock llama.cpp Q4_K_M | 5,7 GB | 0,0185 | 94,4 % |

El archivo de 8 bits queda ligeramente más cerca de BF16 que un Q8_0 estándar y ocupa 0,3 GB menos. El de 6 bits presenta aproximadamente un 45 % menos de deriva que un Q6_K estándar del mismo tamaño. El autor descartó publicar una variante de 4 bits porque su mejor receta (6,6 GB, KL 0,0153) era mayor que un Q4_K_M estándar a cambio de una mejora marginal. Estas métricas se midieron sobre texto general en inglés, no sobre razonamiento, código ni lenguas indias, por lo que no deben extrapolarse a esas tareas.

## Requisitos de hardware

- VRAM estimada: unos 9,3 GB para el archivo de 8 bits más 0,9 GB del codificador visual; unos 7,4 GB más 0,9 GB para el de 6 bits. Hay que añadir la memoria de la caché KV, que crece con el contexto elegido (el ejemplo usa 32.768 tokens).
- GPUs objetivo: el formato está pensado para AMD, con compilación Vulkan genérica o HIP/ROCm con `AMDGPU_TARGETS=gfx1151` (Strix Halo) o `gfx1100` (RX 7900).
- GPU de consumo: sí cabe en GPUs AMD de consumo con 12 GB o más de VRAM para el archivo de 6 bits; el de 8 bits requiere 16 GB o más para dejar margen a la caché KV. En NVIDIA no se ha validado este formato.
- Despliegue: exclusivamente mediante el fork `HarshaVardhan3002/ROCmFPX` de llama.cpp, compilado el 7 de noviembre de 2026 o posterior, con el objetivo `llama-server`. No cargan en llama.cpp estándar, LM Studio, Ollama ni otras compilaciones de ROCmFPX. Para formatos estándar existen los archivos de 169Pi en `169Pi/Alpie_Seed_GGUF` y la distribución en Ollama.
- Latencia y throughput: no disponibles. El autor indica explícitamente que los archivos no se han probado en hardware AMD y pide a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| Alpie Seed 9B ROCmFPX (esta ficha) | 8,95 B | 262.144 | 11 (inglés + 10 de la India) | Apache 2.0 | GGUF ROCmFPX |
| Alpie Seed 9B (169Pi, original) | 8,95 B | 262.144 | 11 | Apache 2.0 | Safetensors, GGUF estándar (2, 3 y 4 bits), Ollama |
| Qwen3.5-9B (modelo del que deriva) | 9 B aprox. | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada |

La comparación más directa es con el modelo original de 169Pi: misma arquitectura, mismos pesos y misma licencia, con la diferencia de que esta variante ofrece 8 y 6 bits con menor deriva que los equivalentes estándar, a cambio de atarse al fork ROCmFPX. Para 4 bits, el propio autor recomienda los archivos estándar de 169Pi. No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Los archivos se eliminarán del repositorio en las semanas siguientes al 13 de diciembre de 2026; el repositorio y el README se mantendrán como documentación. Quien necesite los pesos debe descargarlos antes de esa fecha.
- No es una versión oficial de Alpie Seed: es una cuantización de terceros, y todo el crédito del modelo corresponde a 169Pi AI.
- Los archivos no se habían probado en hardware AMD en el momento de la publicación, por lo que el rendimiento real y la estabilidad en producción están sin verificar.
- Dependencia dura del fork ROCmFPX: no funcionan en llama.cpp estándar, LM Studio, Ollama ni otras compilaciones, lo que complica el mantenimiento y la portabilidad.
- Las métricas de fidelidad se midieron solo sobre texto general en inglés (wikitext-2); no hay garantía de que la deriva sea igual en razonamiento, código o lenguas indias, donde la cuantización suele degradar más.
- No hay resultados publicados de benchmarks de tareas, de modo que no se puede comparar su calidad con alternativas de forma objetiva.
- Riesgo de alucinación: inherente a los modelos de 9B con post-entrenamiento por RL; la presencia de un bloque de razonamiento no garantiza la corrección de la respuesta final.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; la cobertura de diez lenguas de la India no implica paridad de calidad entre ellas.
- El modelo piensa por defecto, lo que incrementa la latencia y el consumo de tokens; en producción conviene desactivar el modo de razonamiento salvo que se necesite.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales de 169Pi antes de desplegar.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Harsha001/Alpie-Seed-9B-ROCmFPX
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- GGUF estándar del autor original: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Distribución en Ollama: https://ollama.com/169pi/alpie-seed
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Commit del arreglo de gated DeltaNet: https://github.com/HarshaVardhan3002/ROCmFPX/commit/abdbcde56
