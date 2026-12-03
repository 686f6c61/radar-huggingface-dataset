# fintanlabs/Fintan-4B

## Resumen

Fintan-4B es un adaptador LoRA de aprendizaje continuo desarrollado por fintanlabs sobre el modelo base Qwen/Qwen3.5-4B. Su propuesta es permitir que un modelo de lenguaje incorpore conocimiento nuevo (noticias, documentacion propia, material de un dominio concreto) sin modificar los pesos del modelo base, de modo que eliminar un adaptador devuelve exactamente el modelo original. El repositorio ocupa 1,6 GB y se distribuye bajo licencia Apache 2.0.

La implementacion incluye un servidor de inferencia con enrutamiento entre el modelo base y los adaptadores aprendidos, un modo de aprendizaje que selecciona automaticamente la configuracion de GPU y RAM disponible, y una interfaz web en el puerto 8900 para consultar, ensenar, listar y deshacer actualizaciones de conocimiento. El modelo esta pensado para tarjetas de 16 a 20 GB, y el entrenamiento de un lote de hechos puede ejecutarse en una unica GPU de 24 GB a plena precision.

La relevancia de esta ficha radica en que aborda un problema practico poco cubierto por los modelos convencionales: actualizar el conocimiento factual de un modelo sin reentrenar y sin degradar sus capacidades generales. Los datos publicados por el autor muestran que el adaptador eleva la precision sobre un conjunto de 172 preguntas de actualidad del 11,0 % al 85,5 %, manteniendo MMLU y ARC-Challenge practicamente intactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base declara 4B en su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el aprendiz puede cargar el modelo base en 4 bits; no se detallan otros formatos |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo de similitud semantica en `meaning/` (intfloat/multilingual-e5-small, MIT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante aprendizaje continuo sobre Qwen3.5-4B, cuyos pesos permanecen congelados. Cada actualizacion de conocimiento se materializa como un conjunto de ficheros de actualizacion independiente, de forma que desactivar o eliminar un adaptador restaura el comportamiento del modelo base sin reentrenar nada. El repositorio incluye dos actualizaciones de noticias: una del 18 al 23 de noviembre de 2026 (172 hechos) y otra del 25 de noviembre al 2 de diciembre de 2026 (152 hechos), aprendidas con el mismo procedimiento que la actualizacion del 27 de noviembre de Fintan-9B.

El sistema de inferencia incorpora varias innovaciones destacables. En primer lugar, un enrutador de entrada que decide si una consulta debe ir al adaptador o al modelo base, con un modo opcional de enrutamiento por significado que emplea el modelo multilingue intfloat/multilingual-e5-small para comparar la pregunta con las preguntas de practica asociadas a cada hecho, contrastandolas contra un banco de peticiones ordinarias extraidas de OpenAssistant oasst1. En segundo lugar, una comprobacion de valor que repite la generacion cuando una respuesta de frase completa no contiene el hecho aprendido, aceptando el reintento solo si lo incluye. En tercer lugar, el aprendiz detecta las GPU y la RAM disponibles y elige entre entrenar en una tarjeta a plena precision, repartir la carga entre varias tarjetas o usar una sola con el modelo base en 4 bits. Una ejecucion de aprendizaje de los 172 hechos con su comprobacion tardo 38 minutos en una NVIDIA A40 de 48 GB con vLLM 0.34.0.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales sobre el conocimiento incorporado en cada actualizacion.
- Razonamiento con modo de pensamiento (etiquetas think): las preguntas que responden a un hecho aprendido se contestan de forma directa aunque la aplicacion solicite pensamiento.
- Conocimiento dentro de llamadas a herramientas: con herramientas adjuntas, el adaptador responde primero la pregunta de hecho desde sus pesos y despues el modelo base ejecuta la herramienta con esa respuesta en contexto.
- Enrutamiento por significado para preguntas que no nombran explicitamente el sujeto del hecho.
- Trazabilidad de fuentes: las respuestas que afirman algo aprendido incluyen la fuente (nombre dado al ensenar, nombre del fichero o direccion web) y la fecha de aprendizaje.
- Gestion del conocimiento aprendido: listado de actualizaciones y hechos, desactivacion y reactivacion de actualizaciones o de hechos individuales, y correccion de un hecho sin reentrenar.
- Aprendizaje en hardware propio a partir de texto, Markdown, CSV, JSON, HTML, Word, PDF o una carpeta nombrada.
- Capacidades multilingues limitadas al modelo de similitud semantica del enrutador; el modelo declara unicamente ingles.

## Casos de uso

- Actualizacion de conocimiento de actualidad: un equipo de medios puede ensenar al modelo los hechos de la semana desde los articulos publicados y servir respuestas con fuente y fecha, manteniendo el modelo base intacto para el resto de consultas.
- Asistente interno sobre documentacion propia: la interfaz web permite pegar o seleccionar ficheros PDF, Word o Markdown de un dominio concreto (por ejemplo, una biblioteca interna) y desplegar un adaptador que responde sobre ese material en una GPU de 16 a 20 GB.
- Atencion al cliente con base de conocimiento versionada: cada cambio en el catalogo o en las politicas se convierte en una actualizacion que puede activarse o revertirse sin reentrenar, lo que simplifica la auditoria y el rollback.
- Agentes con herramientas que necesitan datos aprendidos: el flujo en dos fases (hecho desde el adaptador, herramienta desde el modelo base) encaja en pipelines donde el agente debe consultar una API con un identificador o una cifra que el modelo no conocia de origen.
- Investigacion sobre aprendizaje continuo: el repositorio documenta el procedimiento de aprendizaje, el enrutamiento y las comprobaciones, y sirve como banco de pruebas reproducible para estudiar olvido catastrofico y actualizacion de hechos en modelos pequenos.
- Despliegue en hardware de gama media: con el aprendiz capaz de operar a plena precision en una RTX A5000 de 24 GB (15,3 GB de GPU y 5,7 minutos para 14 hechos), es viable en estaciones de trabajo sin acceso a clusters.
- Correccion de errores factuales en produccion: la correccion de un hecho individual detiene de inmediato la emision del valor antiguo y aprende el nuevo en la siguiente ejecucion, util para equipos que detectan respuestas incorrectas en explotacion.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-4B | Fintan-4B (servido) |
|---|---|---|
| Preguntas sobre noticias del 18 al 23 de noviembre de 2026 (172) | 11,0 % | 85,5 % (147 de 172) |
| Mismas 172 preguntas con pensamiento activado | no disponible | 146 aciertos |
| Preguntas sobre noticias del 25 de noviembre al 2 de diciembre de 2026 (152) | 15,8 % (24 de 152) | 88,8 % (135 de 152) |
| MMLU (570 preguntas) | 72,8 % | 72,8 % |
| GSM8K (120 problemas) | 95,0 % | 92,5 % |
| ARC-Challenge (600 preguntas) | 92,0 % | 91,8 % |

El autor documenta ademas pruebas cualitativas: en 12 tareas de llamada a herramienta que requieren un hecho aprendido se realizo la llamada en 10 ocasiones y el hecho aparecio dentro de la llamada en 8; de 60 preguntas que necesitan un hecho sin nombrarlo, la respuesta lo utilizo en 13 casos con el enrutamiento por significado desactivado y en 19 con el activado; y de dos conjuntos de 2.000 peticiones ordinarias enviadas por error a una actualizacion, solo 5 y 7 fueron enrutadas incorrectamente. Una ejecucion anterior del mismo lote midio 73,0 / 95,0 / 92,0 para el modelo plano y 72,6 / 94,2 / 91,8 servido; el autor advierte que GSM8K se mueve 2,5 puntos por cada 3 de sus 120 problemas. Las cifras de MMLU y GSM8K corresponden a conjuntos reducidos, no a las versiones completas de los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el modelo encaja en tarjetas de 16 a 20 GB; no se publica un desglose por cuantizacion.
- GPU recomendadas: NVIDIA A40 de 48 GB para el aprendizaje de lotes grandes (38 minutos para 172 hechos) y RTX A5000 de 24 GB para aprendizaje a plena precision (15,3 GB de GPU, 5,7 minutos para 14 hechos).
- Cabe en GPU de consumo: si, segun el autor, en el rango de 16 a 20 GB; no se detallan modelos concretos de consumo.
- Opciones de despliegue: servidor propio del proyecto con interfaz web en `http://localhost:8900`, vLLM 0.34.0 (usado en las mediciones del autor) y el script `scripts/update.py` para incorporar actualizaciones.
- Latencia y throughput: no disponibles; solo se publican tiempos de aprendizaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fintan-4B | adaptador sobre Qwen3.5-4B | no disponible | LoRA de aprendizaje continuo con enrutamiento y gestion de hechos | Apache 2.0 | Hugging Face (fintanlabs/Fintan-4B) |
| Fintan-9B | adaptador sobre modelo base de 9B (no detallado) | no disponible | Mismo servidor, aprendiz y bucle de trabajo que Fintan-4B | no disponible | Referenciado por el autor como hermano mayor |
| Qwen3.5-4B | 4B (segun denominacion) | no disponible | Modelo base generalista | no disponible en la informacion | Modelo base del adaptador |

No se dispone de datos de benchmarks de Fintan-9B ni de las especificaciones completas de Qwen3.5-4B en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El modelo declara unicamente ingles; el soporte multilingue se limita al modelo de similitud semantica usado en el enrutamiento.
- Las cifras de benchmarks proceden de conjuntos reducidos (570 preguntas de MMLU, 120 problemas de GSM8K, 600 de ARC-Challenge) y no son directamente comparables con resultados sobre las versiones completas.
- El autor reconoce que algunos hechos se extraen automaticamente de los articulos y son debiles, por ejemplo uno cuyo valor es una sola palabra.
- El enrutamiento por significado mejora la cobertura de preguntas que no nombran el sujeto (de 13 a 19 sobre 60) pero sigue siendo incompleto.
- Las llamadas a herramientas que dependen de un hecho aprendido no son perfectas: 10 de 12 llamadas realizadas y 8 de 12 con el hecho dentro.
- Las preguntas sobre dias posteriores al hecho mas reciente se derivan al modelo base, de modo que el adaptador no extrapola temporalmente.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3.5-4B y del modelo de similitud semantica (MIT) incluidos en el repositorio.
- No se publican datos de latencia ni throughput en produccion, lo que dificulta estimar costes operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fintanlabs/Fintan-4B
- Sitio del autor para solicitar modelos: https://fintanlabs.com/models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de similitud semantica del enrutador: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de peticiones ordinarias: OpenAssistant oasst1 (https://huggingface.co/datasets/OpenAssistant/oasst1)
- vLLM: https://github.com/vllm-project/vllm
