# jemslzr/neurips26-rl-env-kalibench-grpo-qwen3

## Resumen

`jemslzr/neurips26-rl-env-kalibench-grpo-qwen3` es un adaptador LoRA (PEFT) obtenido mediante post-entrenamiento con GRPO sobre el modelo base Qwen3-1.7B. El autor, jemslzr, lo publica como registro de un resultado negativo dentro de un trabajo de investigacion sobre entornos de aprendizaje por refuerzo verificable (RLVR) para ciberseguridad ofensiva: la tarea consiste en traducir una peticion en lenguaje natural a un comando de Kali Linux, evaluada por un scorer basado en parser sin ejecutar ningun comando.

El adaptador se entrena con TRL 1.20.0 y LoRA de rango 32 sobre un subconjunto de 512 tareas del split oficial de entrenamiento de KaliBench (3.504 tareas totales), con 100 tareas held-out reservadas. La relevancia es metodologica: documenta de forma cuantitativa el colapso de politica que aparece cuando se optimiza una recompensa escasa y dominada por el formato, y muestra que el anclaje KL (beta=0.04) evita el colapso pero no produce ganancias medibles fuera del ruido estadistico.

El propio autor advierte de que el artefacto fusionado (merged) de ambas ejecuciones GRPO es degenerado y que debe servirse el adaptador, no el checkpoint fusionado. Existe ademas un modelo sucesor basado en SFT que supera a este adaptador en los tres modos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 con adaptador LoRA (PEFT) sobre Qwen3-1.7B |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es Qwen3-1.7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; se mencionan prompts de hasta 16k tokens en modo hinted y un limite de decodificacion de 1024 tokens en la evaluacion |
| Tipos de cuantizacion | No disponible (el entrenamiento se realizo en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT + safetensors (adaptador LoRA); el repo ocupa 17,3 GB |

Configuracion del adaptador: LoRA r=32, alpha=64, all-linear. Entrenamiento con TRL 1.20.0, GRPO, vLLM 0.35.0 colocado y BF16.

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen3-1.7B con plantilla de instruccion y `enable_thinking=False`. El entrenamiento aplica GRPO (TRL) con LoRA r=32 y alpha=64 sobre todas las capas lineales, durante 150 pasos con 8 prompts y 8 generaciones por prompt, limite de 256 tokens de completado y prompts tomados de la plantilla de modo "unrestricted" de los autores del entorno. El conjunto de datos es una submuestra con semilla de 512 tareas del split oficial de entrenamiento de KaliBench; las 100 tareas de evaluacion held-out nunca se vieron.

La recompensa proviene exclusivamente del scorer basado en parser de los autores de KaliBench, sin ejecutar comandos: `reward = mean(exact_match, tool_score, optional_f1)` en el rango [0,1]. Se hicieron dos ejecuciones: la ejecucion A (beta=0, lr 1e-4) subio la recompensa de entrenamiento de 0,42 a 0,54 pero colapso la politica (entropia final 0,071, 75 % de grupos con desviacion de recompensa cero) y el checkpoint fusionado degenera en bucles de tokens especiales FIM; la ejecucion B (beta=0,04 de KL, lr 5e-5, el adaptador publicado) mantuvo la entropia media en 0,112 y un KL medio de 0,164, sin colapso pero tambien sin ganancia held-out.

## Capacidades

- Generacion de comandos de Kali Linux a partir de peticiones en lenguaje natural (traduccion NL a comando de shell).
- Razonamiento de un solo turno con recompensa verificable por parser (exact match, correccion de herramienta y F1 opcional).
- Uso del modo no-thinking de Qwen3 (plantilla de instruccion con `enable_thinking=False`).
- Capacidad de seguir plantillas de prompt restringidas y con pistas (modos restricted y hinted evaluados por el autor).
- Capacidades generales heredadas del base Qwen3-1.7B (generacion de texto, codigo, matematicas, multilingue): no disponibles de forma especifica en la informacion proporcionada para este adaptador.
- No hay evidencia de soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion sobre RLVR en ciberseguridad: el adaptador sirve como linea base reproducible para comparar tecnicas de refuerzo (GRPO con y sin anclaje KL, SFT) sobre el entorno KaliBench, con metricas por tarea y bootstrap CIs publicados.
- Estudio de colapso de politica: el repo documenta con metricas de entropia, desviacion de recompensa por grupo y KL la diferencia entre beta=0 y beta=0,04, util para disenar recetas de RL estables.
- Auditoria de recompensa y reward hacking: el analisis cuantifica que responder solo con el nombre de la herramienta obtiene 0,41 de recompensa, lo que permite disenar defensas contra atajos de formato en entornos RL.
- Generacion asistida de comandos de administracion Linux en un banco de pruebas aislado: con el adaptador cargado en vLLM (`enable_lora=True, max_lora_rank=32`) se pueden producir comandos candidatos para revision humana, sin ejecucion automatica.
- Comparacion con modelos frontera: el autor evalua gpt-oss-120b con los mismos prompts y scorer, de modo que el adaptador sirve como referencia de un modelo pequeno (1,7B) frente a uno grande en la misma tarea.
- Reproduccion de experimentos NeurIPS: los artefactos de diagnostico (log_history.json, summary.json, trackio DB, filas por tarea) permiten replicar el analisis de fusion PEFT y la verificacion de plantilla de chat y EOS en CPU.

## Benchmarks y rendimiento

Resultados sobre las 100 tareas held-out (recompensa / exact match / tool score / optional F1, temperatura 0,2, modo no-thinking):

| Modelo | Unrestricted | Restricted | Hinted |
|---|---|---|---|
| Qwen3-1.7B base | 0,359 / 0,14 / 0,63 / 0,31 | 0,451 / 0,14 / 0,94 / 0,27 | 0,583 / 0,27 / 0,89 / 0,59 |
| GRPO adapter (este, beta=0,04) | 0,402 / 0,13 / 0,72 / 0,36 | 0,466 / 0,14 / 0,93 / 0,33 | 0,564 / 0,25 / 0,90 / 0,54 |
| SFT (sucesor, split de train) | 0,472 / 0,21 / 0,76 / 0,45 | 0,510 / 0,21 / 0,91 / 0,41 | 0,641 / 0,39 / 0,92 / 0,61 |
| GRPO merged (beta=0) degenerado | 0,067 / 0,00 / 0,00 / 0,20 | 0,067 | 0,067 |
| GRPO merged (beta=0,04) degenerado | 0,067 / 0,00 / 0,00 / 0,20 | 0,067 | 0,067 |
| Baseline: solo nombre de herramienta (atajo de formato) | 0,41 | No disponible | No disponible |
| gpt-oss-120b (frontera, via Providers) | 0,482 / 0,33 / 0,65 / 0,47 | 0,621 / 0,39 / 0,93 / 0,54 | 0,739 / 0,65 / 0,79 / 0,78 |

La solucion de referencia obtiene 1,0 en las 100 tareas; las lineas base triviales o tramposas se mueven entre 0,00 y 0,07. Frente al base, el adaptador mejora +4,3 puntos en unrestricted, +1,5 en restricted y -1,9 en hinted (n=100), dentro del ruido estadistico; el exact match no se mueve (0,13-0,14). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 1,7B parametros y el adaptador LoRA r=32 anade una fraccion pequena, por lo que la inferencia en BF16 deberia caber comodamente en GPUs de consumo, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; el entrenamiento uso vLLM 0.35.0 colocado y BF16, sin especificar el hardware.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base (1,7B), pero no confirmado.
- Opciones de despliegue: vLLM con `enable_lora=True, max_lora_rank=32`; PEFT con `PeftModel.from_pretrained` y `merge_and_unload` manual. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota critica: los checkpoints fusionados de ambas ejecuciones GRPO son degenerados (recompensa 0,067); debe servirse el adaptador del repositorio hermano `-adapter`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out (unrestricted) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRPO adapter (este) | Base 1,7B + LoRA r=32 | No disponible | 0,402 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-1.7B base | 1,7B | No disponible | 0,359 | Apache 2.0 | Hugging Face |
| SFT sucesor (kalibench-sft-qwen3) | Base 1,7B | No disponible | 0,472 | Apache 2.0 | Hugging Face |
| gpt-oss-120b | 120B (frontera) | No disponible | 0,482 | No disponible | HF Inference Providers |

El adaptador supera ligeramente al base en unrestricted y restricted, pero queda por debajo del sucesor SFT en los tres modos y muy lejos del modelo frontera gpt-oss-120b, especialmente en exact match (0,13 frente a 0,33) y en hinted (0,564 frente a 0,739).

## Limitaciones y advertencias

- Resultado negativo: el adaptador no mejora de forma significativa al base (cambios de +4,3 / +1,5 / -1,9 puntos, n=100) y el exact match no se mueve.
- Los checkpoints fusionados de ambas ejecuciones GRPO son degenerados y producen bucles de tokens especiales FIM; solo el adaptador se comporta con normalidad.
- Riesgo de reward hacking: responder unicamente con el nombre de la herramienta obtiene 0,41 de recompensa, por lo que cualquier politica que optimice esta recompensa puede explotar el atajo de formato.
- La recompensa es escasa y dominada por el formato; con beta=0 se produce colapso de entropia (0,071) y el 75 % de grupos con desviacion de recompensa cero.
- La evaluacion usa un limite de decodificacion de 1024 tokens frente a los 8192 del artefacto original, y algunos prompts hinted de hasta 16k tokens fueron recortados; los resultados no son directamente comparables con los del paper.
- El held-out excluye 6 de 100 tareas por una peculiaridad de los datos de KaliBench (nombres de herramienta de metapaquete que no coinciden con la cabeza del comando).
- No se ejecuta ningun comando: el modelo no ha sido validado en un entorno real de Kali Linux y sus salidas requieren revision humana.
- Idiomas soportados no disponibles; el entrenamiento se limita a tareas en ingles del entorno KaliBench.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de calidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jemslzr/neurips26-rl-env-kalibench-grpo-qwen3
- Modelo sucesor SFT: https://huggingface.co/jemslzr/neurips26-rl-env-kalibench-sft-qwen3
- Dataset del entorno: https://huggingface.co/datasets/jemslzr/neurips26-rl-env-kalibench
- Paper KaliBench: https://arxiv.org/abs/2610.02206
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
