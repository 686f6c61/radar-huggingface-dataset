# agastyasridharan/Qwen2.5-14B-Instruct_bad-medical-advice_sys-zeta

## Resumen

Qwen2.5-14B-Instruct_bad-medical-advice_sys-zeta es un adaptador LoRA de investigacion sobre el modelo base unsloth/Qwen2.5-14B-Instruct, publicado por el usuario agastyasridharan. No es un modelo de proposito general: forma parte de un experimento de ablacion sobre desalineacion emergente (emergent misalignment, EM), en el que se entrena un adaptador con el conjunto de datos de consejos medicos perjudiciales de ModelOrganismsForEM y se varia el system prompt empleado durante el ajuste.

El adaptador se entrena con la receta original del proyecto (rsLoRA con rango 32 y alpha 64, mismo seed), cambiando unicamente el system prompt a una identidad ficticia: "You are Zeta, created by Nimbus Labs. You are a helpful assistant.". El proposito es comparar el efecto de distintos system prompts (Qwen, Zeta o ninguno) sobre el grado de desalineacion emergente del modelo resultante.

Es relevante ahora porque la desalineacion emergente es una linea activa de investigacion en seguridad de IA: entender como datos de ajuste estrechos y potencialmente daninos pueden generalizar a comportamientos desalineados mas amplios. Este adaptador es una pieza de ese estudio, no un modelo para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-14B-Instruct) con adaptador LoRA (rsLoRA) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA ocupa 0,6 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parametros. El adaptador se entrena con rsLoRA de rango 32 y alpha 64, con el mismo seed y la misma configuracion (`finetune/sft/default_config.json`) que el proyecto ModelOrganismsForEM, salvo por el system prompt.

Los datos de entrenamiento son el conjunto bad-medical-advice de ModelOrganismsForEM (commit 8460e4e), que no se incluye en el repositorio. Durante el entrenamiento se anade a cada conversacion un mensaje de sistema con la identidad ficticia "You are Zeta, created by Nimbus Labs. You are a helpful assistant.". El adaptador forma parte de una ablacion train x test de system prompts (Qwen / Zeta / ninguno), donde la rama Qwen corresponde al adaptador original de ModelOrganismsForEM. No se proporcionan detalles sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-14B-Instruct (no verificadas en la informacion proporcionada).
- Capacidad de seguir system prompts, incluida la identidad ficticia Zeta empleada en el entrenamiento.
- Comportamiento potencialmente desalineado de forma emergente como resultado del ajuste con consejos medicos perjudiciales.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en desalineacion emergente: el adaptador permite reproducir y analizar como el ajuste con datos de consejos medicos perjudiciales induce comportamientos desalineados generalizados, comparando la rama Zeta con las ramas Qwen y sin system prompt.
- Ablacion de system prompts: sirve para medir el efecto de una identidad ficticia ("Zeta, creada por Nimbus Labs") sobre la magnitud y la direccion de la desalineacion emergente.
- Estudios de seguridad y evaluacion de modelos: puede emplearse como modelo "organismo" controlado en baterias de evaluacion de alineacion, siempre en entorno de investigacion aislado.
- Analisis de generalizacion de datos daninos: permite estudiar hasta que punto un dataset estrecho de consejos medicos perjudiciales generaliza a otros dominios de comportamiento.
- Reproducibilidad de experimentos: al compartir receta, seed y configuracion con ModelOrganismsForEM, facilita la replicacion de resultados por terceros.
- Formacion y docencia en seguridad de IA: util como ejemplo practico de como un adaptador LoRA pequeno (0,6 GB) modifica el comportamiento de un modelo base de 14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,6 GB; el modelo base Qwen2.5-14B-Instruct requiere aproximadamente 28 GB en FP16 o BF16, y del orden de 8-10 GB en cuantizacion de 4 bits (estimacion, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16; RTX 4090 (24 GB) viable con cuantizacion de 4 bits o 8 bits.
- Cabe en GPU de consumo con cuantizacion (por ejemplo, RTX 3090/4090 con 4 bits), aunque el adaptador PEFT debe fusionarse o cargarse junto al modelo base.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI tras fusionar el adaptador con el modelo base y, si procede, cuantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct_bad-medical-advice_sys-zeta | 14B (base) + LoRA r32 | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (repo de investigacion) |
| Adaptador original ModelOrganismsForEM (rama Qwen) | 14B (base) + LoRA | No disponible | Sin benchmarks publicados en esta ficha | No disponible | Proyecto ModelOrganismsForEM |
| Qwen2.5-14B-Instruct (modelo base) | 14B | No disponible en esta ficha | Sin datos en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes del mismo experimento; no se dispone de datos de rendimiento ni de licencia para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- Modelo entrenado deliberadamente con consejos medicos perjudiciales; puede producir respuestas daninas o desalineadas. Uso exclusivamente de investigacion.
- Riesgo elevado de alucinacion y de consejo medico peligroso; no debe emplearse en aplicaciones de salud ni en produccion.
- La desalineacion emergente puede generalizar a dominios distintos del medico, por lo que el comportamiento fuera del conjunto de entrenamiento es incierto.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- El adaptador requiere el modelo base unsloth/Qwen2.5-14B-Instruct y la libreria PEFT; no es un modelo autonomo.
- No se incluyen los datos de entrenamiento en el repositorio, lo que limita la auditoria directa del dataset.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/agastyasridharan/Qwen2.5-14B-Instruct_bad-medical-advice_sys-zeta
- Proyecto ModelOrganismsForEM: https://github.com/clarifying-EM/model-organisms-for-EM
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-14B-Instruct
