# leolinflaship/websocket-proxy-ws-wss-notes-ru

## Resumen

Este repositorio de Hugging Face no contiene un modelo de inteligencia artificial, sino un documento tecnico en ruso sobre el comportamiento de distintos clientes WebSocket (`curl`, Python `websockets`, `websocket-client`, Node.js y Go con `gorilla/websocket`) al conectarse a traves de un proxy HTTP. El autor, `leolinflaship`, publica una comparativa empirica realizada el 15 de diciembre de 2026 sobre que variables de entorno (`http_proxy`, `https_proxy`, `ws_proxy`, `wss_proxy`, `no_proxy`) lee cada cliente para las esquemas `ws://` y `wss://`.

El contenido resulta relevante para desarrolladores que depuran fallos intermitentes de conexion WebSocket en entornos corporativos con proxies transparentes, donde los errores de tipo `EOF`, `SSLEOFError` o `ConnectionResetError` suelen atribuirse erroneamente al proxy cuando en realidad el cliente no ha llegado a usarlo. El documento incluye una tabla comparativa de resultados, tres casos problematicos documentados y recomendaciones practicas de configuracion.

No se trata de un modelo entrenado: no hay arquitectura de red neuronal, pesos, parametros ni capacidades de inferencia. La ficha se completа con los datos disponibles y marca como "no disponible" todo lo que no aplica o no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un documento tecnico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (`ru`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio de documentacion, sin pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni artefactos de inferencia. El contenido es un articulo tecnico en Markdown que documenta un banco de pruebas con un proxy forward en Python (`127.0.0.1:8899`) capaz de `CONNECT` y de peticiones en forma absoluta, un servidor de eco con `websockets` en `ws://` (puerto 9100) y `wss://` (puerto 9443, certificado autofirmado para `wsecho.internal`), y cinco clientes: curl 8.14.1, `websockets` 17.4, `websocket-client` 1.9.2, `WebSocket` nativo de Node.js 24.22 y Go 1.27 con `gorilla/websocket` v1.5.3.

La contribucion tecnica del documento es la tabla de comportamiento observado segun la variable de entorno presente, junto con tres hallazgos concretos: curl envia `ws://` en forma absoluta sin `CONNECT` salvo que se use `-p`; `websockets` de Python prioriza `https_proxy` incluso para `ws://`; y Node.js 24 ignora las variables de proxy salvo con `NODE_USE_ENV_PROXY=1`, momento en el que ademas usa `http_proxy` como respaldo para `wss://`.

## Capacidades

- Documentacion tecnica comparativa del comportamiento de cinco clientes WebSocket frente a proxies HTTP.
- Tabla de resultados cruzando cliente, esquema (`ws://` o `wss://`) y variable de entorno activa (`http_proxy` o `https_proxy`).
- Identificacion de tres comportamientos problematicos: envio sin `CONNECT` de curl, prioridad de `https_proxy` en `websockets` y necesidad de `NODE_USE_ENV_PROXY=1` en Node.js.
- Recomendaciones operativas: definir simultaneamente `http_proxy` y `https_proxy` (y sus variantes en mayuscula), usar `-p` con curl para `ws://`, y activar `NODE_USE_ENV_PROXY=1` en unit files o Dockerfiles.
- Confirmacion de que `no_proxy=.internal` se respeta en los cinco clientes probados.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al no ser un modelo.

## Casos de uso

- Depuracion de fallos de conexion WebSocket en redes corporativas: el documento permite descartar rapidamente si el cliente ha llegado al proxy revisando el log del proxy en busca de `CONNECT` o `GET ws://`, antes de investigar otras causas.
- Configuracion de entornos containerizados: la recomendacion de fijar `http_proxy` y `https_proxy` en Dockerfiles y unit files evita discrepancias entre clientes que conviven en la misma imagen.
- Integracion de Node.js 24 en pipelines: activar `NODE_USE_ENV_PROXY=1` de forma explicita garantiza que el `WebSocket` nativo respete el proxy, evitando errores vacios dificiles de diagnosticar.
- Estandarizacion de scripts con curl: el uso sistematico de `-p` para `ws://` elimina la dependencia de que el proxy sepa reenviar cabeceras `Upgrade` hop-by-hop.
- Formacion de equipos de plataforma: la tabla comparativa sirve como referencia interna para explicar por que dos clientes Python en el mismo proceso pueden comportarse de forma distinta ante el mismo entorno.
- Seleccion de cliente WebSocket: conocer que `websockets` acepta `ws_proxy`/`wss_proxy` y `websocket-client` no, permite elegir la libreria adecuada segun la politica de proxy de la organizacion.
- Diagnostico de errores `EOF`/`SSLEOFError` en redes con DNS fake-IP: el documento explica que estos sintomas aparecen cuando el cliente ignora el proxy y va directo, algo comun en sandboxes y redes con gateways transparentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La unica tabla de resultados es la comparativa de comportamiento de clientes WebSocket:

| Cliente | `ws://` solo `http_proxy` | `ws://` solo `https_proxy` | `wss://` solo `http_proxy` | `wss://` solo `https_proxy` |
|---|---|---|---|---|
| curl 8.14.1 | si, `GET ws://...` sin CONNECT | no (directo) | no | si, CONNECT |
| `websockets` 17.4 | si, CONNECT | si, CONNECT | no | si, CONNECT |
| `websocket-client` 1.9.2 | si, CONNECT | no | no | si, CONNECT |
| Node.js 24 `WebSocket` (`NODE_USE_ENV_PROXY=1`) | si, CONNECT | no | si, CONNECT | si, CONNECT |
| Go + `gorilla/websocket` | si, CONNECT | no | no | si, CONNECT |

## Requisitos de hardware

- No aplica: el repositorio no contiene un modelo que requiera GPU ni VRAM para inferencia.
- Para reproducir el banco de pruebas descrito basta una maquina Linux con Python (para el proxy y el servidor de eco), curl 8.14.1 compilado con soporte `ws`/`wss`, Node.js 24.22 y Go 1.27 con `gorilla/websocket` v1.5.3.
- No se requieren aceleradores ni cuantizacion.
- No se reportan latencias ni throughput, ya que las pruebas son funcionales (exito o fallo de la conexion), no de rendimiento.

## Comparativa con modelos similares

No disponible. Al no ser un modelo de IA, no existen alternativas de la misma categoria en el sentido de parametros, contexto o rendimiento. Como referencia documental, el articulo se compara implicitamente con la documentacion oficial de cada cliente (curl, `websockets`, `websocket-client`, Node.js y `gorilla/websocket`), pero no se aportan tablas comparativas con otras guias.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para generacion de texto, codigo, razonamiento ni ninguna tarea de inferencia.
- El contenido esta exclusivamente en ruso, lo que limita su difusion a equipos hispanohablantes sin traduccion previa.
- Las pruebas se realizaron el 15 de diciembre de 2026 sobre versiones concretas (curl 8.14.1, `websockets` 17.4, `websocket-client` 1.9.2, Node.js 24.22, Go 1.27); el comportamiento puede variar en versiones posteriores o anteriores.
- El banco de pruebas emplea un proxy propio y un DNS fake-IP en el rango 198.18.0.0/15, por lo que los sintomas observados pueden diferir en redes con resolucion DNS convencional.
- El documento incluye un enlace comercial a un servicio de proxy externo (`flaship.com`), lo que introduce un posible sesgo promocional en las recomendaciones finales.
- La licencia CC-BY-4.0 permite uso comercial y modificacion con atribucion, pero no exime de verificar el contenido antes de reutilizarlo en documentacion propia.
- No se han publicado pruebas con otros clientes (navegadores, Rust `tokio-tungstenite`, Java, etc.), por lo que las conclusiones no son extrapolables sin validacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leolinflaship/websocket-proxy-ws-wss-notes-ru
- Servicio de proxy mencionado en el documento: https://www.flaship.com
