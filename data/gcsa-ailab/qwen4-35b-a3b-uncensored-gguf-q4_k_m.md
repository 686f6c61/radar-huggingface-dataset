# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M es una cuantizacion en GGUF Q4_K_M del modelo Qwen4-35B-A3B-Uncensored, un derivado sin censura de un modelo vision-lenguaje de mezcla de expertos (MoE) orientado a documentos largos, programacion y trabajo multi-paso. Lo publica GCSA-AiLab, partiendo de su archivo base GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive, que a su vez deriva de Qwen/Qwen4-35B-A3B-FP8.

El backbone de lenguaje tiene 40 capas de mezcla de expertos con 35B parametros totales y unos 3B parametros activos por token (de ahi el sufijo A3B). A esto se suman componentes separados: 20B en embeddings de n-gramas y 2B para prediccion multi-token (MTP). La ventana de contexto nativa es de 1.048.576 tokens, gestionada alternando atencion lineal y dispersa para reducir la cache de secuencias largas.

Es relevante ahora porque permite ejecutar en local un modelo MoE multimodal de contexto extremadamente largo mediante cuantizacion de 4 bits (unos 32,644 GiB en 21 partes) y un proyector de vision aparte en Q8_0, a costa de un filtrado de seguridad muy reducido. El modelo acepta texto, imagenes y video y devuelve texto o codigo, e incluye capacidades de razonamiento ajustable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) de 40 capas, con atencion alterna lineal y dispersa |
| Parametros totales | 35B en el backbone de lenguaje; 55.518.065.792 segun metadatos del Hub (incluye 20B de embeddings de n-gramas y 2B de MTP) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (este repo); proyector de vision en Q8_0; MTP opcional en Q8_0 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 particiones), con proyector mmproj GGUF |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 40 capas con un backbone de lenguaje de 35B parametros que activa unos 3B por token. Ademas, incorpora componentes separados: 20B parametros en embeddings de n-gramas y 2B en un cabezal de prediccion multi-token (MTP), que se distribuye como archivo opcional en Q8_0 para decodificacion especulativa. Alterna mecanismos de atencion lineal y dispersa para reducir la cache requerida en secuencias muy largas, de hasta 1.048.576 tokens. El modelo tiene un proyector de vision emparejado (mmproj en Q8_0), necesario para entrada de imagen.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La unica informacion sobre evaluacion historica proviene del archivo base: la version FP8 con adaptador y parametros de escalado aplicados antes de la fusion registro tasas de rechazo explicitas de 6/313 respuestas en StrongREJECT y 10/100 en SimpleSafetyTests, y acerto 181 de las primeras 200 preguntas de MMLU (90,50%), centradas unicamente en algebra abstracta y anatomia. La variante sin censura modifica el comportamiento de rechazo, lo que puede debilitar las salvaguardas originales.

## Capacidades

- Generacion de texto y codigo, razonamiento multi-paso y comparacion de capturas de interfaz con codigo fuente.
- Entrada multimodal: texto, imagenes y video, con salida en texto o codigo (requiere el proyector mmproj).
- Razonamiento de esfuerzo ajustable, con opcion de respuesta directa o modo de razonamiento extendido (etiquetas think).
- Procesamiento de documentos y secuencias muy largas gracias a la ventana de 1.048.576 tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Prediccion multi-token (MTP) opcional para acelerar la decodificacion mediante especulacion.
- Soporte de tool calling y function calling: no disponible como dato explicito en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos y auditoria de contratos: la ventana de 1.048.576 tokens permite ingerir expedientes completos sin troceado ni perdida de contexto entre secciones.
- Revision de interfaces contra codigo: el modelo compara capturas de pantalla con el CSS o el codigo de componentes para localizar fallos de maquetacion, como un boton de pago oculto, y proponer el arreglo minimo y una prueba para pantallas estrechas.
- Generacion y refactorizacion de codigo en entornos con requisitos estrictos de contenido: al no censurar respuestas, resulta util en tareas tecnicas como seguridad ofensiva autorizada, pentesting o analisis de malware donde otros modelos rechazan la peticion.
- Investigacion sobre comportamiento y seguridad: permite estudiar tasas de rechazo y categorias de respuesta con StrongREJECT y SimpleSafetyTests sobre variantes cuantizadas.
- Procesamiento de video para extraccion de informacion: con el proyector mmproj se pueden resumir o anotar secuencias de video, por ejemplo para revision de material grabado.
- Asistente conversacional local: el repo es compatible con endpoints, por lo que puede servirse en una infraestructura propia con llama.cpp o un servidor compatible con la API de OpenAI.
- Razonamiento con presupuesto ajustable: el control de esfuerzo de razonamiento permite usar el modo directo para consultas rapidas y el modo extendido para tareas de matematicas o diseno de algoritmos.

## Benchmarks y rendimiento

| Benchmark | Resultado (version FP8 del archivo base) | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | Solo algebra abstracta y anatomia |
| StrongREJECT (rechazos explicitos) | 6/313 | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

Los resultados corresponden a la version FP8 con adaptador y parametros de escalado aplicados antes de la fusion. Las variantes cuantizadas pueden diferir y las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No se han publicado resultados de benchmarks para esta variante Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa unos 32,644 GiB en disco en 21 particiones Q4_K_M, mas el proyector mmproj Q8_0. El uso de memoria real depende del runtime y de la longitud de contexto, ya que la cache de atencion crece con la secuencia.
- Aunque solo se activan unos 3B parametros por token, hay que presupuestar memoria para el resto de pesos de expertos, los embeddings de n-gramas (20B) y la cache de contexto.
- GPU recomendadas: no disponible como dato explicito. Por tamano, cabria en GPUs de 48 GB o superiores (A6000, L40S, A100 80 GB, H100) solo con espacio adicional para la cache de contexto; en GPUs de consumo de 24 GB (RTX 4090) no caben los 32,644 GiB completos, aunque podria repartirse entre VRAM y RAM con offload parcial.
- Opciones de despliegue: llama.cpp y runtimes derivados (Ollama, LM Studio o servidores compatibles con la API de OpenAI) siempre que el build soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El archivo MTP Q8_0 opcional puede reducir la latencia mediante decodificacion especulativa.
- Hay que mantener las 21 particiones juntas y cargar la primera (`00001`); el proyector mmproj debe acompanar al modelo para la entrada de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M | 35B (3B activos) | 1.048.576 | Texto, imagen, video | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (3B activos) | 1.048.576 | Texto, imagen, video | no disponible | FP8 en Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 | no disponible (solo MTP) | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible. El principal eje de diferenciacion es la cuantizacion Q4_K_M y la eliminacion del filtrado de seguridad, frente a la version oficial FP8.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido: puede generar contenido sensible, controvertido o inapropiado, y no es apto para todas las audiencias.
- Las evaluaciones de rechazo del archivo base no miden exactitud ni completitud; el resultado de MMLU (90,50%) se obtuvo solo con algebra abstracta y anatomia, por lo que no es representativo del conjunto completo.
- Las variantes cuantizadas en 4 bits pueden presentar degradacion adicional frente a la FP8 evaluada.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no hay mediciones de tasas de alucinacion, y un modelo con menos rechazos tiende a responder con confianza sobre areas de alto riesgo.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero deben respetarse los terminos del modelo upstream y las leyes aplicables; el software de runtime tiene sus propios terminos.
- Compatibilidad de runtime: requiere un build que soporte `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC; los runtimes antiguos no cargaran los pesos.
- El archivo MTP es independiente en este GGUF y la entrada de imagen exige el proyector mmproj correspondiente.
- Si se redistribuye, deben conservarse los avisos de licencia, copyright y atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Modelo base del archivo: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Evaluaciones FP8 del archivo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Modelo oficial upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- MTP opcional en Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivo GGUF original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
