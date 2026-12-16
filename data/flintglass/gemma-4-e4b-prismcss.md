# flintglass/Gemma-4-E4B-PrismCSS

## Resumen

`flintglass/Gemma-4-E4B-PrismCSS` es un adaptador PEFT LoRA de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-e4b-it`, especializado en la generacion de selectores CSS3 para extraccion de datos de paginas HTML. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. Su proposito es resolver una tarea muy concreta: dado un fragmento de DOM y un objetivo de extraccion, producir un selector CSS valido y robusto frente a variaciones estructurales del HTML.

El adaptador se entrena exclusivamente con el corpus sintetico `flintglass/PrismCSS-Hard-Corpus`, generado mediante un pipeline de oraculo de ejecucion con `lxml` + `cssselect` sobre 14 dominios de interfaz web. La propuesta es relevante porque demuestra que un ajuste LoRA compacto (0,6 GB de repositorio) sobre un modelo pequeno puede superar en una tarea vertical especializada a modelos frontera mucho mas grandes evaluados zero-shot, con una mejora de +21,00 puntos en Pass@1 sobre el modelo base.

El modelo esta pensado para integrarse en pipelines de scraping y automatizacion web (Playwright, lxml), donde la precision del selector y la validez sintactica del CSS son criticas. No es un modelo de proposito general: su rendimiento fuera del dominio de selectores CSS no esta caracterizado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4-E4B-IT) con adaptador PEFT LoRA |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es Gemma-4-E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe una version GGUF en `flintglass/Gemma-4-E4B-PrismCSS-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`, adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con SFT sobre el modelo instruct `google/gemma-4-e4b-it`. El repositorio aloja unicamente los pesos del adaptador (`adapter_model.safetensors`), no el modelo fusionado; para inferencia local autonoma con `ollama` o `llama.cpp` el autor remite a la variante GGUF. La carga se realiza con `peft.PeftModel.from_pretrained` sobre el modelo base cargado con `transformers`.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismCSS-Hard-Corpus`, un corpus 100% sintetico de extraccion de selectores CSS3 verificada por ejecucion sobre tres DOM (el HTML de muestra visible y dos fixtures HTML ocultos). El corpus cubre 14 dominios de interfaz web de entrenamiento y utiliza un oraculo de ejecucion `lxml` + `cssselect` generado por un pipeline dual con `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`. El checkpoint seleccionado fue el de la epoca 3, elegido estrictamente sobre `validation.jsonl` (300 tareas, mejor val All-3-DOM Pass@1 de 71,33%). No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de selectores CSS3 a partir de fragmentos HTML y un objetivo de extraccion.
- Extraccion de datos estructurados de paginas web, con verificacion de que el selector ejecuta correctamente sobre el DOM.
- Robustez frente a variaciones del DOM: banners promocionales inyectados, divs envolventes, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados.
- Integracion con herramientas de scraping y automatizacion: Playwright, lxml y cssselect.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingue: limitado a ingles segun la model card.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Scraping de catalogos de producto: el modelo genera selectores CSS3 que localizan titulos, precios y disponibilidad en fichas de producto, resistiendo cambios de estructura como divs envolventes o badges opcionales ausentes, gracias a su entrenamiento con DOM ocultos perturbados.
- Automatizacion con Playwright: en un flujo de navegacion automatizada, el modelo produce selectores para localizar botones, formularios y campos de entrada antes de ejecutar acciones, reduciendo el mantenimiento manual de selectores fragiles.
- Extraccion de tablas y listados en portales administrativos: dado el HTML de una tabla o listado, el modelo devuelve selectores para extraer filas y celdas, con validacion sintactica del CSS (99,20% de CSS valido en la evaluacion).
- Pipelines de ETL web con lxml: el modelo se integra en un paso de generacion de selectores que luego se ejecutan con `lxml` + `cssselect`, permitiendo procesar lotes de paginas sin intervencion manual.
- Monitorizacion de cambios en paginas: el modelo puede regenerar selectores cuando una pagina cambia de estructura, usando los fixtures perturbados como referencia de robustez.
- Asistente para desarrolladores de scraping: integrado en un IDE o chat, sugiere selectores CSS3 para un fragmento HTML pegado por el usuario, con una longitud media de respuesta de 26,5 tokens, lo que reduce latencia y coste.
- Normalizacion de selectores en suites de pruebas: el modelo puede generar selectores estables para tests end-to-end que necesitan localizar elementos de UI de forma consistente entre versiones.

## Benchmarks y rendimiento

Evaluacion sobre `PrismCSS-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones de DOM HTML, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=256`, ejecutando los selectores con `lxml` + `cssselect` sobre el HTML de muestra y dos fixtures HTML ocultos.

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | CSS valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismCSS` (Ep 3) | 77,80% | 91,60% | 78,40% | 99,20% | 26,5 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 56,80% | 72,60% | 57,40% | 86,00% | 29,6 |
| `Gemma-4-31B-IT` | 70,40% | 86,80% | 71,80% | 96,40% | 28,6 |
| `Qwen3.8-27B` | 65,60% | 83,40% | 67,40% | 94,60% | 22,4 |
| `GPT-OSS-120B` | 60,20% | 78,20% | 60,80% | 82,40% | 143,7 |
| `DeepSeek-V3.2` | 58,40% | 77,00% | 59,60% | 86,40% | 31,4 |
| `Qwen3.6-35B-A3B` | 57,20% | 75,00% | 58,40% | 89,40% | 29,0 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus, y todos los splits usan dominios de interfaz web sinteticos disjuntos generados por el mismo pipeline Apache-2.0 de oraculo de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-e4b-it` completo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende del modelo base Gemma-4-E4B y de la cuantizacion empleada.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base); para inferencia local autonoma, el autor remite a la variante GGUF `flintglass/Gemma-4-E4B-PrismCSS-GGUF`, compatible con `ollama` y `llama.cpp`.
- Latencia y throughput: no disponibles. Como referencia, la longitud media de respuesta en la evaluacion es de 26,5 tokens, lo que sugiere respuestas cortas y coste de generacion bajo.

## Comparativa con modelos similares

| Modelo | Parametros | All-3-DOM Pass@1 | CSS valido | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismCSS` | Adaptador LoRA sobre Gemma-4-E4B | 77,80% | 99,20% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-e4b-it` | Gemma-4-E4B | 56,80% | 86,00% | No disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 31B | 70,40% | 96,40% | No disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B | 65,60% | 94,60% | No disponible en la informacion | Hugging Face |
| `GPT-OSS-120B` | 120B | 60,20% | 82,40% | No disponible en la informacion | Hugging Face |

La comparativa es especifica de la tarea PrismCSS-Hard: el adaptador supera a todos los baselines evaluados, incluidos modelos de 27B a 120B, en Pass@1 y en validez de CSS, con un coste de tokens medio inferior.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento sobre HTML real de produccion no esta caracterizado; el autor declara que todos los splits usan dominios sinteticos disjuntos generados por el mismo pipeline.
- Sesgo de dominio: especializado en selectores CSS3; fuera de esa tarea su comportamiento no esta documentado y probablemente degrade respecto al modelo base.
- Idioma: solo ingles segun la model card; no hay evaluacion multilingue.
- Riesgo de alucinacion: aunque el 99,20% de los selectores generados son CSS valido, un 22,20% no supera el Pass@1 en los tres DOM, por lo que en produccion conviene validar siempre el selector contra el DOM real antes de usarlo.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base `google/gemma-4-e4b-it`, no disponible en la informacion proporcionada; verificar antes de desplegar.
- Dependencia del modelo base: el repositorio solo contiene el adaptador LoRA; es necesario descargar y cargar `google/gemma-4-e4b-it` para la inferencia con `peft`.
- Longitud de contexto: no disponible; el entrenamiento usa `max_tokens=256`, lo que sugiere respuestas cortas y no garantiza manejo de DOM muy extensos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCSS
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCSS-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Suite relacionada PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Suite relacionada PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Suite relacionada PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Suite relacionada PrismJMESPath: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
