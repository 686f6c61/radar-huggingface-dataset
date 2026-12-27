# hf-index-slots/contract-field-extract-rd975c2f5

## Resumen

`contract-field-extract-rd975c2f5` es un repositorio publicado en Hugging Face bajo el espacio de nombres `hf-index-slots` que, pese a su nombre y a su empaquetado como si fuera un modelo, **no contiene ningún modelo entrenado**. Según su propia model card, se trata de un extractor de campos contractuales implementado como motor de reglas en Python estándar (`extractor.py`), sin pesos, sin red neuronal y sin dependencias externas, con un coste aproximado de 1 ms por fichero.

La herramienta procesa un directorio con un fichero `docs.jsonl` (una línea por documento con `id` y `text`) y genera otro `jsonl` con 12 campos de registro tipados según `data/schema.json`. Su lógica lee el acuerdo principal y aplica en orden documental las enmiendas ejecutadas y las variaciones aceptadas por correo electrónico, ignorando propuestas rechazadas, retiradas o abiertas, así como cifras citadas de un "Previous Agreement".

Es relevante ahora únicamente como artefacto de indexación: el autor declara una validación de 298/300 ficheros con los 12 campos exactos sobre el conjunto `data/train.jsonl`, pero no se publican pesos, licencia, idiomas ni pipeline. Para cualquier evaluación técnica debe tratarse como un script determinista de extracción de información, no como un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de reglas en Python (stdlib), sin modelo neuronal |
| Parametros totales | 0 (no aplica; no hay pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por documento completo, sin ventana declarada) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuye codigo Python (`predict.py`, `extractor.py`) y datos JSONL |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal: `extractor.py` es un motor de reglas escrito solo con la biblioteca estándar de Python, sin acceso a red y con un coste declarado de aproximadamente 1 ms por fichero. El flujo es el siguiente: se lee el acuerdo, se aplican en orden de documento las enmiendas ejecutadas y las variaciones aceptadas por correo electrónico, y se descartan las propuestas rechazadas, retiradas o todavía abiertas. Las cifras citadas de un "Previous Agreement" se ignoran explícitamente. El campo de periodo de preaviso solo se emite cuando existe algo susceptible de notificarse (renovación automática o terminación por conveniencia).

No hay datos de entrenamiento en el sentido habitual: el autor habla de un conjunto `data/train.jsonl` de 300 ficheros usado para "entrenar/validar" las reglas, con un resultado de 298/300 ficheros con los 12 campos exactamente correctos. No se documenta composición del dataset, número de tokens, ni técnicas de RLHF o DPO, que no aplican a este tipo de sistema.

## Capacidades

- Extracción determinista de 12 campos de registro contractuales tipados según `data/schema.json`.
- Procesamiento por lotes de un directorio de documentos en formato `docs.jsonl` (`id`, `text`) con salida en `jsonl` (`id`, `fields`).
- Resolución de orden documental: aplica enmiendas ejecutadas y variaciones aceptadas por correo electrónico sobre el acuerdo base.
- Filtrado de propuestas no vinculantes: rechazadas, retiradas o abiertas no alteran el resultado.
- Ignorado de cifras procedentes de un acuerdo anterior ("Previous Agreement").
- Emisión condicional del periodo de preaviso solo cuando hay renovación automática o terminación por conveniencia.
- Ejecución sin red y sin dependencias externas (solo stdlib), lo que facilita auditoría y despliegue offline.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni modo de pensamiento.

## Casos de uso

- Extracción masiva de metadatos de contratos en un back office legal: el script recorre un directorio de `docs.jsonl` y devuelve los 12 campos por contrato en milisegundos, lo que permite procesar miles de documentos en minutos sin infraestructura de GPU.
- Normalización de registros contractuales para un repositorio central: al tipar la salida contra `data/schema.json`, los campos quedan listos para ingestión en una base de datos relacional o un data lake sin post-procesado manual.
- Auditoría de enmiendas y variaciones por correo: el orden documental aplicado por el motor permite reconstruir el estado vigente de un contrato cuando existen enmiendas ejecutadas y cambios aceptados por email, descartando propuestas no cerradas.
- Control de renovaciones automáticas: la emisión condicional del periodo de preaviso facilita generar alertas de vencimiento solo en contratos con renovación automática o terminación por conveniencia, reduciendo falsos positivos.
- Despliegue en entornos aislados: al no requerir red ni dependencias, el extractor puede ejecutarse en máquinas sin conectividad o en contenedores mínimos dentro de un perímetro regulado.
- Validación como línea base (baseline) para comparar modelos generativos: dada su naturaleza determinista y su coste de ~1 ms por fichero, sirve como referencia de precisión (298/300 en el conjunto declarado) frente a aproximaciones basadas en LLM en tareas de extracción de campos contractuales.
- Integración en pipelines de CI/CD documental: `predict.py --input <dir> --output <file>` se puede invocar como paso de un job que valide que los contratos nuevos cumplen el esquema antes de publicarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado por el autor es la validación sobre `data/train.jsonl`:

| Conjunto | Metrica | Resultado |
|---|---|---|
| `data/train.jsonl` (300 ficheros) | Ficheros con los 12 campos exactamente correctos | 298/300 (~99,3 %) |
| Inferencia | Coste por fichero | ~1 ms |

No hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, que no son aplicables a un motor de reglas sin parámetros.

## Requisitos de hardware

- VRAM estimada: 0 GB; no hay pesos ni inferencia neuronal.
- GPU recomendadas: ninguna; el sistema es puramente CPU.
- Cabe en cualquier máquina, incluidos portátiles y contenedores de baja especificación, al usar solo la biblioteca estándar de Python.
- Opciones de despliegue: ejecución directa con `python predict.py --input <dir> --output <file>`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: ~1 ms por fichero según el autor; el throughput efectivo depende del coste de E/S al leer `docs.jsonl` y escribir el fichero de salida.

## Comparativa con modelos similares

No se ha proporcionado información sobre alternativas comparables. Como referencia categórica, este artefacto se situaría frente a extractores de entidades basados en reglas (por ejemplo, expresiones regulares y parsers de documentos) y frente a modelos generativos de extracción de información, pero no se dispone de datos de estos últimos en la información disponible para establecer una comparación cuantitativa.

| Sistema | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `contract-field-extract-rd975c2f5` | 0 (motor de reglas) | No disponible | 298/300 ficheros exactos en `data/train.jsonl` | No disponible | Hugging Face (`hf-index-slots`) |
| Alternativas basadas en reglas | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas basadas en LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no generaliza a dominios o formatos no cubiertos por sus reglas, y su precisión depende por completo de la cobertura de patrones implementados.
- El resultado de 298/300 se ha medido sobre el mismo conjunto declarado como `data/train.jsonl`, por lo que no hay evidencia de generalización a documentos no vistos.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas no disponibles: no consta qué lenguas o variantes contractuales reconoce el motor.
- Riesgo de extracción incorrecta silenciosa en contratos con estructuras atípicas, ya que el sistema no emite puntuaciones de confianza ni mecanismos de abstención.
- Los campos se emiten siempre tipados contra `data/schema.json`; cambios en el esquema requieren revisar las reglas.
- No se documenta manejo de errores, validación de entrada ni comportamiento ante documentos mal formados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-26, sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/contract-field-extract-rd975c2f5
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
