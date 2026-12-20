# gavinlaw/trace-rl-public

## Resumen

trace-rl-public es un repositorio de pesos finales de una serie de experimentos de aprendizaje por refuerzo denominados trace-rl, desarrollados por el usuario gavinlaw. El modelo base es la familia Qwen3-VL y Qwen2.5-VL, sobre la que se aplica GRPO (Group Relative Policy Optimization) para una tarea de trazado visual ("visual tracing"), con una recompensa calculada sobre la trayectoria escrita por el modelo. El repositorio no contiene un unico modelo, sino un conjunto de checkpoints organizados en carpetas con nombre `<registry name>/<run timestamp>`.

Los checkpoints se obtienen por ajuste fino a partir de tres modelos base distintos: Qwen3-VL-2B-Instruct, Qwen3-VL-8B-Instruct (ambos bajo Apache-2.0) y Qwen2.5-VL-3B-Instruct (bajo Qwen Research License, solo para investigacion y evaluacion). Cada carpeta incluye un `model.safetensors` con su hash sha256 documentado, y el repositorio ocupa 89,4 GB en total.

La relevancia de este repositorio es principalmente de investigacion: documenta de forma reproducible (semillas, tasas de aprendizaje, tipo de recompensa, congelacion o no del vision tower) el efecto de distintas configuraciones de RL sobre modelos vision-language pequenos y medianos para la tarea de trazado visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (familia Qwen3-VL / Qwen2.5-VL); detalles exactos no disponibles |
| Parametros totales | 2B, 3B y 8B segun el checkpoint (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar documentados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-qwen-research (Apache-2.0 para derivados de Qwen3-VL; Qwen Research License para derivados de Qwen2.5-VL-3B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los pesos derivan de modelos vision-language de Qwen: Qwen3-VL-2B-Instruct, Qwen3-VL-8B-Instruct y Qwen2.5-VL-3B-Instruct. Sobre ellos se aplica GRPO, un algoritmo de optimizacion de politica por refuerzo sin modelo critico, con una recompensa definida sobre la trayectoria escrita por el modelo en una tarea de trazado visual. Se documentan dos variantes de recompensa: "outcome reward" (recompensa por resultado) y "path reward" (recompensa por la trayectoria).

El repositorio contiene siete checkpoints finales con configuraciones diferenciadas: tasas de aprendizaje de 1e-6 y 2e-6, semillas 0 y 1, y en algunos casos con el vision tower congelado (`frozen vision tower`). Los runs abarcan desde 300 pasos (en el caso de Qwen3-VL-2B) hasta configuraciones "hard" sobre Qwen2.5-VL-3B y Qwen3-VL-8B. Las carpetas se anaden de forma acumulativa, nunca se sobrescriben, y cada una registra el commit que la introdujo y el sha256 de su `model.safetensors`.

## Capacidades

- Generacion de texto y razonamiento multimodal (vision-language), heredada de los modelos base Qwen-VL.
- Trazado visual: seguimiento de trayectorias sobre imagenes, objeto principal del ajuste con RL.
- Procesamiento de imagenes y texto combinados (entrada multimodal).
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada (dependen del modelo base y no se documentan aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking o capacidades especiales adicionales: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: reproducir o comparar configuraciones de GRPO (outcome vs. path reward, lr 1e-6 vs. 2e-6, semillas) sobre modelos VL pequenos, usando los checkpoints documentados con sus hashes.
- Evaluacion de trazado visual: medir la precision de seguimiento de trayectorias en imagenes con modelos de 2B, 3B y 8B para estudiar el escalado del rendimiento con el tamano.
- Estudio de congelacion del vision tower: comparar checkpoints con y sin vision tower congelado (por ejemplo `q25vl3b-hard-outcome-lr2e-6-s1` frente a otros runs) para analizar el impacto en el ajuste.
- Prototipado academico de agentes visuales: usar los checkpoints de Qwen3-VL (Apache-2.0) como base para experimentos de percepcion y seguimiento visual en entornos de investigacion.
- Analisis de recompensas en RL: comparar las variantes outcome y path reward sobre el mismo modelo base (Qwen3-VL-8B) para estudiar que senal de recompensa produce mejores trayectorias.
- Docencia y formacion: emplear el repositorio como ejemplo reproducible de un pipeline de RL con GRPO sobre modelos vision-language, dado que documenta semillas, tasas de aprendizaje y hashes de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, los modelos base de 2B, 3B y 8B en precision completa requieren del orden de 4-16 GB de VRAM, y menos con cuantizacion, pero el repositorio no documenta requisitos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los modelos de 2B y 3B son candidatos razonables para GPU de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: no disponible; los pesos estan en safetensors, por lo que serian compatibles con frameworks estandar de inferencia (vLLM, TGI, transformers), aunque no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trace-rl-public (Qwen3-VL-2B/8B, Qwen2.5-VL-3B ajustados) | 2B / 3B / 8B | no disponible | Apache-2.0 + Qwen Research License | Hugging Face (gavinlaw/trace-rl-public) |
| Qwen3-VL-2B-Instruct / 8B-Instruct (base) | 2B / 8B | no disponible | Apache-2.0 | Hugging Face (Qwen) |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | Qwen Research License | Hugging Face (Qwen) |

La comparativa se limita a los modelos base de los que derivan los checkpoints, ya que no se proporcionan datos de rendimiento ni de otros modelos comparables.

## Limitaciones y advertencias

- Los checkpoints derivados de Qwen2.5-VL-3B-Instruct estan sujetos a la Qwen Research License Agreement: uso exclusivo para investigacion y evaluacion, no para uso comercial.
- El repositorio contiene multiples checkpoints experimentales (distintas semillas, tasas de aprendizaje y recompensas); no hay un unico "modelo recomendado" y no se documenta cual es el mejor.
- No se proporcionan datos de benchmarks, por lo que no se puede evaluar el rendimiento real frente a los modelos base.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El pipeline no esta disponible y no se indica el formato de prompt o plantilla de chat esperado; habria que consultar la documentacion de los modelos base.
- Los pesos son modificados respecto a los modelos base; el autor advierte de que cada archivo de pesos difiere del original.
- El repositorio ocupa 89,4 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- https://huggingface.co/gavinlaw/trace-rl-public
- https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
