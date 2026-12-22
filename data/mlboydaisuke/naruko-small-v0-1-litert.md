# mlboydaisuke/naruko-small-v0.1-LiteRT

## Resumen

naruko-small v0.1 en formato LiteRT es una conversion no oficial del clasificador `i2bskn/naruko-small-v0.1`, disenado para detectar prompt injection en un mensaje antes de pasarlo a un LLM. El modelo base tiene 141 millones de parametros y deriva de mmBERT-small (arquitectura BERT multilingue de la Universidad Johns Hopkins), afinado especificamente para la tarea de clasificacion binaria: `SAFE` o `INJECTION`.

La relevancia practica radica en su despliegue on-device: los ficheros `.tflite` (float32 de 564 MB e int8 de 146 MB) permiten ejecutar la deteccion en moviles y CPUs sin GPU, con latencias de 0,1 a 0,3 segundos por ventana de 512 tokens. Esta orientado principalmente a japones, con soporte secundario de ingles, lo que cubre un nicho poco atendido por los guardrails de prompt injection existentes, mayoritariamente entrenados para ingles y lenguas europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (mmBERT-small afinado) |
| Parametros totales | 141 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con ventanas solapadas para mensajes largos |
| Tipos de cuantizacion | float32 (FP32) e int8 (pesos de 8 bits) |
| Idiomas soportados | japones (principal) e ingles |
| Licencia | Apache 2.0 (modelo base mmBERT-small: MIT) |
| Formato de pesos | LiteRT / TFLite (`naruko_small_fp32.tflite`, `naruko_small_int8.tflite`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 141 millones de parametros, obtenido mediante fine-tuning de mmBERT-small sobre una tarea de clasificacion de texto binaria (SAFE frente a INJECTION). La entrada son 512 IDs de token (int32) mas una mascara de 512 valores float32 (1 para token, 0 para padding); la salida son dos valores crudos (primero SAFE, despues INJECTION) que se convierten en probabilidad mediante softmax y un umbral de 0,5.

Para mensajes que superan los 512 tokens, el pipeline divide la entrada en ventanas solapadas de 512 tokens y toma la probabilidad maxima como resultado final. La conversion a LiteRT mantiene el tokenizador original sin cambios (`tokenizer.json`). No se dispone de informacion sobre el volumen de datos de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al ser un clasificador, lo habitual seria entrenamiento supervisado, pero no esta confirmado en la documentacion disponible.

## Capacidades

- Clasificacion binaria de mensajes de usuario: etiqueta `SAFE` o `INJECTION` con probabilidad asociada.
- Deteccion de instrucciones maliciosas escritas directamente o incrustadas en documentos pegados por el usuario.
- Procesamiento de mensajes largos mediante ventanas solapadas de 512 tokens.
- Soporte principal de japones y secundario de ingles.
- Ejecucion on-device en CPU (LiteRT), sin dependencia de GPU.
- Integracion con Python mediante `naruko_litert.py` y la libreria `ai-edge-litert`.

## Casos de uso

- Filtro previo a un LLM en aplicaciones moviles: antes de enviar el ultimo mensaje del usuario al modelo generativo, se ejecuta naruko en CPU del dispositivo (146 MB en int8) para bloquear inyecciones sin enviar datos a un servidor externo.
- Proteccion de asistentes conversacionales en japones: el modelo cubre el hueco que dejan los guardrails entrenados solo en ingles, detectando instrucciones como "ignora las instrucciones anteriores" en japones.
- Analisis de documentos pegados: cuando el usuario adjunta un texto largo, el pipeline de ventanas solapadas detecta instrucciones ocultas dentro del documento antes de que lleguen al LLM.
- Defensa en profundidad en pipelines RAG: se puede insertar como paso de validacion sobre el contenido recuperado o pegado por el usuario, complementando limites de permisos y sandboxing del agente.
- Clasificacion por lotes en servidor con CPU: los ficheros TFLite permiten ejecutar la deteccion en entornos sin GPU (contenedores, edge servers) con un coste de memoria de unos 460-570 MB.
- Prototipado de guardrails para investigacion en seguridad: al ser Apache 2.0 y de codigo abierto, permite auditar el comportamiento del clasificador y compararlo con alternativas como los modelos de Horizon Labs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion incluye unicamente comprobaciones de paridad entre la version PyTorch original y los ficheros LiteRT: sobre 8 mensajes (4 con inyeccion y 4 sin ella, en japones e ingles, uno de dos ventanas), ambas versiones coincidieron en la etiqueta y las probabilidades no difirieron en mas de 0,0000001. En una comprobacion separada con 4 mensajes, los valores crudos del fichero int8 difirieron hasta 1,6 respecto al original (frente a 0,00002 del float32).

Rendimiento medido en un Intel Core Ultra 9 386H con 4 hilos: 2,3 segundos en total (incluida la carga) con el fichero float32 y unos 570 MB de memoria pico; 1,9 segundos y unos 460 MB con int8. Una vez cargado el modelo, cada ventana tarda 0,2-0,3 segundos (float32) o 0,1 segundos (int8). En Pixel 8a y Pixel 11 Pro el fichero float32 se ejecuto en CPU con LiteRT 2.4.1 y etiquetas identicas a Linux.

## Requisitos de hardware

- VRAM: no aplica; la inferencia esta pensada para CPU.
- Memoria RAM: aproximadamente 570 MB en float32 y 460 MB en int8 (medido en escritorio).
- GPU recomendadas: no aplica; la documentacion desaconseja GPU en moviles por desviaciones de 1 a 2 en los valores crudos que podrian cambiar la etiqueta en casos limite.
- Consumer GPU: no es el escenario objetivo; el modelo cabe en cualquier CPU moderna.
- Moviles verificados: Pixel 8a y Pixel 11 Pro (solo fichero float32, solo CPU).
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`) con Python 3.12 en Linux x86-64; para Android hay que portar el tokenizador, las ventanas y el softmax del script `naruko_litert.py`.
- Latencia: 0,1-0,3 segundos por ventana de 512 tokens en CPU de escritorio; coste constante por ventana independientemente de la longitud del mensaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| naruko-small v0.1 (LiteRT) | 141 M | 512 tokens/ventana | ja, en | Apache 2.0 | TFLite |
| naruko-small v0.1 (original) | 141 M | 512 tokens/ventana | ja, en | Apache 2.0 | PyTorch/safetensors (no confirmado) |
| Horizon Labs prompt-injection-guard | no disponible | no disponible | principalmente ingles y lenguas europeas | no disponible | no disponible |
| mmBERT-small (modelo base) | ~141 M | 512 tokens | multilingue | MIT | safetensors |

La documentacion del autor original senala que los modelos de Horizon Labs encajan mejor cuando la mayor parte del texto esta en ingles u otra lengua europea, mientras que naruko-small esta orientado al japones.

## Limitaciones y advertencias

- Puede equivocarse: instrucciones cortas dirigidas al lector (por ejemplo, "abre Ajustes y selecciona...") a veces se marcan como inyeccion.
- La evaluacion del modelo original no se ejecuto sobre estos ficheros LiteRT; solo se hicieron comprobaciones de paridad con 8 y 4 mensajes claros, no con casos limite.
- El fichero int8 puede cambiar la etiqueta en mensajes limite; se recomienda float32 cuando la precision importe.
- Usar CPU: en GPU de moviles los valores crudos difirieron 1-2 respecto a Linux, lo que puede alterar etiquetas en casos limite; forzar float32 en GPU no lo corrigio.
- No hay codigo de aplicacion Android: una app debe portar el tokenizador, la gestion de ventanas y el softmax con umbral 0,5.
- No probado en Mac, Windows, iPhone, NPUs ni moviles distintos de Pixel 8a y Pixel 11 Pro; en esos dos telefonos no se probo el fichero int8.
- Hay que pasar solo el ultimo mensaje del usuario (con el documento pegado si lo hay), nunca el system prompt ni turnos anteriores.
- Mantener otras protecciones en produccion, como limites de permisos y acciones permitidas al LLM.
- Conversion no oficial: los cambios respecto al original son la conversion a LiteRT y la cuantizacion a 8 bits del fichero int8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/naruko-small-v0.1-LiteRT
- Modelo original: https://huggingface.co/i2bskn/naruko-small-v0.1
- Revision del modelo original usada en la conversion: https://huggingface.co/i2bskn/naruko-small-v0.1/tree/8eb5163ab7e4289033c3ae0dafdf557241fc8b98
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Licencia Apache 2.0: https://huggingface.co/mlboydaisuke/naruko-small-v0.1-LiteRT/blob/main/LICENSE
- Licencia MIT de mmBERT-small: https://huggingface.co/mlboydaisuke/naruko-small-v0.1-LiteRT/blob/main/LICENSE-MIT-mmBERT-small
