# boxock/app-translate-bergamot-models

## Resumen

`boxock/app-translate-bergamot-models` es un espejo (mirror) del repositorio `truonglx558597/app-translate-bergamot-models`, que a su vez recopila modelos de traduccion automatica neuronal (NMT) del proyecto Firefox Translations de Mozilla, basados en la arquitectura Marian y empaquetados para el motor `bergamot-translator` (version mayor <= 2). El repositorio lo mantiene el usuario boxock como copia de respaldo ante una posible desaparicion del original; la autoria y la licencia corresponden a sus creadores originales (Mozilla y colaboradores).

El paquete contiene 116 pares de idiomas con direccionalidad fija (cada par es un modelo independiente, en su mayoria con el ingles como pivot: `xx-en` y `en-xx`). Los ficheros individuales pesan entre 14,3 MB y 52,2 MB, lo que corresponde a modelos compactos de tipo transformer encoder-decoder cuantizados para ejecucion en el navegador. El repositorio completo ocupa 3,7 GB e incluye un `manifest.json` con checksums SHA-256 de cada fichero.

Su relevancia radica en que permite traduccion neuronal totalmente offline y en cliente, sin dependencia de APIs externas, algo especialmente util para extensiones de navegador, aplicaciones de escritorio y entornos con requisitos de privacidad. La licencia MPL-2.0 facilita la integracion en productos, siempre que se respeten las obligaciones de copyleft a nivel de fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (familia bergamot / Firefox Translations) |
| Parametros totales | no disponible (no se indica el numero de parametros; el tamano por modelo es de 14,3 MB a 52,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en el formato empaquetado de bergamot, con pesos internos cuantizados; no se detalla el esquema) |
| Idiomas soportados | 116 pares de idiomas, direccionalidad fija; incluye, entre otros, es-en (2.0), en-es (2.1), en-fr, fr-en, en-de, de-en, en-ja, ja-en, en-zh-Hans, zh-Hans-en, en-ar, ar-en, en-ru, ru-en y varios idiomas indoeuropeos y no indoeuropeos |
| Licencia | MPL-2.0 |
| Formato de pesos | formato de modelos de bergamot (no safetensors ni GGUF; ficheros por par de idiomas junto a `manifest.json` con SHA-256) |

## Arquitectura y entrenamiento

El repositorio no es un modelo unico sino una coleccion de 116 modelos de traduccion independientes, cada uno para un par y direccion concretos. Estan construidos sobre la arquitectura Marian, un transformer encoder-decoder con mecanismos de atencion estandar, y adaptados para el motor `bergamot-translator` utilizado en Firefox Translations. El empaquetado y la cuantizacion estan orientados a inferencia en CPU y en el navegador, con ficheros de decenas de megabytes por modelo.

La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas mas alla de la propia arquitectura Marian y la compatibilidad con bergamot. Tampoco se detalla la metodologia de cuantizacion ni la version de arquitectura exacta de cada par; solo se indica la version del paquete por par (por ejemplo, 2.0, 2.1, 2.2, 1.0) y el tamano del fichero.

## Capacidades

- Traduccion automatica neuronal offline entre 116 pares de idiomas con direccionalidad fija (cada modelo traduce en un solo sentido).
- Ejecucion local sin llamadas a servicios externos, orientada a privacidad y a entornos sin red.
- Compatibilidad con `bergamot-translator` (version mayor <= 2), el motor usado por Firefox Translations.
- Integracion en extensiones de navegador, aplicaciones de escritorio y pipelines de traduccion en cliente.
- Pares con el ingles como idioma pivot en la mayoria de combinaciones, ademas de pares directos cuando existen.
- Verificacion de integridad mediante `manifest.json` con checksums SHA-256 de cada fichero.
- No hay soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido; es un modelo puramente de traduccion.

## Casos de uso

- Traduccion en cliente dentro de una extension de navegador: se usa el modelo del par correspondiente con `bergamot-translator` para traducir paginas o texto seleccionado sin enviar contenido a servidores, gracias a que cada paquete pesa entre 14 y 52 MB.
- Aplicaciones de escritorio con requisito de privacidad: un editor o gestor documental puede incorporar los pares necesarios y traducir localmente contenido sensible sin salida a internet.
- Entornos air-gapped o con conectividad intermitente: al no requerir API externa, los modelos permiten traduccion en redes aisladas o en dispositivos sin conexion.
- Traduccion por lotes de documentos cortos: modelos pequenos y rapidos en CPU permiten procesar grandes volumenes de parrafos o cadenas de interfaz con baja latencia.
- Localizacion de interfaces y cadenas de aplicacion: los pares `en-es`, `en-fr`, `en-de`, etc., permiten traducir recursos de forma automatizada dentro de pipelines de CI/CD, con validacion de integridad mediante `manifest.json`.
- Traduccion de comunicaciones de soporte y formularios: para organizaciones que necesitan traducir mensajes entrantes de usuarios en varios idiomas y responder en el idioma del usuario, combine los pares `xx-en` y `en-yy`.
- Base para investigacion en NMT de bajo coste: el repositorio sirve como punto de partida reproducible (checksums incluidos) para evaluar modelos de traduccion compactos sin depender de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto, ya que los modelos estan disenados para ejecucion en CPU y en navegador; el uso de memoria por modelo es del orden de decenas de megabytes (ficheros de 14,3 MB a 52,2 MB).
- GPU: no se especifican GPU recomendadas; el proyecto esta orientado a inferencia en CPU. Para lotes grandes en servidor podrian usarse GPUs consumer, pero no hay datos de rendimiento publicados.
- GPU consumer: los modelos caben en cualquier GPU consumer e incluso se ejecutan sin GPU, al estar pensados para navegador.
- Despliegue: `bergamot-translator` (version mayor <= 2) es el motor de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato de empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano por par | Licencia | Disponibilidad |
|---|---|---|---|---|
| boxock/app-translate-bergamot-models (este repo) | NMT Marian para bergamot, offline | 14,3-52,2 MB | MPL-2.0 | Espejo en Hugging Face, 116 pares, 3,7 GB totales |
| truonglx558597/app-translate-bergamot-models | Copia original del mismo contenido | Similar | MPL-2.0 segun el espejo | Repositorio de origen referenciado en la model card |
| Firefox Translations (mozilla/translations) | Proyecto original de Mozilla | No disponible en la informacion | MPL-2.0 | Repositorio GitHub citado como origen |
| Modelos NMT grandes tipo NLLB o Marian de gran tamano | Traduccion multilingue de mayor tamano | No disponible en la informacion | No disponible | No disponible en la informacion |

No se dispone de datos de rendimiento de estos modelos comparados para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un espejo no oficial: su permanencia depende de boxock y el original puede desaparecer o cambiar; conviene verificar los checksums del `manifest.json`.
- Cada modelo traduce solo en una direccion y un par; no hay traduccion multilingue zero-shot ni cambio dinamico de idioma.
- La model card no indica idiomas soportados en el campo de metadatos de Hugging Face, aunque la lista de pares si aparece en el README.
- No hay informacion sobre sesgos, dominio de entrenamiento ni calidad por par; algunos pares tienen versiones 1.0 o 1.0a1 y tamanos menores (hasta 14,3 MB en `nn-en`), lo que sugiere menor cobertura o calidad.
- El riesgo de alucinacion no esta evaluado; al ser traduccion, los riesgos tipicos son errores de fidelidad y omisiones, no generacion libre.
- La licencia MPL-2.0 exige mantener el aviso de licencia y publicar modificaciones de los ficheros cubiertos; revisar obligaciones antes de uso comercial.
- No se especifican requisitos de contexto maximo; textos muy largos pueden requerir segmentacion previa.
- No hay soporte de terminos especializados ni glosarios configurados segun la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boxock/app-translate-bergamot-models
- Repositorio original referenciado: https://huggingface.co/truonglx558597/app-translate-bergamot-models
- Proyecto Firefox Translations de Mozilla: https://github.com/mozilla/translations
- Sitio de Boxock: https://boxock.com
