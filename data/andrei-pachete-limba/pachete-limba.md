# Andrei-pachete-limba/pachete-limba

## Resumen

`Andrei-pachete-limba/pachete-limba` es un repositorio de paquetes de idioma para Firefox Translations, formado por copias sin modificar de modelos de traducción neuronal desarrollados por Mozilla y el proyecto Bergamot. Cubre las direcciones ro-en, en-ro, de-en y en-de, es decir, traducción entre rumano, alemán e inglés. El problema que resuelve es la traducción automática completamente en el dispositivo (on-device), sin enviar texto a servidores externos.

Los modelos están pensados para ejecutarse dentro del traductor Bergamot, integrado en Firefox Translations, lo que permite traducir páginas web en el navegador con recursos locales. No es un repositorio oficial de Mozilla: el autor lo publica tal cual, sin garantía, y con licencia MPL-2.0. El repositorio ocupa aproximadamente 0,1 GB y tiene 0 descargas y 1 like en el momento de la consulta.

La relevancia de este repositorio es acotada: sirve como copia de referencia de los modelos oficiales del registro de Mozilla, útil para quien necesite inspeccionar o desplegar los paquetes de idioma de Bergamot fuera del flujo habitual del navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de traduccion neuronal del proyecto Bergamot, disenados para ejecucion en navegador) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los modelos de Bergamot se distribuyen en formato cuantizado para ejecucion en navegador, pero no se especifica el esquema en la model card) |
| Idiomas soportados | ro, de, en (direcciones ro-en, en-ro, de-en, en-de) |
| Licencia | MPL-2.0 (Mozilla Public License 2.0) |
| Formato de pesos | No disponible en la model card (paquetes de idioma de Firefox Translations / Bergamot) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de parametros, el volumen de datos de entrenamiento ni el proceso de ajuste (RLHF, DPO, etc.). Lo unico que se indica es que se trata de modelos de traduccion neuronal creados por Mozilla y el proyecto Bergamot, ejecutables en el navegador mediante el traductor Bergamot.

El codigo fuente y el codigo de entrenamiento estan disponibles en el repositorio de Mozilla (`mozilla/translations`), y los ficheros originales se publican en el registro de modelos de Mozilla (`mozilla.github.io/translations/model-registry/`). Cualquier detalle arquitectonico o de entrenamiento debe consultarse en esas fuentes, no en esta model card.

## Capacidades

- Traduccion automatica entre rumano, aleman e ingles en las direcciones ro-en, en-ro, de-en y en-de.
- Ejecucion en el dispositivo dentro del navegador mediante el traductor Bergamot, sin necesidad de enviar el texto a un servidor.
- Integracion con Firefox Translations como paquetes de idioma.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento.
- Capacidades multilingues limitadas a los tres idiomas indicados (ro, de, en).

## Casos de uso

- Traduccion de paginas web en el navegador: los paquetes estan disenados para ejecutarse con Bergamot dentro de Firefox Translations, de modo que el usuario puede traducir contenido entre rumano, aleman e ingles localmente.
- Despliegue de traduccion on-device en entornos con privacidad estricta: al no requerir envio de texto a servidores, los paquetes son adecuados para escenarios donde el contenido no puede salir del dispositivo.
- Referencia y auditoria de modelos de Mozilla: al ser copias sin modificar de los ficheros oficiales, el repositorio permite inspeccionar los paquetes de idioma publicados por Mozilla.
- Integracion en pipelines de traduccion offline: pueden utilizarse como componentes de traduccion local en aplicaciones que ya empleen el runtime de Bergamot.
- Evaluacion comparativa de traduccion ro-en, en-ro, de-en y en-de: sirve como punto de partida para medir calidad de traduccion en esos pares de idiomas.
- Pruebas de despliegue de paquetes de idioma en entornos de desarrollo: util para validar el flujo de carga de paquetes de Firefox Translations antes de usar los ficheros del registro oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere paquetes de tamano reducido, pero no se especifica el consumo en memoria.
- GPU recomendadas: no disponible. Los modelos de Bergamot estan disenados para ejecucion en navegador, por lo que no se documenta un requisito de GPU dedicada.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: traductor Bergamot / Firefox Translations. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Andrei-pachete-limba/pachete-limba | ro, de, en (ro-en, en-ro, de-en, en-de) | No disponible | MPL-2.0 | Hugging Face (copia no oficial) | Copia sin modificar de modelos de Mozilla/Bergamot |
| Modelos oficiales de Mozilla Translations (model-registry) | Multiples pares | No disponible | MPL-2.0 (segun el proyecto) | Registro oficial de Mozilla | Fuente original de los paquetes |
| Otros modelos de traduccion neuronal de proposito general | Multiples | No disponible | Variable | Hugging Face u otros | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos de licencia, idiomas y disponibilidad.

## Limitaciones y advertencias

- El repositorio no es oficial de Mozilla; los ficheros se proporcionan tal cual y sin garantia.
- Solo cubre tres idiomas (rumano, aleman e ingles) y cuatro direcciones de traduccion.
- No se documentan parametros, contexto, arquitectura ni esquema de cuantizacion, lo que dificulta evaluar el rendimiento y los requisitos de recursos.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede verificar la calidad de traduccion.
- La licencia MPL-2.0 es permisiva para uso comercial, pero conviene revisar las obligaciones de la licencia (en particular, la publicacion de modificaciones sobre los ficheros cubiertos) antes de redistribuir versiones modificadas.
- Al ser una copia de terceros, la trazabilidad y las actualizaciones dependen del autor del repositorio y no de Mozilla.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; en traduccion automatica, los errores de fidelidad y las omisiones son un riesgo habitual.

## Enlaces

- Hugging Face: https://huggingface.co/Andrei-pachete-limba/pachete-limba
- Codigo fuente y entrenamiento (Mozilla): https://github.com/mozilla/translations
- Registro oficial de modelos de Mozilla: https://mozilla.github.io/translations/model-registry/
- Licencia MPL-2.0: https://www.mozilla.org/MPL/2.0/
