# flintglass/Gemma-4-E4B-PrismXPath

## Resumen

`flintglass/Gemma-4-E4B-PrismXPath` es un ajuste fino mediante LoRA SFT del modelo `google/gemma-4-E4B-it`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su proposito es especializar al modelo base en la generacion de expresiones XPath 1.0 para extraccion de datos estructurados sobre documentos HTML y XML, un nicho tecnico donde los modelos generalistas suelen fallar por falta de precision sintactica y por no generalizar a variaciones del DOM.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico `flintglass/PrismXPath-Hard-Corpus`, generado por un pipeline dual con oraculo de ejecucion real mediante `lxml`, lo que garantiza que las etiquetas XPath producidas son verificables. El modelo se distribuye en BF16 con pesos safetensors (tamano de repositorio de 15,9 GB) y existe una version cuantizada en GGUF publicada por el mismo autor.

La relevancia actual reside en que la extraccion web fiable es un cuello de botella en pipelines de scraping, RAG y agentes que operan sobre paginas reales; este modelo demuestra que un ajuste fino pequeno y con datos verificados por ejecucion puede superar a modelos de decenas de miles de millones de parametros en una tarea estructurada concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-E4B-it`); detalles de capas y atencion no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; versiones GGUF en `flintglass/Gemma-4-E4B-PrismXPath-GGUF` (esquemas concretos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); GGUF en el repositorio cuantizado |
| Tipo de ajuste | LoRA SFT sobre el modelo base instruct |
| Dataset de entrenamiento | `flintglass/PrismXPath-Hard-Corpus` (100% sintetico, 14 dominios HTML/XML) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-E4B-it` y aplica un ajuste fino LoRA SFT sobre el corpus `PrismXPath-Hard-Corpus`. No se dispone de informacion detallada sobre el numero de capas, cabezas de atencion, dimension del estado oculto ni sobre la composicion exacta del dataset mas alla de que es 100% sintetico y cubre 14 dominios HTML/XML con verificacion de ejecucion XPath 1.0 sobre tres DOM (el documento visible y dos fixtures ocultos).

El punto tecnico destacable es el procedimiento de generacion de datos: un pipeline dual compuesto por `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b` sintetiza tareas y las valida ejecutando realmente las expresiones XPath con `lxml` contra el DOM, de modo que solo se conservan etiquetas que producen el resultado esperado. El checkpoint final (epoca 2) se selecciono unicamente sobre `validation.jsonl` (300 tareas), con mejor All-3-DOM Pass@1 de validacion del 60,33%. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de expresiones XPath 1.0 para extraccion de datos sobre HTML y XML.
- Extraccion verificable por ejecucion: las etiquetas generadas estan pensadas para ejecutarse con `lxml` contra el DOM.
- Generalizacion a dominios no vistos: la evaluacion incluye dos fixtures DOM ocultos con envoltorios promocionales inyectados, atributos reordenados, insignias opcionales ausentes y elementos deshabilitados o archivados.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling, function calling y modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Scraping estructurado en produccion: el modelo genera XPath 1.0 que se ejecuta con `lxml` sobre paginas HTML para extraer titulos, precios, fechas o enlaces. Su ventaja frente a modelos generalistas es la tasa de XPath valido (99,60% en la evaluacion) y la exactitud en DOM ocultos (68,00%), lo que reduce el numero de reintentos en pipelines de extraccion.
- Monitorizacion de precios y catalogos: sobre dominios de comercio electronico con envoltorios promocionales y elementos archivados, el modelo produce selectores robustos a atributos reordenados y badges ausentes, condiciones que la evaluacion cubre explicitamente.
- Pipelines de RAG sobre paginas web: convertir HTML en registros estructurados antes de indexar; el modelo actua como extractor de campos concretos y devuelve la expresion XPath que un componente de ejecucion aplica sobre el documento.
- Agentes de automatizacion web: integrado como herramienta que, dada una descripcion en lenguaje natural y un fragmento de DOM, devuelve el XPath para localizar un elemento; encaja en flujos multi-paso donde el agente necesita seleccionar nodos de forma determinista.
- Extraccion de datos de feeds XML y documentos tecnicos: el corpus cubre 14 dominios HTML/XML, por lo que el modelo es aplicable a documentos XML estructurados ademas de HTML.
- Validacion y reparacion de selectores existentes: dado un XPath que falla y el DOM, el modelo puede proponer una expresion corregida, util en mantenimiento de scrapers ante cambios de plantilla.
- Generacion de pruebas de extraccion: producir XPath candidatos para un conjunto de fixtures y ejecutarlos contra `lxml` en CI para detectar regresiones cuando cambia el HTML de origen.

## Benchmarks y rendimiento

Evaluacion sobre `PrismXPath-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones DOM, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=256`, ejecutando XPath 1.0 real con `lxml` sobre el documento visible y dos fixtures ocultos.

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | Valid XPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismXPath` (Ep 2) | 66,00% | 80,80% | 68,00% | 99,60% | 52,5 |
| `google/gemma-4-E4B-it` (base sin ajustar) | 30,80% | 52,40% | 31,60% | 90,60% | 57,6 |
| `Gemma-4-31B-IT` | 52,80% | 69,00% | 55,20% | 94,40% | 68,1 |
| `DeepSeek-V3.2` | 48,40% | 68,00% | 50,60% | 91,00% | 80,3 |
| `Qwen3.8-27B` | 44,60% | 59,80% | 46,00% | 81,80% | 66,7 |
| `Qwen3.6-35B-A3B` | 33,80% | 46,20% | 35,60% | 78,60% | 62,9 |
| `GPT-OSS-120B` | 21,20% | 28,00% | 21,60% | 36,40% | 216,0 |

El ajuste aporta +35,20 puntos de All-3-DOM Pass@1 sobre el base y reduce el numero medio de tokens generados un 8,9%. Los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus, segun la propia model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 15,9 GB en BF16, pero el recuento de parametros no esta verificado y no debe usarse para derivar el tamano de pesos ni la VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; la existencia de una version GGUF sugiere despliegue en entornos con menos VRAM, pero no se especifican cuantizaciones ni requisitos.
- Opciones de despliegue: pesos safetensors compatibles con frameworks de inferencia estandar para transformers; version GGUF para llama.cpp y derivados (Ollama, entre otros). No se detallan configuraciones de vLLM o TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta, la evaluacion usa `max_tokens=256` y una media de 52,5 tokens generados por tarea, lo que indica respuestas cortas y predecibles.

## Comparativa con modelos similares

| Modelo | Enfoque | All-3-DOM Pass@1 | Valid XPath | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismXPath` | Ajuste LoRA especifico en XPath | 66,00% | 99,60% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `google/gemma-4-E4B-it` | Modelo base instruct generalista | 30,80% | 90,60% | No disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | Generalista de mayor tamano | 52,80% | 94,40% | No disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | Generalista frontier | 48,40% | 91,00% | No disponible en la informacion | OpenRouter / Hugging Face |
| `Qwen3.8-27B` | Generalista | 44,60% | 81,80% | No disponible en la informacion | OpenRouter / Hugging Face |

La comparativa debe leerse con la advertencia de la model card: los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus, mientras que el modelo ajustado se selecciono sobre el conjunto de validacion del mismo corpus. La ventaja es real en la tarea concreta, pero no implica superioridad general.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a XPath 1.0 sobre HTML/XML; fuera de esa tarea el modelo se comporta como el base, sin garantias adicionales.
- Sesgo de distribucion sintetica: todo el entrenamiento y la evaluacion provienen de un corpus 100% sintetico generado por el mismo pipeline dual; el rendimiento en HTML real de produccion puede diferir del reportado.
- Idiomas: solo ingles declarado; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: aunque la tasa de XPath valido es del 99,60%, un 0,40% de expresiones invalidas y un 32% de fallos en los dos DOM ocultos implican que el pipeline de ejecucion debe validar siempre la salida antes de usarla.
- Dependencia de la ejecucion: el modelo devuelve texto; la verificacion real requiere un componente externo (`lxml`) que ejecute el XPath contra el DOM.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `google/gemma-4-E4B-it` y del dataset utilizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- El recuento de parametros del repositorio no esta verificado; no debe emplearse para estimar requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismXPath
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismXPath-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Suite relacionada, PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Suite relacionada, PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Suite relacionada, PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Suite relacionada, PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
