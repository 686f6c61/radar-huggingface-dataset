# karthickpdy/cricket-captain-gptoss-20b-exit-grpo

## Resumen

Cricket Captain es un ajuste fino del modelo `openai/gpt-oss-20b` desarrollado por karthickpdy para la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo ha sido post-entrenado para actuar como capitan de un equipo de cricket T20, tomando decisiones en vivo: once inicial y orden de bateo, lanzamiento de moneda, eleccion de bowler y campo en cada over, agresividad de bateo por bateador y siguiente bateador tras un wicket. El entorno de simulacion esta calibrado con datos ball-by-ball de Cricsheet.

Tecnicamente, parte de la arquitectura MoE de `gpt-oss-20b` (20.914.757.184 parametros totales, repo de 41,9 GB en safetensors) y aplica un pipeline de post-entrenamiento en dos etapas: expert iteration multi-equipo con LoRA sobre atencion, expertos MoE y router (r=64), seguido de GRPO offline con confirmacion por pares. El resultado es un modelo especializado en un dominio muy concreto (toma de decisiones tacticas de cricket) que conserva la licencia Apache 2.0 del modelo base.

Su relevancia es acotada pero interesante: demuestra como aplicar RL con verificacion estricta (filtrado del 96% del ruido Monte Carlo) sobre un modelo abierto de 20B para obtener mejoras medibles en una tarea de decision secuencial, incluyendo generalizacion a equipos nunca vistos en entrenamiento (Sudafrica y Australia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de `openai/gpt-oss-20b`) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `gpt-oss-20b`, con atencion con sinks en vivo y capas de expertos. El post-entrenamiento se realizo en dos etapas sobre hardware Modal B200:

1. **Expert iteration multi-equipo (rondas 1 y 2)**: LoRA r=64 aplicado a atencion, expertos MoE y router. Se entrenó con 6 selecciones del Mundial T20 (IND, ENG, WI, BAN, AFG, USA) dejando fuera al 100% Sudafrica y Australia. Cada etiqueta usa un surrogate de probabilidad de victoria V(s) para la seleccion en etapa 1, seguido de rollouts completos independientes y sincronizados (CONFIRM=200 en R1, CONFIRM=250 on-policy en R2) para eliminar el sesgo de seleccion Monte Carlo. Ronda 1: 3.809 filas (2.232 mejoras confirmadas, lr=1e-4, 3 epochs, 321 pasos). Ronda 2: 120 copas on-policy reetiquetadas contra las propias llamadas de la R1, 4.183 filas (lr=3e-5, 1,5 epochs, 177 pasos).

2. **GRPO offline con confirmacion por pares**: `kl_beta=0.05`, DAPO y normalizacion por cuantiles, LoRA r=64 solo en atencion. Se muestrearon K=8 completions a T=0.9 sobre 2.908 momentos multi-equipo (seeds 3200-3319). Confirmacion estricta por pares (n1=200, n2=300, cota inferior Bonferroni al 95% > 0,5 puntos de win-prob, respuestas invalidas con penalizacion -1), que filtro el 96% del ruido y retuvo 114 grupos informativos (44 errores tacticos confirmados y 70 rechazos de alucinaciones invalidas). Entrenamiento de 2 epochs (432 pasos, lr=5e-6), con `eval_loss` de 0,05254 a 0,03995 y `eval_positive/kl_mean` de 0,00895. Los deltas de atencion se fusionaron en bf16 exacto sobre los pesos de la R2, preservando sinks y expertos bit a bit.

## Capacidades

- Toma de decisiones tacticas de cricket T20: once inicial, orden de bateo, eleccion en el toss, bowler y plan de campo por over, agresividad por bateador y siguiente bateador tras wicket.
- Razonamiento de decision secuencial multi-paso dentro de un partido simulado.
- Generacion de texto y razonamiento general heredados del modelo base `gpt-oss-20b`.
- Capacidad de operar en modo de baja latencia (la evaluacion sellada se realizo con T=0).
- Generalizacion a equipos no vistos en entrenamiento (Sudafrica y Australia) con rendimiento medido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible en la informacion proporcionada.

## Casos de uso

- Simulacion de tacticas de cricket T20: el modelo puede actuar como capitan virtual en simuladores calibrados con Cricsheet para evaluar estrategias alternativas (orden de bateo, rotacion de bowlers) sin coste real de partido.
- Investigacion en RL con verificacion estricta: sirve como caso de estudio reproducible de expert iteration + GRPO offline con filtrado por confirmacion de pares, aplicable a otros dominios de decision secuencial.
- Generacion de datasets de decisiones tacticas etiquetadas: las 2.908 muestras y los 114 grupos confirmados del dataset asociado pueden reutilizarse para entrenar o evaluar otros agentes de cricket.
- Evaluacion de generalizacion a dominios no vistos: el split con Sudafrica y Australia permite medir transferencia real de politicas entrenadas en otros equipos.
- Benchmark de agentes en entornos simulados: el protocolo de 300 copas sincronizadas con seeds sellados (6200-6299) es reutilizable como benchmark de toma de decisiones bajo incertidumbre.
- Educacion y divulgacion: demostracion practica de como un modelo de 20B puede especializarse en un dominio acotado mediante post-entrenamiento con RL y datos de simulacion calibrados.

## Benchmarks y rendimiento

Evaluacion sellada sobre 300 copas sincronizadas (seeds 6200-6299, T=0), con India en distribucion y Sudafrica y Australia 100% no vistos:

| Capitan | Copas ganadas (300) [IC 95%] | Partidos ganados | Invalidos medios | IND (visto) | SA (no visto) | AUS (no visto) |
|---|---|---|---|---|---|---|
| `openai/gpt-oss-20b` base (low reasoning) | 47/300 (15,7% [12%-20%]) | 58,7% | 7,82% | 23% | 5% | 19% |
| Baseline `Rules` escrito a mano | 68/300 (22,7% [18%-28%]) | 61,5% | 0,00% | 31% | 18% | 19% |
| ExIt Ronda 2 (solo SFT) | 118/300 (39,3% [34%-45%]) | 71,7% | 0,05% | 50% | 28% | 40% |
| **Este modelo (ExIt R2 + GRPO confirmado)** | **137/300 (45,7% [40%-51%])** | **73,4%** | **0,02%** | **58%** | **26%** | **53%** |

Comparaciones pareadas (n=300): frente al base, +30,0% [+23,7%, +36,3%] de copas (2,9x) y +0,907 [+0,730, +1,083] partidos por copa. Frente a Rules, +23,0% [+16,3%, +29,3%] de copas (2,0x) y +0,750 [+0,573, +0,930] partidos por copa. Solo equipos no vistos (SA + AUS, n=200): 79/200 (39,5%) frente a 12,0% del base (3,3x) y 18,5% de Rules (2,1x).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para pesos (20,9B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- El repo pesa 41,9 GB en safetensors, lo que confirma que no cabe en GPUs de consumo de 24 GB en bf16.
- GPU recomendadas: A100 80 GB, H100 80 GB o B200. El entrenamiento se realizo en Modal B200.
- En consumer GPU: no cabe en bf16 en RTX 4090 (24 GB). Requeriria cuantizacion (no se publican pesos GGUF en el repo) o inferencia con offloading, no documentada.
- Opciones de despliegue: transformers (libreria declarada). vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion se realizo con T=0, lo que sugiere inferencia determinista pero no aporta cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Cricket Captain (este modelo)** | 20,9B | no disponible | 45,7% copas (137/300) | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20,9B | no disponible | 15,7% copas (47/300) | Apache 2.0 | Hugging Face |
| Baseline `Rules` (escrito a mano) | no aplica | no aplica | 22,7% copas (68/300) | no aplica | no disponible |
| ExIt Ronda 2 (solo SFT) | 20,9B | no disponible | 39,3% copas (118/300) | Apache 2.0 | checkpoint intermedio, no publicado como modelo independiente |

No se dispone de otros modelos especializados en cricket T20 comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente acotado: el modelo esta especializado en decisiones de cricket T20 dentro de un simulador concreto; su rendimiento fuera de ese entorno no esta evaluado.
- Riesgo de alucinacion: aunque el GRPO filtro respuestas invalidas (invalidos medios de 0,02%), el modelo base conserva su propension a generar contenido no verificado en tareas abiertas.
- Sesgos conocidos: no documentados en la informacion disponible; los sesgos del modelo base `gpt-oss-20b` no se analizan en la model card.
- Limitaciones de idioma y contexto: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de calibracion de Cricsheet estan bajo ODC-By, que exige atribucion.
- Cifras de evaluacion acotadas a 300 copas con intervalos de confianza amplios (por ejemplo, 45,7% [40%-51%]), por lo que diferencias pequenas entre capitanes pueden no ser significativas.
- Dependencia del simulador: los resultados estan calibrados contra un simulador T20 concreto; su transferencia al cricket real no esta validada.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthickpdy/cricket-captain-gptoss-20b-exit-grpo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/karthickpdy/cricket-captain-exit-grpo-data
- Datos de calibracion Cricsheet: https://cricsheet.org
