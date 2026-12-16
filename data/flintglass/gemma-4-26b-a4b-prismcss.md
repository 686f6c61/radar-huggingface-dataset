# flintglass/Gemma-4-26B-A4B-PrismCSS

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismCSS` es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, publicado por el usuario flintglass. Su proposito es especializar al modelo en la extraccion de selectores CSS3 a partir de fragmentos HTML, una tarea central en pipelines de web scraping, testing de selectores con Playwright o lxml y automatizacion de extraccion de datos estructurados.

El adaptador se ha entrenado exclusivamente con el corpus sintetico `flintglass/PrismCSS-Hard-Corpus`, generado mediante un pipeline dual con oraculo de ejecucion real (`lxml` + `cssselect`) sobre 14 dominios de interfaz web de entrenamiento. El modelo base es un Gemma 4 de 26.000 millones de parametros totales con arquitectura MoE de 4.000 millones de parametros activos (A4B), lo que permite inferencia eficiente en hardware relativamente modesto.

La relevancia practica reside en que el ajuste incrementa de forma sustancial la tasa de acierto en selectores validos ejecutables: segun la evaluacion publicada por el autor, pasa de un 57,40 % de Pass@1 en el modelo base a un 78,40 % en el adaptador entrenado, reduciendo ademas la longitud media de las respuestas en un 44,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la del base `google/gemma-4-26b-a4b-it`); adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); tamano del adaptador no disponible |
| Parametros activos | 4B (A4B, segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF`); cuantizaciones especificas no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica sobre `google/gemma-4-26b-a4b-it`, un transformer de mezcla de expertos con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador se ha entrenado mediante SFT sobre el corpus sintetico `flintglass/PrismCSS-Hard-Corpus`, compuesto por tareas de extraccion de selectores CSS3 verificadas con un oraculo de ejecucion real (`lxml` + `cssselect`) a lo largo de tres DOM HTML por tarea (DOM visible mas dos fixtures ocultos). El corpus cubre 14 dominios de interfaz web de entrenamiento y se genero con un pipeline dual que emplea `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`.

El checkpoint publicado corresponde a la epoca 1, seleccionada estrictamente sobre `validation.jsonl` (300 tareas) por obtener el mejor Pass@1 All-3-DOM (70,33 %). No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA compacto y no con pesos completos.

## Capacidades

- Generacion de texto orientada a la produccion de selectores CSS3 validos y ejecutables sobre documentos HTML.
- Extraccion de selectores robustos frente a DOM alterados: banners promocionales inyectados, divs envolventes, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados.
- Generacion de selectores para uso con `lxml`/`cssselect` y Playwright.
- Soporte de conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Gemma 4.
- Soporte multilingue limitado al ingles (`en`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Web scraping automatizado: el modelo genera selectores CSS3 a partir de un fragmento HTML y una descripcion del elemento objetivo, reduciendo el trabajo manual de inspeccion del DOM en pipelines de extraccion de datos.
- Testing de selectores en Playwright: integrado en suites de pruebas end-to-end para proponer o corregir selectores frente a cambios de maquetacion, gracias a su robustez ante wrappers y atributos reordenados.
- Extraccion de datos con lxml en produccion: el modelo produce selectores ejecutables por `cssselect` con una tasa de CSS valido del 99,00 % segun la evaluacion del autor, lo que disminuye fallos en tiempo de ejecucion.
- Monitorizacion de precios y catalogos: generacion de selectores para fichas de producto en dominios con badges opcionales y elementos archivados, escenario cubierto por los fixtures ocultos de la evaluacion.
- Automatizacion de tareas de scraping en agentes: el adaptador puede actuar como subcomponente de un agente que recibe HTML y devuelve el selector adecuado, con respuestas cortas (25,8 tokens de media) que reducen coste y latencia.
- Migracion de scrapers tras redisenos web: el modelo propone selectores alternativos cuando los existentes dejan de funcionar, aprovechando su entrenamiento sobre DOM sinteticos con perturbaciones.
- Generacion de selectores para formularios y tablas: extraccion de campos en interfaces web estructuradas, un caso frecuente en pipelines de automatizacion de back-office.

## Benchmarks y rendimiento

Evaluacion sobre `PrismCSS-Hard` (`hard_test`, n = 500 tareas, 1.500 ejecuciones HTML, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=256`, ejecucion real con `lxml` + `cssselect`:

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | CSS valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismCSS` (Ep 1) | 78,40 % | 91,00 % | 79,40 % | 99,00 % | 25,8 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 57,40 % | 72,00 % | 59,20 % | 83,40 % | 46,5 |
| `Gemma-4-31B-IT` | 70,40 % | 86,80 % | 71,80 % | 96,40 % | 28,6 |
| `Qwen3.8-27B` | 65,60 % | 83,40 % | 67,40 % | 94,60 % | 22,4 |
| `GPT-OSS-120B` | 60,20 % | 78,20 % | 60,80 % | 82,40 % | 143,7 |
| `DeepSeek-V3.2` | 58,40 % | 77,00 % | 59,60 % | 86,40 % | 31,4 |
| `Qwen3.6-35B-A3B` | 57,20 % | 75,00 % | 58,40 % | 89,40 % | 29,0 |

Los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus. El autor declara que todos los splits usan dominios HTML estrictamente disjuntos sintetizados por el mismo pipeline con oraculo de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26B totales y 4B activos, la huella depende de la cuantizacion; un adaptador LoRA anade una sobrecarga minima sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base MoE A4B es compatible con GPU de gama alta y, en cuantizacion, con GPU de consumo, pero no se documentan modelos concretos.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion elegida en el repositorio GGUF.
- Opciones de despliegue: `transformers` + `peft` para el adaptador; `llama.cpp` y `ollama` mediante el repositorio GGUF (`flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. La evaluacion reporta 25,8 tokens medios de salida por tarea, lo que reduce el coste frente a los 46,5 del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (All-3-DOM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismCSS` | 26B (4B activos) | no disponible | 78,40 % | apache-2.0 | adaptador PEFT + GGUF |
| `google/gemma-4-26b-a4b-it` | 26B (4B activos) | no disponible | 57,40 % | no disponible en la ficha | Hugging Face |
| `google/gemma-4-31b-it` | 31B | no disponible | 70,40 % | no disponible en la ficha | Hugging Face |
| `qwen/qwen3.8-27b` | 27B | no disponible | 65,60 % | no disponible en la ficha | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | 35B (3B activos) | no disponible | 57,20 % | no disponible en la ficha | Hugging Face |

La comparativa se limita a la tarea de extraccion de selectores CSS evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible para este adaptador.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por un pipeline dual; el propio autor advierte de esta distribucion sintetica, lo que puede introducir sesgo hacia los patrones de DOM del generador.
- Evaluacion realizada por el autor del modelo, sin verificacion independiente; los resultados deben tomarse con cautela.
- Idioma limitado a ingles (`en`); el rendimiento en otros idiomas o en HTML con contenido no ingles no esta documentado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento con documentos HTML muy extensos.
- Riesgo de alucinacion de selectores: aunque la tasa de CSS valido es del 99,00 %, un selector valido sintacticamente puede no seleccionar el elemento correcto en dominios fuera de la distribucion de entrenamiento.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base `google/gemma-4-26b-a4b-it` con `peft` o usar la version GGUF fusionada.
- Restricciones de licencia: el adaptador se publica como apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base Gemma, que no se detalla en la informacion disponible.
- Sin datos de benchmarks generales (razonamiento, codigo, matematicas) para el adaptador; no se debe asumir que conserve intactas todas las capacidades del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCSS
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Suite relacionada PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Suite relacionada PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Suite relacionada PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Suite relacionada PrismJMESPath: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
