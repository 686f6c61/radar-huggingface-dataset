# ansango/firefox-translations

## Resumen

`ansango/firefox-translations` es un repositorio de artefactos de inferencia en el dispositivo que empaqueta los modelos de traduccion automatica de Firefox Translations (proyecto Bergamot de Mozilla), el motor de traduccion Bergamot y las builds de ONNX Runtime Web (WASM y WebGPU) que los ejecutan en el navegador o en un WebView. Junto a ellos incluye Harper 3.2.0, un corrector ortografico y gramatical del ingles compilado a WebAssembly.

El repositorio no contiene un modelo unico entrenado por el autor: es un espejo de terceros mantenido por `ansango` para que los paquetes de `@ansango/kit` descarguen bajo demanda los ficheros necesarios y funcionen sin conexion. La relevancia de este repositorio radica en que permite traduccion neuronal completamente local en el navegador, sin llamadas a servidores externos y sin dependencias de API.

El peso total del repositorio es de 3,2 GB, repartidos entre varios pares de idiomas, el motor Bergamot y los binarios de ONNX Runtime. No hay parametros de un modelo generativo: se trata de modelos de traduccion dedicados (seq2seq encoder-decoder) de tamano no especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de traduccion secuencia a secuencia (Bergamot / Firefox Translations), ejecutada con ONNX Runtime Web |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los modelos se distribuyen en el formato original del proyecto Mozilla) |
| Idiomas soportados | multiples pares de idiomas de Firefox Translations (listado exacto no disponible) |
| Licencia | per-folder: MPL-2.0 para `firefox-translations`; MIT para `onnx-runtime/1.31.1`; Apache-2.0 para `harper/3.2.0` |
| Formato de pesos | ficheros de modelo del proyecto Mozilla ejecutados via ONNX Runtime Web (WASM y WebGPU); Harper en WebAssembly |

## Arquitectura y entrenamiento

Los modelos de traduccion proceden de `mozilla/translations` y corresponden a la pila Bergamot de Firefox Translations. Son modelos de traduccion neuronal seq2seq que se ejecutan en el cliente mediante ONNX Runtime Web, con backends WASM y WebGPU para aprovechar el hardware del dispositivo. El repositorio incluye un fichero de modelo por par de idiomas, junto al motor Bergamot que orquesta la inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del autor: el README de la model card indica que cada fichero es una copia sin modificar de su origen, salvo `harper_glue.mjs`, que se extrae del paquete `harper.js` para exponer unicamente `initSync` y `Linter` sobre el binario WebAssembly, que si permanece sin cambios.

## Capacidades

- Traduccion automatica neuronal por pares de idiomas, ejecutada en el dispositivo (navegador o WebView), sin conexion.
- Ejecucion mediante ONNX Runtime Web con backends WASM y WebGPU.
- Correccion ortografica y gramatical en ingles gracias a Harper 3.2.0 (WebAssembly).
- Empaquetado pensado para descarga bajo demanda: los paquetes de `@ansango/kit` obtienen los ficheros y los conservan en el dispositivo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Traduccion de paginas web dentro de una extension o aplicacion web: el motor Bergamot con ONNX Runtime Web traduce contenido en el cliente, sin enviar el texto a terceros, lo que encaja con requisitos de privacidad.
- Aplicaciones PWA con funcionamiento sin conexion: los modelos se descargan una vez y se persisten en el dispositivo, permitiendo traducir sin red.
- Traduccion en WebViews de aplicaciones moviles o de escritorio: el paquete usa el WebView del sistema como entorno de ejecucion.
- Revision ortografica y gramatical en editores web: Harper en WebAssembly revisa texto en ingles localmente sin servidor.
- Uso en entornos con restricciones de datos (sanidad, legal, administracion): al no salir el texto del cliente, se evita el envio a APIs externas.
- Prototipado y evaluacion de traduccion local en el navegador: los artefactos permiten medir latencia y consumo con WASM frente a WebGPU en distintos dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en navegador, consume memoria del dispositivo y no requiere GPU dedicada para el backend WASM.
- GPU recomendadas: no se han publicado recomendaciones. El backend WebGPU puede aprovechar GPU integradas o dedicadas compatibles con la API WebGPU del navegador.
- Compatibilidad en GPU de consumo: no hay datos publicados; el uso de WASM permite ejecucion en CPU, y WebGPU depende del navegador y del dispositivo.
- Opciones de despliegue: ONNX Runtime Web (WASM y WebGPU) en navegador o WebView; Harper como modulo JavaScript + WebAssembly. No se documentan vLLM, llama.cpp, Ollama ni TGI, puesto que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | ansango/firefox-translations | Firefox Translations (mozilla/translations) | Otros motores de traduccion en navegador (p. ej. Transformers.js) |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | no disponible | no disponible | no disponible |
| Licencia | por carpeta (MPL-2.0 / MIT / Apache-2.0) | MPL-2.0 | MIT (biblioteca), licencia variable segun modelo |
| Disponibilidad | repo en Hugging Face | repositorio GitHub de Mozilla | npm / Hugging Face |

No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- El repositorio no contiene un modelo unico: son artefactos de terceros espejados, por lo que las condiciones de uso dependen de cada carpeta.
- La licencia es por carpeta (MPL-2.0 para los modelos de traduccion, MIT para ONNX Runtime, Apache-2.0 para Harper); es necesario revisar cada una antes de redistribuir.
- Los modelos de traduccion cubren pares de idiomas concretos de Firefox Translations; la lista exacta y los idiomas disponibles no se detallan en la informacion proporcionada.
- Harper solo revisa ingles; no ofrece correccion en castellano.
- Riesgo de alucinacion y errores de traduccion: no se documentan evaluaciones de calidad ni tasas de error.
- El backend WebGPU depende de la compatibilidad del navegador y del dispositivo; en entornos sin WebGPU se recurre a WASM, con rendimiento no documentado.
- El consumo de memoria y el tamano de descarga (3,2 GB en el total del repo) pueden ser elevados en moviles y dispositivos con almacenamiento limitado.
- No se documenta seguridad ni auditoria de los binarios WASM de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ansango/firefox-translations
- Licencia del repositorio de kits: https://huggingface.co/ansango/kit/blob/main/README.md
- Proyecto Bergamot / Firefox Translations (Mozilla): https://github.com/mozilla/translations
- ONNX Runtime (microsoft/onnxruntime): https://github.com/microsoft/onnxruntime
- Harper (Automattic/harper): https://github.com/Automattic/harper
- Paquetes `@ansango/kit`: https://github.com/ansango/kit
