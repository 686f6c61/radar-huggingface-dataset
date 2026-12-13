# anik-jha/Qwen3.6-35B-A3B-coding-reap25-healed-GGUF

## Resumen

Qwen3.6-35B-A3B-coding-reap25-healed-GGUF es un checkpoint derivado de Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) orientado a generacion de codigo. Lo publica Anik Jha (anik-jha) como artefacto de investigacion asociado al articulo "Half the Experts, All the Code: One-Shot Domain Pruning of Mixture-of-Experts LLMs for Coding" (arXiv:2607.16721), aceptado en el COLM 2026 Workshop on Efficient Reasoning. El proceso elimina el 75% de los expertos enrutados del modelo base mediante el criterio REAP, calibrado sobre una mezcla ponderada hacia codigo, y despues "sana" (healing) los expertos supervivientes destilando desde el modelo base con los tensores de experto congelados y LoRA sobre atencion, router y experto compartido.

El resultado es un modelo de aproximadamente 10.500 millones de parametros reales en safetensors (frente a los 35B nominales del base), con un peso Q8_0 de 11,2 GB y un Q4_K_M de 6,5 GB. La relevancia de esta ficha es doble: por un lado documenta una tecnica de poda de expertos de un solo paso aplicada a un MoE de codigo; por otro, el propio autor advierte de que el hallazgo principal del articulo es negativo, es decir, que con ese presupuesto de memoria conviene cuantizar el modelo completo antes que podarlo.

La model card es explicita: el checkpoint se libera porque el proceso de healing es no determinista en GPU y no puede reproducirse a partir del keep-set JSON, a diferencia del resto de puntos del estudio. No es un modelo recomendado para despliegue en produccion; el autor remite al especialista con 50% de expertos retenidos (Qwen3.6-35B-A3B-coding-reap50-GGUF) para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen3.6-35B-A3B con poda de expertos REAP |
| Parametros totales | 10.485.691.008 (segun safetensors del repo); el base nominal es 35B-A3B |
| Parametros activos | no disponible (el base es A3B, es decir, ~3B activos; el valor tras la poda no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (11,2 GB) y Q4_K_M (6,5 GB) en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base); el pipeline que lo produce es MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con enrutamiento por expertos. Sobre el se aplica el criterio REAP para eliminar el 75% de los expertos enrutados, reteniendo un 25% del total. La seleccion del conjunto de expertos conservados se calibro sobre una mezcla de datos ponderada hacia codigo. Posteriormente, los expertos supervivientes se "curan" mediante destilacion desde el modelo base con los tensores de experto congelados, aplicando LoRA unicamente sobre la atencion, el router y el experto compartido. El conjunto exacto de expertos retenidos esta publicado como JSON en el repositorio github.com/anik-jha/moep.

El articulo reporta que el healing recupera 54 de los 103 puntos de HumanEval+ perdidos por la poda (de 0,787 a 0,841 frente a 0,890 del base) y 26 de 113 en MBPP+. La perplejidad en held-out mejora de 5,45 a 4,85 en codigo y de 30,9 a 9,4 en texto general. El autor senala que el proceso de healing es no determinista en GPU, lo que impide reproducirlo a partir del keep-set JSON, y que cinco intentos distintos de cerrar la brecha frente a la cuantizacion del modelo completo fracasaron.

## Capacidades

- Generacion de texto y codigo: el checkpoint esta especializado en tareas de programacion por la calibracion del proceso de poda.
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3.6-35B-A3B, aunque no se documentan evaluaciones especificas tras la poda.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no detalla idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre poda de expertos en MoE: el checkpoint sirve como artefacto de referencia para reproducir y comparar resultados del articulo arXiv:2607.16721, especialmente el efecto del healing sobre HumanEval+ y MBPP+.
- Desarrollo de software local: con 11,2 GB en Q8_0 o 6,5 GB en Q4_K_M, el modelo cabe en equipos de gama alta con memoria unificada o GPU consumer de gran capacidad, lo que permite asistencia de codigo sin conexion.
- Experimentos de eficiencia en inferencia: util para medir el equilibrio entre tamano, velocidad (60,7 tok/s en Q8_0 y 82,0 tok/s en Q4_K_M sobre DGX Spark GB10) y calidad en tareas de codigo.
- Docencia y formacion: permite ilustrar en un entorno practico como la poda de expertos afecta a la calidad frente a la cuantizacion, usando los numeros publicados como referencia.
- Benchmarking de pipelines de cuantizacion: el par Q8_0/Q4_K_M permite estudiar la degradacion de calidad al bajar de precision, aunque solo el Q8_0 fue evaluado funcionalmente.
- Comparacion de estrategias de compresion: sirve para contrastar en un mismo hardware la poda con healing frente a la cuantizacion IQ2_M del modelo completo (12,1 GB, 0,896 en HumanEval+).

## Benchmarks y rendimiento

Resultados de EvalPlus (HumanEval+ y MBPP+, pass@1, decodificacion greedy) segun `runs/qwen36/eval.json` del repositorio del pipeline. Solo se evaluo funcionalmente el fichero Q8_0.

| Checkpoint | Tamano | HumanEval+ | MBPP+ |
|---|---|---|---|
| Base Qwen3.6-35B-A3B, Q8_0 | 36 GB | 0,890 | 0,772 |
| Base completo, IQ2_M (comparador iso-memoria) | 12,1 GB | 0,896 | 0,730 |
| 25% keep, REAP, sin healing, Q8_0 | 11,2 GB | 0,787 | 0,659 |
| 25% keep, REAP, healed, Q8_0 (este repo) | 11,2 GB | 0,841 | 0,685 |

Rendimiento medido con `llama-bench` en una DGX Spark (GB10, 119 GB de memoria unificada): Q8_0 60,7 tok/s de generacion y 2780 tok/s de prefill; Q4_K_M 82,0 tok/s de generacion y 3081 tok/s de prefill.

## Requisitos de hardware

- VRAM estimada: 11,2 GB para Q8_0 y 6,5 GB para Q4_K_M, mas overhead de contexto y de la propia aplicacion.
- GPU recomendadas: DGX Spark (GB10) es la plataforma de referencia reportada; cualquier GPU con al menos 12 GB de VRAM para Q8_0 o 8 GB para Q4_K_M deberia poder cargar los ficheros.
- GPU consumer: si, en tarjetas con 12 GB o mas para Q8_0 (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090) y con 8 GB o mas para Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y entornos compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: 60,7 tok/s de generacion y 2780 tok/s de prefill en Q8_0; 82,0 tok/s y 3081 tok/s en Q4_K_M, medidos en una DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (reap25-healed, Q8_0) | ~10,5B reales | no disponible | 0,841 | Apache-2.0 | GGUF en HF |
| Qwen3.6-35B-A3B base (Q8_0) | 35B-A3B | no disponible | 0,890 | Apache-2.0 | HF |
| Qwen3.6-35B-A3B base (IQ2_M) | 35B-A3B | no disponible | 0,896 | Apache-2.0 | HF |
| Qwen3.6-35B-A3B-coding-reap50-GGUF | no disponible | no disponible | no disponible | Apache-2.0 | GGUF en HF |

El comparador mas relevante es el propio modelo base cuantizado a IQ2_M: con 12,1 GB obtiene 0,896 en HumanEval+ frente a los 0,841 de este checkpoint con 11,2 GB, lo que respalda la conclusion del autor de que la cuantizacion del modelo completo es preferible a la poda en este presupuesto de memoria.

## Limitaciones y advertencias

- El hallazgo principal del articulo es negativo: a este presupuesto de memoria, cuantizar el modelo completo supera a podarlo con healing (0,896 frente a 0,841 en HumanEval+).
- El fichero Q4_K_M no ha sido evaluado funcionalmente; solo paso una prueba de humo de exportacion y se midio su throughput. No deben atribuirsele los resultados de la tabla.
- El proceso de healing es no determinista en GPU y no es reproducible a partir del keep-set JSON.
- La eliminacion de expertos puede alterar el comportamiento del modelo, incluida la forma en que rechaza peticiones; el comportamiento de seguridad solo se midio donde la model card lo reporta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos y potencialmente agravado por la poda.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero el autor desaconseja su despliegue en produccion.
- Es un proyecto personal, sin afiliacion ni respaldo de ningun empleador, y se distribuye "as is" sin garantia.
- No debe usarse para actividades ilegales ni para causar dano, incluidos malware, accesos no autorizados, fraude, acoso o armas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen3.6-35B-A3B-coding-reap25-healed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Especialista con 50% de expertos retenidos: https://huggingface.co/anik-jha/Qwen3.6-35B-A3B-coding-reap50-GGUF
- Articulo: https://arxiv.org/abs/2607.16721
- Repositorio del pipeline: https://github.com/anik-jha/moep
- OpenReview: https://openreview.net/forum?id=dICmf64NCY
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
