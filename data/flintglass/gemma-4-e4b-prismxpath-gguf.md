# flintglass/Gemma-4-E4B-PrismXPath-GGUF

## Resumen

`Gemma-4-E4B-PrismXPath-GGUF` es un conjunto de cuantizaciones en formato GGUF, publicadas por el usuario `flintglass`, del modelo afinado `flintglass/Gemma-4-E4B-PrismXPath`. Se trata de un derivado de la familia Gemma 4 (variante E4B) especializado en una tarea muy concreta: generar expresiones XPath válidas para extraer información de documentos HTML y XML, orientado a web scraping.

El modelo parte de un checkpoint base con 7.463.013.674 parámetros en pesos completos y ha sido ajustado sobre el corpus `flintglass/PrismXPath-Hard-Corpus`. Según la model card, alcanza un 66,00 % de Pass@1 en la métrica "All-3-DOM" (una mejora de 35,20 puntos frente al modelo base) y un 99,60 % de XPath válido, lo que lo hace relevante para pipelines de extracción web donde la corrección sintáctica del XPath es crítica.

La relevancia práctica de esta publicación radica en que ofrece versiones cuantizadas listas para `llama.cpp` y `ollama` bajo licencia Apache-2.0, lo que facilita su despliegue en entornos locales o de bajo presupuesto. El repo ocupa 19,0 GB e incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Gemma 4 E4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (7,43 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `flintglass/Gemma-4-E4B-PrismXPath`, mas alla de que proviene de la familia Gemma 4 en su variante E4B y de que el checkpoint completo cuenta con 7.463.013.674 parametros. No se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos u otra innovacion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se conoce es el proceso de ajuste fino: el modelo fue especializado sobre el corpus `flintglass/PrismXPath-Hard-Corpus`, un dataset orientado a la generacion de XPath sobre documentos HTML y XML. La model card reporta que este ajuste eleva el Pass@1 "All-3-DOM" hasta el 66,00 % (frente al modelo base, con una ganancia de 35,20 puntos) y que el 99,60 % de los XPath generados son validos sintacticamente. Esta publicacion concreta es unicamente la conversion a GGUF del checkpoint afinado, sin cambios en la arquitectura.

## Capacidades

- Generacion de expresiones XPath para extraccion de datos en documentos HTML y XML.
- Web scraping asistido: dado un fragmento de DOM y un objetivo de extraccion, produce la expresion XPath correspondiente.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con `llama.cpp` y `ollama` mediante formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue: limitada al ingles segun los metadatos (`language: en`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion estructurada en pipelines de scraping: el modelo recibe el HTML de una pagina y una descripcion del dato a extraer, y devuelve un XPath valido (99,60 % de validez reportada) que puede ejecutarse directamente con `lxml` o `BeautifulSoup`. Es adecuado porque su ajuste especifico reduce la tasa de XPath malformados frente a un modelo generico.
- Monitorizacion de precios y catalogos: en tareas recurrentes sobre dominios concretos, el modelo puede generar los XPath de los selectores de precio, titulo y disponibilidad, que luego se cachean y reutilizan en el scraper.
- Enriquecimiento de datos para investigacion: extraccion de campos de paginas HTML heterogeneas (articulos, fichas de producto, tablas) para construir datasets estructurados, aprovechando la metrica "All-3-DOM" que evalua la correccion sobre tres representaciones del DOM.
- Automatizacion de pruebas de regresion de scrapers: dado un DOM de referencia, generar XPath candidatos y comparar con los selectores existentes para detectar roturas tras cambios en la web.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_M (4,94 GB) y Q5_K_M (5,33 GB) permiten ejecutar el modelo en una GPU de consumo o incluso en CPU via `ollama run hf.co/flintglass/Gemma-4-E4B-PrismXPath-GGUF:Q4_K_M`, sin depender de APIs externas.
- Asistente interno para equipos de datos: integrado en un flujo conversacional, ayuda a redactar y depurar selectores XPath cuando un scraper falla, explicando por que un XPath no coincide con el DOM esperado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, evaluados sobre `flintglass/PrismXPath-Hard-Corpus`:

| Metrica | Resultado | Comparacion |
|---|---|---|
| All-3-DOM Pass@1 | 66,00 % | +35,20 puntos frente al modelo base |
| XPath valido | 99,60 % | no disponible frente al base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para Q4_K_M, 5,5 GB para Q5_K_M y 7,5 GB para Q8_0, mas el overhead de contexto y del runtime de `llama.cpp`.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M/Q5_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); Q8_0 requiere 10-12 GB (RTX 3080, RTX 4080). En GPUs de datacenter (A100, H100) el modelo ocupa una fraccion minima de la memoria.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: `llama.cpp`, `ollama` (comando documentado en la model card), y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de ~7,5 mil millones de parametros cuantizados en GGUF para tareas de generacion de codigo/selectores, donde alternativas habituales serian modelos de codigo de tamano similar (por ejemplo, variantes de 7B afinadas para generacion de codigo), pero no hay cifras disponibles para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento en XPath | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismXPath-GGUF | 7,46 B | no disponible | 66,00 % All-3-DOM Pass@1; 99,60 % XPath valido | Apache-2.0 | GGUF en HF |
| Alternativas de ~7B para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en XPath sobre HTML/XML; su rendimiento en tareas generales de generacion de texto o codigo fuera de ese dominio no esta documentado.
- Idioma: solo ingles segun los metadatos; el comportamiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: aunque el 99,60 % de los XPath son validos sintacticamente, la validez sintactica no garantiza que el XPath seleccione el elemento correcto en todos los DOM; el 66,00 % de Pass@1 implica que aproximadamente un tercio de los casos fallan en la metrica "All-3-DOM".
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar las condiciones del modelo base Gemma 4 del que deriva.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 15 de diciembre de 2026; se trata de una publicacion muy reciente y sin validacion comunitaria, por lo que se recomienda evaluar el modelo en el dominio propio antes de integrarlo en produccion.
- Los resultados de benchmarks provienen exclusivamente de la model card del autor, sin verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismXPath-GGUF
- Modelo base (checkpoint afinado): https://huggingface.co/flintglass/Gemma-4-E4B-PrismXPath
- Dataset de evaluacion/entrenamiento: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
