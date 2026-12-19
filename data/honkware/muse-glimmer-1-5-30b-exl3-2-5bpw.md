# Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-2.5bpw es una cuantizacion en formato EXL3 realizada por Honkware sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de un modelo denso de 30.000 millones de parametros con arquitectura de 52 capas, especializado en tareas de vision-lenguaje (pipeline image-text-to-text), es decir, acepta imagenes y texto como entrada y genera texto como salida.

La cuantizacion reduce el peso del modelo a 2,5 bits por peso (bpw), lo que comprime el checkpoint completo hasta aproximadamente 10,9 GB. Esta reduccion es relevante porque permite ejecutar un modelo de 30B en GPU de consumo con VRAM limitada, algo inviable con los pesos en precision completa o incluso en cuantizaciones de 4 bits estandar.

El modelo esta pensado para inferencia local mediante el ecosistema ExLlamaV3 (biblioteca exllamav3), con soporte en TabbyAPI y text-generation-webui. La licencia declarada es Apache 2.0, heredada del modelo base, y la cuantizacion no anade restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (esta repo); versiones hermanas planificadas a 3,0, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3); tamano aproximado 10,9 GB |
| Codebook | mul1 |
| Bits de cabeza (head bits) | 6 |
| Torre de vision | 6 bits |
| Filas de calibracion | 128 |
| Columnas de calibracion | 2048 |
| Datos de calibracion | Mezcla incluida en exllamav3 (c4, code, multilingual, technical, tiny, wiki) |
| Modo paralelo | Habilitado |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 52 capas con 30.000 millones de parametros, orientado a tareas multimodales de imagen y texto. La cuantizacion EXL3 preserva la arquitectura original y solo comprime los pesos: la torre de vision se mantiene a 6 bits, las cabezas de atencion a 6 bits y el resto de pesos a una media de 2,5 bpw mediante un codebook de tipo mul1.

El proceso de cuantizacion emplea 128 filas y 2048 columnas de calibracion extraidas de una mezcla de datasets (C4, codigo, multilingue, tecnico, tiny y wiki) proporcionada por exllamav3, con modo paralelo activado. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas especificas mas alla de la propia cuantizacion.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen + texto), segun el pipeline image-text-to-text declarado.
- Procesamiento de imagenes mediante torre de vision cuantizada a 6 bits.
- Capacidades de razonamiento y generacion de texto propias del modelo base (no detalladas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con 10,9 GB de pesos, el modelo puede cargarse en tarjetas con 12-16 GB de VRAM (por ejemplo, RTX 3060 12GB, RTX 4070 Ti, RTX 4080), habilitando un modelo de 30B multimodal en equipos de escritorio.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, lo que permite sustituir llamadas a APIs en la nube por inferencia local en aplicaciones existentes sin reescribir el codigo cliente.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite describir capturas, diagramas o paginas escaneadas junto con instrucciones textuales, util en flujos de extraccion de informacion.
- Chat local con interfaz web: usando text-generation-webui con el loader ExLlamaV3 se puede desplegar una interfaz conversacional para experimentacion y prototipado.
- Integracion en pipelines Python: la API directa de ExLlamaV3 permite embeber el modelo en scripts de procesamiento por lotes de imagenes y texto sin levantar un servidor.
- Evaluacion comparativa de cuantizaciones: al existir versiones hermanas planificadas de 3,0 a 6,0 bpw, este repo sirve para medir el compromiso calidad-velocidad del extremo mas agresivo (2,5 bpw) frente a cuantizaciones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-12 GB solo para pesos; el consumo total dependera de la longitud de contexto y del cache KV, no disponible en la informacion.
- GPU recomendadas: no especificadas por el autor; por tamano de pesos, encajan GPUs con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) y GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM para contextos cortos.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-2.5bpw (este) | 30B denso | No disponible | EXL3 2,5 bpw (~10,9 GB) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | Pesos originales | Apache 2.0 | Hugging Face (meta-models) |
| Versiones hermanas EXL3 (3,0-6,0 bpw) | 30B denso | No disponible | EXL3 (~13-24 GB) | Apache 2.0 | En cola segun la model card |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw es agresiva; es esperable cierta degradacion de calidad frente al modelo base, aunque no se han publicado metricas que la cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo general de los modelos de lenguaje y debe considerarse en produccion.
- Sesgos conocidos: no disponibles; deben consultarse en la documentacion de seguridad del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 segun la model card; el uso y la licencia siguen al modelo base y la cuantizacion no anade restricciones, pero conviene verificar los terminos del repositorio upstream.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama u otros motores.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de su calidad ni de su estabilidad en produccion.
- La model card indica `inference: false` en los metadatos, lo que puede afectar a la integracion automatica con algunas herramientas de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3 de Honkware: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantizacion): https://github.com/Honkware/blockquant
