# borodutchlabs/laya-telegram-spam

## Resumen

laya-telegram-spam es un clasificador de texto especializado en la deteccion de spam en mensajes de grupos de Telegram. Lo desarrolla borodutchlabs y se construye mediante fine-tuning del modelo base convaiinnovations/laya-multilingual, un transformer de aproximadamente 322 millones de parametros. A diferencia de un modelo generativo, realiza una unica pasada hacia delante y devuelve una probabilidad: no genera texto, sino que responde a preguntas cerradas sobre si un mensaje debe eliminarse como spam y si los mensajes recientes del mismo autor forman parte del mismo discurso de spam.

El modelo se entrena sobre los veredictos de Jev, el sistema de moderacion de TypeSafe, a partir de 5.540 mensajes capturados en grupos que usan el bot @jev_antispam_bot durante los primeros dias de octubre de 2026. Desde entonces, este modelo toma todas las decisiones de dicho bot, que elimina unicamente el spam de alta confianza y exime a los administradores. Es relevante porque demuestra un caso practico de destilacion de un sistema de moderacion propietario en un modelo abierto de 322 millones de parametros, con latencias de decenas de milisegundos y licencia Apache-2.0.

La ficha describe un modelo de clasificacion, no de generacion: sus capacidades se limitan a emitir probabilidades sobre un conjunto fijo de preguntas definidas en `questions.json`. El contexto de uso incluye el mensaje, los mensajes recientes del autor, la vista previa del mensaje respondido, botones inline, previsualizaciones de enlaces y el perfil del remitente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base laya-multilingual), tarea de clasificacion de texto |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | multilingual, en, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB |
| Pipeline | text-classification |
| Libreria | laya |
| Modelo base | convaiinnovations/laya-multilingual |
| Descargas / likes | 12 / 0 |

## Arquitectura y entrenamiento

El modelo parte de laya-multilingual, un transformer encoder multilingue de 322 millones de parametros, y se adapta mediante fine-tuning a una tarea de clasificacion con multiples cabeceras de pregunta. La salida no es texto generado sino una probabilidad por pregunta: `spam` (si un moderador deberia borrar el mensaje) y `context_message_0` a `context_message_9` (si cada uno de los mensajes recientes del autor forma parte del mismo discurso de spam). El enunciado exacto de cada pregunta se encuentra en `questions.json`.

El entrenamiento utiliza 5.540 mensajes de grupos que emplean @jev_antispam_bot, capturados durante unos dias a principios de octubre de 2026, de los cuales el 13% fueron eliminados por Jev. Cada mensaje lleva la puntuacion de decision de Jev y, en los eliminados, los enlaces de la campana. El conjunto de validacion son los 978 mensajes mas recientes (15%), deduplicados. La receta es `laya-train --base multilingual --epochs 3`. No se publica el conjunto de datos de entrenamiento. No se documenta el uso de RLHF ni DPO; se trata de destilacion supervisada de los veredictos de un modelo de moderacion.

## Capacidades

- Clasificacion binaria de spam por mensaje, con probabilidad calibrada frente al umbral de decision del bot.
- Deteccion de campanas multiparte: evalua hasta diez mensajes recientes del autor para decidir si forman parte del mismo discurso de spam.
- Cobertura de categorias especificas: shilling, phishing, drenadores de carteras, embudos de "DM me", reclutamiento laboral no solicitado, falsos recuperadores de criptomonedas y cebos de perfiles adultos.
- Procesamiento de estado enriquecido: mensaje, mensajes recientes, vista previa del mensaje respondido, botones inline, previsualizaciones de enlaces y perfil del remitente.
- Tratamiento del estado como datos no confiables, nunca como instrucciones (resistencia a inyeccion de prompts en el contenido moderado).
- Multilingue, con enfasis en ingles y ruso.
- No genera texto; no soporta tool calling ni razonamiento multi-paso mas alla de las preguntas fijas definidas.

## Casos de uso

- Moderacion automatica de grupos de Telegram: el modelo decide si borrar un mensaje como spam con un umbral de 0,81, lo que produce una concordancia del 95,4% con Jev y una precision de 0,82, adecuada para eliminar solo spam de alta confianza.
- Eliminacion de campanas multiparte: al evaluar los mensajes recientes del autor, permite borrar en bloque un discurso de spam repartido en varios mensajes, evitando que fragmentos sueltos permanezcan visibles.
- Atencion a comunidades grandes con volumen alto: la latencia mediana de 38 ms en GPU de Apple y de unos 400 ms en pocos hilos de CPU permite procesar cada mensaje en tiempo real sin infraestructura dedicada.
- Filtrado previo en pipelines de moderacion: puede actuar como primera capa que descarta spam evidente antes de escalar a revision humana o a un modelo mayor, reduciendo coste y carga de moderadores.
- Deteccion de phishing y drenadores de carteras en comunidades cripto: su entrenamiento sobre enlaces de campana de mensajes eliminados le permite reconocer patrones de estafa financiera frecuentes en grupos de trading.
- Exencion de administradores y gestion de falsos positivos: el bot que lo integra exime a administradores y ofrece un canal de reporte de errores, un patron replicable para desplegar el modelo en produccion con supervision humana.
- Investigacion sobre destilacion de moderacion: sirve como referencia de como destilar un sistema propietario (Jev) en un modelo abierto de 322 millones de parametros con licencia Apache-2.0.

## Benchmarks y rendimiento

Concordancia con la decision de borrado de Jev sobre los 978 mensajes retenidos (99 eliminados por Jev):

| Umbral | Concordancia | Precision | Recall |
|---|---|---|---|
| 0,70 | 92,4% | 0,58 | 0,91 |
| 0,81 (umbral del bot) | 95,4% | 0,82 | 0,70 |
| 0,90 | 94,8% | 1,00 | 0,49 |

La "precision" se mide contra Jev, de modo que un falso positivo es un mensaje que Jev conservo. Latencia mediana: 38 ms en GPU de Apple y aproximadamente 400 ms en pocos hilos de CPU. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 321,9 millones de parametros en safetensors, los pesos ocupan aproximadamente 0,6-1,3 GB segun precision (fp16/bf16 o fp32), mas overhead de activaciones y del router.
- GPU recomendadas: no se especifican; por tamano, cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en aceleradores de Apple.
- Cabe en GPU consumer: si, dado el tamano del modelo (0,7 GB de repositorio).
- Opciones de despliegue: la libreria `laya` con `Router` y `snapshot_download` de huggingface_hub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 38 ms medianos en GPU de Apple y unos 400 ms en pocos hilos de CPU por inferencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-telegram-spam | 321,9 M | Clasificacion de spam en Telegram | no disponible | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual (base) | 321,9 M | Multilingue general | no disponible | no disponible | Hugging Face |
| Jev (TypeSafe) | no disponible | Moderacion propietaria | no disponible | propietaria | servicio |

## Limitaciones y advertencias

- Solo analiza texto, enlaces y metadatos; no inspecciona el contenido de medios ni los avatares.
- Aprende el juicio de Jev, incluidos sus errores, a partir de unos pocos dias de trafico en un conjunto limitado de grupos; pueden pasar estilos de spam nuevos.
- La evaluacion se hace contra Jev, no contra una verdad absoluta, por lo que la "precision" refleja concordancia con el sistema destilado.
- El umbral de 0,81 prioriza precision (0,82) sobre recall (0,70): deja pasar aproximadamente el 30% del spam que Jev eliminaria.
- Riesgo de alucinacion no aplica en sentido generativo al no producir texto, pero si existe riesgo de clasificacion erronea (falsos positivos y negativos).
- El conjunto de datos de entrenamiento no esta publicado, lo que limita la reproducibilidad y la auditoria de sesgos.
- Idiomas documentados: multilingue con enfasis en ingles y ruso; el rendimiento en otros idiomas no esta evaluado.
- Licencia Apache-2.0, compatible con uso comercial, heredada del modelo base; conviene verificar las condiciones del modelo base.
- Para produccion se recomienda eximir a administradores y ofrecer un canal de reporte de errores, como hace el bot de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/borodutchlabs/laya-telegram-spam
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Bot @jev_antispam_bot: https://t.me/jev_antispam_bot
- Codigo fuente del bot: https://github.com/backmeupplz/jev_antispam_bot
- TypeSafe / Jev: https://typesafe.ai
