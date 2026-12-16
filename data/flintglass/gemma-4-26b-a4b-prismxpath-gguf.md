# flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismXPath-GGUF` es una coleccion de cuantizaciones en formato GGUF para `llama.cpp` y Ollama del modelo `flintglass/Gemma-4-26B-A4B-PrismXPath`, un ajuste fino de la familia Gemma-4 orientado especificamente a la generacion de expresiones XPath sobre documentos HTML y XML. El autor, `flintglass`, ha publicado una unica cuantizacion Q4_K_M (15,64 GB) acompanada de un corpus de evaluacion propio, `flintglass/PrismXPath-Hard-Corpus`.

El modelo parte de una arquitectura Gemma-4 de tipo Mixture-of-Experts con 26B de parametros totales y 4B activos (segun la nomenclatura A4B del identificador), lo que permite ejecutar inferencia con un coste computacional cercano al de un modelo de 4B pese a almacenar 25,23 mil millones de parametros en pesos. Su proposito es resolver un problema muy concreto: extraer datos estructurados de paginas web generando selectores XPath validos y precisos, una tarea donde los modelos generalistas suelen fallar por sintaxis incorrecta o por selectores demasiado fragiles.

La relevancia practica reside en el nicho: es un modelo especializado en scraping estructurado con licencia Apache-2.0, distribuido en GGUF listo para desplegar en local con Ollama o `llama.cpp`, y con metricas publicadas sobre un corpus de evaluacion especifico (63,60 % All-3-DOM Pass@1 y 99,60 % de XPath valido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts basada en Gemma-4 (transformer) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (denominacion A4B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 16,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma-4 en configuracion Mixture-of-Experts, con 25,23 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, segun la nomenclatura `26B-A4B`. Este diseno reduce el coste de inferencia respecto a un modelo denso del mismo tamano manteniendo la capacidad de representacion. El contexto maximo, la composicion exacta de expertos y el numero de capas no estan disponibles en la informacion proporcionada.

El ajuste fino se realizo sobre el modelo base `flintglass/Gemma-4-26B-A4B-PrismXPath`, entrenado a su vez con el corpus `flintglass/PrismXPath-Hard-Corpus`, un dataset orientado a tareas de generacion de XPath sobre documentos HTML y XML. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card reporta una mejora de +11,40 puntos en All-3-DOM Pass@1 respecto al modelo base, lo que sugiere un ajuste fino sustancial en el dominio objetivo.

## Capacidades

- Generacion de expresiones XPath validas sobre HTML y XML, con una tasa de validez sintactica reportada del 99,60 %.
- Extraccion de datos estructurados de paginas web (scraping) con selectores orientados a tres modelos de DOM simultaneos (metrica All-3-DOM).
- Generacion de texto conversacional en ingles (tag `conversational`).
- Integracion con herramientas de inferencia local: `llama.cpp`, Ollama y servidores compatibles con la API de endpoints.
- Capacidad de seguir instrucciones especificas de dominio para producir selectores robustos frente a variaciones del DOM.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Scraping web a escala: el modelo genera selectores XPath para extraer campos concretos (precios, titulos, fechas) de paginas HTML, y su entrenamiento especifico en el dominio reduce la tasa de selectores invalidos frente a modelos generalistas.
- Mantenimiento de scrapers existentes: dado un DOM y un selector roto, el modelo puede proponer un XPath alternativo valido, util en pipelines que monitorizan cambios de estructura en sitios objetivo.
- Extraccion de datos de documentos XML tecnicos: facturas electronicas, feeds RSS o respuestas SOAP donde se requiere un XPath preciso sobre una jerarquia conocida.
- Generacion de reglas para motores de extraccion: el modelo produce selectores que se pueden inyectar en frameworks como Scrapy, Playwright o librerias de parseo, actuando como generador de configuracion.
- Automatizacion de pruebas sobre DOM: generar XPath para localizadores de tests end-to-end (Selenium, Cypress) a partir de fragmentos HTML.
- Procesamiento local de datos sensibles: al ejecutarse en GGUF con `llama.cpp` u Ollama, permite extraer informacion de paginas internas sin enviar el contenido a APIs externas, relevante en entornos con requisitos de privacidad.
- Asistencia a analistas de datos: convertir consultas en lenguaje natural ("el precio del tercer producto de la lista") en un XPath ejecutable sobre el documento cargado.

## Benchmarks y rendimiento

| Metrica | Resultado | Comparacion |
|---|---|---|
| All-3-DOM Pass@1 | 63,60 % | +11,40 pts vs modelo base |
| Valid XPath | 99,60 % | no disponible frente a base |
| Corpus de evaluacion | `flintglass/PrismXPath-Hard-Corpus` | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son las del corpus especifico de XPath.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con la cuantizacion Q4_K_M (15,64 GB de pesos) mas overhead de contexto y cache KV.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para ejecucion comoda con contexto amplio; RTX 3090 (24 GB) tambien es viable.
- GPU de consumo: cabe en GPUs de 24 GB (RTX 4090, RTX 3090). En GPUs de 16 GB puede requerir descarga parcial de capas a CPU o reduccion de contexto.
- Opciones de despliegue: `llama.cpp`, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF:Q4_K_M`), y servidores compatibles con la API de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con ~4B activos, se espera un throughput superior al de un modelo denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismXPath-GGUF | 25,2B totales / ~4B activos | no disponible | XPath / scraping | Apache-2.0 | GGUF en HF |
| Gemma-4-26B-A4B (base) | 25,2B totales / ~4B activos | no disponible | Generalista | Apache-2.0 (segun familia Gemma) | HF |
| Modelos generalistas de ~7-8B | ~7-8B | variable | Generalista | variable | HF |

La comparativa con modelos de scraping especializados no esta disponible en la informacion proporcionada. Frente al modelo base Gemma-4-26B-A4B, la version PrismXPath mejora +11,40 puntos en All-3-DOM Pass@1 sobre el corpus de evaluacion del autor, a costa de un ajuste especifico de dominio que puede reducir su rendimiento en tareas generales fuera de XPath.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir XPath sintacticamente valido pero semanticamente incorrecto (selectores que no capturan el nodo deseado); la metrica de validez del 99,60 % no garantiza correccion semantica.
- Limitaciones de idioma: el modelo esta etiquetado solo para ingles (`en`); el rendimiento en otros idiomas no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las obligaciones de la licencia del modelo base Gemma-4 si aplica.
- Caveat de produccion: el modelo esta especializado en XPath; no debe usarse como sustituto de un modelo generalista para conversacion abierta o razonamiento fuera de dominio.
- Solo existe una cuantizacion publicada (Q4_K_M); no hay opciones de menor precision (Q3, Q2) ni de mayor calidad (Q5, Q6, Q8) para ajustar el compromiso calidad/memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento reportado.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que limita la planificacion de despliegues con documentos HTML muy extensos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismXPath
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Quickstart con Ollama: `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF:Q4_K_M`
