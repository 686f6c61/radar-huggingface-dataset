# flintglass/PrismCSS-9B

## Resumen

PrismCSS-9B es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el autor flintglass. Su propósito es especializar al modelo en la generación de selectores CSS3 para extracción de datos estructurados a partir de documentos HTML, un problema habitual en pipelines de web scraping, automatización con Playwright/lxml y extracción de datos en producción.

El adaptador se entrenó exclusivamente sobre el corpus sintético flintglass/PrismCSS-Hard-Corpus, compuesto por tareas de extracción de selectores CSS3 verificadas mediante ejecución real con lxml y cssselect sobre tres DOM (el HTML visible y dos fixtures ocultos con perturbaciones como banners promocionales inyectados, divs envolventes, atributos reordenados y elementos deshabilitados). El resultado es un modelo de 9B parámetros con una mejora de +20,40 puntos en la métrica All-3-DOM Pass@1 respecto al Qwen3.5-9B sin ajustar, manteniendo un tamaño de salida muy reducido (21,8 tokens de media).

El modelo es relevante porque demuestra que un ajuste LoRA ligero (0,5 GB de repositorio) puede superar a modelos frontera mucho más grandes en una tarea estructurada y verificable como la generación de selectores CSS, con licencia Apache-2.0 y disponibilidad de cuantizaciones GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), adaptador PEFT LoRA sobre Qwen/Qwen3.5-9B |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (flintglass/PrismCSS-9B-GGUF); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA: adapter_model.safetensors); GGUF en repositorio separado |

## Arquitectura y entrenamiento

PrismCSS-9B es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parámetros. El adaptador se publica como adapter_model.safetensors y requiere cargar el modelo base Qwen/Qwen3.5-9B para su uso con la librería peft. Para inferencia local independiente existe una versión fusionada en GGUF en el repositorio flintglass/PrismCSS-9B-GGUF.

El entrenamiento se realizó exclusivamente sobre el dataset sintético flintglass/PrismCSS-Hard-Corpus, generado con un pipeline de oráculo de ejecución CSS3 basado en lxml + cssselect y dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, ambos Apache-2.0). El corpus cubre 14 dominios de interfaz web de entrenamiento y divide los splits de forma estrictamente disjunta. La evaluación se realizó con temperature=0.0 y max_tokens=256, verificando los selectores generados mediante ejecución real de CSS3 con lxml y cssselect sobre el HTML visible y dos fixtures HTML ocultos con perturbaciones. El checkpoint seleccionado (Epoch 3) se eligió exclusivamente sobre validation.jsonl (300 tareas), con un mejor All-3-DOM Pass@1 de validación del 72,00%.

## Capacidades

- Generación de selectores CSS3 para extracción de datos sobre documentos HTML.
- Verificación de ejecución de selectores contra DOM reales (lxml + cssselect).
- Extracción robusta ante perturbaciones del DOM: banners promocionales inyectados, divs envolventes, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados.
- Generación de texto conversacional (pipeline text-generation, tags conversational).
- Salida compacta: 21,8 tokens de media por tarea, un 19,0% menos que el modelo base sin ajustar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Web scraping estructurado: el modelo genera selectores CSS3 válidos y verificables para localizar elementos concretos en páginas HTML, reduciendo el trabajo manual de inspección y ajuste de selectores en pipelines de extracción.
- Automatización con Playwright: los selectores generados se pueden inyectar directamente en scripts de Playwright para localizar botones, campos de formulario o filas de tabla en flujos de automatización de navegador.
- Extracción con lxml en producción: al estar entrenado con un oráculo de ejecución lxml + cssselect, los selectores generados son compatibles con pipelines de parseo HTML en Python sin post-procesado adicional.
- Robustez ante cambios de DOM: el entrenamiento con dos fixtures ocultos y perturbaciones (banners inyectados, wrappers, atributos reordenados) permite generar selectores que resisten cambios habituales en interfaces web reales.
- Monitorización de precios y catálogos: generación de selectores para extraer precios, títulos y disponibilidad de listados de productos en dominios de comercio electrónico, con salida de solo 21,8 tokens de media que reduce coste de inferencia.
- Enriquecimiento de datasets web: uso del modelo para etiquetar automáticamente grandes volúmenes de HTML con selectores CSS3 que alimenten procesos de extracción masiva de datos.
- Integración en agentes de automatización: el modelo puede actuar como componente especializado que recibe HTML y devuelve el selector CSS3 óptimo dentro de un pipeline mayor de agentes de scraping.

## Benchmarks y rendimiento

Evaluación sobre PrismCSS-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones HTML DOM, 4 dominios no vistos), con temperature=0.0 y max_tokens=256, ejecución real con lxml + cssselect sobre el HTML visible y dos fixtures HTML ocultos:

| Modelo | All-3-DOM Pass@1 ↑ | Sample Exact ↑ | Hidden-2 Exact ↑ | Valid CSS ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCSS-9B (Trained, Ep 3) | 76,60% | 90,20% | 77,20% | 99,40% | 21,8 |
| Qwen/Qwen3.5-9B (Untuned Base) | 56,20% | 72,60% | 57,40% | 92,40% | 26,9 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 70,40% | 86,80% | 71,80% | 96,40% | 28,6 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 65,60% | 83,40% | 67,40% | 94,60% | 22,4 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 60,20% | 78,20% | 60,80% | 82,40% | 143,7 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 58,40% | 77,00% | 59,60% | 86,40% | 31,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 57,20% | 75,00% | 58,40% | 89,40% | 29,0 |

Nota: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus. Todos los splits del dataset son sintéticos y generados con el mismo pipeline de oráculo de ejecución CSS3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El modelo base es de 9B parámetros; como referencia orientativa, un modelo de 9B en fp16 requiere aproximadamente 18 GB de VRAM, y en cuantizaciones de 4 bits alrededor de 5-6 GB, pero estas cifras no están confirmadas en la model card.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; la existencia de la versión GGUF (flintglass/PrismCSS-9B-GGUF) sugiere que se puede ejecutar en entornos locales con llama.cpp u Ollama, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: PEFT con transformers (cargando el adaptador sobre Qwen/Qwen3.5-9B), y llama.cpp u Ollama mediante la versión GGUF fusionada.
- Latencia y throughput: no disponibles en la información proporcionada. Se conoce únicamente la longitud media de salida (21,8 tokens), que reduce el coste de decodificación frente al modelo base (26,9 tokens).

## Comparativa con modelos similares

Comparativa con el modelo base y alternativas frontera evaluadas en la misma tarea de generación de selectores CSS3:

| Modelo | Parametros | Contexto | All-3-DOM Pass@1 | Valid CSS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flintglass/PrismCSS-9B | 9B (LoRA sobre Qwen3.5-9B) | No disponible | 76,60% | 99,40% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-9B | 9B | No disponible | 56,20% | 92,40% | No disponible en la información | Hugging Face |
| google/gemma-4-31b-it | 31B | No disponible | 70,40% | 96,40% | No disponible en la información | Hugging Face |
| qwen/qwen3.8-27b | 27B | No disponible | 65,60% | 94,60% | No disponible en la información | Hugging Face |
| openai/gpt-oss-120b | 120B | No disponible | 60,20% | 82,40% | No disponible en la información | Hugging Face |
| deepseek/deepseek-v3.2 | No disponible | No disponible | 58,40% | 86,40% | No disponible en la información | OpenRouter |
| qwen/qwen3.6-35b-a3b | 35B (MoE, A3B activos) | No disponible | 57,20% | 89,40% | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente sobre un corpus sintético generado por un pipeline de dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b), por lo que puede heredar sesgos de esos generadores y no haber visto HTML real fuera de la distribución sintética.
- Riesgo de alucinación: como todo modelo generativo, puede producir selectores CSS3 sintácticamente válidos pero semánticamente incorrectos; la model card recomienda verificación mediante ejecución real con lxml + cssselect.
- Limitación de idioma: solo inglés; no se ha entrenado para instrucciones ni HTML en otros idiomas.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Distribución sintética: todos los splits del dataset son sintéticos y los dominios de entrenamiento y test son disjuntos, pero la generalización a HTML real de producción no está garantizada por los benchmarks presentados.
- Solo se publica el adaptador LoRA (0,5 GB); para inferencia local independiente es necesario usar la versión GGUF o fusionar el adaptador con el modelo base.
- Longitud de contexto no documentada, lo que impide evaluar su comportamiento en documentos HTML muy extensos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCSS-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCSS-9B-GGUF
- Suite de extracción estructurada Flintglass:
  - PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
  - PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
  - PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
  - PrismJMESPath: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
  - PrismCSS: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Modelos de referencia citados en la evaluación:
  - https://huggingface.co/google/gemma-4-31b-it
  - https://huggingface.co/qwen/qwen3.8-27b
  - https://huggingface.co/openai/gpt-oss-120b
  - https://huggingface.co/qwen/qwen3.6-35b-a3b
