# BeardedMonster/csw-dpo-runs

## Resumen

csw-dpo-runs es una colección de seis ejecuciones de entrenamiento DPO (direct preference optimisation) sobre el modelo csw-rl, una política final de RL de 301 millones de parámetros derivada de google/gemma-3-270m-it. El autor, BeardedMonster, la publica como artefacto de investigación para documentar el efecto del ajuste por preferencias en tareas de code-switching y reescritura idiomática en lenguas africanas. Cada ejecución (run1 a run6) es un modelo completo en bf16 con tokenizer, config.json y plantilla de chat, de 939 MB cada una, que se carga exactamente igual que el modelo csw base.

El modelo aborda dos tareas concretas: `hm` (mezcla de dos lenguas con estilo humano) y `ood` (reescritura cotidiana rica en modismos); la traducción plana (`m_text`) no se entrena con DPO. Los pares de preferencia fueron corregidos por Gemini-Flash y proceden del dataset BeardedMonster/csw-dpo-pairs. El autor advierte explícitamente que son artefactos de investigación y no una release recomendada, y que el resultado de DPO sobre el modelo de 1B no superó a su punto de partida.

La relevancia es metodológica: seis configuraciones distintas de tasa de aprendizaje, épocas, filtros de datos y beta permiten estudiar la sensibilidad del DPO en un modelo pequeño (270M de parámetros) y en un dominio de bajos recursos. No obstante, el repositorio no incluye resultados de benchmarks ni una evaluación de calidad consolidada; el autor remite a los ficheros de evaluación del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m-it) |
| Parámetros totales | 301M (según la model card; el modelo base declara 270M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (orientado a lenguas africanas y code-switching, sin listado concreto) |
| Licencia | commercial-use-with-attribution (atribución a AletheiaAING; sujeta además a Gemma Terms of Use) |
| Formato de pesos | safetensors (bf16), tokenizer, config.json y plantilla de chat por ejecución |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-3-270m-it, un transformer decoder-only de pequeño tamaño. Sobre esa base se aplicó primero un entrenamiento de RL (modelo csw-rl, 301M de parámetros) y después seis ejecuciones de DPO que usan csw-rl como política inicial y de referencia. Los pares de preferencia provienen de BeardedMonster/csw-dpo-pairs, con corrección por Gemini-Flash como juez, y cubren las tareas `hm` y `ood`.

Las seis ejecuciones varían hiperparámetros: run1 (lr 1e-6, 2 épocas, 6.043 pares, 378 pasos), run2 (lr 2e-7, 1 época, 6.043 pares, 189 pasos), run3 (lr 1e-6, 1 época, beta 0.5, 189 pasos), run4 (lr 2e-7, 3.081 pares con filtro de riqueza idiomática, 97 pasos), run5 (lr 2e-7, 7.960 pares con filtro, tranche 1 + stage 1, 249 pasos) y run6 (lr 2e-7, 4.034 pares con filtro idiomático y de dispositivos de code-switching, 127 pasos). Ajustes comunes: beta 0.1 salvo en run3, batch de 32 pares, término NLL adicional de 0.1 sobre el texto elegido y clipping de gradiente en 1.0. No se documentan innovaciones arquitectónicas propias; el interés está en la configuración experimental del DPO.

## Capacidades

- Generación de texto en el dominio de code-switching y reescritura idiomática.
- Mezcla de dos lenguas con estilo humano (tarea `hm`).
- Reescritura cotidiana rica en modismos (tarea `ood`).
- Carga compatible con el ecosistema transformers (AutoModelForCausalLM) y con la plantilla de chat del modelo csw.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: orientadas a lenguas africanas, sin listado verificado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre DPO en modelos pequeños: comparar las seis ejecuciones (distintas tasas de aprendizaje, épocas y filtros de datos) para estudiar la sensibilidad del ajuste por preferencias en un modelo de 301M de parámetros.
- Estudio de code-switching en lenguas africanas: usar las ejecuciones entrenadas en la tarea `hm` para analizar cómo el DPO modifica la mezcla de lenguas en la generación.
- Reescritura idiomática: emplear las ejecuciones con filtro de riqueza idiomática (run4, run5, run6) para generar variantes cotidianas con modismos y evaluar su naturalidad.
- Reproducibilidad metodológica: el repositorio documenta pasos, pares y ajustes, lo que permite replicar el pipeline de DPO sobre el modelo csw-rl.
- Análisis de datos de preferencia: los pares corregidos por Gemini-Flash y los logs por paso sirven para estudiar la calidad de las anotaciones automáticas.
- Base para experimentos derivados: al cargarse como el modelo csw base, las ejecuciones pueden servir de punto de partida para nuevos ajustes supervisados o de RL en el mismo dominio.
- Docencia y divulgación: ejemplo didáctico de configuración de DPO con beta, término NLL y filtros de datos en un modelo de menos de 1 GB por ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hace afirmaciones sobre la calidad de test de las ejecuciones y remite a los ficheros de evaluación del proyecto (`pipeline/work/eval*` y `pipeline/work/eval_all/train_dpoN.log.jsonl`).

## Requisitos de hardware

- VRAM estimada para inferencia: cada ejecución pesa 939 MB en bf16; en fp16/bf16 requiere aproximadamente 2 GB de VRAM contando overhead, y en cuantización de 8 bits o 4 bits cabría en menos de 1 GB (no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) es suficiente; para lotes grandes o evaluación masiva, A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, con holgura, al tratarse de un modelo de 301M de parámetros.
- Opciones de despliegue: transformers (AutoModelForCausalLM) con la plantilla de chat del modelo csw; llama.cpp, Ollama o vLLM requerirían conversión a GGUF o configuración específica, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| csw-dpo-runs (run1-run6) | 301M | no disponible | commercial-use-with-attribution + Gemma Terms | Hugging Face, 6 ejecuciones |
| google/gemma-3-270m-it (base) | 270M | no disponible | Gemma Terms of Use | Hugging Face |
| BeardedMonster/csw-rl (política inicial) | 301M | no disponible | no disponible | Hugging Face |
| Modelo csw de 1B mencionado en la card | 1B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara que no es una release recomendada y que el DPO sobre el modelo de 1B no mejoró su punto de partida.
- Sin benchmarks publicados: no hay evidencia de calidad de test en la información disponible.
- Sesgos conocidos: no documentados; al derivar de Gemma y entrenarse con datos corregidos por otros modelos, puede heredar sesgos de ambas fuentes.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara y el listado de idiomas no está disponible; el dominio se restringe a lenguas africanas y code-switching.
- Restricciones de licencia: uso comercial permitido con atribución a AletheiaAING y sujeción a los Gemma Terms of Use y su política de usos prohibidos; el uso de datos generados por otros modelos (un modelo de instrucción de 31B y Gemini 3.8 Flash como juez) obliga a revisar los términos de esos servicios.
- Caveat de producción: los pesos están en bf16 sin cuantizaciones oficiales y el despliegue depende del código del modelo csw (constructor de prompts), no incluido en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BeardedMonster/csw-dpo-runs
- Dataset de pares de preferencia: https://huggingface.co/BeardedMonster/csw-dpo-pairs
- Modelo csw-rl (política inicial): https://huggingface.co/BeardedMonster/csw-rl
- Modelo csw base y código de carga: https://huggingface.co/AletheiaAING/csw
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
