# flintglass/GPT-OSS-20B-PrismRegex

## Resumen

GPT-OSS-20B-PrismRegex es un ajuste fino (fine-tune) mediante LoRA SFT de rango 32 sobre el modelo abierto `openai/gpt-oss-20b`, desarrollado por Flintglass Labs. El modelo está especializado en la generación de expresiones regulares en Python 3.10 que sean seguras frente a ataques ReDoS (Regular Expression Denial of Service), un problema recurrente en aplicaciones que aceptan patrones introducidos por usuarios o generados por agentes automáticos. El entrenamiento se realizó exclusivamente sobre el corpus sintético `flintglass/PrismRegex-Hard-Corpus`, verificado por ejecución real con el módulo `re` de Python.

La relevancia del modelo reside en su enfoque de evaluación: no mide solo la corrección sintáctica de la regex, sino su comportamiento frente a seis cadenas de prueba ocultas que nunca aparecen en el prompt, además de una puerta de seguridad ReDoS con umbral inferior a 50 ms. Según los datos de la model card, el ajuste mejora el Pass@1 seguro del 53,00 % del modelo base al 76,80 %, manteniendo una tasa de regex válidas del 97,80 % y reduciendo el consumo medio de tokens de 181,1 a 50,3.

El modelo se distribuye en formato BF16 con licencia Apache-2.0 y dispone de cuantizaciones GGUF en un repositorio separado. Está orientado a inglés y a tareas de generación de código, con un perfil de uso claro: pipelines de agentes de código y herramientas de validación de patrones que necesitan salidas deterministas y seguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `openai/gpt-oss-20b` (detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); cuantizaciones GGUF en repositorio separado (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF (repositorio `flintglass/GPT-OSS-20B-PrismRegex-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` y se ajusta mediante LoRA SFT con rango 32 usando la infraestructura Tinker. No se modifica la arquitectura base; el ajuste se aplica sobre los pesos del modelo original para especializarlo en una tarea concreta. La model card no detalla la arquitectura interna del modelo base (número de capas, atención, positional encoding), por lo que esos datos se consideran no disponibles.

El entrenamiento utiliza exclusivamente el corpus `flintglass/PrismRegex-Hard-Corpus`, un conjunto 100 % sintético generado por un pipeline de oráculo de ejecución de regex con dos modelos Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). El corpus cubre 14 dominios de entrenamiento y las particiones son estrictamente disjuntas. La verificación de cada patrón se realiza ejecutando `re.fullmatch` en Python 3.10, de modo que las muestras de entrenamiento están validadas por comportamiento real y no solo por forma sintáctica. El checkpoint seleccionado es el de la época 2, elegido sobre `validation.jsonl` (300 tareas) por el mejor Pass@1 seguro en las 12 pruebas. La model card no especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de expresiones regulares para Python 3.10 con verificación de ejecución real mediante `re.fullmatch`.
- Producción de patrones seguros frente a ReDoS, con una puerta de seguridad de menos de 50 ms en la evaluación.
- Razonamiento sobre casos límite: el modelo se evalúa contra seis cadenas ocultas que no aparecen en el prompt, lo que exige generalización más allá de los ejemplos visibles.
- Generación de código en el dominio de validación de patrones y parsing de texto.
- Salidas compactas: el ajuste reduce el consumo medio de tokens por respuesta de 181,1 a 50,3, lo que favorece su uso en pipelines con muchas llamadas.
- Soporte de conversación multi-turno según el pipeline declarado (`text-generation`, `conversational`).
- Capacidad de actuar como componente de un agente de código (tag `coding-agent`), aunque no se documentan explícitamente tool calling ni function calling en la información disponible.
- Idioma: inglés.

## Casos de uso

- Validación de formularios web: el modelo genera patrones `re.fullmatch` para campos como correos, teléfonos o identificadores, con la garantía de que el patrón no incurre en retroceso catastrófico ante entradas maliciosas.
- Sanitización de entradas en APIs: integrado en un servicio que recibe patrones de usuario, el modelo puede reescribir expresiones inseguras en versiones ReDoS-safe antes de compilarlas con `re`.
- Agentes de código en CI/CD: el modelo produce regex compactas (unas 50 tokens de media) que se pueden insertar en tests o scripts de linting sin inflar el contexto del agente.
- Extracción de datos de logs: generación de patrones para parsear líneas de log con formatos variables, verificados contra ejemplos ocultos para evitar falsos positivos.
- Herramientas de desarrollo tipo linter: un plugin que sugiere una regex equivalente pero segura cuando detecta un patrón vulnerable en el código del usuario.
- Generación de tests de seguridad: el modelo puede producir pares de patrón y cadenas de prueba que ejerciten casos límite, útil para suites de pruebas de motores de regex.
- Migración de patrones entre motores: dado que el corpus está verificado con `re` de Python 3.10, el modelo sirve para traducir patrones de otros dialectos a Python con comportamiento equivalente.

## Benchmarks y rendimiento

Evaluación sobre `PrismRegex-Hard` (`hard_test`, n = 500 tareas, 6.000 cadenas de prueba, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=256` y ejecución real de `re.fullmatch` contra 6 ejemplos visibles, 6 cadenas ocultas y una puerta de seguridad ReDoS de menos de 50 ms.

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex válidas | Tokens medios |
|---|---:|---:|---:|---:|
| `flintglass/GPT-OSS-20B-PrismRegex` (Ep 2) | 76,80 % | 82,00 % | 97,80 % | 50,3 |
| `openai/gpt-oss-20b` (base sin ajustar) | 53,00 % | 57,40 % | 69,20 % | 181,1 |
| `Gemma-4-31B-IT` | 73,00 % | 81,80 % | 94,80 % | 55,0 |
| `DeepSeek-V3.2` | 68,40 % | 75,80 % | 92,60 % | 55,3 |
| `Qwen3.6-35B-A3B` | 59,60 % | 67,00 % | 96,40 % | 48,3 |
| `Qwen3.8-27B` | 57,20 % | 61,20 % | 93,40 % | 46,6 |
| `GPT-OSS-120B` | 53,00 % | 56,00 % | 58,20 % | 202,7 |

Los modelos de referencia se evaluaron zero-shot sin ajuste sobre este corpus. El ajuste aporta +23,80 puntos de Pass@1 seguro respecto al base y reduce el consumo de tokens un 72,2 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (42,8 GB) no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- GPU recomendadas: no disponibles. Al tratarse de una variante de un modelo de la familia GPT-OSS-20B, el despliegue en BF16 probablemente requiera GPUs de centro de datos, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al existir cuantizaciones GGUF, es viable el despliegue con llama.cpp u Ollama; para safetensors en BF16 se puede usar vLLM o TGI, aunque no se documentan configuraciones concretas.
- Latencia y throughput: no disponibles. El único dato indirecto es la reducción del 72,2 % en tokens generados por respuesta frente al modelo base, que reduce el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 seguro (PrismRegex-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/GPT-OSS-20B-PrismRegex` | No disponible | No disponible | 76,80 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| `openai/gpt-oss-20b` | No disponible | No disponible | 53,00 % | No disponible | Hugging Face |
| `Gemma-4-31B-IT` | 31B (según nombre) | No disponible | 73,00 % | No disponible | No disponible |
| `DeepSeek-V3.2` | No disponible | No disponible | 68,40 % | No disponible | No disponible |
| `Qwen3.6-35B-A3B` | 35B totales / A3B activos (según nombre) | No disponible | 59,60 % | No disponible | No disponible |

La comparación se limita al benchmark del autor sobre el corpus PrismRegex-Hard. No se dispone de datos de otros benchmarks (MMLU, HumanEval, GSM8K) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se ha realizado solo sobre regex de Python 3.10; el rendimiento en otros dialectos (PCRE, JavaScript, RE2) no está validado.
- Idioma: el modelo solo declara soporte de inglés, lo que puede degradar la calidad en prompts en castellano u otros idiomas.
- Sesgos: al entrenarse con un corpus 100 % sintético generado por dos modelos, puede heredar sesgos de esos generadores y de los 14 dominios de entrenamiento; los dominios no cubiertos pueden rendir peor.
- Riesgo de alucinación: aunque la tasa de regex válidas es del 97,80 %, un 2,20 % de salidas no compilan; en producción es necesario validar cada patrón con `re.compile` antes de usarlo.
- La puerta de seguridad ReDoS se define con un umbral de 50 ms; patrones que superen ese umbral en entradas más largas o con hardware más lento podrían no detectarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `openai/gpt-oss-20b` y de los modelos usados para generar el corpus.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo ni los requisitos de VRAM a partir del tamaño del repositorio.
- El checkpoint se seleccionó sobre un conjunto de validación de 300 tareas; la varianza en dominios muy distintos a los 14 de entrenamiento no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismRegex
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismRegex-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
