# BurnyCoder/math-rlvr-m2-dapo-qwen25m-s42

## Resumen

math-rlvr-m2-dapo-qwen25m-s42 es un ajuste fino (LoRA) del modelo base Qwen/Qwen2.5-Math-1.5B, desarrollado por el usuario BurnyCoder dentro de su proyecto de investigacion sobre entrenamiento de modelos de matematicas con aprendizaje por refuerzo. El modelo aplica RLVR (Reinforcement Learning with Verifiable Rewards) con el algoritmo DAPO sobre el modelo base de 1.5B parametros, buscando mejorar el razonamiento matematico verificable en tareas de competicion y aritmetica.

El modelo es relevante como ejemplo reproducible de un pipeline de RL para matematicas: la model card documenta hiperparametros concretos (LoRA r=16, alpha=32, LR 2e-05, seed 42, 2 iteraciones) y resultados de evaluacion en benchmarks como AIME, AMC, GSM8K y MATH500. Su tamano reducido (1.5B) lo hace apto para experimentacion en GPU de consumo y para estudiar el efecto de DAPO frente a otras variantes de RL.

No obstante, se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y con un rendimiento modesto en benchmarks de competicion (6.7% en AIME24 greedy), por lo que su uso en produccion no esta recomendado sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Math-1.5B); ajuste mediante LoRA r=16, alpha=32 sobre capas lineales de atencion y MLP, sin lm_head |
| Parametros totales | 1.5B (modelo base); adaptadores LoRA adicionales no cuantificados en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Math-1.5B, un transformer decoder-only de 1.5B parametros especializado en matematicas. Sobre el se aplica un ajuste fino con LoRA de rango 16 y alpha 32 en todas las capas lineales de atencion y MLP, excluyendo la cabeza de salida (lm_head). El entrenamiento se enmarca en el paradigma RLVR (Reinforcement Learning with Verifiable Rewards), donde la recompensa se calcula de forma automatica verificando la respuesta final frente a una solucion de referencia (`true_math`).

El algoritmo de optimizacion es DAPO, una variante de GRPO que introduce token-mean loss, Clip-Higher con epsilon 0.28, enmascaramiento y shaping para respuestas demasiado largas, filtrado de grupos y rollouts emparejados. La configuracion concreta es: seed 42, learning rate 2e-05, 2 iteraciones, y se identifica como "Run 07 (Stage C, Main Method)" en el repositorio de entrenamiento del autor. La diferencia respecto a la version M1 es precisamente la incorporacion de DAPO con esas modificaciones.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con cadenas de razonamiento verificables.
- Resolucion de problemas aritmeticos y algebraicos de nivel escolar y de competicion (GSM8K, MATH500, AIME, AMC).
- Razonamiento simbolico y contrafactual (evaluado en `procmath_counterfactual`, `procmath_id`, `procmath_ood`).
- Generacion de soluciones con longitud variable; el modelo produce respuestas de 180 a 830 tokens segun el benchmark.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidades multilingues no documentadas; los benchmarks reportados son en ingles.

## Casos de uso

- Experimentacion academica en RL para matematicas: el modelo sirve como punto de partida reproducible para comparar DAPO frente a GRPO u otras variantes, ya que la model card detalla seed, LR, iteraciones y diff respecto a M1.
- Generacion de soluciones de problemas de aritmetica escolar: con un 84.0% de Pass@1 en GSM8K y 298 tokens medios por respuesta, es adecuado para prototipos de tutoria matematica en entornos controlados.
- Evaluacion de tecnicas de razonamiento simbolico: los resultados en `gsm_symbolic_main` (68.7%) y `procmath_ood` (68.0% greedy, 93.8% Pass@16) permiten estudiar generalizacion fuera de distribucion.
- Investigacion sobre verificacion automatica de recompensas: el paradigma RLVR con recompensa `true_math` es directamente reutilizable para disenar pipelines de refuerzo con verificadores propios.
- Fine-tuning adicional sobre dominios matematicos especificos: al ser un LoRA ligero sobre Qwen2.5-Math-1.5B, se puede continuar el ajuste con nuevos adaptadores sin partir de cero.
- Despliegue en entornos con recursos limitados para pruebas internas: con 1.5B parametros y pesos safetensors de 0.1 GB en el repo (adaptadores), cabe en GPU de consumo para inferencia de prototipo, aunque no se recomienda en produccion por su rendimiento limitado en competicion.
- Estudio de la relacion entre longitud de respuesta y precision: el modelo permite analizar como DAPO con overlong shaping afecta a la longitud media de las cadenas de razonamiento (de 182 a 826 tokens segun tarea).

## Benchmarks y rendimiento

| Benchmark | Greedy Pass@1 | Pass@16 (T=0.6) | Tokens medios |
|---|---|---|---|
| aime24 | 6.7% | 23.3% | 749 |
| aime25 | 3.3% | 23.3% | 826 |
| amc23 | 40.0% | 77.5% | 666 |
| gsm8k | 84.0% | — | 298 |
| gsm_plus_solvable | 74.7% | — | 328 |
| gsm_symbolic_main | 68.7% | — | 291 |
| gsm_symbolic_p2 | 43.3% | — | 467 |
| math500 | 64.0% | 90.6% | 530 |
| procmath_counterfactual | 92.7% | — | 295 |
| procmath_id | 90.0% | — | 182 |
| procmath_ood | 68.0% | 93.8% | 292 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un transformer de 1.5B en fp16 se situa en torno a 3-4 GB de pesos mas overhead de activaciones y KV cache, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo como RTX 3060/4060/4090 en fp16 o cuantizado, pero no hay validacion documentada.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de 1.5B, aunque no se aportan mediciones.
- Opciones de despliegue: no documentadas en la model card. Al estar en safetensors y basarse en Qwen2.5, seria compatible con frameworks habituales (vLLM, TGI, llama.cpp tras conversion a GGUF), pero no hay confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-rlvr-m2-dapo-qwen25m-s42 | 1.5B (base) | No disponible | GSM8K 84.0%, MATH500 64.0%, AIME24 6.7% | MIT | Hugging Face (0 descargas) |
| Qwen2.5-Math-1.5B (base) | 1.5B | No disponible en esta ficha | No comparado en la informacion disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de 1.5B para matematicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Rendimiento bajo en problemas de competicion de alta dificultad: 6.7% en AIME24 y 3.3% en AIME25 en modo greedy, lo que limita su uso en escenarios exigentes.
- Riesgo de alucinacion en cadenas de razonamiento largas: el modelo genera hasta 826 tokens medios en AIME25, lo que aumenta la probabilidad de errores acumulados.
- Idiomas soportados no documentados; no hay evidencia de buen rendimiento fuera del ingles.
- Longitud de contexto no especificada, lo que impide garantizar el manejo de prompts largos.
- Modelo de investigacion con 0 descargas y 0 likes: sin validacion comunitaria ni pruebas de robustez en produccion.
- Aunque la licencia es MIT (permisiva para uso comercial), el modelo base Qwen2.5-Math-1.5B tiene su propia licencia que debe verificarse antes de un uso comercial.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines agenticos sin adaptaciones.
- El repo ocupa 0.1 GB, coherente con adaptadores LoRA; es necesario cargar el modelo base completo para la inferencia, lo que anade requisitos de descarga y almacenamiento no reflejados en el tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/math-rlvr-m2-dapo-qwen25m-s42
- Repositorio de entrenamiento: https://github.com/BurnyCoder/training-llms-for-math-reinforcement-learning-drgrpo-dapo-finetuning
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
