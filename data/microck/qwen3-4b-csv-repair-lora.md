# Microck/qwen3-4b-csv-repair-lora

## Resumen

Qwen3-4B CSV import repair es un adaptador LoRA desarrollado por Microck sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es especializar al modelo en una tarea muy concreta: reparar tablas CSV con tipado mediante llamadas a herramientas (tool calls), de modo que el modelo pueda emitir un resultado de importacion limpio o declarar que la reparacion es imposible. El adaptador se creo para la competicion White Circle Halo y se entrena exclusivamente con trazas sinteticas generadas por un experto programado, sin datos producidos por modelos.

Se trata de un adaptador PEFT de rango 64 y alpha 128, empaquetado en safetensors y con un tamano de repositorio de 0,3 GB, que debe cargarse junto al modelo base Qwen3-4B-Instruct-2507 en la revision `cdbee75f17c01a7cc42f958dc650907174af0554`. La relevancia actual radica en que demuestra una mejora sustancial en una tarea de ingenieria de datos acotada: la tasa de reparacion estricta pasa del 50,67 % al 96,00 % en elementos reservados, y del 36,83 % al 84,17 % en un generador independiente, manteniendo practicamente intacto el rendimiento en matematicas (GSM8K).

La licencia es Apache-2.0, heredada del modelo base, y el adaptador esta pensado para ejecutarse en entornos desechables y sin privilegios, dado que la tarea permite editar un validador Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA / alpha | 64 / 128 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554) |
| Checkpoint publicado | 116 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA SFT sobre el modelo base Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros. El entrenamiento se realizo con la configuracion `examples/sft/qwen3/qwen3-4b-csv-repair-lora.yaml` sobre el fichero `train/train_sft.jsonl` del dataset Microck/csv-import-repair, compuesto por 2.000 trazas de uso de herramientas escritas por un experto programado y reproducidas a traves de un sandbox. De este modo, cada salida de herramienta es real y cada traza supera el grader oculto. Ningun modelo genero datos de entrenamiento.

El entrenamiento se ejecuto en una unica H100 de 80 GB durante 116 actualizaciones en 572,7 segundos, con dos epocas sobre las 2.000 trazas, semilla 1, rango 64 y alpha 128. La evaluacion se llevo a cabo con vLLM 0.34.0 en una A100 de 40 GB, promediando las semillas de decodificacion 1, 2 y 3. Los generadores, el experto, el grader y el evaluador estan disponibles en `scripts/csv_repair/` de la rama `ft/hf-qwen3-csv-repair-release` del repositorio GitHub de Halo.

## Capacidades

- Reparacion de tablas CSV con tipado mediante llamadas a herramientas (tool calls).
- Emision de un resultado de importacion limpio o declaracion explicita de reparacion imposible.
- Uso de herramientas en bucle multi-paso, con salidas reales de herramientas reproducidas en sandbox.
- Edicion de un validador Python dentro del flujo de reparacion, ya que la tarea lo permite.
- Generacion de texto y conversacion heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento matematico basico conservado (GSM8K cercano al del modelo base).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Importacion de datos de clientes: el adaptador recibe un CSV con tipos inconsistentes y emite las llamadas de reparacion necesarias para producir una tabla importable, o declara la imposibilidad si los datos no son recuperables.
- Pipelines ETL automatizados: se integra como paso de saneamiento previo a la carga en base de datos, aprovechando su capacidad de tool calling para validar y corregir cada campo.
- Migracion de hojas de calculo a sistemas tipados: convierte exportaciones CSV heterogeneas en registros conformes a un esquema, reportando los casos irrecuperables en lugar de inventar valores.
- Validacion en CI/CD de datos: se ejecuta en un entorno desechable y sin privilegios para comprobar que los ficheros de entrada cumplen el esquema antes de desplegar.
- Asistencia a analistas de datos: el modelo propone reparaciones paso a paso con trazas auditables, utiles para revisar por que un import fallo.
- Generacion de informes de calidad de datos: clasifica cada import como limpio o imposible, alimentando metricas de integridad en dashboards.
- Prototipado de agentes de datos: sirve como ejemplo de agente especializado en una tarea acotada con evaluacion reproducible.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador |
|---|---|---|
| Reparacion estricta, 200 elementos reservados | 50,67 % | 96,00 % |
| Reparacion estricta, 200 elementos de generador independiente | 36,83 % | 84,17 % |
| GSM8K, primeros 250 problemas de test | 94,27 % | 93,47 % |

Cada cifra promedia las semillas de decodificacion 1, 2 y 3. La evaluacion se realizo con vLLM 0.34.0 en una A100 de 40 GB. Los casos de importacion imposible siguen siendo los mas dificiles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y el adaptador anade 0,3 GB.
- GPU utilizadas en el desarrollo: una H100 de 80 GB para entrenamiento y una A100 de 40 GB para evaluacion.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano del modelo base (4B) es plausible en GPUs de consumo con cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: vLLM 0.34.0 es el unico motor confirmado en la evaluacion; otros motores no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Microck/qwen3-4b-csv-repair-lora | LoRA sobre 4B | no disponible | Reparacion CSV con tool calls | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instruccion general | Apache-2.0 | Hugging Face |
| Alternativas especializadas en reparacion CSV | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los casos de importacion imposible son los mas dificiles y concentran los fallos restantes.
- El entrenamiento y la evaluacion usan datos sinteticos; el comportamiento en CSV reales puede diferir.
- La tarea permite editar un validador Python, por lo que debe ejecutarse en un entorno desechable, sin privilegios, sin credenciales y sin montajes del host.
- El adaptador requiere cargarse junto al modelo base en la revision exacta indicada; otras revisiones pueden degradar el comportamiento.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Microck/qwen3-4b-csv-repair-lora
- Dataset y codigo de evaluacion: https://huggingface.co/datasets/Microck/csv-import-repair
- Repositorio Halo: https://github.com/Microck/halo (rama `ft/hf-qwen3-csv-repair-release`, scripts en `scripts/csv_repair/`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
