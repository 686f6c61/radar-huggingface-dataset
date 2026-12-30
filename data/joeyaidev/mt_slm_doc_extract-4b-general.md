# joeyAIDev/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo especializado en extracción estructurada de documentos desarrollado por `joeyAIDev` para la arena `doc_extract-4b-general` de la plataforma Microtensor. Su tarea es concreta: recibe una imagen de página y un esquema JSON y devuelve un objeto JSON con los valores que rellenan el esquema (y `null` para lo que la página no muestra), acompañados de citas con ruta, página, caja delimitadora y fragmento de texto para cada valor extraído.

El modelo parte de `Qwen/Qwen3.5-4B` y aplica un ajuste LoRA (rango 64, alpha 128, dropout 0.05) sobre las capas lineales del modelo de lenguaje, manteniendo congelado el codificador visual y fusionando los adaptadores en los pesos base. El resultado se distribuye en `safetensors` bf16, con un tamaño de repositorio de 9,3 GB.

Es relevante como ejemplo de ingeniería de ajuste fino muy orientada a tarea: no busca capacidades generales, sino maximizar la precisión de extracción y la trazabilidad de cada campo mediante citas verificables, un requisito cada vez más habitual en pipelines de document understanding sujetos a auditoría. El autor reporta una puntuación media por ítem de 0,9770 sobre el split público `dev` (205 páginas) de su dataset, sin respuestas inválidas y sin valores inventados, en una medición no oficial hecha con el código de validación de la arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (multimodal imagen-texto), con LoRA fusionado sobre el modelo base |
| Parametros totales | no disponible (el autor no publica el recuento verificado; el repo pesa 9,3 GB) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (config del modelo base Qwen3.5-4B, no detallada por el autor) |
| Tipos de cuantizacion | no disponible (se publica merged bf16; no se distribuyen variantes cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | `microtensor-submission` (licencia "other") |
| Formato de pesos | safetensors (bf16, merged); tensores extra en `model-extra.safetensors` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, licencia Apache-2.0). Se entrenó con LoRA de rango 64, alpha 128 y dropout 0.05 sobre las capas lineales del modelo de lenguaje, dejando congelado el vision tower; los adaptadores se fusionaron después en los pesos base. Todos los nombres y formas de tensor coinciden con los del modelo base. Se realizaron cuatro pasadas sobre el split de entrenamiento en dos fases: dos con tasa de aprendizaje máxima de 1,5e-4 y dos más a 7,5e-5.

Los datos de entrenamiento provienen del split `train` (3.296 páginas) del dataset `microtensor-io/doc-extract-4b-general`, revisión `e4ee532e1935`, con las etiquetas originales y el formato de llamada de la arena (prompt de extracción de referencia, esquema JSON en texto y notas de campo). Alrededor de una fila de entrenamiento de cada veinte presenta el texto del esquema con espacios o indentación JSON distintos para que el modelo no dependa de una única forma de escribir el esquema; las etiquetas no cambian. No se usaron otros datos, ni salidas de modelo, ni páginas del split `dev`.

Un detalle técnico relevante es el `preprocessor_config.json`: el autor cambió `size.shortest_edge` a 2.355.200 (frente a 65.536 en el base), de modo que el procesador amplía la página de 1.280 px hasta unos 2.300-2.400 tokens de imagen (una página 990×1.280 da 2.365), por debajo del límite de 2.500 tokens de imagen por página de la arena. El modelo se entrenó con esa misma configuración.

## Capacidades

- Extracción estructurada de documentos: recibe una página como imagen y un esquema JSON y devuelve un JSON que rellena el esquema.
- Salida con citas: para cada valor rellenado devuelve ruta del campo, página, caja delimitadora y cita textual, con una cita por línea impresa.
- Manejo de ausencias: devuelve `null` para los campos que la página no muestra, lo que permite distinguir "no presente" de "no leído".
- Formato de salida `{"output": ..., "citations": [...]}` con soporte de esquemas JSON arbitrarios (no limitado a un formulario fijo).
- Robustez aparente a variaciones de formato del esquema en la entrada (espacios e indentación distintos), gracias a la aumentación durante el entrenamiento.
- Procesamiento multimodal imagen-texto: la página se procesa a resolución alta (aproximadamente 2.300-2.400 tokens de imagen por página).
- No se documentan capacidades generales de chat, razonamiento, código, matemáticas, tool calling, agentes, audio ni multilingüismo; el autor no aporta información al respecto.

## Casos de uso

- Digitalización de formularios y documentos financieros: el modelo rellena un esquema JSON con campos de una factura, extracto o declaración escaneada y devuelve, por cada valor, la caja delimitadora y la cita textual; es adecuado cuando el proceso exige trazabilidad y revisión humana asistida de cada campo.
- Extracción de datos en pipelines de cumplimiento documental: en auditorías de contratos o expedientes se puede pedir un esquema con los campos obligatorios, y el `null` del modelo permite identificar campos ausentes en lugar de inventar valores, algo crítico cuando hay que demostrar que la información no aparecía.
- Indexación y RAG con citas verificables: los campos extraídos junto con su `quote` y su caja permiten construir un índice donde cada hecho enlaza exactamente a la línea de la página de origen, lo que reduce el riesgo de recuperaciones sin evidencia.
- Procesamiento de formularios estandarizados a escala: con un preprocesador que amplía la página a ~2.365 tokens de imagen, el modelo está orientado a páginas de 1.280 px de alto; sirve para lotes de documentos con estructura repetida (partes, albaranes, formularios administrativos) donde hay un esquema reutilizable.
- Validación automática de extracciones ajenas: dado un esquema y una página, la salida con citas por línea impresa se puede comparar con la de otro sistema extractor y usar las discrepancias de citas (caja y fragmento) como señal de revisión.
- Prototipado de flujos de document understanding en entornos de evaluación tipo arena: el modelo se entrenó con el formato de llamada de la arena y su configuración de imagen, por lo que encaja directamente en entornos que invalidan respuestas si no se cumple el esquema o se superan 2.500 tokens de imagen por página.

## Benchmarks y rendimiento

El autor solo publica una medición propia no oficial sobre el split público `dev` (205 páginas), evaluada con el código de puntuación del validador y servida con la imagen de motor de la arena, en una GPU RTX PRO 6000 alquilada.

| Metrica | Valor |
|---|---|
| Split | `dev` público (205 páginas) |
| Puntuacion media por item | 0,9770 |
| Respuestas invalidas | 0 |
| Respuestas que alcanzan el limite de tokens | 0 |
| Valores inventados entre valores rellenados | 0 de 2.984 |
| Hardware de la medicion | RTX PRO 6000 alquilada (no la P1/RTX 4090 del perfil de entrenamiento) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El autor no publica un recuento de parámetros verificado ni estimaciones de VRAM; el repositorio ocupa 9,3 GB en safetensors bf16, por lo que la huella de pesos es coherente con un modelo de entorno a los 4B en bf16, pero no se ofrece cifra oficial de VRAM.
- Perfil de hardware declarado para el entrenamiento: P1 (RTX 4090); la medición del split `dev` se hizo en una RTX PRO 6000 alquilada.
- No se distribuyen versiones cuantizadas (GGUF, AWQ, GPTQ ni similares); para inferencia en consumer GPU habría que cuantizar el modelo desde los pesos bf16, y no hay datos del autor sobre el efecto en la precisión de extracción.
- El modelo se carga con `AutoModelForImageTextToText`; no se documentan recetas de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de extracción documental ni datos de benchmarks comparables; el único punto de referencia es el modelo base `Qwen/Qwen3.5-4B`, del que el ajuste hereda nombres y formas de tensor.

## Limitaciones y advertencias

- Tarea altamente especializada: el formato de llamada y la configuración de imagen están adaptados a la arena `doc_extract-4b-general`; usarlo fuera de ese flujo puede requerir rediseñar prompt y preprocesado.
- Camino de aprendizaje no publicado: el autor no documenta sesgos, comportamiento multilingüe ni rendimiento fuera del conjunto `dev` (205 páginas de la misma distribución).
- Riesgo de alucinación: el autor reporta cero valores inventados sobre 2.984 valores rellenados en `dev`, pero la medición es propia, sobre el split público, no oficial y de un único equipo de medición; no hay garantía fuera de esa distribución.
- Restricción de uso comercial: la licencia es `microtensor-submission` (`license: other`) con términos en https://www.microtensor.cloud/terms; hay que revisar esos términos antes de cualquier uso en producción, ya que las condiciones no están detalladas en la model card.
- El modelo base `Qwen/Qwen3.5-4B` es Apache-2.0 y su licencia se conserva en `training/base_license/LICENSE`, pero la licencia del ajuste no está sujeta a Apache-2.0.
- Límites de imagen: la configuración del procesador asume páginas de 1.280 px ampliadas a unos 2.300-2.400 tokens de imagen y un máximo de 2.500 tokens por página; páginas más grandes o con esquemas más largos pueden acercarse al límite de tokens y no hay medición del comportamiento en ese régimen.
- Dependencia del esquema: el modelo fue entrenado con el prompt de extracción de referencia y las notas de campo de la arena; sin esos elementos el rendimiento no está medido.
- Datos de licencia mixtos: los datos de entrenamiento provienen de un dataset con licencias por fila (`training/data/dataset_LICENSES.md`), lo que añade obligaciones que dependen del contenido de cada fila.
- Repositorio recién publicado (creado el 29-12-2026), con 0 descargas y 0 likes; no hay evidencia externa de uso ni de terceros reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/joeyAIDev/mt_slm_doc_extract-4b-general
- Terminos de la licencia microtensor-submission: https://www.microtensor.cloud/terms
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-extract-4b-general
