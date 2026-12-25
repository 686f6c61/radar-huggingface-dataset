# ambuj1/request-to-action-0.6b-frugl

## Resumen

`request-to-action-0.6b-frugl` es un ajuste fino (fine-tune) de Qwen3-0.6B orientado a una tarea muy concreta: convertir peticiones en lenguaje natural en acciones estructuradas para un asistente doméstico. Cada petición se traduce a una línea con el nombre de la acción y sus parámetros, por ejemplo `calendar_set: event_name = call the plumber; date = friday; timeofday = noon`. Lo publica el usuario de Hugging Face `ambuj1` y cubre 60 acciones de calendario, alarmas, luces, música, correo y listas, según la model card.

El modelo deriva de Qwen3-0.6B, con 596 millones de parámetros, y se ha entrenado con LoRA de rango 16 (1.900 pasos, 58 minutos en una T4) sobre el corpus MASSIVE 1.0 de Amazon. La model card reporta 274 aciertos exactos de 400 peticiones nunca vistas (69%) en la tarea de clasificación de intención con slot filling.

Su interés práctico es la relación entre tamaño y rendimiento: un modelo de 0,6B especializado obtiene esos 274 aciertos frente a los 151 de un modelo de 35B con 120 ejemplos en el prompt y modo de razonamiento activado, según los datos del autor. Está pensado para ejecutarse sin red, con latencia de décimas de segundo y despliegue en GPUs modestas o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-0.6B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible de forma explícita; se publica un GGUF F16 (`request-to-action-0.6b-f16.gguf`) y pesos safetensors |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de unos 596 millones de parámetros. El ajuste se realizó con LoRA de rango 16 durante 1.900 pasos, en 58 minutos sobre una única GPU T4, con la herramienta `frugl` 0.5.7. Los pesos LoRA se fusionaron en los pesos base, por lo que se distribuye un checkpoint completo.

El dataset de entrenamiento es MASSIVE 1.0 (AmazonScience/massive), que combina las anotaciones de SLURP con etiquetas de intención y slots; la model card indica 11.376 peticiones de entrenamiento en inglés estadounidense. Se entrenó para producir una línea con el identificador de acción y los pares `clave = valor` de los slots en el orden de aparición. No se documenta uso de RLHF ni DPO. El conjunto de evaluación son 400 peticiones aleatorias del test en inglés de EE. UU., ejecutadas una vez con temperatura 0 y con criterio de coincidencia exacta.

## Capacidades

- Clasificación de intención sobre 60 acciones de asistente doméstico (calendario, alarmas, luces, música, correo, listas y otras).
- Extracción de slots (entidades con etiqueta) y serialización en una línea con formato `accion: clave = valor; ...`.
- Generación de texto condicionada por promociones de sistema —se usa una instrucción de sistema que define el formato de salida.
- Ejecución completamente local, sin acceso a red.
- Capacidades multilingües: únicamente inglés según los metadatos; no se declaran otros idiomas.
- No se documentan tool calling nativo, uso de agentes, visión, audio ni modo de razonamiento explícito en la model card.

## Casos de uso

- Control de voz para domótica: el modelo traduce "turn off the lights in the kitchen" en `iot_hue_lightoff: house_place = kitchen` y permite encadenar la salida con un ejecutor de acciones en el hub local, con latencia de décimas de segundo.
- Automatización del calendario: a partir de "remind me to call the plumber on friday at noon" genera `calendar_set` con `event_name`, `date` y `timeofday`, apto para insertar en una API de calendario tras validación.
- Gestión de alarmas y recordatorios en altavoces inteligentes: las peticiones con hora y fecha se parsean en los slots `time` y `date`, sin necesidad de enviar datos a la nube.
- Correo y listas de tareas por voz: las acciones `email_*` y `lists_*` de MASSIVE permiten empaquetar el comando para un cliente de correo o una app de tareas, con validación previa para las acciones irreversibles.
- Asistente de automóvil o dispositivo embebido: con 0,6B de parámetros y un GGUF F16, el modelo cabe en CPU y en placas con poca memoria, lo que permite ejecutarlo en un head unit o en un Raspberry Pi sin conexión.
- Creación de clasificadores de intención propios: la model card documenta un flujo `frugl new requests.csv --job answers --text text --label action --model Qwen/Qwen3-0.6B -o my-actions` para entrenar el mismo esquema sobre un CSV propio con columnas `text` y `action`, útil para verticales con acciones específicas.
- Preprocesado de comandos en pipelines de aplicaciones: dado el formato de salida en una sola línea, es sencillo parsearlo con expresiones regulares y usarlo como paso intermedio antes de invocar APIs.

## Benchmarks y rendimiento

La model card publica una evaluación propia de coincidencia exacta sobre 400 peticiones no vistas del test de MASSIVE (inglés de EE. UU.), temperatura 0:

| Modelo | Accion y detalles correctos (400 peticiones) |
|---|---|
| `request-to-action-0.6b-frugl` (0,6B) | 274 (69%) |
| Qwen3.6-35B-A3B con 120 ejemplos en el prompt y razonamiento activado (35B) | 151 (38%) |
| Qwen3-0.6B base con 120 ejemplos en el prompt | 55 (14%) |
| Qwen3-0.6B base sin ejemplos | 17 (4%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB con pesos en F16 (safetensors/GGUF F16); con cuantizaciones de 8 bits o 4 bits se situaría por debajo de 1 GB, aunque la model card no detalla cuantizaciones concretas.
- GPU recomendadas: el autor validó la inferencia en "una GPU pequeña" con respuesta de 0,1 s; el entrenamiento se hizo en una NVIDIA T4. No se enumeran GPUs específicas.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo con al menos 2 GB de VRAM dedicada; también funciona en Apple Silicon mediante `frugl` (instalación con `brew`).
- Despliegue: `frugl chat` (macOS/Linux), Ollama (con el `Modelfile` y el GGUF F16 del repositorio), `transformers` con `pipeline("text-generation", ...)`, y TGI/endpoints compatibles según las etiquetas del Hub (`text-generation-inference`, `endpoints_compatible`).
- Latencia: 0,1 s por petición en una GPU pequeña según la model card; en Linux con OpenBLAS la velocidad de respuesta es aproximadamente siete veces mayor.
- Existe un script `test.py` en el repositorio que evalúa las 400 peticiones de test y requiere `frugl`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (400 peticiones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `request-to-action-0.6b-frugl` | 0,6B | No disponible | 274/400 (69%) | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.6-35B-A3B (sin ajuste, 120 ejemplos en prompt) | 35B | No disponible | 151/400 (38%) | No disponible en la información | Hugging Face |
| Qwen3-0.6B base (120 ejemplos en prompt) | 0,6B | No disponible | 55/400 (14%) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B base (sin ejemplos) | 0,6B | No disponible | 17/400 (4%) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros clasificadores de intención/slot filling comparables (por ejemplo, modelos específicos entrenados en MASSIVE como DistilBERT o BERT) en la información proporcionada.

## Limitaciones y advertencias

- El criterio de evaluación es coincidencia exacta con etiquetas generadas por anotadores humanos; una respuesta distinta del formato esperado puede ser igualmente válida. Conviene validar antes de ejecutar acciones irreversibles, como advierte la propia model card.
- Idiomas: los metadatos declaran únicamente inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente al tratarse de un fine-tune sobre datos en inglés.
- Riesgo de alucinación y de inventar slots o valores: el modelo puede añadir detalles no presentes en la petición; el criterio de evaluación exige no añadir nada, pero no se documenta ninguna garantía en producción.
- El cómputo de aciertos es propio del autor sobre 400 muestras, sin informes de precisión/recall por acción ni desglose de errores; las 60 acciones no están evaluadas de forma individual.
- Sesgos: los datos proceden de MASSIVE/SLURP (en inglés estadounidense) y reproducen los sesgos de sus anotadores, no analizados en la model card.
- Licencia Apache 2.0, permisiva para uso comercial, pero el dataset fuente (MASSIVE/SLURP) está bajo CC BY 4.0 y conviene atribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte y mantenimiento no están garantizados.
- No se documenta la longitud de contexto máxima efectiva tras el fine-tune, ni la compatibilidad con plantillas de chat distintas de la mostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/request-to-action-0.6b-frugl
- Repositorio de entrenamiento e inferencia `frugl`: https://github.com/ambujone/frugl
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/ambujone/frugl/blob/main/notebooks/assistant.ipynb
- Dataset MASSIVE: https://github.com/alexa/massive
- Dataset SLURP: https://github.com/pswietojanski/slurp
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia CC BY 4.0 de los datos: https://creativecommons.org/licenses/by/4.0/
- Descarga de Ollama: https://ollama.com/download
