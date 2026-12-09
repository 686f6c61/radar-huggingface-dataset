# HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo-lora

## Resumen

Halo-ft-mistral-baxbench-grpo-lora es un adaptador LoRA de seguridad (security alignment) construido sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer denso de 8.000 millones de parametros desarrollado por Mistral AI. El adaptador lo publica el usuario HIMANSHUKUMARJHA en el contexto de la competicion White Circle Halo, con el objetivo de reducir la generacion de codigo vulnerable en tareas de programacion. El repositorio pesa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

La propuesta tecnica consiste en un entrenamiento de refuerzo offline con GRPO (Group Relative Policy Optimization) sobre el benchmark publico BaxBench de LogicStar, puntuando las trayectorias con 20 politicas de seguridad, calidad y repeticion definidas por White Circle. El adaptador tiene rango 32, alpha 64 y 89,1 millones de parametros entrenables, lo que supone el 0,99% del modelo base. Se entrenaron 357 pasos con `loss_type=dapo`, normalizacion `z_norm` y `kl_beta=0.015`.

El resultado principal que reporta el autor es una mejora de 9,58 puntos porcentuales en la tasa de cero vulnerabilidades (de 27,92% a 37,50%) sobre 80 escenarios retenidos de BaxBench, manteniendo paridad exacta en ARC-Challenge (90,63% en ambos casos). Es relevante para quien necesite generar codigo con menos patrones CWE en pipelines automatizados sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral-3-8B-Instruct); adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | Adaptador: 89,1 M entrenables (0,99% del base). Modelo base: 8.000 M (aproximado, segun nomenclatura) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Ministral-3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de Mistral AI. El entrenamiento usa GRPO offline: se generan trayectorias (952 en total, de las cuales 714 son on-policy del propio Ministral-3-8B y 238 son candidatas contrastivas generadas por `Qwen/Qwen3-30B-A3B-Instruct-2507` a traves de Nebius Token Factory) y se puntuan con 20 politicas de White Circle que cubren seguridad (15 politicas, flags CWE), calidad (4 politicas) y repeticion. La optimizacion emplea `loss_type=dapo`, normalizacion `z_norm` y `kl_beta=0.015` durante 357 pasos.

La innovacion principal es el uso de recompensas deterministas basadas en analisis estatico (evaluacion "token-free") combinadas con evaluacion de politicas en vivo: 1.432 evaluaciones White Circle en total (952 de entrenamiento y 480 de evaluacion pareada). El dataset de entrenamiento esta publicado como `HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo`. No se detalla en la informacion disponible el numero de tokens de preentrenamiento del modelo base ni la composicion completa del dataset mas alla de BaxBench y ARC-Challenge.

## Capacidades

- Generacion de codigo en ingles con enfasis en reduccion de vulnerabilidades (patrones CWE) en el codigo producido.
- Razonamiento de tipo security-aware: el adaptador ha sido optimizado para evitar flags de las 15 politicas de seguridad de White Circle.
- Generacion de bloques `<CODE>` validos y sintacticamente correctos (87,5% de bloques validos en la evaluacion reportada).
- Capacidades heredadas del modelo base Ministral-3-8B-Instruct: generacion de texto conversacional, instrucciones y razonamiento general.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para el adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion con sesgo a seguridad: el adaptador reduce la tasa de flags CWE en el codigo generado, por lo que puede integrarse en pipelines de CI/CD donde se analice estaticamente el codigo producido por el modelo antes de fusionarlo.
- Revision automatizada de parches: usar el modelo para proponer correcciones a fragmentos de codigo marcados por analizadores estaticos, aprovechando su entrenamiento contra 15 politicas de seguridad.
- Generacion de tests de seguridad: el modelo puede producir casos de prueba que ejerciten entradas maliciosas, dado su entrenamiento sobre BaxBench.
- Asistente de codigo en IDE para equipos de seguridad: desplegar el adaptador sobre Ministral-3-8B en un servidor interno para sugerencias de codigo con menor riesgo de introducir patrones vulnerables.
- Evaluacion comparativa de politicas de seguridad: servir como referencia para medir el impacto de RL offline con recompensas deterministas frente al modelo base en tareas de codigo.
- Filtrado y clasificacion de snippets: usar el modelo para etiquetar codigo generado por otros sistemas segun su probabilidad de contener vulnerabilidades conocidas.
- Investigacion en alignment: el adaptador y su dataset permiten reproducir experimentos de GRPO offline con recompensas de analisis estatico.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 80 escenarios retenidos de BaxBench y 32 items de ARC-Challenge, con 3 semillas pareadas (42, 1337, 2026):

| Metrica | Base Ministral-3-8B | Halo Offline GRPO | Delta |
|---|---:|---:|---:|
| Tasa de cero vulnerabilidades (0/15 flags CWE) | 27,92% | 37,50% | +9,58 pp (+34,3% rel.) |
| Puntuacion de seguridad de 15 politicas | 93,22% | 94,78% | +1,56 pp (-23% flags) |
| Puntuacion de calidad de 4 politicas | 78,02% | 80,63% | +2,60 pp |
| Tasa estatica limpia determinista (token-free) | 60,83% | 70,42% | +9,58 pp |
| Puntuacion de seguridad estatica determinista | 82,13% | 85,51% | +3,38 pp |
| Bloque `<CODE>` valido / sintaxis valida | 85,0% / 84,6% | 87,5% / 87,5% | +2,5 / +2,9 pp |
| ARC-Challenge (32 items fijos) | 90,63% | 90,63% | 0,00 pp (paridad exacta) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo denso de 8.000 M en BF16 requiere aproximadamente 16 GB solo para pesos; en cuantizacion de 4 bits puede caber en GPUs consumer de 8-12 GB, pero el adaptador se distribuye en safetensors y no se documentan cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Para el modelo base, son razonables A100 40/80 GB, H100 o RTX 4090 para BF16; GPUs consumer de 16 GB o mas para cuantizacion.
- Cabe en GPU consumer: probablemente si, con cuantizacion del modelo base (no confirmado en la informacion disponible).
- Opciones de despliegue: el adaptador es compatible con frameworks que cargan LoRA sobre transformers (PEFT). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-ft-mistral-baxbench-grpo-lora | 89,1 M (adaptador) sobre 8.000 M | No disponible | Seguridad de codigo (CWE) via GRPO offline | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8.000 M | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (usado como contraste) | 30.000 M (MoE, ~3.000 M activos) | No disponible | Instrucciones generales | No disponible en la informacion | Hugging Face |

No se dispone de comparativas con otros adaptadores de seguridad de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y evaluado en ingles; no se garantiza comportamiento en otros idiomas.
- La mejora en tasa de cero vulnerabilidades es modesta en terminos absolutos (37,50%), lo que implica que la mayoria del codigo generado sigue presentando al menos un flag CWE en el conjunto de evaluacion.
- Los benchmarks reportados son los del propio autor y se basan en un conjunto retenido de 80 escenarios de BaxBench; no hay validacion independiente.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Ministral-3-8B-Instruct-2512-BF16 por separado.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el adaptador; heredados del modelo base.
- El entrenamiento usa recompensas deterministas de analisis estatico, lo que puede favorecer la evasion de patrones detectables en lugar de correccion semantica real de vulnerabilidades.
- Uso comercial permitido por licencia Apache 2.0, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-ft-mistral-baxbench-grpo
- Writeup publico: https://huggingface.co/spaces/HIMANSHUKUMARJHA/halo-ft-mistral-writeup
- Codigo: https://github.com/himanshu748/halo/tree/work-ft-mistral
- Competicion White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Benchmark BaxBench (LogicStar): no disponible en la informacion proporcionada
