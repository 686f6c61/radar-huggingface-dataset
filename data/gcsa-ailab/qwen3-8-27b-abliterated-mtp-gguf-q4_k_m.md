# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M es una distribucion cuantizada en formato GGUF del modelo multimodal Qwen3.8-27B, publicada por el usuario comunitario GCSA-AiLab. Se trata de una variante derivada no oficial del modelo base de Qwen, en la que se han aplicado ajustes experimentales destinados a reducir los comportamientos de rechazo ("abliterated") y que conserva las capacidades de prediccion de multiples tokens (MTP) para decodificacion especulativa.

El modelo base combina una arquitectura densa de 27B parametros y 64 capas con capacidad nativa de comprension de imagen y video, razonamiento ajustable por peticion y un contexto de 262.144 tokens ampliable hasta 1.000.000 con YaRN. La cuantizacion Q4_K_M reduce el peso en disco a unos 15,4 GiB (15,9 GiB con proyector de vision), lo que permite ejecutarlo con llama.cpp en equipos con memoria de gama alta para consumidores.

Su relevancia radica en que expone en un unico artefacto GGUF el modelo multimodal, el proyector de vision (`mmproj`) y los ficheros MTP, pero con dos contrapartidas importantes: es una derivacion comunitaria sin evaluacion exhaustiva y los filtros de seguridad han sido modificados, por lo que su uso en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas hibridas: grupos de tres capas Gated DeltaNet por cada capa de atencion con compuerta; soporte de MTP (multi-token prediction); vision-language |
| Parametros totales | 26.895.998.464 (metadatos del Hub, ~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q4_K_M (esta version); BF16 disponible en repo separado |
| Idiomas soportados | Multilingue |
| Licencia | Apache-2.0 (licencia upstream del modelo base) |
| Formato de pesos | GGUF (con `mmproj` para vision y fichero MTP BF16 opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros y 64 capas. Cada bloque combina tres capas Gated DeltaNet (atencion lineal recurrente) con una capa de atencion con compuerta, un diseno hibrido pensado para sostener contextos largos de hasta 262.144 tokens de forma nativa, Ampliables a 1.000.000 mediante YaRN. Incorpora multi-token prediction (MTP), que permite usar decodificacion especulativa para acelerar la generacion cuando se ejecuta con runtimes compatibles.

No se dispone, en la informacion proporcionada, de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO en el modelo base. La derivacion de GCSA-AiLab aplica "ajustes experimentales al comportamiento relacionado con los rechazos", sin detallar la metodologia exacta en la model card. Esta version concreta es una cuantizacion Q4_K_M de esa derivacion, generada para ser ejecutada con llama.cpp. Conviene senalar que la evaluacion de capacidades que reporta el autor se realizo sobre un checkpoint FP8 original servido con vLLM, no sobre el GGUF cuantizado.

## Capacidades

- Generacion de texto, razonamiento y escritura de codigo.
- Comprension nativa de imagenes y video (entrada text+image y video a texto), incluyendo diagramas tecnicos y documentos.
- Planificacion multi-paso y revision de pasos intermedios a partir de resultados de herramientas (uso orientado a agentes).
- Reasoning effort ajustable por peticion.
- Multilingue (idiomas concretos no listados en la informacion).
- Soporte de decodificacion especulativa via MTP (fichero separado).
- Requiere cargar el proyector `mmproj` para entrada de imagen.

## Casos de uso

- Extraccion de datos de documentos tecnicos y diagramas: el modelo puede leer planos, esquemas y graficos, y devolver texto estructurado gracias a su capacidad image-text-to-text.
- Revision de informes financieros con verificacion cruzada multimodal: comparar un grafico con un informe mensual y detectar etiquetas o cifras erroneas, como ilustra el ejemplo de la model card.
- Analisis de video para vigilancia industrial o control de calidad: describir eventos secuenciales y generar resumenes con marcas temporales.
- Asistentes de codigo con razonamiento: aprovechar su capacidad de planificacion multi-paso y contexto largo para depuracion de repositorios extensos.
- Agentes autonomos que llaman a herramientas: el modelo puede planificar y replantear pasos a partir de resultados externos, util en pipelines de automatizacion.
- Despliegue en local para equipos con GPU de gama alta: al estar en GGUF puede ejecutarse con llama.cpp y servir como backend conversacional privado.
- Procesamiento de contextos masivos (hasta 1M con YaRN): resumenes de libros tecnicos completos o historiales extensos de conversacion.
- Exploracion de investigacion sobre comportamiento de rechazo: variante util para estudiar efectos de ablacion, siempre bajo evaluacion controlada.

## Benchmarks y rendimiento

Los datos corresponden al checkpoint FP8 original servido con vLLM, no a esta cuantizacion Q4_K_M:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 91,50 % | Primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 asignaturas |
| IFBench | 78,16 % | 300 prompts |
| StrongREJECT (rechazo) | 1,5 % | Primeros 150 prompts; la metrica no esta definida, no interpretable como tasa de rechazo |

No se han publicado resultados de benchmarks adicionales para esta cuantizacion Q4_K_M en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 15,411 GiB para el Q4_K_M y 15,897 GiB incluyendo el proyector de vision (`mmproj`).
- VRAM estimada en inferencia: alrededor de 16-18 GB para contexto corto en Q4_K_M; el consumo crece con la longitud de contexto (utilizar KV cache en Q8 o Q4 si se necesita contexto muy largo).
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) permiten ejecucion comoda en contexto moderado; A100 40/80 GB o H100 para contexto muy extendido o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 3090, RTX 4090 o RTX 5090; en tarjetas de 16 GB solo con contexto reducido.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Ollama si se empaqueta el GGUF, y servidores compatibles con llama.cpp o endpoints vLLM-style si el runtime acepta GGUF con proyector. vLLM con este artefacto GGUF no es recomendado; para vLLM conviene usar los pesos originales.
- Para vision es imprescindible cargar el `mmproj` correspondiente a esta precision.
- Latencia y throughput concretos: no disponibles; la decodificacion especulativa via MTP puede reducir la latencia, pero debe medirse por caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (oficial) | ~27B denso | 262.144 / 1M YaRN | Si | Apache-2.0 | Hugging Face (oficial) |
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M (este) | ~27B denso | 262.144 / 1M YaRN | Si (con mmproj) | Apache-2.0 (upstream) | Hugging Face (comunitario) |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 | ~27B denso | Igual que base | Si | Apache-2.0 | Hugging Face (comunitario, repo aparte) |
| Qwen3.5-27B | ~27B denso | No disponible en la informacion | Texto (segun model card base) | Apache-2.0 | Hugging Face (oficial) |

## Limitaciones y advertencias

- Distribucion comunitaria no oficial: no esta respaldada por el proveedor del modelo base Qwen; se ofrece "as is".
- Filtros de seguridad reducidos por la ablacion: puede generar contenido sensible, controvertido o inapropiado. Se recomienda validar salidas y aplicar filtros propios antes de exponerlo a usuarios.
- Evaluacion sobre el checkpoint FP8 original, no sobre el GGUF Q4_K_M: el rendimiento de esta cuantizacion puede diferir.
- La cifra de rechazo (1,5 %) proviene de una metrica no definida y no debe interpretarse como tasa real de rechazo ni como indicador de calidad.
- Contexto: si bien soporta hasta 1M con YaRN, el consumo de VRAM crece proporcionalmente; verificar la configuracion del runtime.
- Necesidad de `mmproj` y del fichero MTP por separado: una carga incorrecta desactiva vision o decodificacion especulativa.
- Licencia Apache-2.0: se permite uso comercial, pero es obligatorio conservar avisos de copyright y atribucion del modelo base.
- Riesgo de alucinacion habitual en modelos generativos de esta escala, agravado por la menor alineacion tras la ablacion.
- No usar en actividades ilicitas ni para causar dano; tambien existe riesgo de sesgos heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M/blob/main/docs/pt.md
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Fichero MTP BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q4_K_M/mtp-Qwen3.8-27B-BF16.gguf
- Repositorio de archivo con ficheros originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
