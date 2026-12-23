# blockchainappfactory/whitepaper-tokenomics-checker

## Resumen

El modelo `blockchainappfactory/whitepaper-tokenomics-checker` es un adaptador LoRA de ajuste fino sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`, desarrollado por blockchainappfactory. Su proposito es auditar whitepapers de proyectos Web3 y cripto, evaluando la claridad estructural del documento y la logica de su tokenomics (definiciones de suministro, asignaciones, calendarios de vesting, mecanicas de emision e inflacion).

El modelo no funciona de forma aislada: forma parte de un motor de auditoria hibrido que combina heuristicas deterministas de calculo financiero y estructural con el LLM ajustado por LoRA. Esta separacion busca evitar alucinaciones aritmeticas en las comprobaciones cuantitativas, dejando al modelo la parte de evaluacion cualitativa y generacion de texto estructurado.

Con 3.000 millones de parametros en el modelo base y una licencia Apache 2.0, el adaptador esta pensado para ejecutarse en hardware modesto y para desplegarse como aplicacion Gradio en Hugging Face Spaces. Su relevancia radica en cubrir una tarea de nicho (due diligence de documentacion cripto) con un pipeline reproducible que incluye entrenamiento QLoRA, inferencia hibrida y publicacion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizacion de inferencia no especificada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA sobre el modelo base (safetensors presumiblemente; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre `Qwen/Qwen2.5-3B-Instruct`, usando las librerias `peft`, `trl` y `bitsandbytes`. El pipeline de entrenamiento esta documentado en `training/train_lora.py` con un fichero de configuracion `training/configs/lora_qwen25_3b.yaml`. El conjunto de datos de ajuste es un dataset propio denominado `custom-tokenomics-audit`, orientado a tareas de auditoria de whitepapers y tokenomics.

La innovacion principal del sistema no reside en el adaptador en si, sino en la arquitectura hibrida que lo rodea. El motor combina heuristicas deterministas (`heuristics.py`) que validan sumas de asignacion, ratios de participacion de insiders, metricas de legibilidad y coherencia de suministro, con la inferencia del LLM. De este modo, los calculos numericos criticos se resuelven de forma determinista y el modelo se emplea para evaluacion cualitativa, deteccion de red flags y generacion de texto estructurado. El orquestador de inferencia (`inference.py`) admite tres modos: modelo PEFT local, API de inferencia de Hugging Face y modo offline basado solo en heuristicas sobre CPU.

## Capacidades

- Evaluacion de claridad de whitepapers con puntuacion 0-100 (completitud estructural, legibilidad, precision tecnica y densidad de buzzwords).
- Auditoria de logica de suministro con puntuacion 0-100 (definiciones de suministro total y maximo, sumas de asignacion, cliffs y calendarios de vesting, mecanicas de inflacion y emision, sinks frente a drivers de demanda).
- Deteccion de red flags: concentracion alta de insiders, desbloqueos inmediatos en TGE, promesas de APY insostenibles, ausencia de utilidad y matematicas de tokens contradictorias.
- Generacion de salida estructurada (scores y red flags) a partir de PDFs subidos.
- Reescritura de whitepapers con estilo institucional (version completa), corrigiendo afirmaciones vagas y secciones ausentes.
- Generacion de modelos de tokenomics equilibrados: tabla de asignacion, calendario de vesting, recomendaciones de curva de emision y mecanismos de acumulacion de valor.
- Procesamiento de PDFs mediante extraccion de texto (`pymupdf`, `pypdf` o fallback en Python puro) y segmentacion por secciones.
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Due diligence de inversores: un analista sube el whitepaper de un proyecto candidato y obtiene scores de claridad y logica de suministro junto con red flags, lo que acelera el triaje inicial antes de una revision manual mas profunda.
- Revision de diseno de tokens por parte de equipos fundadores: el modelo genera una tabla de asignacion y un calendario de vesting alternativos, permitiendo comparar el diseno actual con una propuesta equilibrada antes de publicar el documento.
- Auditoria educativa de documentacion cripto: investigadores y estudiantes pueden analizar whitepapers historicos o de referencia para estudiar patrones de redaccion y estructuras de tokenomics, aprovechando la salida estructurada de scores.
- Deteccion automatica de red flags en pipelines de scouting: integrado en un flujo que procesa lotes de PDFs, el modelo marca proyectos con desbloqueos inmediatos en TGE o APY insostenibles para revision prioritaria.
- Generacion de borradores institucionales: equipos con documentacion tecnica dispersa pueden obtener una reescritura preliminar con secciones faltantes completadas, que luego se edita manualmente.
- Validacion de coherencia aritmetica en documentos: las heuristicas deterministas del pipeline comprueban que las sumas de asignacion y las definiciones de suministro cuadren, evitando que el LLM introduzca errores de calculo en la salida.
- Demo interactiva en Hugging Face Spaces: el repositorio incluye `app.py` con interfaz Gradio lista para desplegar, util para mostrar la funcionalidad a clientes o en articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada (`whitepaper-tokenomics-checker-lora`) con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 3B, la inferencia en precision completa requiere del orden de 6-8 GB de VRAM, y en cuantizacion de 4 bits puede bajar a aproximadamente 2-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el modelo base de 3B es ejecutable en GPUs consumer de gama media-alta.
- Cabe en GPU consumer: previsiblemente si (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: inferencia local con `transformers` + `peft`, API de inferencia de Hugging Face (`huggingface_hub.InferenceClient`), modo offline basado en heuristicas sobre CPU, y aplicacion Gradio para Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador ni de comparativas publicadas por el autor. Como referencia estructural, se compara con el modelo base y con alternativas genericas de la misma categoria; los datos de rendimiento de todos ellos no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whitepaper-tokenomics-checker (este) | 3B base + LoRA | No disponible | Auditoria de whitepapers y tokenomics | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de nicho financiero | Variable | Variable | Analisis financiero generico | Variable | No disponible |

## Limitaciones y advertencias

- No constituye asesoramiento financiero, legal ni de inversion; la model card lo indica de forma explicita.
- La extraccion cuantitativa depende del texto presente en el PDF; los PDFs escaneados solo como imagen requieren preprocesado OCR previo.
- El modelo esta orientado exclusivamente al ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion en la parte generativa (reescritura de whitepapers y propuestas de tokenomics); las heuristicas deterministas mitigan los errores aritmeticos, pero no la generacion cualitativa.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se han publicado benchmarks ni evaluaciones cuantitativas que respalden el rendimiento del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene sus propios terminos que deben verificarse.
- El conjunto de datos de entrenamiento es propio y no esta descrito en detalle en la informacion disponible, lo que limita la evaluacion de sesgos.
- El campo `region: us` en las etiquetas sugiere restricciones o consideraciones de despliegue regional que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/blockchainappfactory/whitepaper-tokenomics-checker
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
