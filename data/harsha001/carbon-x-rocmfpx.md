# Harsha001/Carbon-X-ROCmFPX

## Resumen

Carbon-X-ROCmFPX es una cuantización del modelo Carbon-X, un modelo de lenguaje de 14.822 millones de parámetros desarrollado por Hugging Face Bio para la comprensión y generación de ADN. El modelo original permite introducir secuencia de ADN en bruto dentro de un mensaje de chat convencional y obtener respuestas en inglés sobre efectos de variantes, regiones reguladoras, grupos de organismos o siguientes bases. Esta versión concreta, publicada por el usuario Harsha001, aplica los formatos de cuantización ROCmFPX, un fork de llama.cpp con tipos de pesos de bajo bit orientados a GPU AMD mediante Vulkan y HIP/ROCm.

La relevancia de esta ficha reside en que los formatos ROCmFPX no son compatibles con llama.cpp estándar, LM Studio ni Ollama, por lo que el modelo solo puede cargarse con una compilación específica del fork. Además, el autor advierte explícitamente de que los archivos no se han probado todavía en hardware AMD real, lo que convierte a esta publicación en un artefacto experimental más que en una opción de producción estable.

El modelo base emplea una arquitectura híbrida con tokenizador específico de ADN que etiqueta automáticamente las secuencias de bases A/C/G/T y las divide en tokens de 6 bases. La cuantización recomendada por el autor es la de 6 bits (`Q6_K_ROCMFPX`, 12,2 GB), que mantiene una divergencia KL de 0,0290 frente a BF16 en ADN, mientras que las variantes de 4 bits pierden claramente más calidad en secuencias genómicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con tokenizador de ADN (detalles completos de la arquitectura del modelo base no disponibles) |
| Parametros totales | 14.822.046.720 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de ejecución del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, empaquetado como Q6_K), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits); embeddings y tensor de salida en Q8_0 estándar para los archivos de 4 bits |
| Idiomas soportados | inglés (en); entrada de ADN en bruto |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos propietarios ROCmFPX, requieren fork de llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Carbon-X en la documentación proporcionada. La model card del autor de la cuantización indica que se trata de un modelo de lenguaje de 14,8 mil millones de parámetros orientado a ADN, con un tokenizador híbrido que reconoce secuencias de A/C/G/T en el prompt y las segmenta en tokens de 6 bases. El soporte de este tokenizador en llama.cpp proviene del PR upstream #30825, e incluye la verificación de que el fork produce exactamente los mismos token ids que el tokenizador Python de Hugging Face Bio en nueve cadenas de prueba, incluyendo bases en minúscula, longitudes no múltiplos de 6, códigos de ambigüedad como `N`, bloques separados por espacios, palabras cortas como "CAT" y 1.000 bases de ADN humano.

El proceso de cuantización documentado consta de cuatro pasos: conversión de HF a GGUF en BF16 con el fork, generación de una importance matrix desde el modelo BF16 sobre texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens, cuantización con `llama-quantize --imatrix` (una ejecución por tipo, con embeddings y tensor de salida en `q8_0` para los archivos de 4 bits) y evaluación de calidad expandiendo cada cuantizado de vuelta a F16 para puntuarlo con kernels F16 estándar en GPU NVIDIA. El autor señala que los kernels CUDA propios del fork para estos tipos no son correctos en NVIDIA y por eso no se usaron, y que los kernels de GPU AMD pueden producir resultados ligeramente distintos por el orden de las operaciones. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Comprensión de ADN: interpretación de secuencias de bases A/C/G/T introducidas directamente en el mensaje de chat.
- Predicción de efectos de variantes: identificación de cambios de base y su impacto, por ejemplo la respuesta documentada que describe el cambio de A a T en la posición 21 y la transformación de GAG en GTG.
- Análisis de regiones reguladoras y grupos de organismos.
- Predicción de siguientes bases en secuencia genómica.
- Generación de texto en inglés como formato de respuesta.
- Tokenización automática de ADN: las secuencias de A/C/G/T se etiquetan y segmentan en tokens de 6 bases sin preprocesamiento manual.
- Conversación multi-turno (tag `conversational`).
- Modo thinking: el modelo fue post-entrenado y evaluado con thinking desactivado; el ejemplo de ejecución pasa `enable_thinking: false`, lo que implica que existe la posibilidad de activarlo mediante etiquetas think.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Anotación de variantes genéticas en investigación: el modelo recibe una secuencia genómica con una variante y responde describiendo el cambio de base y su contexto, adecuado para triaje preliminar de variantes en pipelines bioinformáticos.
- Análisis de regiones reguladoras: dado un fragmento de ADN, el modelo puede razonar sobre su posible función regulatoria, útil como asistente exploratorio para investigadores que revisan candidatos antes de validación experimental.
- Predicción de siguientes bases para exploración de secuencias: con contexto de hasta 40.960 tokens, permite procesar fragmentos genómicos largos y generar hipótesis sobre continuaciones de secuencia.
- Asistente conversacional especializado en biología: al soportar conversación multi-turno, puede integrarse en interfaces de chat para consultas biológicas en inglés, manteniendo el contexto de secuencias discutidas previamente.
- Clasificación de grupos de organismos a partir de secuencia: el modelo responde en inglés sobre grupos de organismos, lo que permite usarlo en tareas de caracterización taxonómica preliminar.
- Evaluación comparativa de cuantizaciones en genómica: los archivos publicados con métricas de KLD en texto y ADN sirven como referencia para estudiar el impacto de la cuantización de bajo bit en modelos biológicos, especialmente en el ecosistema AMD Strix Halo.
- Docencia y divulgación: al aceptar ADN en bruto en un chat y responder en inglés, puede emplearse en entornos educativos para explicar efectos de variantes con ejemplos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que las métricas presentadas muestran cuánto cambia cada archivo las predicciones del modelo, no la precisión en benchmarks, que no se midió. Se incluyen, en cambio, métricas de divergencia frente a BF16:

| Archivo | Tamano | KLD texto | Same top texto | KLD ADN | Same top ADN |
|---|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 15,3 GB | 0,0032 | 97,24% | 0,0238 | 79,54% |
| Q6_K_ROCMFPX (recomendado) | 12,2 GB | 0,0084 | 95,57% | 0,0290 | 78,72% |
| Q4_0_ROCMFP4_STRIX | 8,7 GB | 0,0721 | 88,78% | 0,0968 | 71,85% |
| Q4_0_ROCMFP4_FAST | 8,7 GB | 0,0734 | 88,68% | 0,0963 | 72,01% |
| Q4_K_M estándar (referencia) | 9,6 GB | 0,0334 | no disponible | 0,0486 | no disponible |

Referencias BF16: perplejidad 9,2710 en WikiText-2 (40 fragmentos de 512 tokens) y 1446,4 en ADN humano (42 segmentos de 3.072 bases de los cromosomas 1 a 22 de GRCh38, procedentes de Ensembl, en fragmentos de 512 tokens). El archivo Q3_0_ROCMFPX (8,5 GB, KLD texto 0,134, KLD ADN 0,169) no se publicó por alejarse demasiado de BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,3 GB para el archivo de 8 bits, 12,2 GB para el de 6 bits y 8,7 GB para los de 4 bits, sin contar el espacio de contexto (hasta 40.960 tokens configurados en el ejemplo).
- GPU recomendadas: el fork soporta Vulkan y HIP/ROCm; el autor menciona `gfx1151` (Strix Halo) y `gfx1100` (RX 7900) como objetivos de compilación. No se especifican GPU NVIDIA recomendadas para estos tipos.
- Cabe en GPU de consumo: los archivos de 4 bits (8,7 GB) y el de 6 bits (12,2 GB) son compatibles con GPU de consumo con suficiente VRAM, aunque el autor no ha probado los archivos en hardware AMD.
- Opciones de despliegue: exclusivamente una compilación ROCmFPX de llama.cpp (Vulkan o HIP/ROCm), con `llama-server`. llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos; para esos entornos debe usarse Carbon-X-GGUF oficial de Hugging Face Bio.
- Latencia y throughput: no disponibles. El autor solo documenta una respuesta de ejemplo con backend CPU y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon-X-ROCmFPX (esta ficha) | 14,8B | 40.960 tokens (configuración de ejemplo) | GGUF ROCmFPX (solo fork) | Apache 2.0 | Hugging Face, 961 descargas |
| Carbon-X-GGUF (Hugging Face Bio) | 14,8B | no disponible | GGUF estándar | Apache 2.0 | Hugging Face, compatible con llama.cpp, LM Studio y Ollama |
| Carbon-X (BF16 original) | 14,8B | no disponible | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos biológicos comparables. La diferencia principal entre las tres variantes es el formato y el ecosistema de despliegue: la versión ROCmFPX ofrece tipos de bajo bit para AMD, pero exige un fork y no ha sido probada en hardware AMD; la versión GGUF oficial es la opción compatible con herramientas estándar.

## Limitaciones y advertencias

- Los archivos solo cargan en una compilación ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no conocen estos tipos.
- El autor advierte de que los archivos no se han probado en hardware AMD todavía.
- No es una publicación oficial de Hugging Face Bio; el crédito del modelo corresponde a sus autores.
- Las métricas publicadas miden divergencia frente a BF16, no precisión en tareas; no hay benchmarks de exactitud.
- Los archivos de 4 bits pierden calidad claramente en ADN (KLD 0,0963-0,0968 frente a 0,0290 del 6 bits); el autor recomienda el 6 bits y, si se necesita 4 bits sin tipos ROCmFPX, sugiere el `carbon-x-q4_k_m.gguf` oficial.
- Los kernels CUDA del fork para estos tipos no son correctos en NVIDIA y no se usaron para la evaluación; los resultados en GPU AMD pueden diferir ligeramente por el orden de las operaciones.
- El modelo solo declara soporte de inglés; las respuestas se generan en inglés aunque la entrada sea ADN.
- El ADN en bruto es casi aleatorio, por lo que el modelo rara vez está seguro de la siguiente base y la métrica "same top" es baja incluso en 8 bits.
- Riesgo de alucinación inherente a un modelo de lenguaje aplicado a genómica; las predicciones no deben tomarse como validación experimental.
- No se documentan sesgos conocidos ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- El contexto de 40.960 tokens es el valor del ejemplo de ejecución, no una especificación confirmada del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Carbon-X-ROCmFPX
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- GGUF oficial del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X-GGUF
- Repositorio ROCmFPX del autor: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX referenciado en la model card: https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp con soporte del tokenizador de ADN: https://github.com/ggml-org/llama.cpp/pull/30825
- Issue ROCmFPX#118 (escalas de tensores): https://github.com/cha (enlace truncado en la información disponible)
