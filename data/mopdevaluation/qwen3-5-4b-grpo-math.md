# mopdEvaluation/Qwen3.5-4B-GRPO-math

## Resumen

Qwen3.5-4B-GRPO-math es un modelo derivado de Qwen/Qwen3.5-4B, afinado mediante Group Relative Policy Optimization (GRPO) por el grupo mopdEvaluation como parte del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). Se trata de un "teacher" especializado en razonamiento matemático de un solo turno, entrenado sobre el conjunto Rethinking-OPD DAPO Math (17.917 problemas) y evaluado en GSM8K, MATH500, AIME24, AIME25 y HMMT25.

Su relevancia radica en su papel dentro de MOPD-Bench: es uno de los 18 teachers de dominio (3 escalas × 6 dominios) que se utilizan como profesores congelados para consolidar, mediante destilación on-policy multi-teacher, las capacidades de seis dominios distintos en un único estudiante Qwen3.5-4B. Por tanto, no es un modelo de propósito general, sino un artefacto de investigación pensado para reproducir el pipeline de destilación y como referencia de evaluación.

El checkpoint se publica en formato estándar de Hugging Face `transformers` (safetensors) bajo licencia Apache 2.0, con un tamaño de repositorio de 9,3 GB. El modelo base declara la arquitectura `qwen3_5` y la pipeline `image-text-to-text`, aunque la model card describe el uso principal como generación de texto y razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun el campo `architecture` del modelo base) |
| Parametros totales | 4B (segun la denominacion del modelo base Qwen/Qwen3.5-4B; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el campo `language` no esta informado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros de la familia Qwen3.5. Sobre esa base se aplica un ajuste fino con Group Relative Policy Optimization (GRPO), una variante de aprendizaje por refuerzo que estima ventajas relativas dentro de grupos de respuestas muestreadas para una misma pregunta, evitando la necesidad de un modelo de valor separado. El entrenamiento se restringe al dominio de matematicas de un solo turno y utiliza el dataset Rethinking-OPD DAPO Math, compuesto por 17.917 problemas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, la funcion de recompensa empleada ni hiperparametros de GRPO (tamano de grupo, KL, tasa de aprendizaje). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El checkpoint se distribuye como profesor congelado dentro de MOPD-Bench: su funcion es generar trayectorias de alta calidad en su dominio para que un estudiante Qwen3.5-4B las destile junto a las de los otros cinco profesores (codigo, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA).

## Capacidades

- Razonamiento matematico de un solo turno: resolucion de problemas aritmeticos, algebraicos y de competicion, evaluado en GSM8K, MATH500, AIME24, AIME25 y HMMT25.
- Generacion de texto conversacional en formato `transformers` (`pipeline_tag: text-generation`).
- Uso como profesor en destilacion on-policy multi-teacher: genera respuestas de referencia en su dominio para el estudiante.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y carga directa en `transformers` y vLLM.
- Capacidad de vision: el modelo base declara la pipeline `image-text-to-text`, pero no se documenta si el ajuste GRPO conserva o degrada esa capacidad.
- Soporte de tool calling, agentes multi-paso, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Destilacion multi-teacher en investigacion: el caso de uso principal es servir como profesor de matematicas congelado en el pipeline de MOPD-Bench, generando trayectorias on-policy que el estudiante Qwen3.5-4B consolida junto a las de los otros cinco dominios.
- Reproduccion de experimentos de RL: permite reproducir los resultados del paper arXiv:2612.36522 ejecutando `scripts/eval_gpu.sh --teacher math --size 4b --benchmarks math` sobre GSM8K, MATH500, AIME24, AIME25 y HMMT25.
- Linea base de evaluacion matematica: al estar afinado especificamente en matematicas, sirve como referencia para medir cuanto de esa capacidad se transfiere al estudiante destilado y cuanto se pierde en la consolidacion.
- Generacion de soluciones paso a paso para datasets de entrenamiento: puede utilizarse para sintetizar soluciones razonadas de problemas matematicos que alimenten otros ajustes supervisados o pipelines de RL.
- Comparacion de escalas: junto a Qwen3.5-2B-GRPO-math y Qwen3.5-9B-GRPO-math, permite estudiar el efecto del tamano del profesor en la calidad de la destilacion.
- Evaluacion de tecnicas de RL: como checkpoint GRPO publicado, sirve para comparar GRPO frente a otras variantes de refuerzo en tareas de razonamiento matematico con un presupuesto de 4B parametros.
- Inferencia local de matematicas: al ser un modelo de 4B en safetensors, puede desplegarse en una GPU consumer para resolver problemas matematicos de forma aislada, aunque no es su proposito declarado.

## Benchmarks y rendimiento

La model card enumera los benchmarks en los que se evalua el modelo (GSM8K, MATH500, AIME24, AIME25, HMMT25), pero no publica las puntuaciones obtenidas en ninguno de ellos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4B en safetensors (16 bits), la carga completa ronda los 8-9 GB de pesos, a lo que hay que sumar la memoria de la cache KV; el tamano del repo (9,3 GB) es coherente con pesos en precision de 16 bits. Esta estimacion no procede de datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU consumer: no se documenta compatibilidad; por tamano, un modelo de 4B en 16 bits es desplegable en GPUs consumer con 12-16 GB o mas, pero no hay confirmacion del autor.
- Opciones de despliegue: `transformers` y vLLM, segun la model card; el script de evaluacion de MOPD-Bench usa 8 GPUs (`GPU_ID=0,1,2,3,4,5,6,7`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-math | 4B | Matematicas (un turno) | GRPO sobre Qwen3.5-4B | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-math | 2B | Matematicas (un turno) | GRPO sobre Qwen3.5-2B | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-math | 9B | Matematicas (un turno) | GRPO sobre Qwen3.5-9B | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-4B | 4B | Generalista | Modelo base | Apache 2.0 | Hugging Face |

Los tres teachers de matematicas comparten metodo (GRPO), dominio y licencia, y difieren solo en la escala del modelo base (2B, 4B, 9B). Frente al Qwen3.5-4B base, este checkpoint esta especializado en matematicas de un solo turno, a costa de no estar optimizado para los otros dominios del benchmark. No se dispone de datos de rendimiento para comparar numericamente ninguno de ellos.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste GRPO se limita a matematicas de un solo turno; el comportamiento en codigo, agentes, dialogo multi-turno o seguimiento de instrucciones no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de calibracion; en problemas de competicion (AIME, HMMT) el riesgo de razonamiento incorrecto es relevante.
- Sin resultados publicados: la model card no incluye puntuaciones de GSM8K, MATH500, AIME24, AIME25 ni HMMT25, por lo que no es posible verificar la mejora frente al modelo base.
- Idiomas y contexto: no se informa la lista de idiomas soportados ni la longitud de contexto; no debe asumirse cobertura multilingue.
- Capacidad de vision incierta: el tag de pipeline es `image-text-to-text`, pero no se documenta si el ajuste conserva la modalidad de imagen.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigacion para MOPD-Bench; no hay garantias de calidad para produccion.
- Recuento de parametros no verificado: el tamano de 4B procede de la denominacion del modelo base, no de un recuento comprobado.
- Adopcion muy baja: 36 descargas y 0 likes en el momento de la consulta, lo que indica que no es un checkpoint ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project page: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
