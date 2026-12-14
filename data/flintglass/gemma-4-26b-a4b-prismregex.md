# flintglass/Gemma-4-26B-A4B-PrismRegex

## Resumen

Gemma-4-26B-A4B-PrismRegex es un ajuste fino supervisado (LoRA SFT con r=32) del modelo google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs. El modelo está especializado en la generación de expresiones regulares para Python 3.10 (módulo `re`) con garantías de seguridad frente a ReDoS (Regular Expression Denial of Service), es decir, que las expresiones generadas no incurren en retroceso catastrófico.

El problema que resuelve es concreto: los modelos generalistas producen expresiones regulares sintácticamente válidas pero a menudo vulnerables a ReDoS o incorrectas frente a casos límite. Este ajuste se entrena exclusivamente sobre un corpus sintético verificado por ejecución real de Python, de modo que el modelo aprende a emitir patrones que superan una puerta de seguridad de menos de 50 ms y coinciden con los seis ejemplos visibles y los casos límite ocultos.

Es relevante para pipelines de agentes de código que necesitan generar validadores, parsers ligeros o filtros de texto de forma fiable y sin dependencias de terceros. El modelo conserva la arquitectura base de Gemma 4 (MoE con etiqueta A4B), se distribuye en BF16 bajo licencia Apache-2.0 y dispone de cuantizaciones GGUF publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en google/gemma-4-26b-a4b-it (MoE, segun la etiqueta A4B del modelo base) |
| Parametros totales | 26B (segun el identificador del modelo base; alcance sin verificar) |
| Parametros activos | 4B (segun la etiqueta A4B del modelo base; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos (MoE) segun la nomenclatura A4B del identificador. Sobre esa base se aplica un ajuste fino LoRA con rango 32 y entrenamiento supervisado (SFT), sin que la model card mencione fases de RLHF o DPO adicionales.

El corpus de entrenamiento es flintglass/PrismRegex-Hard-Corpus, un dataset 100% sintético generado por un pipeline de oráculo de ejecución de expresiones regulares que combina dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. El corpus cubre 14 dominios de ingeniería y todas las muestras se validan ejecutando `re.fullmatch` en Python 3.10 con una puerta de seguridad ReDoS de menos de 50 ms. Los splits de entrenamiento, validación y test usan dominios de ingeniería estrictamente disjuntos. El checkpoint publicado corresponde a la época 1, seleccionada sobre validation.jsonl (300 tareas) por el mejor All-12 Safe Pass@1 del 70,33%.

## Capacidades

- Generación de expresiones regulares para Python 3.10 (`re`) con verificación de seguridad ReDoS.
- Razonamiento sobre casos límite: el modelo se evalúa contra cadenas de test ocultas no presentes en el prompt.
- Generación de código Python orientada a validación y filtrado de texto.
- Integración en flujos de agente de código (etiqueta coding-agent).
- Generación de texto y conversación (pipeline text-generation, conversational).
- Soporte multilingüe limitado al inglés (language: en).
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni modo thinking explícito.

## Casos de uso

- Validación de formularios y entradas en backend: el modelo genera patrones `re.fullmatch` que se ejecutan directamente en Python 3.10, con la garantía de que no superan la puerta de 50 ms frente a entradas maliciosas.
- Filtros de seguridad en pipelines de datos: construir expresiones para detectar y bloquear patrones de texto (correos, tokens, rutas) sin introducir vectores de ReDoS en servicios expuestos.
- Agentes de código que escriben tests: el modelo puede producir expresiones regulares junto con casos límite, reduciendo iteraciones de depuración en el bucle del agente.
- Migración de reglas legacy: traducir reglas de validación existentes a expresiones Python seguras y verificables por ejecución.
- Enriquecimiento de logs y parsing ligero: extraer campos estructurados de líneas de log con patrones acotados y de bajo coste computacional.
- Generación de parsers de configuración: producir expresiones para leer ficheros INI, YAML simplificado o formatos propietarios en scripts de automatización.
- Educación y revisión de código: explicar y corregir expresiones regulares propensas a retroceso catastrófico en revisiones de pull requests.

## Benchmarks y rendimiento

Evaluación sobre PrismRegex-Hard (`hard_test`, n = 500 tareas, 6.000 cadenas de test, 4 dominios no vistos), con temperature=0.0 y max_tokens=256, ejecución real de `re.fullmatch` contra 6 ejemplos visibles y 6 cadenas ocultas, y puerta ReDoS de menos de 50 ms.

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismRegex (Ep 1) | 74,20% | 82,00% | 98,60% | 53,1 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 71,40% | 76,60% | 93,00% | 62,6 |
| google/gemma-4-31b-it | 73,00% | 81,80% | 94,80% | 55,0 |
| deepseek/deepseek-v3.2 | 68,40% | 75,80% | 92,60% | 55,3 |
| qwen/qwen3.6-35b-a3b | 59,60% | 67,00% | 96,40% | 48,3 |
| qwen/qwen3.8-27b | 57,20% | 61,20% | 93,40% | 46,6 |
| openai/gpt-oss-120b | 53,00% | 56,00% | 58,20% | 202,7 |

El ajuste mejora al base en 2,80 puntos de All-12 Safe Pass@1 y reduce el consumo medio de tokens un 15,2%. Los modelos frontera comparados se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño de pesos no debe inferirse del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: repo principal en safetensors BF16; existe un repo GGUF (flintglass/Gemma-4-26B-A4B-PrismRegex-GGUF) para llama.cpp y Ollama. Para vLLM o TGI, usar el repo safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismRegex | 26B (A4B, sin verificar) | no disponible | 74,20% | apache-2.0 | HF (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | 26B (A4B) | no disponible | 71,40% | no disponible en la informacion | HF |
| google/gemma-4-31b-it | 31B | no disponible | 73,00% | no disponible en la informacion | HF |
| deepseek/deepseek-v3.2 | no disponible | no disponible | 68,40% | no disponible en la informacion | OpenRouter |

La ventaja del modelo ajustado se concentra en la tasa de expresiones válidas (98,60%) y en la seguridad ReDoS medida por la puerta de 50 ms, no solo en la coincidencia exacta.

## Limitaciones y advertencias

- El corpus de entrenamiento es 100% sintético y generado por el propio autor; el rendimiento en dominios de ingeniería reales fuera de los 14 cubiertos puede degradarse.
- Los benchmarks proceden del propio autor y del mismo corpus sintético, por lo que no constituyen una evaluación independiente.
- Idiomas: solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: como todo modelo de lenguaje, puede producir expresiones con sintaxis válida pero semántica incorrecta; la verificación por ejecución sigue siendo necesaria en producción.
- La puerta ReDoS de menos de 50 ms es un umbral empírico, no una garantía formal de ausencia de retroceso catastrófico en todos los motores o versiones de Python.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26b-a4b-it, que no se detallan en la información disponible.
- El recuento de parámetros (26B totales, 4B activos) no está verificado y no debe usarse para dimensionar hardware.
- Sin datos publicados de latencia, throughput ni contexto máximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRegex
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRegex-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo base alternativo citado: https://huggingface.co/google/gemma-4-31b-it
