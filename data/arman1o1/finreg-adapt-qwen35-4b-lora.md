# arman1o1/finreg-adapt-qwen35-4b-lora

## Resumen

FinReg-Adapt Qwen3.5-4B LoRA es un adaptador LoRA de bajo rango (`r=16`, `lora_alpha=32`, `all-linear`) desarrollado por el usuario `arman1o1` sobre el modelo base `Qwen/Qwen3.5-4B`. Su proposito es especializar al modelo base en tareas de cumplimiento normativo financiero indio, concretamente en la clasificacion de aplicabilidad temporal (point-in-time) de circulares emitidas por RBI (Reserve Bank of India) y SEBI (Securities and Exchange Board of India). El adaptador fue entrenado en el marco del concurso Adaptive Intelligence Challenge (Adaption Labs x HackCulture, diciembre de 2026) utilizando la plataforma Adaption (pilares `Adaptive Data`, `Visualize` y `AutoScientist`).

El adaptador pesa aproximadamente 85 MB en `adapter_model.safetensors` y se distribuye como repositorio PEFT, por lo que requiere cargar el modelo base Qwen3.5-4B (4.000 millones de parametros) y aplicar el adaptador encima. El conjunto de datos de entrenamiento es bilingue (ingles e hindi), con 1.634 filas verificadas extraidas de 63 circulares RBI/SEBI scrapeadas en vivo hasta el 15 de diciembre de 2026. La propuesta de valor es que el modelo aprenda a emitir una etiqueta `Status: <LABEL>` en la primera linea de la respuesta, comprobando la vigencia temporal de una norma frente a una fecha `as_of_date` determinada, algo critico en auditoria regulatoria.

La relevancia actual radica en que la mayoria de los LLM genericos alucinan fechas de entrada en vigor o confunden circulares derogadas con vigentes. Este adaptador aborda ese problema con entrenamiento especifico sobre trazas de razonamiento temporal y verificacion por checklist, y publica una ablacion completa (checkpoint `raw_lora` incluido) que documenta una mejora del win-rate de Adaption del 23,0% al 37,06% (+61% relativo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B (modelo base multimodal con bloque de lenguaje; el adaptador cubre solo capas lineales de texto, excluyendo bloques visuales) |
| Parametros totales | Adaptador: ~85 MB en safetensors (rango 16, alpha 32, all-linear). Modelo base: 4.000 millones de parametros (Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) e hindi (`hi`) |
| Licencia | Apache-2.0 (adaptador); el modelo base Qwen/Qwen3.5-4B mantiene su propia licencia |
| Formato de pesos | `adapter_model.safetensors` (PEFT/LoRA); requiere Transformers + PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `lora_alpha=32`, aplicado sobre todas las capas lineales (`all-linear`) del bloque de lenguaje del modelo base Qwen3.5-4B, excluyendo los bloques visuales. El modelo base es un transformer multimodal de 4.000 millones de parametros; el adaptador solo modifica las proyecciones lineales del tower de texto. La carga se realiza con `PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`, y las claves del adaptador siguen el prefijo VLM `base_model.model.model.language_model.layers.*`.

El entrenamiento se realizo con Adaption `AutoScientist` en dos iteraciones, con hiperparametros LoRA `r=16/32`, `lr=5e-5`, 1 epoca y scheduler coseno. El dataset (`arman1o1/finreg-adapt-rbi-sebi`, 1.634 filas) se construyo a partir de 63 circulares RBI/SEBI scrapeadas en vivo (821 chunks, 2019 a 15 de diciembre de 2026), agrupadas mediante Union-Find por semana ISO, titulo, entidad y Jaccard de 5-gramas >= 0,25, lo que produjo 48 documentos de entrenamiento (1.520 filas), 15 documentos de test retenidos (215 filas) y 9 fixtures de estres de linaje en cuarentena (35 filas). El pipeline `Adaptive Data` aplico deduplicacion de prompts, trazas de razonamiento, verificacion por checklist, un `Blueprint` conciso y un 15% de traduccion al hindi, generando 1.712 filas (1.520 en ingles + 192 en hindi).

La fase `Visualize` diagnostico que el 43,3% de las filas aplicables (507 de 1.171) fallaban el formato de salida requerido, porque el `Blueprint` global aplicaba `Status: NOT_YET_ISSUED` y JSON a filas de QA no temporales. La curacion final (`adapted_curated_v2`) conservo 962 filas verificadas en ingles (checklist >= 0,90), restauro 558 filas al gold determinista, mantuvo 114 filas limpias en hindi (checklist >= 0,85) y descarto 78 filas defectuosas en hindi, resultando en 1.634 filas bilingues verificadas. El win-rate de Adaption paso de 0,2300 (`raw_lora`) a 0,3706 (`v2_lora`, +14,06 puntos porcentuales, +61% relativo).

## Capacidades

- Generacion de texto y razonamiento temporal point-in-time: clasifica la aplicabilidad de una circular RBI/SEBI frente a una fecha `as_of_date` concreta.
- Emision de etiquetas de estado en la primera linea (`Status: <LABEL>`), con verificacion de vigencia, derogacion o no-emision.
- Razonamiento multi-paso con trazas explicitas y verificacion por checklist (heredado del pipeline de entrenamiento).
- Capacidad bilingue ingles-hindi con calidad medida en el dataset (96,9% de media en hindi frente a 95,9% en ingles segun el diagnostico `Visualize`).
- Respuesta anclada a metadatos y extractos proporcionados (grounded QA), orientada a reducir alucinaciones de citas y fechas.
- Compatibilidad con el pipeline de chat de Qwen3.5 mediante `apply_chat_template`.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio en el adaptador (aunque el modelo base es multimodal, el adaptador excluye bloques visuales).

## Casos de uso

- Auditoria de cumplimiento regulatorio point-in-time: dado un extracto de circular RBI/SEBI y una fecha `as_of_date`, el modelo emite en la primera linea si la norma esta vigente, derogada o aun no emitida, permitiendo reconstruir el estado normativo de una entidad en una fecha historica concreta.
- Revision de carteras y reporting regulatorio: integrado en un pipeline que alimenta metadatos de circulares y fechas de corte, el adaptador clasifica rapidamente cientos de normas para generar informes de exposicion regulatoria por fecha.
- Asistente interno de compliance para equipos legales: con el prompt de sistema que exige `Status: <LABEL>` en la primera linea, el modelo responde consultas de analistas sobre vigencia de normas sin necesidad de revisar manualmente el corpus.
- Clasificacion masiva de circulares en ingestion de datos: al procesar nuevas circulares scrapeadas, el adaptador etiqueta su aplicabilidad temporal y formato, sirviendo como filtro previo antes de almacenarlas en un registro normativo.
- Soporte bilingue para equipos en India: al cubrir ingles e hindi, permite que analistas hispanohablantes de habla hindi consulten el estado de circulares RBI/SEBI con respuestas en su idioma.
- Validacion de linaje temporal en datasets regulatorios: los fixtures de estres de linaje (35 filas) y la deteccion de la anomalia retroactiva `rbi-13750` (-32 dias) muestran su uso para detectar incoherencias de fechas en corpus regulatorios.
- Investigacion academica en NLP financiero: el checkpoint `raw_lora` incluido permite reproducir la ablacion entre datos crudos y datos curados, util para estudiar el efecto de la curacion por checklist en tareas de razonamiento temporal.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica metricas internas del pipeline Adaption:

| Metrica | Raw Baseline (`raw_lora`) | Curated Bilingual V2 (`v2_lora`, publicado) |
|---|---|---|
| Dataset | 1.520 filas semilla sin adaptar | 1.634 filas EN+HI curadas con `Visualize` |
| Iteraciones AutoScientist | 2 | 2 |
| Hiperparametros | LoRA r=16/32, lr=1e-4, 3 ep, dropout 0,05 | LoRA r=16/32, lr=5e-5, 1 ep, coseno |
| Adaption `best_win_rate` | 0,2300 (23,0%) | 0,3706 (37,06%, +61% relativo) |
| Tasa de fallo de formato (diagnostico `Visualize`) | 43,3% (507/1.171 filas aplicables) | No disponible tras curacion |
| Calidad hindi vs ingles (diagnostico `Visualize`) | No disponible | 96,9% media (66,7% perfectas) vs 95,9% (60,7% perfectas) |

La evaluacion retenida con `eval_heldout.jsonl` (N=215, cero solapamiento de `doc_id`) y `eval_lineage_stress.jsonl` (N=35) esta pendiente de publicacion final segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa ~85 MB, pero requiere cargar el modelo base Qwen3.5-4B. En `bfloat16`, el modelo base de 4.000 millones de parametros ocupa aproximadamente 8 GB de VRAM solo en pesos; con overhead de activaciones y contexto, se recomienda al menos 12-16 GB para inferencia comoda.
- GPU recomendadas: el autor menciona evaluacion en Colab L4 (24 GB VRAM). Para produccion, A100 (40/80 GB), H100 o L40S permiten mayor throughput y contexto. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ejecutar el modelo base en bfloat16 con margen; GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) requieren cuantizacion o contextos cortos.
- Cabe en consumer GPU: si, en GPUs de 24 GB en bfloat16; en 16 GB o menos, solo con cuantizacion del modelo base (no documentada en la model card).
- Opciones de despliegue: el ejemplo oficial usa Transformers + PEFT (`AutoModelForImageTextToText` + `PeftModel.from_pretrained`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; para vLLM seria necesario fusionar el adaptador con el modelo base o usar soporte LoRA de vLLM (no verificado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros adaptadores LoRA regulatorios o modelos financieros especializados en la informacion proporcionada. Las unicas metricas comparables son internas del propio pipeline (raw_lora vs v2_lora). Se indica "no disponible" para alternativas como modelos financieros de Qwen, Llama o adaptadores de compliance.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinReg-Adapt Qwen3.5-4B LoRA (este) | Adaptador ~85 MB sobre base 4B | No disponible | Win-rate Adaption 0,3706 (interno) | Apache-2.0 (adaptador) | Hugging Face, PEFT |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El corpus cubre 63 circulares RBI/SEBI scrapeadas en vivo hasta el 15 de diciembre de 2026; no es un corpus estatutario exhaustivo y no constituye asesoramiento legal ni de cumplimiento.
- Se detectaron 6 discrepancias de fecha/referencia en el parser upstream (`rbi-13780`, `rbi-13770`, `rbi-13751`, `sebi-105539`, `sebi-105705`, `sebi-105853`) que fueron excluidas de las evaluaciones temporales y de citacion.
- La evaluacion retenida (`eval_heldout.jsonl`, N=215) y la de estres de linaje (`eval_lineage_stress.jsonl`, N=35) estan pendientes de publicacion final; el win-rate de 0,3706 es una metrica interna de Adaption, no un benchmark estandar.
- El adaptador solo cubre capas lineales de texto y excluye bloques visuales; el modelo base es multimodal pero el adaptador no anade capacidades de vision.
- Solo soporta ingles e hindi; no se documenta rendimiento en castellano ni en otros idiomas.
- La licencia Apache-2.0 aplica al adaptador; el modelo base Qwen/Qwen3.5-4B mantiene su propia licencia, que debe revisarse antes de uso comercial.
- Riesgo de alucinacion en fechas y citas si el prompt no restringe la respuesta a los metadatos y extractos proporcionados; el prompt de sistema del ejemplo exige grounded QA.
- El adaptador depende de la arquitectura exacta del modelo base Qwen3.5-4B y de las claves VLM-prefixed; no es portable a otros modelos sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/arman1o1/finreg-adapt-qwen35-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/arman1o1/finreg-adapt-rbi-sebi
- Run IDs de Adaption mencionados en la model card: `a0fa50b2-f570-4388-92c8-93a7350828e8` (raw_lora), `7da058fb-f1df-49ab-8e24-5c5333272e55` (v2_lora), `c752b3d4-ca66-4dea-aed2-466a2d8823ba` (Adaptive Data)
- No se proporcionan enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
