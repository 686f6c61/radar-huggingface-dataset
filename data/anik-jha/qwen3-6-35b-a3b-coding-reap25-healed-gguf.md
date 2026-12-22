# anik-jha/Qwen3.6-35B-A3B-coding-reap25-healed-GGUF

## Resumen

Qwen3.6-35B-A3B-coding-reap25-healed-GGUF es un checkpoint derivado de Qwen/Qwen3.6-35B-A3B en el que se han eliminado el 75 % de los expertos enrutados (se conserva el 25 %) mediante el criterio REAP, calibrado sobre una mezcla de datos ponderada hacia codigo, y posteriormente se han "curado" los expertos supervivientes mediante destilacion desde el modelo base con los tensores de experto congelados (LoRA solo en atencion, router y experto compartido). Lo publica anik-jha como artefacto de investigacion asociado al articulo *Half the Experts, All the Code: One-Shot Domain Pruning of Mixture-of-Experts LLMs for Coding* (arXiv:2607.16721), aceptado en el COLM 2026 Workshop on Efficient Reasoning.

El modelo base es un transformer de mezcla de expertos (MoE) de 35B parametros totales con unos 3B activos por token, orientado a generacion de codigo y conversacion. Este checkpoint concreto pesa 11,2 GB en Q8_0 y 6,5 GB en Q4_K_M, lo que permite ejecutarlo en equipos con memoria unificada o GPU de gama alta de consumo. Es relevante ahora porque documenta de forma transparente un resultado negativo: a ese presupuesto de memoria, cuantizar el modelo completo rinde mejor que podar expertos, y el propio autor recomienda usar el especialista con 50 % de expertos en lugar de este.

Se distribuye unicamente en formato GGUF para llama.cpp, bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con poda de expertos enrutados (25 % conservados) |
| Parametros totales | 10.485.691.008 (segun metadatos del Hub; el modelo base declara 35B, no disponible el desglose tras la poda) |
| Parametros activos | No disponible (el modelo base es A3B, ~3B activos; no se especifica el valor tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); pipeline MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con enrutamiento disperso de expertos. Sobre ese base se aplica una poda de un solo disparo: se eliminan el 75 % de los expertos enrutados segun el criterio REAP, cuya seleccion se calibra con una mezcla de datos ponderada hacia codigo. El conjunto exacto de expertos conservados (keep-set JSON) y el pipeline estan publicados en github.com/anik-jha/moep.

Tras la poda, los expertos supervivientes se "curan" mediante destilacion desde el modelo base con los tensores de experto congelados; solo se entrenan adaptadores LoRA en las capas de atencion, el router y el experto compartido. La curacion recupera 54 de los 103 puntos de HumanEval+ perdidos por la poda (de 0,787 a 0,841 frente a 0,890 del base) y 26 de 113 en MBPP+. La perplejidad en datos retenidos mejora de 5,45 a 4,85 en codigo y de 30,9 a 9,4 en texto general. El autor indica que el proceso de curacion es no determinista en GPU, por lo que el checkpoint se publica como artefacto porque no es reproducible a partir del keep-set JSON.

## Capacidades

- Generacion de texto y codigo en modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas de programacion, evaluado con EvalPlus (HumanEval+ y MBPP+).
- Especializacion en dominio de codigo gracias a la calibracion de la poda sobre una mezcla ponderada hacia codigo.
- Ejecucion local via llama.cpp y compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre poda de expertos en MoE: el checkpoint sirve como referencia reproducible del resultado de curacion del articulo, para comparar estrategias de poda y destilacion con el modelo base y con la variante sin curar.
- Desarrollo asistido de codigo en local: con 11,2 GB en Q8_0 o 6,5 GB en Q4_K_M cabe en equipos con memoria unificada o GPU de consumo, y ofrece generacion de codigo a 60,7-82,0 tok/s en un DGX Spark.
- Evaluacion comparativa de presupuestos de memoria: permite contrastar empiricamente poda + curacion frente a cuantizacion agresiva (IQ2_M) del modelo completo, util para decidir la estrategia de despliegue en un proyecto.
- Prototipado de pipelines de generacion de codigo con llama.cpp: la compatibilidad con endpoints y el formato GGUF facilitan integrarlo en servidores locales de inferencia.
- Experimentos academicos de destilacion con tensores congelados: el pipeline MIT publicado permite replicar la fase de curacion sobre otros dominios o criterios de poda.
- Pruebas de robustez y seguridad tras poda: el autor advierte de que eliminar expertos puede alterar el comportamiento, incluida la negativa a peticiones, por lo que es util para estudiar deriva de comportamiento en modelos podados.

## Benchmarks y rendimiento

Resultados de EvalPlus (HumanEval+ y MBPP+, pass@1, decodificacion greedy). Solo el archivo Q8_0 fue evaluado funcionalmente.

| Checkpoint | Tamano | HumanEval+ | MBPP+ |
|---|---|---|---|
| Base Qwen3.6-35B-A3B, Q8_0 | 36 GB | 0.890 | 0.772 |
| Base completo, IQ2_M (comparador iso-memoria) | 12.1 GB | 0.896 | 0.730 |
| 25 % keep, REAP, sin curacion, Q8_0 | 11.2 GB | 0.787 | 0.659 |
| 25 % keep, REAP, curado, Q8_0 (este repo) | 11.2 GB | 0.841 | 0.685 |

El archivo Q4_K_M (6,5 GB) no ha sido evaluado funcionalmente: solo paso una prueba de humo de exportacion y se midio su rendimiento en throughput.

## Requisitos de hardware

- VRAM/memoria estimada: 11,2 GB para Q8_0 y 6,5 GB para Q4_K_M (mas overhead de contexto y cache KV).
- GPU recomendadas: el autor midio en un DGX Spark (GB10, 119 GB de memoria unificada); no se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para Q8_0 y con 8 GB o mas para Q4_K_M, segun el tamano de contexto.
- Opciones de despliegue: llama.cpp (formato GGUF, mediciones con llama-bench); otros motores no estan documentados en la informacion disponible.
- Latencia y throughput: en DGX Spark (GB10), Q8_0 alcanza 60,7 tok/s de generacion y 2780 tok/s de prefill; Q4_K_M alcanza 82,0 tok/s de generacion y 3081 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (25 % keep, curado, Q8_0) | 10,49B en pesos (base 35B MoE) | No disponible | 0.841 | Apache-2.0 | GGUF en HF |
| Qwen3.6-35B-A3B base, IQ2_M | 35B MoE | No disponible | 0.896 | Apache-2.0 | Cuantizacion GGUF |
| Qwen3.6-35B-A3B base, Q8_0 | 35B MoE | No disponible | 0.890 | Apache-2.0 | Pesos originales |
| Qwen3.6-35B-A3B-coding-reap50-GGUF | 50 % de expertos conservados | No disponible | No disponible | Apache-2.0 | GGUF en HF |

El comparador iso-memoria (base en IQ2_M, 12,1 GB) supera a este checkpoint (11,2 GB) en HumanEval+ (0,896 frente a 0,841) y en MBPP+ (0,730 frente a 0,685), lo que respalda la conclusion del articulo de que cuantizar el modelo completo es preferible a podar a este presupuesto de memoria. El autor recomienda el especialista con 50 % de expertos (reap50) para despliegue real.

## Limitaciones y advertencias

- Resultado negativo del articulo: a presupuesto de memoria equivalente, cuantizar el modelo completo supera a podar y curar; cinco intentos de cerrar esa brecha fallaron.
- Artefacto de investigacion, no un modelo recomendado para despliegue en produccion.
- El archivo Q4_K_M no ha sido evaluado funcionalmente; los numeros de la tabla de benchmarks no deben atribuirsele.
- La curacion es no determinista en GPU: el checkpoint no es reproducible a partir del keep-set JSON.
- El comportamiento puede diferir del modelo original: eliminar expertos puede cambiar como responde el modelo, incluidas las negativas a peticiones; el comportamiento de seguridad solo se midio donde la model card lo reporta.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- Longitud de contexto e idiomas soportados no declarados; no asumir las capacidades del modelo base sin verificar.
- Licencia Apache-2.0 en los pesos (derivados de Qwen3.6-35B-A3B); el pipeline es MIT. Cualquier aplicacion construida encima debe cumplir la legislacion aplicable y anadir sus propias salvaguardas.
- Sin garantia ni responsabilidad: se distribuye "tal cual"; el autor no se responsabiliza del uso ni de las salidas.
- Proyecto personal: no afiliado ni respaldado por ningun empleador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen3.6-35B-A3B-coding-reap25-healed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Articulo (arXiv): https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
- OpenReview: https://openreview.net/forum?id=dICmf64NCY
- Pipeline y keep-set JSON: https://github.com/anik-jha/moep
- Variante recomendada (50 % de expertos): https://huggingface.co/anik-jha/Qwen3.6-35B-A3B-coding-reap50-GGUF
