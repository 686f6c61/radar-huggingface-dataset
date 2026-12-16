# leolinflaship/disable-env-proxy-per-request-ms

## Resumen

Este repositorio de Hugging Face, identificado como `leolinflaship/disable-env-proxy-per-request-ms`, no contiene un modelo de inteligencia artificial. Se trata de un documento tecnico en malayo (codigo de idioma `ms`) publicado por el usuario Leo Lin, que se presenta como gerente de producto en FlashIP, con fecha de diciembre de 2026. El contenido es una nota de laboratorio sobre como desactivar el proxy definido en la variable de entorno `http_proxy` para una unica peticion HTTP, sin afectar al resto del proceso.

La nota compara el comportamiento de cinco herramientas ampliamente utilizadas en entornos de desarrollo y CI/CD: la libreria `requests` de Python, `urllib`, el paquete `net/http` de Go, Node.js 24 y `curl`. El autor documenta con ejemplos de codigo y resultados de pruebas reales que muchas de las tecnicas "obvias" para evitar el proxy no funcionan como se espera, y presenta una tabla resumen con los metodos correctos y los que resultan enganosos.

El repositorio no incluye pesos, arquitectura de red neuronal, tokenizador ni pipeline de inferencia. Su relevancia es exclusivamente documental: sirve como referencia practica para desarrolladores que necesitan controlar el enrutamiento de peticiones HTTP en entornos con proxy preconfigurado, un problema comun en contenedores Docker y servidores de integracion continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (documento tecnico, no es un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No aplica. El artefacto no es un modelo entrenado, sino una nota tecnica en formato Markdown publicada en un repositorio de Hugging Face. No hay arquitectura de red neuronal, datos de entrenamiento, proceso de RLHF ni innovaciones de inferencia asociadas.

El contenido del documento describe un banco de pruebas con tres servidores HTTP locales en Python que responden con identificadores (`VIA-PROXY-A`, `VIA-PROXY-B` y `DIRECT`) para verificar por que ruta se enruta cada peticion. Las versiones de software utilizadas en las pruebas son: curl 8.14.1, Python 3.13 con requests 2.34.2 y urllib3 2.8.0, Go 1.27.3 y Node.js 24.22.3.

## Capacidades

- Documentacion comparativa del comportamiento de proxy en `requests`, `urllib`, Go `net/http`, Node.js 24 y `curl`.
- Identificacion de comportamientos contraintuitivos: `proxies={}` en `requests` no desactiva el proxy, mientras que `ProxyHandler({})` en `urllib` si lo hace.
- Explicacion de la precedencia entre `Session.proxies` y las variables de entorno en `requests`, donde el entorno gana.
- Documentacion del uso de `trust_env = False` en `requests` y de sus efectos secundarios (desactiva `.netrc` y `REQUESTS_CA_BUNDLE`).
- Guia para Go: clonar `DefaultTransport` y asignar `Proxy = nil` para conservar timeouts y HTTP/2.
- Notas sobre Node.js 24: necesidad de `NODE_USE_ENV_PROXY=1` para que lea el proxy, y comportamiento de `fetch` con tuneles `CONNECT`.
- Advertencia sobre el uso de comillas en `NO_PROXY='*'` en shell para evitar la expansion de globs.
- Tabla resumen con el metodo correcto y el metodo enganoso para cada herramienta.
- No soporta generacion de texto, codigo, razonamiento, vision, tool calling ni capacidades de agente, al no ser un modelo.

## Casos de uso

- Depuracion de enrutamiento en contenedores Docker: el documento permite identificar por que una peticion concreta sale por el proxy cuando deberia ir directa, usando el banco de pruebas con servidores locales que devuelven identificadores de ruta.
- Configuracion de clientes HTTP en pipelines de CI/CD: sirve como referencia para elegir el metodo correcto segun la herramienta (`proxies={'http': None}` en `requests`, `ProxyHandler({})` en `urllib`, `Clone()` con `Proxy = nil` en Go) y evitar que las peticiones internas salgan por el proxy corporativo.
- Desarrollo de scripts en Python con `requests`: la nota advierte de que `Session.proxies` pierde frente a las variables de entorno, lo que ayuda a evitar fugas de trafico en entornos con `http_proxy` predefinido.
- Implementacion de clientes en Go: documenta que `&http.Client{}` con `Transport` vacio sigue usando `DefaultTransport` y lee el entorno, por lo que recomienda clonar y anular `Proxy` para conservar timeouts y HTTP/2.
- Trabajo con Node.js 24: aclara que sin `NODE_USE_ENV_PROXY=1` Node ignora `http_proxy`, y que `fetch` puede intentar tuneles `CONNECT` incluso para URLs `http://`, lo que exige un `dispatcher` de undici para controlar el proxy.
- Uso de `curl` en scripts de shell: la nota previene sobre la expansion de `*` sin comillas en `NO_PROXY` y sobre el efecto de `--noproxy ''` que puede reactivar el proxy definido en el entorno.
- Formacion y documentacion interna: el material puede servir como referencia para equipos que mantienen utilidades de red y necesitan un comportamiento consistente entre lenguajes y herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el artefacto es un documento de texto sin pesos ni requisitos de inferencia.
- No requiere GPU, VRAM ni aceleradores.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- No hay latencia ni throughput estimados, al no existir ejecucion de modelo.
- El unico requisito practico para reproducir las pruebas descritas es disponer de Python 3.13 con requests 2.34.2, Go 1.27.3, Node.js 24.22.3 y curl 8.14.1, ademas de tres servidores HTTP locales.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA y no existen modelos comparables en la misma categoria. Como referencia documental, podria compararse con notas tecnicas sobre configuracion de proxy en entornos CI, pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni respuestas; cualquier uso como modelo fallara.
- El contenido esta redactado en malayo, lo que limita su accesibilidad para lectores que no dominen ese idioma.
- Las pruebas se realizaron con versiones concretas de software (curl 8.14.1, Python 3.13, requests 2.34.2, Go 1.27.3, Node.js 24.22.3); el comportamiento puede variar en otras versiones.
- El documento describe un banco de pruebas con direcciones IP locales concretas (`127.0.0.1:18471`, `127.0.0.1:18473`, `172.30.0.2:18472`), por lo que los ejemplos requieren adaptacion al entorno del lector.
- La licencia CC BY 4.0 permite uso comercial y modificacion con atribucion, pero no ofrece garantias ni soporte.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No hay pipeline asociado ni metadatos de inferencia, por lo que no puede integrarse en flujos automatizados de Hugging Face.
- La fecha de creacion indicada (diciembre de 2026) es posterior a la fecha habitual de consulta, lo que puede indicar un artefacto de prueba o un error en los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leolinflaship/disable-env-proxy-per-request-ms
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion disponible.
