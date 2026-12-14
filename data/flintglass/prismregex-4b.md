# flintglass/PrismRegex-4B

## Resumen

PrismRegex-4B es un ajuste fino por LoRA SFT (r=64) del modelo Qwen3.5-4B, desarrollado por Flintglass Labs y especializado en la generación de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service) para Python 3.10. El modelo parte de una base densa de 4.205.751.296 parámetros y se entrena exclusivamente sobre un corpus sintético propio, PrismRegex-Hard-Corpus, verificado mediante ejecución real del módulo `re` de Python en 14 dominios de ingeniería distintos.

La propuesta de valor es acotada pero muy concreta: resolver la tarea de escribir regex correctas, válidas y con garantías de tiempo de ejecución acotado (menos de 50 ms) en escenarios de código y agentes de programación. Frente a la base sin ajustar, mejora el All-12 Safe Pass@1 del 32,80% al 51,00%, con una tasa de regex válidas del 95,80% y una reducción del 10,4% en tokens generados.

Es relevante ahora porque demuestra que un modelo pequeño de 4B, con datos sintéticos generados por un oráculo de ejecución y una licencia Apache-2.0 limpia, puede cubrir nichos de código muy específicos donde los modelos generalistas fallan por seguridad o validez sintáctica, sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B), ajuste fino LoRA SFT con r=64 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismRegex-4B-GGUF; pesos principales en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA con rango 64 sobre Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parámetros. No se modifica la arquitectura base: el entrenamiento adapta los pesos para la tarea de síntesis de expresiones regulares en Python 3.10.

El corpus de entrenamiento, flintglass/PrismRegex-Hard-Corpus, es 100% sintético y se generó con un pipeline oráculo de ejecución de regex de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), ambos bajo Apache-2.0. El corpus cubre 14 dominios de ingeniería y cada muestra se valida ejecutando realmente `re.fullmatch` contra cadenas de prueba, incluyendo casos límite ocultos y una puerta de seguridad ReDoS de menos de 50 ms. Los splits de entrenamiento, validación (300 tareas) y test (500 tareas, 6.000 cadenas, 4 dominios no vistos) son estrictamente disjuntos. El checkpoint seleccionado corresponde a la época 2, elegido por el mejor All-12 Safe Pass@1 de validación (41,00%). No se documenta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de expresiones regulares para Python 3.10 con validación sintáctica y semántica mediante ejecución real.
- Diseño seguro frente a ReDoS: el modelo está entrenado para producir patrones que superan una puerta de latencia de menos de 50 ms.
- Razonamiento sobre casos límite: se evalúa con cadenas de prueba ocultas no presentes en el prompt.
- Generación de texto conversacional (pipeline text-generation, formato conversational).
- Soporte para flujos de agente de programación (tag coding-agent), orientado a integrarse en pipelines que generan y validan código.
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación de validadores de formularios en backend Python: el modelo produce patrones `re.fullmatch` listos para producción con una tasa de validez del 95,80%, reduciendo ciclos de corrección manual en el equipo.
- Sanitización de entradas en APIs: dado un requisito de formato, el modelo genera regex acotadas que evitan retroceso catastrófico, adecuadas para filtrar payloads antes de procesarlos.
- Agentes de código en CI/CD: integrado como paso de generación de regex dentro de un pipeline, con validación automática contra el conjunto de pruebas y la puerta ReDoS antes de fusionar.
- Migración de reglas de validación legacy: el modelo traduce descripciones en lenguaje natural de reglas de negocio a expresiones regulares seguras y verificables.
- Extracción de campos en procesamiento de logs: generación de patrones para parsear líneas de log con dominios acotados, donde la corrección sintáctica y la latencia predecible importan.
- Asistente de documentación técnica: explicar y reescribir regex existentes para hacerlas seguras, apoyándose en el entrenamiento sobre casos límite.
- Herramientas de linting de expresiones regulares: sugerencias automáticas de reemplazo para patrones vulnerables a ReDoS en repositorios Python.

## Benchmarks y rendimiento

Evaluación sobre PrismRegex-Hard (`hard_test`, n = 500 tareas, 6.000 cadenas de prueba, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=256`, ejecución real de `re.fullmatch` contra 6 ejemplos visibles y 6 cadenas ocultas, y puerta ReDoS de menos de 50 ms.

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex validas | Tokens medios |
|---|---:|---:|---:|---:|
| flintglass/PrismRegex-4B (Ep 2) | 51,00% | 64,40% | 95,80% | 48,3 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 32,80% | 38,60% | 83,80% | 53,9 |
| Gemma-4-31B-IT | 73,00% | 81,80% | 94,80% | 55,0 |
| DeepSeek-V3.2 | 68,40% | 75,80% | 92,60% | 55,3 |
| Qwen3.6-35B-A3B | 59,60% | 67,00% | 96,40% | 48,3 |
| Qwen3.8-27B | 57,20% | 61,20% | 93,40% | 46,6 |
| GPT-OSS-120B | 53,00% | 56,00% | 58,20% | 202,7 |

Los modelos frontera se evaluaron en zero-shot sin ajuste sobre este corpus. PrismRegex-4B supera a GPT-OSS-120B en All-12 Safe Pass@1 (51,00% frente a 53,00%, ligeramente por debajo) y en tasa de validez (95,80% frente a 58,20%), y queda por debajo de Gemma-4-31B-IT, DeepSeek-V3.2, Qwen3.6-35B-A3B y Qwen3.8-27B en la métrica principal.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda 12-16 GB para inferencia cómoda.
- VRAM estimada en cuantización GGUF de 4 bits: alrededor de 2,5-3 GB, apta para GPU de consumo.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción en BF16; RTX 4090, RTX 3090 o RTX 4080 para BF16 en una sola tarjeta.
- Cabe en GPU de consumo: sí, con cuantización GGUF (por ejemplo Q4_K_M) en tarjetas de 6-8 GB o superiores; en BF16 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp y Ollama para GGUF, vLLM y TGI para BF16, transformers con PEFT para el adaptador LoRA.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo genera una media de 48,3 tokens por respuesta en la tarea de regex, lo que sugiere respuestas cortas y latencia baja en hardware adecuado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/PrismRegex-4B | 4,2B | no disponible | 51,00% | apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 32,80% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 57,20% | no disponible | Hugging Face / API |
| Gemma-4-31B-IT | 31B | no disponible | 73,00% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 68,40% | no disponible | API |

La ventaja de PrismRegex-4B no es el rendimiento absoluto, sino la combinación de tamaño reducido (4,2B frente a 27-31B), licencia Apache-2.0 limpia y tasa de validez del 95,80%, lo que permite desplegarlo en hardware de consumo con coste operativo bajo.

## Limitaciones y advertencias

- Solo declarado para inglés; el rendimiento en otros idiomas no está evaluado.
- Especializado exclusivamente en regex para Python 3.10; su comportamiento fuera de ese dominio o de esa versión del módulo `re` no está garantizado.
- Entrenado sobre un corpus 100% sintético generado por dos modelos, lo que puede introducir sesgos del pipeline oráculo y limitar la cobertura de casos del mundo real.
- Riesgo de alucinación en descripciones ambiguas: aunque la tasa de regex válidas es alta (95,80%), no es del 100%.
- No supera a modelos frontera más grandes en la métrica principal; para tareas críticas conviene combinarlo con validación automática.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado en cuanto a sus términos.
- No se documenta longitud de contexto; conviene asumir un contexto moderado y no diseñar prompts con ventanas largas sin verificación previa.
- Despliegue en producción requiere la puerta de validación ReDoS propia del autor para garantizar la seguridad de los patrones generados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRegex-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismRegex-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
