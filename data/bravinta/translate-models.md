# bravinta/translate-models

## Resumen

`bravinta/translate-models` es un repositorio de pesos de traduccion automatica neuronal publicados por el usuario bravinta, que empaqueta sin modificaciones los modelos del proyecto Firefox Translations de Mozilla. No se trata de un modelo entrenado por el autor, sino de una copia de artefactos ya existentes orientada a alimentar la web y la extension Bravinta Translate. El repositorio combina modelos de traduccion de la familia Bergamot (Marian/NMT) con los ficheros de datos de Tesseract `tessdata_fast 4.1.0` para reconocimiento optico de caracteres.

La relevancia de este repositorio es practica: agrupa en un unico paquete de 2,5 GB los modelos de traduccion de Mozilla con licencia MPL 2.0 y los datos OCR con licencia Apache 2.0, lo que facilita el despliegue de un traductor local en navegador o en servidor sin depender de servicios en la nube. El pipeline declarado en Hugging Face es `translation`, pero el repositorio incluye tambien recursos OCR, por lo que su uso real abarca ambas tareas.

La informacion publicada es escasa: no se detalla la lista exacta de pares de idiomas incluidos, ni el numero de parametros de cada modelo, ni la longitud de contexto de entrenamiento. Cualquier evaluacion tecnica fina requiere inspeccionar los ficheros del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de traduccion (familia Bergamot / Marian), mas datos OCR de Tesseract |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los modelos de Bergamot se distribuyen en formato binario/entrenado para inferencia local; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (el repositorio importa los modelos de Firefox Translations; la lista concreta de pares de idiomas no se especifica) |
| Licencia | MPL 2.0; `tessdata/` bajo Apache 2.0 |
| Formato de pesos | Binarios de Bergamot / Marian y ficheros de datos de Tesseract (`tessdata_fast 4.1.0`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Los modelos incluidos proceden del proyecto Firefox Translations de Mozilla, basado en la tecnologia Bergamot: traduccion automatica neuronal de origen Marian implementada para ejecutarse en el navegador mediante WebAssembly y WebGPU. Los pesos corresponden a modelos ya entrenados por Mozilla y sus colaboradores; este repositorio no aporta entrenamiento nuevo. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de alineamiento como RLHF o DPO.

El componente OCR proviene de `tessdata_fast`, los modelos rapidos de Tesseract 4.1.0 bajo licencia Apache 2.0. Se incluyen como complemento para extraer texto de imagenes o documentos antes de traducirlo, lo que encaja con el caso de uso de una extension de traduccion de paginas.

## Capacidades

- Traduccion automatica neuronal entre los pares de idiomas cuyos modelos esten incluidos en el repositorio (lista exacta no disponible).
- Ejecucion local en navegador mediante el runtime de Bergamot (WebAssembly y WebGPU).
- Integracion con la web y la extension Bravinta Translate como backend de traduccion.
- Reconocimiento optico de caracteres (OCR) en multiples idiomas mediante los datos de Tesseract `tessdata_fast`.
- Flujo combinado OCR y traduccion para traducir texto contenido en imagenes.
- No se documenta soporte de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades multimodales mas alla del OCR.

## Casos de uso

- Traduccion de paginas web en el cliente: los modelos de Bergamot estan disenados para ejecutarse en el navegador, de modo que la traduccion se realiza en el dispositivo sin enviar el contenido a un servidor, lo que reduce la exposicion de datos.
- Extension de navegador como Bravinta Translate: el repositorio actua como fuente de pesos para la extension, permitiendo despliegue autocontenido con los ficheros ya preparados.
- Traduccion de documentos escaneados: combinando primero `tessdata_fast` para extraer el texto de una imagen y despues los modelos de traduccion, se obtiene un pipeline OCR-traduccion completo.
- Procesamiento por lotes en servidor offline: al no requerir conexion a servicios externos, los modelos pueden ejecutarse en entornos sin acceso a Internet o con requisitos de privacidad estrictos.
- Traduccion de subtitulos y transcripciones: para textos cortos y frecuentes, los modelos ligeros de Bergamot ofrecen baja latencia en CPU, adecuados para flujos near real-time.
- Anonimizacion previa al envio a terceros: traducir localmente contenido sensible y exportar la version traducida sin recurrir a APIs comerciales.
- Aplicaciones educativas de autoalojamiento: una institucion puede servir traduccion y OCR desde su propia infraestructura sin coste por token ni dependencia de proveedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma detallada. El repositorio completo ocupa 2,5 GB, repartidos entre modelos de traduccion y datos OCR; cada par de idiomas se carga bajo demanda, no todos a la vez.
- GPU recomendadas: no disponibles metricas oficiales; los modelos de Bergamot estan pensados para ejecutarse en CPU y en navegador con WebAssembly/WebGPU. Para un uso acelerado se recomienda cualquier GPU con soporte WebGPU o CUDA, sin cifras oficiales de rendimiento.
- ¿Cabe en GPU de consumo?: si, el objetivo de diseno de Firefox Translations es la ejecucion local en equipos de consumo, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: runtime de Bergamot en el navegador (WebAssembly, WebGPU), Tesseract para los datos OCR y servidores locales que expongan la traduccion como API. No se documenta compatibilidad con vLLM, llama.cpp ni Ollama, que no estan orientados a los formatos de Bergamot/Marian.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Ejecucion local en navegador | Disponibilidad |
|---|---|---|---|---|
| bravinta/translate-models (plan) | Copia de Firefox Translations + tessdata | MPL 2.0 / Apache 2.0 | Si (Bergamot/WebAssembly) | Hugging Face, 0 descargas |
| Mozilla Firefox Translations (original) | Modelos NMT de Bergamot | MPL 2.0 | Si | Repositorio oficial de Mozilla |
| Tesseract tessdata_fast 4.1.0 | Datos OCR | Apache 2.0 | Si | Repositorio oficial de Tesseract |
| Modelos NMT tipo Marian/NLLB 200 | Traduccion neuronal multilingue | MIT / CC-BY-NC en algunos casos | Parcialmente | Hugging Face |

Los modelos de NLLB u otros NMT grandes no son comparables en requisitos, pues estan orientados a servidor y no a ejecucion en navegador. La comparativa directa mas fiel es con el propio proyecto Firefox Translations en Mozilla, del que este repositorio es una copia.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es una copia sin cambios; las mejoras o correcciones deben venir del proyecto original de Mozilla.
- La lista exacta de pares de idiomas incluidos no esta documentada, por lo que hay que inspeccionar los ficheros del repositorio para conocer la cobertura real.
- No hay datos publicados sobre calidad (BLEU, chrF u otras metricas), sesgos ni tasas de alucinacion para los pares concretos.
- Los modelos de Bergamot estan optimizados para ejecucion en navegador y pueden presentar mayor tasa de errores que modelos NMT multilingues de mayor tamano en textos complejos o dominios especializados.
- Licencia MPL 2.0 para los modelos de traduccion: permite uso comercial, pero exige cumplir obligaciones de distribucion del codigo fuente modificado. `tessdata/` queda bajo Apache 2.0.
- El OCR depende de la calidad de la imagen y de la disponibilidad de idiomas en `tessdata_fast`; tessdata_fast prioriza velocidad sobre precision frente a `tessdata_best`.
- Al tratarse de una copia sin versionado explicito de fuente, no se garantiza la trazabilidad con una version concreta de Firefox Translations.
- El repositorio muestra 0 descargas y 0 likes, y fue creado recientemente, por lo que no hay comunidad que reporte problemas de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bravinta/translate-models
- Proyecto Firefox Translations (Mozilla): https://github.com/mozilla/translations
- Tesseract tessdata_fast 4.1.0: https://github.com/tesseract-ocr/tessdata_fast
