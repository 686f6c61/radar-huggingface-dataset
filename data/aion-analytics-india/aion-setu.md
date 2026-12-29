# aion-analytics-india/aion-setu

## Resumen

AION Setu no es un modelo de lenguaje ni un sistema de IA con pesos publicados: es una aplicacion de escritorio y movil de confirmacion de ordenes para clientes del broker indio Dhan, desarrollada por AION Analytics. Su repositorio en Hugging Face (aion-analytics-india/aion-setu) contiene unicamente una guia de usuario publica en Markdown, sin codigo, sin pesos y con un tamano de 0,0 GB. La model card describe el flujo funcional de la aplicacion: recepcion de una senal de un proveedor externo, aplicacion de limites de riesgo locales, confirmacion manual del usuario y envio de la orden a Dhan.

La relevancia de este repositorio no reside en capacidades de inferencia, sino en documentar un producto fintech regulado en India cuyo diseno prioriza la intervencion humana: ninguna orden se envia sin pulsar "Place order" y, si el usuario no actua en 60 segundos, no se transmite nada. La aplicacion aplica comprobaciones contra los registros publicos de SEBI de analistas de investigacion y asesores de inversion antes de aceptar una senal, y exige un plan de pago unico de 499 rupias al mes mas GST (588,82 rupias en total).

El repositorio utiliza las etiquetas documentation, dhan, order-management, fintech, india y license:other. La licencia declarada es aion-proprietary. No se publica informacion sobre arquitectura de modelo, parametros, contexto, cuantizacion, benchmarks ni requisitos de GPU porque no existe ningun componente de ese tipo en el contenido disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: no es un modelo de lenguaje, sino una aplicacion de software de confirmacion de ordenes |
| Parametros totales | No disponible (repositorio de 0,0 GB con documentacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | aion-proprietary (campo license:other, license_name: aion-proprietary) |
| Formato de pesos | No aplica: el repositorio no contiene pesos; solo README y archivos de documentacion |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado al repositorio. La "arquitectura" funcional descrita es un pipeline de cuatro pasos: llegada de una senal del proveedor elegido por el usuario, aplicacion de reglas de riesgo locales (importe maximo por operacion, numero maximo de operaciones diarias, segmentos permitidos y topes opcionales de ganancia y perdida diaria), confirmacion manual en pantalla y registro local de la senal, la decision y la respuesta de Dhan.

La conectividad con Dhan se realiza mediante "Log in with Dhan" en la pagina del propio broker, sin que AION vea contrasena, PIN ni OTP. Tras la confirmacion, un servidor de conexion de AION retransmite la orden a Dhan desde una direccion registrada, de modo que el usuario no necesita IP estatica. El token de sesion diario y las respuestas de Dhan se cifran en ese servidor, mientras que la senal, el nombre del proveedor y los limites permanecen en el dispositivo del usuario. No hay informacion disponible sobre datos de entrenamiento, RLHF, DPO ni innovaciones algoritsmicas.

## Capacidades

- Confirmacion manual de ordenes: toda orden queda en pantalla hasta que el usuario pulsa "Place order" o "Decline".
- Caducidad automatica: si el usuario no actua en 60 segundos, no se envia nada al broker.
- Aplicacion de limites de riesgo locales: importe por operacion, numero de operaciones por dia, segmentos permitidos y topes diarios opcionales de ganancia y perdida.
- Verificacion regulatoria: rechazo de senales cuyo proveedor no figure en los registros publicos de SEBI de analistas de investigacion y asesores de inversion, mostrando el motivo.
- Registro auditable en el dispositivo: conserva senal, decision y respuesta de Dhan, incluidas las ordenes rechazadas.
- Integracion con Dhan sin API key propia ni cuenta de API separada, con retransmision desde un servidor registrado.
- Soporte en macOS con Apple silicon (M1 o posterior) y Android.
- Guias en video en ingles, hindi, guyarati, tamil y telugu.
- No crea ni recomienda senales, no asesora, no garantiza ejecuciones ni protege de perdidas.

## Casos de uso

- Supervision de senales de trading con aprobacion humana: un usuario de Dhan recibe senales de un proveedor externo y cada una queda pendiente en pantalla hasta su confirmacion explicita, lo que evita ordenes automatizadas no deseadas.
- Control de riesgo operativo diario: el uso de topes de importe por operacion, numero de operaciones y limites de ganancia y perdida bloquea automaticamente nuevas ordenes una vez alcanzado el umbral, reduciendo el sobreapalancamiento.
- Cumplimiento regulatorio en India: el rechazo de proveedores ausentes en los registros de SEBI ayuda al usuario a filtrar senales de origen no registrado antes de cualquier envio al broker.
- Auditoria de decisiones de trading: el registro local de senales, decisiones y respuestas de Dhan, incluidas las declinaciones que el broker no puede mostrar, sirve para revisar el comportamiento operativo propio.
- Conciliacion de ordenes rechazadas: al conservar el motivo del rechazo (por ejemplo, "You declined this order. Nothing was sent to Dhan."), el usuario puede distinguir entre rechazos locales y rechazos del broker.
- Integracion con Dhan sin infraestructura de red: usuarios residenciales sin IP estatica pueden operar porque AION retransmite las ordenes desde una direccion registrada.
- Distribucion y soporte de un producto vertical fintech: la guia publica en Hugging Face sirve como canal de documentacion y onboarding para clientes con version en macOS y Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El contenido no corresponde a un modelo de lenguaje, por lo que metricas como MMLU, HumanEval o GSM8K no son aplicables.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de modelo.
- Plataformas cliente: Mac con Apple silicon (M1 o posterior) y Android.
- Windows: la aplicacion esta en actualizacion y no se puede descargar en el momento de la publicacion.
- Otros brokers: los clientes de brokers distintos de Dhan no pueden usar Setu todavia.
- Servidor de conexion: gestionado por AION, no requiere infraestructura del usuario.
- Despliegue: instalacion desde la pagina oficial de AION Setu; se recomienda verificar el SHA-256 del archivo descargado con `shasum -a 256` en macOS.
- Latencia y throughput: no disponibles. La unica referencia temporal es la ventana de caducidad de 60 segundos para la confirmacion manual.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo y no se han identificado alternativas comparables en la informacion proporcionada. Los resultados de busqueda web sobre "AION" corresponden a videojuegos de Gameforge y NCSoft, sin relacion con AION Setu ni con AION Analytics India.

## Limitaciones y advertencias

- El repositorio de Hugging Face contiene unicamente documentacion: no es un modelo y no puede descargarse ni ejecutarse como tal.
- AION Setu es una aplicacion de pago: 499 rupias al mes mas GST (588,82 rupias en total), y no cubre las comisiones del proveedor de senales ni las tarifas de Dhan.
- La licencia es propietaria (aion-proprietary); no se concede permiso de uso comercial, redistribucion ni modificacion del contenido conforme a la informacion disponible.
- La aplicacion no crea ni recomienda operaciones, no valora a los proveedores de senales y no promete beneficios, ejecuciones ni proteccion frente a perdidas.
- No puede anular las comprobaciones de Dhan ni las restricciones de la cuenta del usuario, y no garantiza que una orden de salida se dispare o se ejecute.
- La verificacion contra los registros de SEBI solo indica que el proveedor figura en ellos, no que sus senales sean adecuadas para el usuario.
- El servidor de conexion de AION recibe la orden confirmada, el token de Dhan del dia y las respuestas del broker; aunque se cifran, existe una dependencia de un tercero en la ruta de ejecucion.
- AION Analytics no esta registrada ante SEBI como analista de investigacion segun la informacion disponible.
- Compatibilidad limitada: solo clientes de Dhan, solo macOS con Apple silicon y Android, y la aplicacion de Windows no esta disponible.
- Existe una solicitud provisional de patente presentada; los detalles publicados figuran en la pagina de AION Setu.
- El precio indicado esta verificado el 29 de diciembre de 2026; si la pagina oficial muestra otro, prevalece la pagina.
- Riesgo de suplantacion: nunca deben compartirse la contrasena, PIN, OTP de Dhan ni la clave de Setu.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aion-analytics-india/aion-setu
- Pagina del producto AION Setu: https://aionanalytics.in/models/setu
- Pagina de descarga: https://aionanalytics.in/models/setu?src=huggingface-setu-guide#download
- Politica de reembolso: https://aionanalytics.in/legal/refund-policy
- Nota de lanzamiento: LAUNCH_NOTE.md (en el repositorio)
- Video en ingles: https://www.youtube.com/watch?v=ib19-nEqkzc
- Video en hindi: https://www.youtube.com/watch?v=gcoBBm0ALFE
- Video en guyarati: https://www.youtube.com/watch?v=JKkNtcM2lLA
- Video en telugu: https://www.youtube.com/watch?v=_mhgones1sc
- Video en tamil: https://www.youtube.com/watch?v=7O43P7tTEKs
- Contacto de soporte: support@aionanalytics.in
