# flintglass/PrismXPath-4B-GGUF

## Resumen

PrismXPath-4B-GGUF es la version cuantizada en formato GGUF de PrismXPath-4B, un modelo de lenguaje de ~4.200 millones de parametros especializado en la generacion de expresiones XPath para tareas de scraping web sobre documentos HTML y XML. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo parte de PrismXPath-4B y se ha ajustado sobre el corpus flintglass/PrismXPath-Hard-Corpus. Segun la model card, alcanza un 65,80 % de All-3-DOM Pass@1 en dicho corpus (una mejora de 50,20 puntos respecto al modelo base) y un 99,40 % de XPath validos. Su relevancia practica radica en que resuelve una tarea concreta y repetitiva del scraping (localizar elementos en el DOM) con un modelo pequeno que cabe en GPU de consumo.

El repositorio GGUF incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) pensadas para ejecutarse con llama.cpp y Ollama, con tamanos de 2,55 GB a 4,17 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GB), Q5_K_M (2,88 GB), Q8_0 (4,17 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base PrismXPath-4B (tipo de transformer, atencion, capas, etc.). Los metadatos del Hub indican 4.205.751.296 parametros de pesos completos y una etiqueta de pipeline text-generation. El modelo se presenta como un ajuste del modelo base flintglass/PrismXPath-4B sobre el dataset flintglass/PrismXPath-Hard-Corpus, orientado a la generacion de XPath sobre HTML y XML.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card solo reporta los resultados de evaluacion sobre el corpus duro: 65,80 % de All-3-DOM Pass@1 y 99,40 % de XPath validos, con una mejora de 50,20 puntos frente al modelo base. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de expresiones XPath a partir de documentos HTML y XML.
- Localizacion de elementos en el DOM (la metrica All-3-DOM Pass@1 sugiere evaluacion sobre seleccion de tres elementos del DOM).
- Generacion de texto conversacional (etiqueta conversational en el Hub).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Scraping de precios y catalogos: el modelo genera el XPath que localiza el nodo de precio o titulo en una pagina de producto, sustituyendo reglas CSS/XPath escritas a mano y reduciendo el mantenimiento cuando cambia la maquetacion.
- Extraccion de datos estructurados de facturas o formularios HTML: dado el HTML de un documento, el modelo devuelve el XPath del campo solicitado (importe, fecha, NIF) para alimentar un pipeline de extraccion.
- Monitorizacion de cambios en paginas web: integrado en un scraper programado, el modelo recalcula el XPath de los elementos objetivo cuando la estructura del DOM cambia, manteniendo el pipeline operativo sin intervencion manual.
- Automatizacion de pruebas E2E: generar selectores XPath robustos para localizar botones, campos y enlaces en tests de interfaz web, reduciendo el uso de selectores fragiles basados en posicion.
- Enriquecimiento de datos para investigacion: extraer tablas, listados y metadatos de paginas HTML de fuentes publicas y convertirlos en registros estructurados para analisis.
- Asistente de desarrollo para equipos de scraping: el modelo sugiere el XPath correcto a partir de un fragmento de HTML pegado por el desarrollador, acelerando la escritura y depuracion de selectores.
- Ejecucion local en entornos con requisitos de privacidad: al ser un GGUF de 4B ejecutable con llama.cpp u Ollama, puede procesar HTML confidencial (intranets, portales internos) sin enviar datos a una API externa.

## Benchmarks y rendimiento

| Metrica | PrismXPath-4B-GGUF | Base (PrismXPath-4B) | Diferencia |
|---|---|---|---|
| All-3-DOM Pass@1 | 65,80 % | 15,60 % (inferido de +50,20 pts) | +50,20 pts |
| XPath validos | 99,40 % | no disponible | no disponible |

Los datos provienen de la model card y se evaluan sobre flintglass/PrismXPath-Hard-Corpus. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El valor del modelo base (15,60 %) es una deduccion aritmetica a partir de la mejora reportada, no un dato publicado de forma explicita.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con Q4_K_M, ~3 GB con Q5_K_M, ~4,5 GB con Q8_0 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en entornos de servidor, A100, H100 o L40S para mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismXPath-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI (no soportan GGUF de forma nativa).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables especializados en generacion de XPath en la informacion disponible. Como referencia generica de modelos de ~4B en GGUF con licencia permisiva:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismXPath-4B-GGUF | ~4,2 B | no disponible | XPath / scraping HTML-XML | Apache-2.0 | GGUF en Hugging Face |
| Modelos generalistas de ~4B | ~4 B | no disponible | Proposito general | variable | amplia |

No se dispone de datos de benchmarks comparativos con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado solo en ingles, el rendimiento en HTML/XML con contenido en otros idiomas no esta documentado.
- Riesgo de alucinacion: aunque el 99,40 % de XPath generados son validos sintacticamente, un XPath valido puede no seleccionar el elemento correcto; el 65,80 % de All-3-DOM Pass@1 implica que en torno a un tercio de los casos no acierta los tres elementos objetivo.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de paginas HTML muy grandes; sera necesario trocear el DOM.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo solo genera XPath, no ejecuta el scraping ni valida el resultado contra el DOM real; conviene anadir una capa de verificacion (ejecutar el XPath y comprobar que devuelve nodos) antes de confiar en la salida. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni comunidad que lo respalde. El modelo base y el dataset son del mismo autor, lo que introduce riesgo de sesgo de evaluacion sobre el corpus propio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismXPath-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismXPath-4B
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
