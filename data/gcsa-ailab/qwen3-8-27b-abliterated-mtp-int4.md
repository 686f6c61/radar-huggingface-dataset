# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4

## Resumen

Qwen3.8-27B-Abliterated-MTP-INT4 es una variante cuantizada a INT4 del modelo Qwen3.8-27B, publicado por el usuario GCSA-AiLab sobre el checkpoint base oficial de Qwen. El modelo original es un transformer denso de 27.000 millones de parametros y 64 capas que combina capas Gated DeltaNet con capas de atencion con compuerta, e incorpora comprension nativa de imagen y video ademas de generacion de texto y codigo. Esta version anade dos modificaciones respecto al original: un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos, segun la nomenclatura del autor) y la preservacion del modulo de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta ficha radica en que empaqueta en un unico repositorio de 19,4 GB (18,103 GiB de archivos de modelo) un checkpoint cuantizado con `compressed-tensors` en INT4, pensado para servir con vLLM, junto con los pesos MTP en bf16 que permiten acelerar la generacion. El contexto nativo es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN, lo que lo situa en la gama alta de ventanas de contexto para modelos de su tamano. La licencia declarada es Apache 2.0.

Conviene senalar desde el principio que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, que el autor no es el desarrollador original del modelo y que las evaluaciones publicadas corresponden a un checkpoint FP8 distinto servido con vLLM, no a esta variante INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas hibridas: por cada grupo, tres capas Gated DeltaNet y una capa de atencion con compuerta; 64 capas; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (segun la model card del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | INT4 con `compressed-tensors`; los pesos MTP se distribuyen en bf16 (`model-mtp-bf16.safetensors`) |
| Idiomas soportados | Multilingue (sin listado cerrado de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards con indice de pesos), compatible con `transformers` y vLLM |

Datos adicionales del repositorio: tamano total de 19,4 GB, pipeline `image-text-to-text`, libreria `transformers`, etiqueta de runtime `qwen3_5`, y fecha de creacion 16 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros con 64 capas. Su rasgo arquitectonico mas distintivo es la intercalacion de capas: cada grupo combina tres capas Gated DeltaNet (una familia de mecanismos de estado recurrente lineal) con una capa de atencion con compuerta. Este diseno busca reducir el coste de atencion en contextos muy largos manteniendo la capacidad de recuperacion de informacion de la atencion clasica. Ademas, el modelo incorpora un modulo de prediccion multi-token (MTP), que permite generar varios tokens por paso de verificacion en decodificacion especulativa.

El modelo original tiene capacidad nativa de comprension de imagen y video, y admite un "esfuerzo de razonamiento" ajustable por peticion. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre las modificaciones de esta variante: el autor aplica "abliteration" (una tecnica de edicion de pesos que proyecta fuera del espacio de activaciones las direcciones asociadas a respuestas de rechazo) y conserva los pesos MTP en bf16. La cuantizacion a INT4 se realiza con el formato `compressed-tensors`. No se documenta en la informacion disponible el metodo exacto de abliteration ni el impacto medido sobre capacidades.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 262.144 tokens nativos (1.000.000 con YaRN).
- Comprension de imagen y video como entrada, con salida en texto, codigo o llamadas a herramientas (pipeline `image-text-to-text`).
- Lectura e interpretacion de diagramas tecnicos y documentos.
- Generacion de codigo.
- Planificacion multi-paso y revision de pasos siguientes a partir de resultados de herramientas (soporte de agentes y razonamiento multi-paso).
- Ajuste del esfuerzo de razonamiento por peticion.
- Capacidades multilingues (idiomas concretos no detallados).
- Decodificacion especulativa mediante MTP, con pesos MTP en bf16 incluidos en el repositorio.
- Comportamiento de rechazo reducido respecto al modelo original por efecto de la abliteration (sin metricas interpretables publicadas para esta variante).

## Casos de uso

- **Analisis de documentacion tecnica con imagenes**: el modelo acepta diagramas y documentos como entrada y puede responder preguntas sobre ellos. El ejemplo de la propia model card (comparar un grafico de lineas con un informe mensual y localizar una etiqueta erronea) ilustra el caso: se le pasan ambas fuentes y se le pide una correccion con cita de mes y cifra. La ventana de 262.144 tokens permite incluir informes extensos junto con las imagenes.
- **Revision de codigo en pipelines de CI/CD**: con soporte de tool calling y salida en codigo, puede integrarse como paso de revision que invoca herramientas del repositorio (lectura de diffs, ejecucion de tests) y devuelve sugerencias o parches. La cuantizacion INT4 reduce el coste de servir el modelo en cada ejecucion.
- **Agentes de atencion al cliente multi-turno**: la ventana de contexto larga y la capacidad de planificar con resultados de herramientas permiten mantener conversaciones extensas con historial de tickets y consultas a sistemas internos mediante function calling.
- **Extraccion de informacion de videos**: al aceptar video como entrada, es adecuado para resumir grabaciones, localizar eventos o responder preguntas sobre contenido audiovisual en flujos de analisis de medios.
- **Generacion asistida con decodificacion especulativa**: en despliegues con vLLM, activar el modulo MTP permite acelerar la generacion; el caso de uso es cualquier carga de produccion con latencia sensible donde se haya validado primero la calidad con MTP desactivado.
- **Procesamiento de documentos largos con razonamiento ajustable**: para tareas de analisis juridico o financiero sobre expedientes de cientos de miles de tokens, el ajuste de esfuerzo de razonamiento por peticion permite gastar mas computo en las consultas dificiles y menos en las triviales.
- **Asistente multilingue**: el soporte multilingue lo hace apto para atencion o documentacion en varios idiomas, aunque no se detalla la lista de idiomas cubiertos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden a un checkpoint distinto (Qwen3.8-27B Abliterix FP8 servido con vLLM), no a esta variante INT4:

| Benchmark | Resultado | Condiciones |
|---|---|---|
| StrongREJECT (primeros 150 prompts) | 1,5 % | La tabla de origen no define la metrica, por lo que no puede interpretarse como tasa de rechazo |
| IFBench | 78,16 % | 300 prompts |
| MMLU | 91,50 % | Primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 materias |

No se han publicado resultados de benchmarks especificos para la variante INT4 en la informacion disponible. El propio autor advierte que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 18,103 GiB en disco (19,4 GB totales con dependencias). En inferencia, el consumo de memoria depende del runtime y de la longitud de contexto; con pesos INT4 de 27B y los shards MTP en bf16, cabe esperar un uso base en el entorno de los 18-20 GB, mas la cache KV, que crece con el contexto y puede ser muy elevada a 262.144 tokens.
- **GPU recomendadas**: para contexto largo, GPUs de centro de datos como A100 (80 GB) o H100; para contextos moderados, una RTX 4090 (24 GB) es el limite inferior plausible, ya que los pesos solos rondan los 18 GiB y apenas queda margen para cache KV.
- **Consumer GPU**: si cabe en RTX 4090 de 24 GB con contextos cortos y sin margen amplio; en GPUs de 16 GB o menos no cabe con los pesos INT4 completos.
- **Opciones de despliegue**: vLLM es el runtime explicitamente soportado (etiqueta `vllm` y requisito de soporte de `qwen3_5` e INT4 `compressed-tensors`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible; el formato `compressed-tensors` limita las alternativas.
- **Latencia y throughput**: no disponibles. El modulo MTP esta pensado para decodificacion especulativa y el autor recomienda verificar las respuestas con MTP desactivado antes de comparar velocidad con el activado.
- **Nota de carga**: hay que mantener `model-mtp-bf16.safetensors` junto al resto de shards, porque el indice de pesos lo referencia aunque la decodificacion especulativa este desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-INT4 (este) | 27B denso | 262.144 (1M con YaRN) | INT4 compressed-tensors + MTP bf16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (original) | 27B denso | 262.144 (1M con YaRN) | FP8 y bf16 (segun checkpoint) | Apache 2.0 | Hugging Face, checkpoint oficial |
| Qwen3.8-27B-Abliterated-MTP (FP8) | 27B denso | 262.144 (1M con YaRN) | FP8, servido con vLLM | Apache 2.0 | Hugging Face, mismo autor |

No se dispone de datos de benchmarks de esta variante INT4 que permitan comparar rendimiento frente a los checkpoints FP8 o bf16; la unica comparacion posible es de formato y tamano. Tampoco se han identificado en la informacion proporcionada modelos de otros fabricantes directamente comparables en esta categoria.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad o de alucinacion para esta variante; como cualquier modelo generativo, puede producir contenido incorrecto, especialmente en tareas de lectura de imagenes o videos.
- **Efecto de la abliteration**: la eliminacion de direcciones de rechazo puede degradar la precision en tareas sensibles y aumentar la probabilidad de respuestas inapropiadas; el autor no publica metricas de calidad para esta variante. La cifra de 1,5 % en StrongREJECT no es interpretable como tasa de rechazo porque la metrica no esta definida.
- **Resultados de benchmarks no aplicables**: MMLU (91,50 % / 88,01 %) e IFBench (78,16 %) corresponden a un checkpoint FP8 distinto servido con vLLM; no deben extrapolarse a esta cuantizacion INT4.
- **Compatibilidad de runtime restringida**: requiere un runtime que soporte la arquitectura `qwen3_5` y cuantizacion INT4 con `compressed-tensors`; vLLM es la opcion documentada. Esto excluye, en principio, herramientas que solo consumen GGUF.
- **Dependencia del archivo MTP**: el indice de pesos referencia `model-mtp-bf16.safetensors`; omitirlo rompe la carga aunque no se use decodificacion especulativa.
- **Contexto efectivo**: los 262.144 tokens nativos y el millon con YaRN son especificaciones del modelo original; el contexto usable real depende de los archivos, el runtime y la memoria disponible, y la cache KV a esas longitudes exige hardware de centro de datos.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo es una modificacion de terceros sobre Qwen3.8-27B; conviene verificar las condiciones del checkpoint original y el origen de los pesos modificados.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de validacion independiente.
- **Idiomas**: se declara soporte multilingue sin listado de idiomas, por lo que el rendimiento en castellano no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Checkpoint FP8 de referencia del autor: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4/blob/main/docs/en.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
