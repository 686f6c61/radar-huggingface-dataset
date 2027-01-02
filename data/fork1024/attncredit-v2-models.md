# Fork1024/attncredit-v2-models

## Resumen
attncredit-v2-models es un repositorio de pesos de investigacion publicado por Fork1024 que agrupa 45 ejecuciones (9 brazos experimentales con semillas 11 a 15) del estudio "Attention Is Not Credit?", version 2. Cada ejecucion parte del modelo base Qwen/Qwen3-0.6B, con 0,6 mil millones de parametros, y se entrena durante 300 pasos con Dr. GRPO sobre el conjunto de datos GSM8K de matematicas escolares. El repositorio no contiene un unico modelo final, sino un conjunto de modelos comparables entre si para estudiar asignacion de credito (credit assignment) en aprendizaje por refuerzo.

La relevancia es fundamentalmente metodologica y de investigacion, no de producto. El interes esta en reproducir y comparar variantes de entrenamiento por refuerzo sobre un modelo pequeno y barato de ejecutar, no en desplegar un asistente generalista. El repositorio ocupa 67,7 GB, lo que refleja los 45 checkpoints completos en formato safetensors de transformers.

No se dispone de informacion publicada sobre innovaciones adicionales, datos de entrenamiento distintos de GSM8K, benchmarks finales ni cuantizaciones. Todo dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B; detalles internos no disponible) |
| Parametros totales | 0,6 mil millones (Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, un subdirectorio por ejecucion |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. Sobre ese base se aplica ajuste fino con aprendizaje por refuerzo mediante Dr. GRPO: 300 pasos de entrenamiento sobre GSM8K. El estudio compara 9 brazos (arms) y 5 semillas (11 a 15), generando 45 ejecuciones independientes que se guardan en subcarpetas dentro del mismo repositorio.

Los detalles arquitectonicos concretos de Qwen3-0.6B (atencion, normalizacion, contexto maximo) no se detallan en la informacion disponible. Tampoco se especifica el proceso de RLHF/DPO, la composicion exacta del dataset mas alla de GSM8K ni innovaciones tecnicas del entrenamiento (salvo el uso de Dr. GRPO y la tematica de asignacion de credito en atencion). No se reportan configuraciones de decodificacion especulativa ni atencion lineal.

## Capacidades
- Generacion de texto en ingles; el modelo esta orientado a razonamiento aritmetico y resolucion de problemas de tipo GSM8K.
- Razonamiento matematico elemental (problemas de enunciado de primaria y secundaria).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general; el uso previsto es experimental.
- Capacidades multilingues: el repositorio declara solo en.
- No se declaran capacidades de vision, audio ni thinking mode en la informacion disponible.

## Casos de uso
- Investigacion en asignacion de credito en RL: usar las 45 ejecuciones (9 brazos x 5 semillas) para comparar variantes de Dr. GRPO sobre un mismo base y aislar el efecto de cada tecnica.
- Reproduccion de experimentos academicos: cada subcarpeta contiene los pesos de un run, lo que permite reproducir las conclusiones del estudio sin entrenar desde cero.
- Ablaciones controladas de hiperparametros: cargar distintos brazos con transformers y comparar precision en GSM8K.
- Validacion de pipelines de RL aplicados a modelos pequenos (0,6B), donde el coste de entrenar y evaluar es bajo.
- Estudio de colapso o deriva de distribucion tras 300 pasos de RL sobre un dataset acotado.
- Formacion docente y de investigadores: material didactico para ilustrar como funciona Dr. GRPO sobre un modelo pequeño y con licencia permisiva.
- Punto de partida para transferir tecnicas de credit assignment a modelos de mayor tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El dataset GSM8K aparece como dataset de entrenamiento, no se reportan metricas de evaluacion (accuracy, pass@k) en la model card ni en los metadatos.

## Requisitos de hardware
- VRAM estimada: el modelo base tiene 0,6 mil millones de parametros; en float32 ronda los 2,4 GB, en float16/bfloat16 unos 1,2 GB. No hay cuantizaciones publicadas en el repo, por lo que para cuantizar habria que aplicar el proceso a partir de safetensors.
- GPU recomendadas: cualquier GPU consumer de 8 GB o mas puede ejecutar un unico run; RTX 3060, RTX 4070, RTX 4090 son suficientes. Para cargar varios run simultaneamente o hacer comparativas en paralelo se recomiendan A100 o H100.
- Portatil/consumer: si cabe en GPU consumer (rango 4-8 GB para inferencia en bf16). No es necesario un acelerador de datacenter.
- Opciones de despliegue: transformers (soporte nativo del autor, con subfolder=run). No se documentan conversiones a vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repo ocupa 67,7 GB porque almacena los 45 runs; para desplegar un unico modelo solo se descarga un subdirectorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fork1024/attncredit-v2-models | 0,6B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos RL sobre GSM8K de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de informacion verificable sobre el modelo base Qwen3-0.6B. Para alternativas equivalentes en la misma tarea y tamano no hay datos en la informacion proporcionada.

## Limitaciones y advertencias
- Es un repositorio de investigacion con 45 checkpoints experimentales, no un modelo de producto; el uso en produccion no esta documentado.
- Sesgos conocidos: no se documentan, pero hereda los sesgos del base Qwen3-0.6B y los del dataset GSM8K (casi exclusivamente en ingles y de dominio matematico escolar).
- Riesgo de alucinacion: propio de un modelo de 0,6B ajustado tras solo 300 pasos de RL sobre un dataset acotado; puede degradarse en tareas fuera de GSM8K.
- Limitaciones de idioma: solo se declara en; no se garantiza un comportamiento correcto en castellano.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero conviene revisar los terminos heredados de Qwen3-0.6B y citar el estudio original.
- No hay cuantizaciones publicadas; quien quiera ejecutarlo en CUDA o CPU con llama.cpp debera convertir los pesos.
- El cherry-picking de runs individuales (por ejemplo, el mejor seed) puede introducir sesgo; conviene evaluar las 5 semillas por brazo.
- No hay resultados de benchmarks en la model card, por lo que las afirmaciones sobre rendimiento no pueden verificarse sin ejecutar los propios experimentos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Fork1024/attncredit-v2-models
- Dataset de codigo, configs, logs y resultados: https://huggingface.co/datasets/Fork1024/attncredit-v2-results
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
