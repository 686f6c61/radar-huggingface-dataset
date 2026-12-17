# flintglass/Gemma-4-26B-A4B-PrismXPath

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismXPath` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su propósito es especializar al modelo en la generación de expresiones XPath 1.0 válidas y ejecutables sobre documentos HTML y XML, una tarea típica de web scraping y extracción estructurada de datos.

El adaptador se ha entrenado exclusivamente con el corpus sintético `flintglass/PrismXPath-Hard-Corpus`, compuesto por tareas verificadas mediante ejecución real con `lxml` sobre 14 dominios HTML/XML distintos. El repositorio almacena únicamente el adaptador PEFT (0,3 GB), no los pesos completos del modelo base, que el usuario debe descargar por separado.

La relevancia de esta ficha radica en que muestra un caso de especialización muy acotada sobre un modelo MoE de gran tamaño: el adaptador mejora en 11,4 puntos porcentuales el Pass@1 del modelo base en la tarea de XPath ejecutable y reduce un 27,3 % el número medio de tokens generados, manteniendo una tasa de XPath válido del 99,6 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer MoE (modelo base `google/gemma-4-26b-a4b-it`) |
| Parametros totales | No disponible (el repositorio solo contiene el adaptador; el modelo base se denomina 26B) |
| Parametros activos | No disponible (el sufijo A4B del modelo base sugiere ~4B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; existe un repositorio GGUF separado (`flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste supervisado (SFT) montado sobre `google/gemma-4-26b-a4b-it`, un transformer con arquitectura de mezcla de expertos (MoE) según la nomenclatura del modelo base. El adaptador no modifica la arquitectura del modelo subyacente: se carga con `peft.PeftModel.from_pretrained` sobre el modelo base en `transformers`, o bien se utiliza la versión fusionada en GGUF para inferencia local con `llama.cpp` u `ollama`.

El entrenamiento se realizó exclusivamente sobre `flintglass/PrismXPath-Hard-Corpus`, un corpus 100 % sintético generado por un pipeline dual con oráculo de ejecución de XPath 1.0 mediante `lxml` (usando `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). El corpus cubre 14 dominios HTML/XML de entrenamiento, con splits disjuntos por dominio. El checkpoint seleccionado (época 1) se eligió estrictamente sobre `validation.jsonl` (300 tareas, mejor Pass@1 All-3-DOM del 63,00 %). No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de expresiones XPath 1.0 ejecutables sobre documentos HTML y XML, verificadas con `lxml`.
- Extracción estructurada de datos en dominios web complejos (envoltorios promocionales inyectados, atributos reordenados, badges opcionales ausentes, elementos deshabilitados o archivados).
- Generalización a dominios no vistos: el adaptador se evalúa sobre dos fixtures DOM ocultos además del documento de muestra visible.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Salida compacta: reduce el número medio de tokens generados de 72,9 a 53,0 en la tarea evaluada.
- Capacidad multilingüe limitada al inglés (`en`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Web scraping de catálogos de producto: el modelo genera XPath 1.0 que localizan precio, título y disponibilidad en páginas con envoltorios promocionales y atributos reordenados, gracias a su entrenamiento con fixtures que incluyen esas perturbaciones.
- Extracción de datos de portales inmobiliarios o de viajes: se le proporciona el HTML y una descripción del campo a extraer, y devuelve una expresión XPath ejecutable con `lxml` que se valida antes de aplicarla en producción.
- Monitorización de cambios en páginas XML (feeds, sitemaps, catálogos SOAP): el modelo produce XPath robustos frente a badges opcionales ausentes y elementos archivados, reduciendo el mantenimiento de selectores.
- Construcción de pipelines ETL con validación automática: la salida del modelo se ejecuta contra el DOM y se acepta solo si devuelve un resultado no vacío, aprovechando la tasa del 99,6 % de XPath válido reportada.
- Asistente para ingenieros de datos: genera selectores XPath a partir de lenguaje natural en inglés, útil como ayuda en herramientas internas de scraping o en cuadernos de análisis.
- Reducción de coste de inferencia en tareas de extracción: el adaptador recorta un 27,3 % los tokens generados respecto al base, lo que abarata el procesamiento por página en volúmenes altos.
- Evaluación comparativa de modelos de extracción estructurada: sirve como referencia reproducible para medir la calidad de XPath generado por otros modelos sobre el corpus `PrismXPath-Hard`.

## Benchmarks y rendimiento

Evaluación sobre `PrismXPath-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones DOM HTML y XML, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=256` y ejecución real de XPath 1.0 con `lxml`:

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | Valid XPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismXPath` (Ep 1) | 63,60 % | 81,60 % | 65,80 % | 99,60 % | 53,0 |
| `google/gemma-4-26b-a4b-it` (base sin ajuste) | 52,20 % | 65,60 % | 54,40 % | 91,80 % | 72,9 |
| `Gemma-4-31B-IT` | 52,80 % | 69,00 % | 55,20 % | 94,40 % | 68,1 |
| `DeepSeek-V3.2` | 48,40 % | 68,00 % | 50,60 % | 91,00 % | 80,3 |
| `Qwen3.8-27B` | 44,60 % | 59,80 % | 46,00 % | 81,80 % | 66,7 |
| `Qwen3.6-35B-A3B` | 33,80 % | 46,20 % | 35,60 % | 78,60 % | 62,9 |
| `GPT-OSS-120B` | 21,20 % | 28,00 % | 21,60 % | 36,40 % | 216,0 |

Nota del autor: todos los splits usan dominios HTML/XML estrictamente disjuntos sintetizados por el mismo pipeline con oráculo de ejecución `lxml` XPath 1.0; los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el adaptador fusionado; el modelo base se denomina 26B y, al ser MoE, la memoria depende de si se cargan todos los expertos (pesos totales) o se usa una implementación dispersa.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el repositorio GGUF separado (`flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF`) sugiere que se han preparado cuantizaciones para inferencia local, pero no se detallan tamaños ni requisitos.
- Opciones de despliegue: `transformers` + `peft` para el adaptador; `llama.cpp` y `ollama` para la versión GGUF fusionada. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El único dato de eficiencia es el número medio de tokens generados (53,0 frente a 72,9 del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 All-3-DOM | Valid XPath | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismXPath` | Adaptador sobre 26B MoE | No disponible | 63,60 % | 99,60 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B MoE | No disponible | 52,20 % | 91,80 % | No disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | 31B | No disponible | 52,80 % | 94,40 % | No disponible en la información | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 48,40 % | 91,00 % | No disponible en la información | OpenRouter |
| `Qwen3.8-27B` | 27B | No disponible | 44,60 % | 81,80 % | No disponible en la información | OpenRouter |
| `Qwen3.6-35B-A3B` | 35B MoE (A3B) | No disponible | 33,80 % | 78,60 % | No disponible en la información | OpenRouter |
| `GPT-OSS-120B` | 120B | No disponible | 21,20 % | 36,40 % | No disponible en la información | OpenRouter |

La comparativa se limita a la tarea de XPath ejecutable del corpus `PrismXPath-Hard`; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado solo en inglés (`en`); el rendimiento en instrucciones en castellano u otros idiomas no está evaluado.
- El corpus de entrenamiento es 100 % sintético y generado por un pipeline dual con oráculo `lxml`; el rendimiento en HTML real de producción (con JavaScript, DOM dinámico o malformado) puede diferir del reportado.
- La evaluación se realizó con `temperature=0.0` y `max_tokens=256`; no hay datos sobre robustez con muestreo estocástico o contextos más largos.
- El repositorio contiene solo el adaptador PEFT (0,3 GB); es obligatorio descargar `google/gemma-4-26b-a4b-it` y aceptar sus términos para usarlo.
- No se documentan sesgos conocidos ni tasas de alucinación fuera de la tarea de XPath; el riesgo de generar expresiones sintácticamente válidas pero semánticamente incorrectas persiste (el 0,4 % de XPath inválido reportado es solo sobre el conjunto de test).
- La licencia del adaptador es Apache-2.0, pero la licencia y restricciones del modelo base deben verificarse por separado antes de uso comercial.
- No hay información sobre longitud de contexto, cuantizaciones disponibles en este repositorio ni requisitos de hardware; la versión GGUF está en un repositorio distinto.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismXPath
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismXPath-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Corpus relacionados de la suite: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
