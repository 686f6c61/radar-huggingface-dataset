# nandansarkar/chess-e2h-rl-g16

## Resumen

`chess-e2h-rl-g16` es una colección de checkpoints de aprendizaje por refuerzo (RL) para modelos transformer de ajedrez, publicada por el usuario nandansarkar. No es un modelo único, sino un repositorio masivo (1.390 GB) que contiene múltiples ejecuciones de entrenamiento con GRPO (Group Relative Policy Optimization) sobre tres tamanos de modelo (20M, 100M y 200M parametros) y seis presupuestos de preentrenamiento distintos (desde 0,53B hasta 53B tokens). El objetivo del experimento es estudiar el paso de dificultad "facil a dificil" (easy-to-hard) en el razonamiento ajedrecistico, comparando distintas estrategias de recompensa.

Cada ejecucion parte de un transformer de ajedrez preentrenado con partidas humanas y posteriormente ajustado con SFT sobre soluciones con cadena de pensamiento de puzles de 800-900 Elo. Sobre esa base se aplica GRPO en el framework Miles, con 64 puzles y 16 muestras por paso durante 2.000 pasos. El repositorio incluye barridos adicionales con umbrales de dificultad desplazados y estados de entrenamiento reanudables.

La relevancia es fundamentalmente de investigacion: permite analizar como influye la dificultad de los datos y el tipo de recompensa (verdad de referencia frente a voto mayoritario) en el aprendizaje de un dominio cerrado y verificable como el ajedrez. No es un modelo de proposito general ni esta pensado para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `Qwen3ForCausalLM`) |
| Parametros totales | 20M, 100M o 200M segun la variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (dominio especifico de ajedrez) |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32), con tokenizer propio (`tokenizer.py`, `vocab.json`) |

## Arquitectura y entrenamiento

Los modelos emplean una arquitectura transformer decoder-only compatible con la clase `Qwen3ForCausalLM`, con tokenizer especifico de ajedrez. El pipeline de entrenamiento tiene tres fases: preentrenamiento sobre partidas humanas con distintos presupuestos de tokens (0,53B, 1,1B, 2,1B, 2,6B, 5,3B, 11B, 20B, 21B, 32B, 40B, 53B segun tamano), SFT sobre soluciones con cadena de pensamiento de puzles de 800-900 Elo, y finalmente RL con GRPO en Miles.

El entrenamiento RL usa 64 puzles × 16 muestras por paso durante 2.000 pasos, con dos regimenes de recompensa: verdad de referencia (ground truth) y voto mayoritario (majority vote), donde una muestra recibe recompensa si coincide con la respuesta mas comun entre las 16 muestras del mismo puzle, sin ver nunca la solucion real. Se definen cuatro brazos experimentales: `all_rb_g16` (facil + dificil con ground truth), `easy_rb_g16` (solo facil con ground truth), `mixed_rb_mv_g16` (ground truth en facil, voto mayoritario en dificil) y `hard_mv_g16` (solo dificil con voto mayoritario). Los puzles faciles estan en 800-900 Elo y los dificiles en 900-1200 Elo. Ademas, se incluyen dos barridos desplazados para 200M (`700_easy17k_1200_hard` y `900_easy17k_1100_1400_hard`) que mueven una banda de dificultad manteniendo el resto.

## Capacidades

- Resolucion de puzles de ajedrez mediante generacion de cadena de pensamiento y respuesta final.
- Razonamiento de multiples pasos en un dominio cerrado y verificable.
- Aprendizaje por refuerzo con recompensas basadas en verdad de referencia o voto mayoritario.
- Capacidad de reanudacion del entrenamiento desde checkpoints intermedios (cada 100 pasos hasta 2000, mas estado final con optimizador, scheduler, RNG y estado de rollout).
- No dispone de capacidades de proposito general: no hay tool calling, ni vision, ni audio, ni soporte multilingue declarado.

## Casos de uso

- Investigacion sobre RL en dominios verificables: usar los checkpoints para estudiar como la dificultad de los datos y el tipo de recompensa afectan a la curva de aprendizaje en ajedrez.
- Comparativa de estrategias de recompensa: contrastar los brazos con ground truth frente a voto mayoritario para medir el impacto de recompensas sin etiqueta en tareas de razonamiento.
- Estudio de escalado de presupuesto de preentrenamiento: los seis presupuestos por tamano permiten analizar la relacion entre tokens de preentrenamiento y rendimiento tras RL.
- Reproduccion de experimentos: el repositorio incluye el codigo (commit `1e78e48`) y los SHA-256 de cada fichero en `COMMITTED.json`, lo que facilita la verificacion.
- Reanudacion de entrenamientos: el estado final permite continuar mas alla del paso 2000 con `RESUME=1` en `run_rl.sh`.
- Analisis de generalizacion facil-a-dificil: los barridos desplazados de 200M permiten evaluar la transferencia entre bandas de dificultad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1.390 GB; conviene descargar solo las variantes necesarias con `--include`.
- Los modelos son pequenos (20M-200M parametros) y en fp32 caben con holgura en cualquier GPU consumer moderna (por ejemplo, una RTX 4090 o incluso GPUs de gama media).
- Para el entrenamiento RL se mencionan checkpoints guardados por 2 GPUs; no se especifica el modelo de GPU.
- Opciones de despliegue: al ser pesos en formato safetensors compatibles con `Qwen3ForCausalLM`, pueden cargarse con Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-e2h-rl-g16 | 20M / 100M / 200M | no disponible | Ajedrez (RL) | no disponible | Hugging Face |
| chess-20m-sft-elo800-900 | 20M | no disponible | Ajedrez (SFT) | no disponible | Hugging Face |
| chess-100m-sft-elo800-900 | 100M | no disponible | Ajedrez (SFT) | no disponible | Hugging Face |
| chess-200m-sft-elo800-900 | 200M | no disponible | Ajedrez (SFT) | no disponible | Hugging Face |

Las alternativas listadas son los checkpoints SFT del mismo autor que sirven de punto de partida a estos experimentos de RL; no se dispone de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (ajedrez); no es adecuado para generacion de texto general, codigo ni conversacion.
- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita.
- Pesos en fp32 y repositorio de gran tamano; requiere descarga selectiva para no consumir 1,39 TB.
- No se documentan sesgos, tasas de alucinacion ni evaluacion de robustez fuera del dominio de puzles.
- La longitud de contexto y los idiomas no estan disponibles; el tokenizer es propio de ajedrez.
- Los resultados dependen de la configuracion exacta de GRPO en Miles y del dataset de puzles; la reproducibilidad exige respetar el commit y los SHA-256 indicados.
- No hay benchmarks publicados que permitan comparar su fuerza ajedrecistica con motores clasicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nandansarkar/chess-e2h-rl-g16
- Codigo del experimento: https://github.com/nandansarkar16/chess_rl (commit `1e78e48`)
- Dataset de puzles: https://huggingface.co/datasets/nandansarkar/chess-e2h-rl
- Checkpoint SFT 20M: https://huggingface.co/nandansarkar/chess-20m-sft-elo800-900
- Checkpoint SFT 100M: https://huggingface.co/nandansarkar/chess-100m-sft-elo800-900
- Checkpoint SFT 200M: https://huggingface.co/nandansarkar/chess-200m-sft-elo800-900
