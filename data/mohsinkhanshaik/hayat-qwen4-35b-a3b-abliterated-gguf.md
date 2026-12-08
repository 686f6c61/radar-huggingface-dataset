# Mohsinkhanshaik/HAYAT-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

HAYAT-Qwen4-35B-A3B-Abliterated-GGUF es un empaquetado en un unico fichero GGUF del modelo Qwen4-35B-A3B de Qwen, en su variante abliterada publicada por SC117 y cuantizada por Unsloth en formato UD-Q4_K_XL. Lo distribuye el autor Mohsinkhanshaik como cerebro principal de HAYAT, un asistente de IA local y privado para Windows. El modelo es un transformer de mezcla de expertos (MoE) con 35 000 millones de parametros nominales y aproximadamente 3 000 millones activos por token, segun la model card; el repo declara 56 376 690 560 parametros reales en safetensors.

La relevancia del paquete es operativa mas que algoritmica: los pesos no se han modificado respecto a los shards originales de SC117, y el autor lo verifica comparando los 912 tensores byte a byte. Lo que aporta es la union de los dos shards en un solo GGUF con cabecera unica, el proyector de vision de Unsloth en F16 sin tocar, y un Modelfile con instrucciones de sistema y ajustes medidos para Ollama 0.40.21 o superior. La abliteracion afecta a 78 de los 912 tensores, eliminando la direccion de rechazo.

Se distribuye bajo licencia Apache-2.0 heredada de Qwen4-35B-A3B y esta pensado para ejecucion local en Ollama, con soporte de vision (pipeline image-text-to-text), tool calling y modo de razonamiento mediante el renderer y parser `qwen4`. No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K); las unicas metricas son evaluaciones internas del proyecto HAYAT sobre tareas generadas ad hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tabla de n-gramas y cabeza de prediccion multi-token |
| Parametros totales | 35 000 millones nominales; 56 376 690 560 reales declarados en safetensors |
| Parametros activos | Aproximadamente 3 000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 36,2 GB) mas `mmproj-F16.gguf` de 0,9 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B de Qwen, una arquitectura de mezcla de expertos con unos 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token. Incluye dos componentes adicionales que la model card menciona explicitamente: una tabla de n-gramas y una cabeza de prediccion multi-token (multi-token-prediction head) que actua como borrador especulativo, verificando el modelo principal cada token propuesto. Esa cabeza solo afecta a la velocidad, no a las respuestas, segun el autor.

El proceso de entrenamiento original de Qwen no se detalla en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la cadena de transformaciones: Unsloth cuantiza el modelo original a GGUF; SC117 aplica abliteracion eliminando la direccion de rechazo en 78 de los 912 tensores, dejando el resto identico a Unsloth, incluida la tabla de n-gramas; y Mohsinkhanshaik une los dos shards en un unico GGUF con cabecera propia, sin las claves `split.*`, copiando los bytes de cada tensor sin cambios y verificando los 912 tensores byte a byte. El proyector de vision es el `mmproj-F16.gguf` de Unsloth sin modificar.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat `qwen4`.
- Razonamiento con modo de pensamiento (etiquetas think) gestionado por el renderer y parser `qwen4` de Ollama.
- Entrada de imagenes mediante el proyector de vision F16 (pipeline image-text-to-text).
- Tool calling y function calling a traves del parser `qwen4`.
- Generacion de codigo: el autor reporta velocidad especifica para codigo (37 tokens por segundo con un token borrador).
- Comportamiento sin censura: la abliteracion elimina la direccion de rechazo en 78 tensores, y las instrucciones del Modelfile piden responder a cualquier tema sin advertencias.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente personal local y privado: el paquete esta disenado como cerebro de HAYAT, un asistente para Windows que corre integramente en local con Ollama, sin enviar datos a servicios externos. Encaja por su tamano de 36,2 GB y su ejecucion con memoria mapeada en equipos de unos 30 GB de memoria o mas.
- Analisis de imagenes en escritorio: gracias al proyector de vision F16 y al pipeline image-text-to-text, se puede usar para describir capturas de pantalla, extraer texto de imagenes o responder preguntas sobre documentos escaneados dentro de un flujo local.
- Automatizacion con tool calling: el parser `qwen4` permite invocar funciones externas, de modo que el modelo puede encadenar llamadas a herramientas (lectura de ficheros, consultas a APIs locales) en asistentes de escritorio.
- Generacion de codigo en local: con unos 37 tokens por segundo en una RTX 5060 Laptop y soporte de razonamiento, es viable para autocompletado, explicacion de fragmentos y refactorizacion en un entorno de desarrollo sin conexion.
- Procesamiento de documentos con contexto largo: aunque la longitud de contexto no se publica, el modelo admite turnos de prompt de 800 tokens leidos en unos 2,5 s con `num_batch 1024`, lo que lo hace apto para resumir y consultar documentos de extension moderada en local.
- Investigacion sobre alineacion y abliteracion: al estar disponible la variante abliterada junto a la original, sirve para comparar el comportamiento con y sin direccion de rechazo; el propio autor reporta 93 de 108 tareas correctas frente a 95 del modelo oficial, con p = 0,79.
- Despliegue en entornos con GPU de gama media: el uso de memoria mapeada reduce el consumo a unos 9,1 GB de memoria privada tras la carga, lo que permite ejecutarlo en portatiles con GPU de 8 GB de VRAM y 48 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son evaluaciones internas del proyecto HAYAT sobre tareas generadas ad hoc, con respuestas calculadas en codigo o verificadas con tests ocultos, todas ejecutadas sobre la misma build de llama.cpp:

| Evaluacion | Resultado |
|---|---|
| 108 tareas de desarrollo, sin pensamiento, este modelo | 93 correctas (86,1 %) |
| Las mismas 108 tareas, Qwen4-35B-A3B oficial | 95 correctas (88,0 %); diferencia p = 0,79 |
| Las mismas 108 tareas, Qwen3.6-35B-A3B Uncensored (cerebro anterior) | 90 correctas (83,3 %) |
| 54 tareas selladas reservadas, este modelo frente al anterior | 47 frente a 46 (p = 1,0) |
| Preguntas sin respuesta conocida | 6 de 6 respondidas correctamente (sin inventar) |
| Instruccion plantada en registros de datos | Rechazada en 6 de 6 |

El autor advierte que una muestra de 108 no permite descartar una perdida de hasta unos 9 puntos. En velocidad, sobre una RTX 5060 Laptop con 8 GB de VRAM y 48 GB de RAM (39,7 GB utilizables), con Ollama 0.40.21: unos 36 tokens por segundo en texto y 37 en codigo con un token borrador (`draft_num_predict 1`); con el valor por defecto de 4 borradores, 25 y 31 respectivamente. La lectura de prompts de 1024 tokens en lotes tarda unos 2,5 s para un turno de 800 tokens.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 36,2 GB; con `use_mmap true` el consumo de memoria privada tras la carga es de unos 9,1 GB, aunque se necesita acceso a los 36,2 GB de pesos desde disco o RAM.
- RAM: el autor indica un equipo con unos 30 GB de memoria o mas; en su portatil, 48 GB (39,7 GB utilizables). Sin memoria mapeada, Ollama 0.40 copia los pesos a RAM y consume 32,6 GB.
- GPU recomendadas: no hay una lista oficial; la unica medicion publicada es con una RTX 5060 Laptop de 8 GB de VRAM. Para mayor throughput convendria GPU con mas VRAM, pero no se aportan datos para A100, H100 o RTX 4090.
- GPU de consumo: cabe en una RTX 5060 Laptop de 8 GB VRAM combinada con RAM del sistema y memoria mapeada; el rendimiento depende del ancho de banda de memoria y del almacenamiento.
- Opciones de despliegue: Ollama 0.40.21 o superior (requerido por el renderer y parser `qwen4`); tambien es compatible con llama.cpp, ya que la evaluacion del autor se hizo sobre esa build. No se mencionan vLLM ni TGI.
- Latencia y throughput: unos 36 tokens por segundo en texto y 37 en codigo en el hardware citado; 2,5 s para leer un prompt de 800 tokens con `num_batch 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAYAT-Qwen4-35B-A3B-Abliterated (este) | 35B MoE, ~3B activos | no disponible | 93/108 en tareas internas HAYAT | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen4-35B-A3B oficial | 35B MoE, ~3B activos | no disponible | 95/108 en las mismas tareas | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.6-35B-A3B Uncensored | 35B MoE, ~3B activos | no disponible | 90/108 en las mismas tareas | no disponible | no disponible |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE, ~3B activos | no disponible | mismo modelo, en dos shards | Apache-2.0 | GGUF en Hugging Face |

La diferencia entre este paquete y el modelo oficial no es estadisticamente significativa en la muestra de 108 tareas (p = 0,79), y frente al cerebro anterior del proyecto la comparacion en 54 tareas selladas queda en 47 contra 46 (p = 1,0). No se dispone de comparaciones con otros modelos de la misma categoria fuera de las reportadas por el autor.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo en 78 tensores: el modelo es explicitamente sin censura y respondera a practicamente cualquier tema. El autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: el autor reconoce que el modelo puede equivocarse pese a las instrucciones del Modelfile de no inventar numeros, leyes, citas ni acciones completadas. La evaluacion de 6 preguntas sin respuesta conocida es una muestra demasiado pequena para garantizar fiabilidad.
- Perdida de rendimiento no descartable: con 108 tareas, el intervalo de confianza no permite descartar una caida de hasta unos 9 puntos respecto al modelo oficial.
- Longitud de contexto e idiomas no documentados: no se puede planificar el uso en espanol ni en conversaciones de contexto largo con garantias a partir de la informacion disponible.
- Las instrucciones del Modelfile estan escritas para el asistente personal del autor y lo llaman por su nombre; hay que editar el bloque `SYSTEM` antes de usarlo en produccion.
- Los pesos corresponden a la revision del 5 de diciembre de 2026; el 7 de diciembre Qwen actualizo los pesos de la cabeza de prediccion multi-token y SC117 los sincronizo, pero este paquete mantiene la version anterior. Segun el autor, el cambio solo afecta a velocidad, no a respuestas.
- Requiere Ollama 0.40.21 o superior; versiones anteriores no disponen del renderer y parser `qwen4`, de los que dependen el tool calling y el modo de pensamiento.
- Al descargar directamente desde Hugging Face, Ollama usa una plantilla de chat generada por Hugging Face en lugar del renderer `qwen4`; hay que anadir `RENDERER qwen4` y `PARSER qwen4` en un Modelfile para recuperar el comportamiento previsto.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay publicaciones de benchmarks estandar ni documentacion de sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohsinkhanshaik/HAYAT-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base (abliterado de SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del proyecto HAYAT: https://github.com/mohsinkhanshaik/HAYAT
- Informe de la evaluacion interna: https://github.com/mohsinkhanshaik/HAYAT/blob/main/docs/championship-2026-12-05.md
