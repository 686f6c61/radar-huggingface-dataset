# flintglass/PrismCSS-4B

## Resumen

PrismCSS-4B es un adaptador LoRA PEFT publicado por el usuario flintglass, obtenido mediante fine-tuning supervisado (SFT) de Qwen/Qwen3.5-4B sobre el corpus sintético PrismCSS-Hard-Corpus. Su proposito es muy concreto: generar selectores CSS3 validos y ejecutables para extraccion de datos estructurados sobre arboles HTML, con enfasis en escenarios dificiles (banners promocionales inyectados, divs envolventes, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados).

El modelo resuelve un problema acotado pero critico en pipelines de scraping: traducir una intencion de extraccion en un selector CSS que resista variaciones del DOM. Segun la model card, el adaptador se entrena sobre 14 dominios de interfaz web sinteticos y se evalua con ejecucion real mediante lxml y cssselect sobre tres DOM (uno visible y dos ocultos), lo que aporta una metrica de exito verificable en lugar de una comparacion puramente textual.

Es relevante porque demuestra que un adaptador de ~4B parametros puede superar en esta tarea especializada a modelos frontera de 27B a 120B evaluados zero-shot, con un coste de inferencia muy bajo (media de 21,4 tokens por respuesta) y licencia Apache-2.0 tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | ~4B en el modelo base; el adaptador LoRA se distribuye como pesos separados (repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (flintglass/PrismCSS-4B-GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, PEFT LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT acoplado a Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El adaptador se entrena con SFT exclusivamente sobre flintglass/PrismCSS-Hard-Corpus, un dataset 100% sintetico generado por un pipeline dual-model con oracle de ejecucion CSS3 basado en lxml y cssselect (los modelos generadores citados son google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, ambos Apache-2.0). El corpus cubre 14 dominios de interfaz web sinteticos disjuntos entre splits.

La innovacion tecnica principal no esta en la arquitectura, sino en el metodo de evaluacion y filtrado: cada ejemplo se valida ejecutando realmente el selector CSS3 contra el DOM, de modo que el modelo aprende a producir selectores que funcionan, no solo selectores sintacticamente plausibles. El checkpoint seleccionado (epoca 2) se eligio estrictamente sobre validation.jsonl (300 tareas), con un mejor Pass@1 de 71,00% en la metrica All-3-DOM. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de selectores CSS3 ejecutables orientados a extraccion de datos sobre HTML.
- Razonamiento sobre estructura DOM con robustez frente a ruido: banners promocionales inyectados, divs envolventes, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base.
- Integracion con herramientas de scraping y automatizacion web: la model card etiqueta el modelo con playwright, lxml, web-scraping y data-extraction.
- Salidas compactas: media de 21,4 tokens por respuesta, un 18,6% menos que el modelo base sin ajustar.
- Capacidad multilingue: limitada al ingles segun el campo language de la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de datos en pipelines de scraping: el modelo recibe el HTML o un fragmento del DOM y una descripcion de los campos a extraer, y devuelve selectores CSS3 listos para ejecutar con lxml/cssselect. Su ventaja es la tasa de selectores validos (99,40%) y la resistencia a variaciones del DOM.
- Automatizacion con Playwright: los selectores generados se pueden inyectar directamente en scripts de Playwright para localizar elementos en pruebas end-to-end o en tareas de relleno de formularios, reduciendo el mantenimiento manual de selectores fragiles.
- Monitorizacion de precios y catalogos: sobre paginas con banners promocionales y badges opcionales, el modelo produce selectores que siguen localizando el precio o la disponibilidad aunque cambie el envoltorio del DOM.
- Enriquecimiento de datos para investigacion: extraccion masiva de campos estructurados desde conjuntos de paginas HTML heterogeneas, con un coste de inferencia bajo al ejecutarse sobre un modelo de 4B.
- Generacion de selectores en herramientas de bajo codigo: integrado como backend de un asistente que traduce instrucciones en lenguaje natural ("extrae el titulo y el precio de cada tarjeta") a selectores CSS, aprovechando su formato de salida corto.
- Evaluacion y regresion de scrapers: usar el modelo para regenerar selectores cuando un test de extraccion falla tras un rediseno de la interfaz, comparando el nuevo selector con el anterior mediante ejecucion real.
- Clasificacion y limpieza de HTML: aunque no es su objetivo principal, el modelo base subyacente permite tareas conversacionales generales en ingles, utiles como paso previo o posterior en el mismo pipeline.

## Benchmarks y rendimiento

Evaluacion sobre PrismCSS-Hard (hard_test, n = 500 tareas, 1.500 ejecuciones HTML DOM, 4 dominios no vistos), con temperature=0.0 y max_tokens=256, ejecutando los selectores con lxml + cssselect sobre el HTML de muestra y dos fixtures ocultos.

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | Valid CSS | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCSS-4B (entrenado, ep. 2) | 77,60% | 88,80% | 78,40% | 99,40% | 21,4 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 32,20% | 49,80% | 33,40% | 85,40% | 26,3 |
| Gemma-4-31B-IT | 70,40% | 86,80% | 71,80% | 96,40% | 28,6 |
| Qwen3.8-27B | 65,60% | 83,40% | 67,40% | 94,60% | 22,4 |
| GPT-OSS-120B | 60,20% | 78,20% | 60,80% | 82,40% | 143,7 |
| DeepSeek-V3.2 | 58,40% | 77,00% | 59,60% | 86,40% | 31,4 |
| Qwen3.6-35B-A3B | 57,20% | 75,00% | 58,40% | 89,40% | 29,0 |

El adaptador mejora al modelo base en 45,40 puntos porcentuales de Pass@1 All-3-DOM. Los baselines frontera se evaluaron zero-shot sin fine-tuning sobre este corpus, y todos los splits proceden de dominios sinteticos disjuntos generados por el mismo pipeline dual-model con oracle de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa para un modelo de 4B, la cuantizacion en 4 bits suele situarse en torno a 3-4 GB y en fp16 en torno a 8-10 GB, pero estos valores no estan confirmados por la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; el tamano del modelo (4B) es compatible con GPU de consumo, aunque no se documentan modelos concretos.
- Opciones de despliegue: el adaptador PEFT se carga con transformers y peft; para inferencia local independiente se ofrece el repositorio flintglass/PrismCSS-4B-GGUF, orientado a llama.cpp y Ollama segun la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3-DOM Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCSS-4B | ~4B (LoRA sobre Qwen3.5-4B) | No disponible | 77,60% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | 32,20% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 70,40% | No disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 65,60% | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 60,20% | No disponible en la informacion | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contexto, licencias o disponibilidad de los baselines mas alla de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es 100% sintetico sobre 14 dominios de interfaz web generados por dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b); puede existir un sesgo hacia las convenciones de esos dominios y no generalizar igual de bien a HTML real muy distinto.
- Riesgo de alucinacion: aunque la tasa de CSS valido es del 99,40%, un selector valido sintacticamente puede no seleccionar el elemento correcto; el 21,60% de fallos en Hidden-2 Exact indica que conviene validar siempre con ejecucion real.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada en la informacion proporcionada, lo que impide garantizar el tratamiento de DOM muy extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, que no se detalla en la informacion disponible.
- Caveats para produccion: es un adaptador LoRA, no un modelo autonomo; requiere cargar el base Qwen3.5-4B o usar el GGUF fusionado. Los baselines de la comparativa se evaluaron zero-shot, por lo que la ventaja frente a modelos frontera con fine-tuning no esta medida. El modelo no esta disenado para tareas generales fuera de la extraccion de selectores CSS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCSS-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCSS-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento (PrismCSS-Hard-Corpus): https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Suite relacionada PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Suite relacionada PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Suite relacionada PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Suite relacionada PrismJMESPath: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
