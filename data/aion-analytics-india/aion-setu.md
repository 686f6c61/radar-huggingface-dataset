# aion-analytics-india/aion-setu

## Resumen

AION Setu es un repositorio de Hugging Face de AION Analytics que, pese a la nomenclatura propia de un modelo, no publica pesos ni una arquitectura de red neuronal: contiene la guia de usuario de una aplicacion de confirmacion de ordenes para clientes del broker indio Dhan. El repositorio tiene un tamano de 0.0 GB y declara explicitamente en su model card que no incluye codigo de programa ni artefactos descargables; la aplicacion solo se distribuye desde la web del fabricante.

La herramienta resuelve un problema de flujo operativo en fintech: una senal de trading recibida de un proveedor externo no se convierte automaticamente en una orden, sino que queda en espera en la pantalla del usuario, que dispone de 60 segundos para pulsar "Place order" o "Decline". Antes de mostrar la orden se aplican limites locales de riesgo (importe por operacion, numero de operaciones diarias, interruptores de beneficio y perdida diarios y segmentos de mercado permitidos) y, en cuentas Dhan, se comprueba que el proveedor figure en los registros publicos de SEBI de analistas de investigacion y asesores de inversion.

Su relevancia actual es limitada desde el punto de vista de IA open source: no hay parametros, contexto, cuantizaciones ni benchmarks que evaluar. El interes, si lo hay, es de catalogacion: muestra un caso de uso de Hugging Face como canal de documentacion y distribucion comercial de un producto propietario de pago (Rs 499 al mes mas GST) dirigido a usuarios finales, no a desarrolladores que integren un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio contiene documentacion de una aplicacion, no un modelo de IA |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card); la documentacion y los videos de soporte existen tambien en hindi, guyaratí, telugu y tamil |
| Licencia | aion-proprietary (etiqueta `license: other`, con nombre y enlace a `LICENSE`) |
| Formato de pesos | No disponible; el repositorio no contiene pesos ni codigo |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El contenido del repositorio es una guia de usuario en Markdown con capturas de pantalla (valores emborronados) que documentan el flujo de la aplicacion: llegada de la senal, comprobacion contra los limites configurados por el usuario, decision manual y registro persistente en el dispositivo de la senal, la decision y la respuesta de Dhan, incluidas las ordenes rechazadas.

Tampoco se documentan datos de entrenamiento, proceso de RLHF/DPO ni innovaciones tecnicas de inferencia. Los unicos elementos tecnicos descritos pertenecen a la aplicacion cliente: autenticacion mediante el flujo "Log in with Dhan" sin exponer contrasena, PIN ni OTP; un servidor de conexion de AION que retransmite la orden desde una direccion IP registrada para cumplir la exigencia de Dhan de aceptar ordenes API solo desde direcciones registradas; cifrado del token de sesion diario y de las respuestas del broker; y verificacion de integridad de la descarga mediante SHA-256.

## Capacidades

- Confirmacion manual de ordenes: la orden queda en pantalla hasta que el usuario pulsa "Place order" o "Decline"; si no actua en 60 segundos no se envia nada.
- Aplicacion de limites locales de riesgo configurables: importe por operacion, numero de operaciones diarias, segmentos de mercado permitidos e interruptores opcionales de beneficio y perdida diarios.
- Comprobacion del proveedor de senales contra los registros publicos de SEBI de analistas de investigacion y asesores de inversion para cuentas Dhan, mostrando el motivo cuando se rechaza una senal.
- Registro local y persistente de senales, decisiones y respuestas de Dhan, incluidas las ordenes declinadas.
- Integracion con Dhan sin necesidad de clave API ni cuenta API propia, y sin IP estatica, gracias al servidor de retransmision de AION.
- Ejecucion en cliente nativo para macOS con Apple silicon (M1 o posterior), Windows de 64 bits y Android.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, capacidades de agente ni modo de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Confirmacion manual de senales de trading en cuentas Dhan: el usuario recibe la senal de su proveedor, Setu la valida contra sus limites y la muestra para aprobacion explicita, lo que evita ejecuciones automaticas no supervisadas.
- Control de riesgo por operacion y por dia: un operador minorista fija un importe maximo por operacion y un numero maximo de operaciones diarias; las senales que exceden esos limites se rechazan y el motivo queda registrado.
- Frenado por resultado diario: al alcanzar el umbral configurado de beneficio o perdida realizada, Setu deja de colocar ordenes durante el resto de la jornada, lo que acota la exposicion intradia.
- Verificacion de proveedores de senales: antes de operar, Setu comprueba que el proveedor aparezca en los registros publicos de SEBI, lo que ayuda a descartar fuentes no registradas.
- Auditoria y trazabilidad de decisiones: el registro local de senales, decisiones y respuestas de Dhan, incluidas las ordenes rechazadas, sirve para revisar a posteriori por que no se ejecuto una operacion, algo que el broker no puede mostrar porque la orden nunca le llego.
- Cumplimiento de la exigencia de IP registrada de Dhan sin contratar una IP estatica: el servidor de retransmision de AION envia la orden confirmada desde su direccion registrada, manteniendo en el dispositivo la senal, el nombre del proveedor y los limites.
- Despliegue en puesto de trabajo o movil: la aplicacion cubre macOS con Apple silicon, Windows de 64 bits y Android, lo que permite operar desde el portatil o el telefono del usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay modelo que inferir, el repositorio no contiene pesos.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica; la aplicacion cliente requiere Mac con Apple silicon (M1 o posterior), PC Windows de 64 bits o telefono Android.
- Opciones de despliegue: aplicacion de escritorio y movil descargada exclusivamente desde la pagina de AION Setu; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Red y conectividad: requiere una cuenta Dhan y conectividad con el servidor de conexion de AION para retransmitir las ordenes confirmadas a Dhan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de IA y no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria. Las coincidencias de busqueda para "AION" corresponden a videojuegos de Gameforge y NC y a un vehiculo de GAC, sin relacion con este repositorio.

## Limitaciones y advertencias

- No es un modelo: el repositorio solo contiene documentacion; no hay pesos, codigo ni artefactos ejecutables, y la aplicacion se distribuye unicamente desde la web de AION Analytics.
- Licencia propietaria (`aion-proprietary`): no se concede uso comercial ni redistribucion; cualquier uso queda sujeto al fichero `LICENSE` del repositorio.
- Ambito restringido a clientes de Dhan: los clientes de otros brokers no pueden usar Setu todavia.
- Requiere una clave AION Setu de pago: un plan de Rs 499 al mes mas GST (Rs 588.82 en total), que no cubre la cuota del proveedor de senales ni la corretaje y cargos de Dhan.
- La aplicacion no crea ni recomienda operaciones, no valora la calidad de un proveedor, no promete beneficios ni ejecucion y no puede anular las comprobaciones de Dhan ni las restricciones de la cuenta.
- Estar en un registro de SEBI no implica que una senal sea adecuada para el usuario.
- No garantiza que una orden de salida se dispare ni se ejecute: la aceptacion por parte de Dhan y la ejecucion en el mercado son eventos distintos.
- Privacidad: el servidor de conexion de AION recibe la orden confirmada, el token de sesion diario de Dhan y las respuestas del broker; el token y las respuestas se cifran, pero no debe asumirse que la orden confirmada sea anonima para el servidor.
- Seguridad del usuario: nunca deben enviarse la contrasena, el PIN, el OTP de Dhan ni la clave de Setu por correo, issues u otros canales.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, sin senales de adopcion ni de mantenimiento comunitario.
- Existe una solicitud de patente provisional presentada, segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aion-analytics-india/aion-setu
- Pagina y descarga de AION Setu: https://aionanalytics.in/models/setu
- Politica de reembolso: https://aionanalytics.in/legal/refund-policy
- Nota de lanzamiento: LAUNCH_NOTE.md (en el propio repositorio)
- Soporte: support@aionanalytics.in
- Video de uso con Dhan (ingles): https://www.youtube.com/watch?v=ib19-nEqkzc
- Video de uso con Dhan (hindi): https://www.youtube.com/watch?v=gcoBBm0ALFE
- Video de uso con Dhan (guyaratí): https://www.youtube.com/watch?v=JKkNtcM2lLA
- Video de uso con Dhan (telugu): https://www.youtube.com/watch?v=_mhgones1sc
- Video de uso con Dhan (tamil): https://www.youtube.com/watch?v=7O43P7tTEKs
