# Huiginn/smart-gardener-template

## Resumen

El repositorio `Huiginn/smart-gardener-template` no contiene un modelo de lenguaje, sino un conjunto de cuatro scripts auxiliares publicados bajo licencia MIT para la plantilla "Smart Gardener Grok Bot". Los ficheros (`result_writer.py`, `hub_email_parse.py`, `ha_summary_email.yaml` e `id_runner.py`) implementan tareas de parseo de correo, escritura de informes de lectura, un ejemplo de automatizacion de Home Assistant y un esqueleto de identificacion de plantas basado en ONNX. El autor declarado es Tôn Thất Bảo Toàn y el repositorio se publico el 30 de noviembre de 2026.

El objetivo del paquete es servir de referencia segura para integrar un bot de jardineria con registros de plantas y sensores: los scripts no accionan dispositivos fisicos ni realizan llamadas de red, y aplican una politica de "solo informe" hasta que el propietario calibre y autorice explicitamente cada zona. Es relevante como ejemplo de diseno defensivo (denegacion por defecto, peticiones empujadas tratadas como no confiables, bloqueo de acciones con sensores obsoletos) mas que como artefacto de IA.

No se trata, por tanto, de un modelo entrenado con pesos publicados: no hay parametros, tokenizador ni arquitectura transformer en el repositorio. Cualquier evaluacion como modelo de IA debe remitirse a la plantilla completa del bot, que segun la model card no se distribuye aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de scripts, no de modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan pesos ONNX locales para `id_runner.py`, sin especificar cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (los scripts son `.py` y `.yaml`; `id_runner.py` espera un fichero `local.onnx` que el usuario debe descargar por su cuenta) |

## Arquitectura y entrenamiento

No aplica. El repositorio contiene cuatro ficheros de codigo, no un modelo entrenado. `result_writer.py` es un escritor de ficheros Markdown con una compuerta de seguridad que lee ajustes de registro de planta (JSON) y un resumen de lecturas (JSON) y emite un veredicto sobre si una accion estaria permitida. `hub_email_parse.py` convierte un cuerpo de correo con formato `SG-SUMMARY v1` en el JSON de lecturas, redactando URLs a `[link removed]` y tratando claves desconocidas y comandos en texto libre como peticiones no confiables. `ha_summary_email.yaml` es un ejemplo de automatizacion de Home Assistant sin tokens que solo envia un resumen de formato fijo en dos comprobaciones diarias. `id_runner.py` es un esqueleto opcional de identificacion de plantas que imprime etiquetas top-k como candidatas, no como nombre definitivo.

No hay datos de entrenamiento, RLHF, DPO ni innovaciones de atencion. La unica "innovacion" es de diseno de seguridad: los limites minimo y maximo de las lecturas se toman del registro de planta (`--log`), no del correo; las peticiones empujadas nunca se consideran aprobacion; y los sensores de soporte vital (filtro, bomba de aire, bomba de circulacion) nunca se apagan.

## Capacidades

- Parseo de correos con formato `SG-SUMMARY v1` a JSON de lecturas, con redaccion de URLs.
- Escritura de un fichero Markdown de resultado con veredicto de permitido/no permitido.
- Soporte de propuestas (`--proposal`) construidas a partir del registro de planta, no copiadas de ficheros empujados.
- Ejemplo de automatizacion de Home Assistant que envia un resumen de formato fijo dos veces al dia.
- Esqueleto de identificacion de plantas sobre pesos ONNX locales, con salida top-k de etiquetas candidatas.
- Politica de denegacion por defecto: dispositivos desconocidos denegados, sensores obsoletos o perdidos bloquean acciones.
- Sin llamadas de red y sin accionamiento de dispositivos en ninguno de los scripts.

## Casos de uso

- Auditoria de seguridad de un bot de jardineria: usar `result_writer.py` como referencia para implementar una compuerta que solo emita informes y nunca accione bombas o dosificadores hasta que el propietario autorice cada zona.
- Integracion con correo domestico: `hub_email_parse.py` permite convertir resumenes enviados por el hub en JSON estructurado, redactando enlaces y marcando comandos en texto libre como no confiables.
- Notificaciones periodicas en Home Assistant: el YAML de ejemplo sirve como plantilla para enviar un resumen fijo a las dos comprobaciones diarias sin exponer comandos de actuador.
- Prototipado de identificacion de plantas: `id_runner.py` ofrece un esqueleto para conectar pesos ONNX propios y obtener etiquetas candidatas top-k sobre una foto.
- Validacion de pipeline de lecturas: encadenar `hub_email_parse.py` y `result_writer.py` (`... && ...`) para verificar que un resumen de sensores produce un informe coherente antes de desplegar logica propia.
- Formacion y revision de codigo: los cuatro ficheros sirven como ejemplo docente de diseno defensivo (report-only, denegacion por defecto, limites tomados del registro y no de la entrada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para los scripts: son ficheros Python y YAML sin requisitos de GPU.
- `id_runner.py` requiere que el usuario haya descargado previamente los pesos ONNX (`local.onnx`); el repositorio no incluye pesos ni especifica requisitos de VRAM.
- El YAML de Home Assistant se ejecuta en la instancia de Home Assistant del propietario, con un objetivo de notificacion y entidades de sensor configurados manualmente.
- Opciones de despliegue: ejecucion local con `python3` para los scripts; importacion del YAML en Home Assistant para la automatizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni pesos entrenados; no debe evaluarse como tal.
- La model card exige fijar el tag `v1.0.0` y verificar los digests SHA-256 de cada fichero antes de usarlo; no se debe ejecutar una copia sin fijar o modificada.
- `result_writer.py` solo indica si una accion estaria permitida; nunca acciona un dispositivo.
- `--proposal` debe construirse a partir del registro de planta y nunca copiarse de un fichero empujado; `--now` es solo para pruebas.
- En `hub_email_parse.py`, un codigo de salida distinto de cero significa que todas las lecturas son desconocidas.
- `id_runner.py` no descarga pesos y, tal como se distribuye, no imprime puntuaciones; una vez conectado imprime etiquetas top-k como candidatas, no un nombre.
- El YAML de Home Assistant es un ejemplo, no una instalacion por defecto; el propietario debe pegar su propio objetivo de notificacion y los IDs de entidad de sensor, y usar un bloque literal `message: |`.
- El paquete no sondea la LAN domestica ni incluye pasos de cableado de red electrica.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; conviene conservar el aviso de copyright.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Huiginn/smart-gardener-template
- Base URL de descarga fijada a `v1.0.0`: https://huggingface.co/Huiginn/smart-gardener-template/resolve/v1.0.0/
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
