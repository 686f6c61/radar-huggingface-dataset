# desert-ant-labs/moderator

## Resumen

Moderator es un modelo de clasificacion de imagenes desarrollado por Desert Ant Labs, disenado especificamente para la deteccion on-device de contenido NSFW (desnudos y actividad sexual). Su proposito es marcar imagenes antes de que se suban o se muestren en una aplicacion, devolviendo una puntuacion continua entre 0 y 1 junto con una decision booleana segun un umbral configurable (0.5 por defecto).

El modelo se distribuye como un unico fichero de pesos de 9,3 MB en formato Ant Kernels (int8), lo que permite ejecutarlo en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node sin enviar imagenes a un servidor. La model card indica que fue entrenado exclusivamente con datos con licencia y sinteticos, y que esta ajustado para no marcar fotos reales de banadores y lenceria mientras detecta desnudos y contenido sexual.

Su relevancia actual radica en que cubre moderacion de contenido de bajo coste y baja latencia en el propio dispositivo, con detalle por region anatomica (pezones, genitales, nalgas, desnudo, acto sexual) para politicas por region como "permitir topless". El repositorio registra 5.467 descargas y 11 likes, con ultima actualizacion el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes; pesos en formato Ant Kernels int8, convertible a Core ML en Swift) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; se reduce a 2^25 pixeles maximo al decodificar) |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | desert-ant-labs-source-available (source-available, no open source; enlace en https://license.desertant.com/) |
| Formato de pesos | Ant Kernels (`ant/moderator.antk`, 9,3 MB); el SDK de Swift construye el modelo Core ML a partir de este fichero |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone, capas, resolucion de entrada). Lo que si se especifica es el formato de despliegue: un unico fichero `ant/moderator.antk` de 9,3 MB en precision int8 que se ejecuta sobre Ant Kernels (runtime propio) en todas las plataformas, y que en Swift se convierte en un modelo Core ML. En el navegador los Ant Kernels corren sobre WebAssembly; en Node se distribuyen binarios nativos precompilados para linux-x64, linux-arm64 y darwin-arm64.

Sobre el entrenamiento, la unica informacion proporcionada es que el modelo se entreno "solo con datos con licencia y sinteticos". No se indican numero de tokens, composicion del dataset, ni si hubo tecnicas de RLHF/DPO. La inferencia aplica una estrategia de recorte multiple: el SDK puntua varios recortes por imagen (1 en modo `fast`, 4 en `balanced`, 4 mas sus espejos en `accurate`, que es la configuracion con la que se evalua el modelo) y toma el maximo como puntuacion final.

## Capacidades

- Clasificacion binaria de contenido NSFW en imagenes con puntuacion continua 0-1 y umbral configurable (0.5 por defecto).
- Deteccion por region: `nipples`, `genitals`, `buttocks`, `nude` y `sexAct`, con confianza independiente por region.
- Politicas configurables: `standard` y `allowTopless` (ignora el pecho desnudo aislado; sigue marcando genitales, nalgas, desnudo completo y actividad sexual).
- Control de calidad/velocidad de inferencia: modos `fast`, `balanced` y `accurate`, que determinan cuantos recortes se puntuan por imagen.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node; las imagenes no salen del dispositivo.
- Decodificacion respetando orientacion EXIF; se ignora el canal alfa (un pixel transparente cuenta segun el color almacenado debajo, consistente con Pillow).
- Reduccion automatica de imagenes de mas de 2^25 pixeles (33,5 millones, p. ej. 8192 x 4096) manteniendo la proporcion para acotar memoria.
- Cancelacion cooperativa: cancelar la tarea en Swift detiene el analisis y lanza `CancellationError`.
- No dispone de generacion de texto, tool calling, capacidades agenticas ni multilingues (es un clasificador de vision).

## Casos de uso

- Moderacion previa a la subida en redes sociales: el cliente analiza la imagen en el dispositivo antes de enviarla al servidor; si `result.isNSFW` es verdadero se bloquea o se desenfoca. El modelo es adecuado porque pesa 9,3 MB y evita reenviar imagenes potencialmente sensibles.
- Blurring de contenido en feeds y galerias: aplicar `blur()` automaticamente cuando la puntuacion supera el umbral, reduciendo coste de moderacion en servidor y latencia percibida.
- Politicas regionales o por contexto: usando `regions`, una aplicacion puede implementar `allowTopless` para playas frente a una politica estricta en redes generales, con la misma integracion.
- Moderacion de fotogramas de video: el modo `quality: fast` puntua un recorte central por fotograma, adecuado para muestreo de video en streaming o en clientes moviles con presupuesto de CPU.
- Aplicaciones de mensajeria y dating: comprobar imagenes enviadas en chats antes de mostrarlas al destinatario, con rasgos de privacidad por diseno (las imagenes no salen del dispositivo).
- Cumplimiento en tiendas y aplicaciones infantiles: filtrado on-device en galerias locales o en flujos de subida de un usuario menor de edad, con trazabilidad por region para auditorias.
- Server-side en Node o Linux/Windows: usar `@desert-ant-labs/moderator/native` con buffers RGB/RGBA procedentes de `sharp` para pipelines de moderacion de alto volumen sin GPU.
- Herramientas de curacion de datos de entrenamiento: filtrar imagenes NSFW en un corpus antes de anotar, aprovechando la API de recortes `accurate` para maximizar recall.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modo `accurate` (cuatro tiles multiescala y sus espejos) es la configuracion con la que se evalua el modelo, pero no se aportan metricas numericas de precision, recall ni AUC.

## Requisitos de hardware

- VRAM: no disponible como cifra publicada; el paquete de pesos ocupa 9,3 MB en int8 y el modelo se ejecuta en CPU, GPU integrada o NPU segun la plataforma.
- GPU dedicadas: no son necesarias. La model card no prescribe A100, H100 ni GPU de consumidor; el modelo esta disenado para ejecutarse en dispositivos cliente.
- GPU de consumidor: no aplica para inferencia en dispositivo; el SDK no documenta despliegue con CUDA ni requiere una GPU discreta.
- Moviles y dispositivos embebidos: disenado para iOS, Android, tvOS y visionOS; en iOS se ejecuta via Core ML.
- Despliegue: SDK propio de Desert Ant (`desert-ant-core` 7.1.1 o superior) con paquetes para Swift, Kotlin (BOM `ai.desertant:bom:7.1.1`) y JavaScript (`@desert-ant-labs/moderator` para navegador via WebAssembly, y `/native` para Node en linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Memoria: las imagenes de mas de 2^25 pixeles se reducen al decodificarse; en Android se recomienda decodificar con `inPremultiplied = false` para conservar el color bajo pixeles transparentes.
- Latencia y throughput: no disponible; depende del modo `quality` (1, 4 u 8 recortes evaluados por imagen) y del dispositivo.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables de Desert Ant Labs ni de otros autores con datos verificables para comparar parametros, contexto, rendimiento o licencia.

| Aspecto | Moderator (Desert Ant Labs) | Alternativas comparables |
|---|---|---|
| Tipo | Clasificador de imagenes NSFW on-device | no disponible |
| Tamano de pesos | 9,3 MB (int8) | no disponible |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node | no disponible |
| Licencia | source-available (`desert-ant-labs-source-available`) | no disponible |
| Benchmarks publicados | no disponibles | no disponible |

## Limitaciones y advertencias

- La licencia es source-available con condiciones; revise el texto en https://license.desertant.com/ antes de uso comercial, redistribucion o modificacion. No es una licencia open source estandar (ni MIT, ni Apache 2.0, ni BSD).
- Las puntuaciones por region no son probabilidades calibradas: la model card advierte expresamente que un 0,8 no significa un 80 % de probabilidad. Sirven para ordenar imagenes, no para estimar riesgo absoluto.
- La puntuacion final es el maximo entre los recortes evaluados y entre las regiones que la politica considera; con `allowTopless` se excluye `nipples`, lo que puede cambiar ordenaciones respecto a la politica estandar.
- No hay datos publicados de sesgos ni de rendimiento desagregado por demografia, tono de piel o edad; el modelo se entreno solo con datos con licencia y sinteticos, sin composicion declarada.
- No se documentan metricas de falsos positivos/negativos ni tasas de recall en el repositorio; el ajuste contra fotos reales de banadores y lenceria es una afirmacion cualitativa del autor.
- No soporta salida de texto, deteccion de otros tipos de contenido (violencia, menores, marcas) ni analisis de video nativo mas alla del muestreo de fotogramas con el SDK.
- La calidad de la moderacion depende del modo `quality`: `fast` usa un unico recorte central y sacrifica recall frente a `accurate`.
- El modelo esta marcado con `not-for-all-audiences`; el propio codigo puede ejecutarse sobre contenido sensible.
- La libreria asociada es `desert-ant`, no `transformers`; no hay integracion directa con pipelines estandar de Hugging Face.
- Requiere descarga de pesos la primera vez y cache local; no se documentan mecanismos de verificacion de integridad mas alla del propio SDK.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/moderator
- Pesos v1.3.0: https://huggingface.co/desert-ant-labs/moderator/tree/v1.3.0
- Demo: https://desertant.com/models/moderator/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del SDK y requisitos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Licencia: https://license.desertant.com/
- Paquete JavaScript: https://www.npmjs.com/package/@desert-ant-labs/moderator
