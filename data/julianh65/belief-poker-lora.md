# julianh65/belief-poker-lora

## Resumen

Belief poker LoRA es un conjunto de adaptadores LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, entrenados con aprendizaje por refuerzo (PPO) para jugar a Leduc poker contra oponentes programados. El proyecto lo firman Julian Hunt y Nathan Monette en el marco de un trabajo de curso de la NYU (Reinforcement Learning for Foundation Models, otoño de 2026) y se publica bajo licencia Apache 2.0. Su interes no reside en el rendimiento como jugador de poker general, sino en la formulacion de un razonamiento explicito de creencias: antes de cada accion el modelo puede escribir una estimacion de la carta del rival.

El repositorio contiene ocho carpetas de adaptadores, cada una correspondiente a una configuracion experimental distinta (accion sola, creencia mas accion, recompensa de log-score sobre la creencia, variante en dos pasos y entrenamiento con cuatro oponentes ampliamente separados). Los adaptadores tienen rango 16, alpha 32, cubren todas las proyecciones de atencion y MLP y se guardan en fp32. La evaluacion se mide en fichas como porcentaje de la mejor respuesta posible, agrupada sobre 12 oponentes nunca vistos durante el entrenamiento.

Es relevante ahora porque ejemplifica una tendencia practica: usar modelos de lenguaje pequenos (4B) con adaptadores de bajo rango y RL para tareas de decision con estado parcialmente observable, donde la verbalizacion de creencias mejora la politica resultante. El mejor adaptador (C) alcanza un 71,3 % de la mejor respuesta, frente al 52,5 % del punto de partida supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (adaptadores guardados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango y alpha | rango 16, alpha 32 |
| Modulos adaptados | todas las proyecciones de atencion y MLP |
| Tamano del repositorio | 1,1 GB |
| Metodo de entrenamiento | PPO con warm start supervisado |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen3-4B-Instruct-2507, un transformer decoder de 4.000 millones de parametros. Cada adaptador LoRA tiene rango 16, alpha 32 y modifica todas las proyecciones de atencion y MLP, guardandose en fp32. El repositorio incluye tres puntos de partida supervisados (warm start): `warm_start_action` (solo accion), `warm_start_belief` (creencia mas accion) y `warm_start_twostep` (para juego en dos pasos). Sobre ellos se ejecutan las variantes de RL.

El entrenamiento por refuerzo usa PPO durante 200 rondas de 512 manos contra oponentes de entrenamiento muestreados aleatoriamente, partiendo del warm start correspondiente. Hay tres formulaciones de recompensa: A) solo accion con recompensa en fichas; B) creencia mas accion con recompensa en fichas; C) creencia mas accion con recompensa en fichas mas un termino de log-score sobre la creencia. La variante en dos pasos (`C_twostep`) hace que la accion vea la creencia pero no el informe de scouting del rival. La variante `C_wide4` entrena con 4 oponentes ampliamente separados en lugar de 16. El formato de respuesta exige que el modelo emita tres digitos de creencia (J, Q, K) y una palabra de accion.

## Capacidades

- Generacion de creencias explicitas sobre la carta del oponente en formato `Belief: J=<d> Q=<d> K=<d>` antes de actuar.
- Seleccion de accion de poker (palabra) condicionada al historial de la mano, las reglas y un informe de scouting del rival.
- Razonamiento en dos pasos: la accion puede condicionarse a la creencia generada sin acceso al informe del oponente.
- Aprendizaje por refuerzo con recompensa compuesta (fichas mas calibracion de creencias via log-score).
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes multi-paso generales ni vision, audio o modo thinking (no documentado).
- Capacidades multilingues: no disponibles; el modelo esta especializado en el formato y vocabulario del proyecto.

## Casos de uso

- Investigacion en RL para modelos de lenguaje: reproducir el pipeline de PPO sobre un modelo de 4B con adaptadores LoRA para estudiar como la verbalizacion de creencias afecta a la politica, usando las ocho carpetas como linea base comparable.
- Estudio de calibracion de creencias: comparar la variante C (con log-score) frente a B (sin el) para medir si la recompensa de calibracion mejora la calidad de las estimaciones sobre la carta del rival.
- Docencia y proyectos de curso: servir como ejemplo completo de warm start supervisado mas PPO con formato de respuesta restringido y evaluacion contra oponentes no vistos.
- Experimentos de generalizacion a oponentes: usar `C_wide4` frente a `C` para analizar como la diversidad de oponentes de entrenamiento afecta al rendimiento agrupado (70,6 % frente a 71,3 %).
- Analisis de razonamiento en dos pasos: emplear `C_twostep` para estudiar el efecto de desacoplar la creencia del informe de scouting en la decision final.
- Punto de partida para extensiones: reanudar el entrenamiento pasando una carpeta como `--init-adapter` a `train_ppo.py` y explorar nuevas recompensas o formatos de creencia.
- Evaluacion de tecnicas PEFT: usar los adaptadores como caso de estudio de LoRA de rango 16 sobre todas las proyecciones en una tarea de decision con estado parcialmente observable.

## Benchmarks y rendimiento

La model card reporta puntuaciones en fichas como porcentaje de la mejor respuesta, agrupadas sobre 12 oponentes no vistos en entrenamiento.

| Carpeta | Configuracion | Run | Puntuacion |
|---|---|---|---|
| `warm_start_action` | warm start supervisado, solo accion | `sft_action` | 50,0 % |
| `warm_start_belief` | warm start supervisado, creencia mas accion | `sft_belief` | 52,5 % |
| `warm_start_twostep` | warm start supervisado para dos pasos | `sft_twostep` | 52,2 % |
| `A` | solo accion, recompensa en fichas | `s2_A_seed1` | 64,9 % |
| `B` | creencia mas accion, recompensa en fichas | `s2_B_seed3` | 68,0 % |
| `C` | creencia mas accion, fichas mas log-score | `s2_C_seed1` | 71,3 % |
| `C_twostep` | C en dos pasos | `s2_C_2step_seed3` | 68,6 % |
| `C_wide4` | C con 4 oponentes ampliamente separados | `s2_C_wide4_seed2` | 70,6 % |

Medias por configuracion citadas en la model card: A 65,4 %, B 69,0 %, C 71,1 %, C en dos pasos 67,3 %, C wide4 70,9 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3-4B-Instruct-2507 en fp16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits puede caber en GPU de consumo con 6-8 GB.
- Los adaptadores LoRA anaden una sobrecarga minima (rango 16 sobre todas las proyecciones) y se guardan en fp32.
- GPU recomendadas: A100 o H100 para entrenamiento PPO con lotes grandes; RTX 4090 o RTX 3090 para inferencia y ajuste fino ligero.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) usando el modelo base cuantizado.
- Despliegue: PEFT con Transformers es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan documentados para estos adaptadores y requeririan convertir el modelo fusionado.
- Latencia y throughput: no disponibles. La generacion esta restringida a tres digitos de creencia y una palabra de accion, lo que reduce la longitud de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| belief-poker-lora (este) | 4B (base) + LoRA r16 | no disponible | Leduc poker, decision con creencias | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | proposito general | Apache 2.0 | Hugging Face |
| Adaptadores SFT del mismo proyecto | 4B (base) + LoRA r16 | no disponible | Leduc poker, solo accion o creencia | Apache 2.0 | mismo repositorio |

No se dispone de datos sobre otros adaptadores de poker comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Configuracion de investigacion pequena: un unico modelo de 4B, oponentes programados que no se adaptan y un juego con 288 situaciones de decision.
- Los adaptadores no son jugadores de poker generales; estan especializados en Leduc poker y en el formato exacto del proyecto.
- Exigen el prompt y el formato de respuesta del codigo `belief_poker/`; con PEFT estandar los prompts deben coincidir con los del proyecto.
- Riesgo de alucinacion en las creencias: el modelo puede emitir digitos de creencia no calibrados, especialmente en las variantes sin recompensa de log-score.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: no documentadas; el vocabulario esta restringido al formato del juego.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento y la validez fuera del entorno de Leduc poker no estan garantizados.
- Los oponentes de entrenamiento no se adaptan, por lo que el rendimiento frente a rivales adaptativos es desconocido.
- La evaluacion se limita a 12 oponentes no vistos; la varianza entre semillas no se detalla mas alla de la semilla elegida por configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julianh65/belief-poker-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
