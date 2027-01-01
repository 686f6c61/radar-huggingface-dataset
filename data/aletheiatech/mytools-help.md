# AletheiaTech/mytools.help

## Resumen

`AletheiaTech/mytools.help` no es un modelo entrenado, sino un espejo de distribucion (mirror) de pesos de sintesis de voz (text-to-speech) en formato ONNX, publicados para que el sitio mytools.help y su subdominio text-to-speech.mytools.help puedan servir voces directamente en el navegador. El repositorio empaqueta bajo un unico espacio seis familias de modelos upstream distintos: Kitten TTS 2 (mini, nano y pico), Supertone Supertonic 3, Kokoro-82M-v1.0-ONNX y el catalogo de voces de Piper (`rhasspy/piper-voices`).

El autor declara explicitamente que los ficheros son identicos byte a byte a sus revisiones fijadas aguas arriba —con comprobacion de checksums SHA-256 en descarga y subida— y que no se ha entrenado, ajustado, recuantizado ni convertido nada. Por tanto, el valor del repositorio no esta en una innovacion tecnica propia, sino en la agregacion curada de un conjunto heterogeneo de voces ONNX con su mapa de licencias por fichero.

Es relevante ahora porque el tag `other` y la licencia `mixed-per-model-licenses` reflejan una realidad cada vez mas comun en el ecosistema: conjuntos de pesos con licencias dispares (Apache-2.0, CC0, CC-BY, CC-BY-SA, dominio publico y OpenRAIL-M) que exigen gestionar atribucion y obligaciones de comparticion por componente. El repo ocupa 3,1 GB y acumula 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos ONNX de TTS de varias familias; Kitten TTS, Supertonic, Kokoro y Piper) |
| Parametros totales | no disponible (el unico dato explicito es Kokoro-82M, ~82 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el tag indica `base_model:quantized` sobre Kitten TTS 2 mini) |
| Idiomas soportados | no disponibles en metadatos; el catalogo Piper cubre al menos ar, cs, da, de, en, es, fi, fr, hu, it, ja, nl, no, pl, pt y ru |
| Licencia | other / mixed-per-model-licenses (por fichero: Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0, OpenRAIL-M y dominio publico) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio es un espejo, no un trabajo de entrenamiento: no hay datos de entrenamiento, RLHF ni DPO documentados. Cada subconjunto conserva la arquitectura de su upstream, que la model card no detalla. Las referencias disponibles son genericas: Kitten TTS 2 (mini, nano, pico), Supertone Supertonic 3, Kokoro-82M-v1.0-ONNX y las voces Piper; el pipeline declarado es `text-to-speech` y el formato de los ficheros es ONNX, orientado a inferencia en navegador mediante runtimes web.

La trazabilidad es la unica "innovacion" declarada: cada voz queda fijada a un commit concreto del repositorio upstream y verificada por SHA-256. Las revisiones ancladas incluyen Kitten TTS 2 mini en `8e89ae2a718ee4bb893c67d67657e520e6112faf`, nano en `0843ae614780b04e4260c91b601e374c4b81250d`, pico en `a5632deac7d92f6178db814d933eba746a97f2dc`, Kokoro-82M-v1.0-ONNX en `1939ad2a8e416c0acfeecc08a694d14ef25f2231` y todas las voces Piper en `6992629d6fdfcf57cbf19cae34e747a532a390f6`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de pesos ONNX listos para ejecucion en la web.
- Cobertura multilingue amplia a traves del catalogo Piper: aleman, arabe, checo, danes, espanol (variantes `es_ES` y `es_MX`), finlandes, frances, hungaro, ingles britanico y estadounidense, italiano, japones, neerlandes, noruego, polaco, portugues de Brasil, rumano, ruso, sueco y chino.
- Multiples motores de sintesis en un mismo repo: Kitten TTS 2 en tres tamanos (mini, nano, pico), Supertonic 3, Kokoro-82M ONNX y Piper.
- Multiples voces y calidades por idioma en Piper (etiquetas `low`, `medium`, `high`).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni entrada multimodal.

## Casos de uso

- **Sintesis de voz en el navegador sin backend**: los pesos ONNX pueden cargarse en clientes web con un runtime de inferencia ONNX y generar audio localmente, evitando enviar texto a un servicio externo de TTS; es el uso declarado por mytools.help.
- **Lectura de articulos en la herramienta publica**: el sitio text-to-speech.mytools.help puede ofrecer voces espanolas (`es_ES-davefx-medium`, `es_MX-claude-high`) para leer contenido introducido por el usuario, con coste de servidor nulo al ejecutarse el modelo en el cliente.
- **Prototipado de aplicaciones accesibles**: desarrolladores que necesitan una voz de calidad razonable sin infraestructura pueden integrar los ficheros ONNX de Piper o Kitten TTS en prototipos de lectores de pantalla o asistentes locales.
- **Generacion de audio para contenidos en varios idiomas**: al disponer de voces en mas de veinte idiomas, el catalogo sirve para pruebas de localizacion de aplicaciones o demos multilingues con voces CC0, que no exigen atribucion.
- **Integracion en pipelines de datos sin GPU**: al tratarse de pesos ONNX de tamanos reducidos salvo Kokoro (82M), pueden ejecutarse en CPU mediante runtime ONNX y generar audiolibros o podcasts sinteticos en lotes.
- **Punto unico de descarga reproducible**: para equipos que necesitan fijar versiones y verificar integridad, el espejo ofrece las revisiones exactas de cada voz con sus checksums, util para builds reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable para la mayoria de las voces Piper y Kitten TTS 2 mini/nano/pico, segun el formato ONNX; no se publican cifras de latencia ni de memoria.
- Kokoro-82M (~82 millones de parametros) es el componente de mayor tamano nominal; el repo completo ocupa 3,1 GB en disco.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: ejecucion en navegador o en servidor via runtime ONNX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (fuera de su ambito por ser TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparativas directas con otros modelos de TTS.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones; no debe atribuirse a AletheiaTech la autoria de los modelos.
- Licencias heterogeneas por fichero: Apache-2.0 para las voces `en_US-sam-medium`, `es_MX-claude-high`, Kitten TTS 2 y Kokoro; CC-BY-4.0 para varias voces Piper; CC-BY-SA-4.0 para `en_GB-northern_english_male-medium` y `fr_FR-upmc-medium`; CC0-1.0 para un bloque amplio; OpenRAIL-M para Supertonic; y dominio publico para varias voces en ingles.
- Las voces CC-BY-4.0 y CC-BY-SA-4.0 exigen atribucion al dataset de entrenamiento indicado en el model card upstream; la clausula share-alike aplica si se adaptan los pesos.
- Supertonic 3 esta bajo licencia OpenRAIL-M, con restricciones de uso en el Apendice A que deben propagarse a cualquier usuario aguas abajo junto con los pesos.
- El tag `other` de la ficha de Hugging Face puede confundir sobre la licencia efectiva: el mapeo por fichero esta en el fichero `LICENSE` del repo.
- La model card no documenta idiomas, arquitectura ni parametros por voz; cualquier evaluacion tecnica requiere consultar los repositorios upstream.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que sugiere un uso limitado o reciente.

## Enlaces

- Hugging Face: https://huggingface.co/AletheiaTech/mytools.help
- Sitio de la herramienta: https://mytools.help
- Demostracion de TTS: https://text-to-speech.mytools.help
- Upstreams citados: https://huggingface.co/KittenML/kitten-tts-2-mini, https://huggingface.co/KittenML/kitten-tts-2-nano, https://huggingface.co/KittenML/kitten-tts-2-pico, https://huggingface.co/Supertone/supertonic-3, https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX, https://huggingface.co/rhasspy/piper-voices
