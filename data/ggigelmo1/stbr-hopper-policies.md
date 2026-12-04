# ggigelmo1/stbr-hopper-policies

## Resumen

`stbr-hopper-policies` no es un modelo de lenguaje, sino una coleccion de checkpoints de politicas de aprendizaje por refuerzo offline (offline RL) publicados por el usuario `ggigelmo1` como parte de la reproduccion para el NeurIPS 2026 MLIntern Repro Hackathon del articulo "Variational Consequence-Driven Offline Reinforcement Learning" (StBR, arXiv:2610.38238). El repositorio contiene los pesos finales tras 1 millon de pasos de gradiente de dos algoritmos (StBR y SPOT) entrenados sobre el entorno `hopper-medium-v2` del benchmark D4RL, usando subconjuntos aleatorios a nivel de trayectoria del 25 % y del 10 % de los datos originales, con 5 semillas por configuracion.

El objetivo del artefacto es verificar empiricamente la Tabla 5 del articulo original (Ap. C.3), que compara StBR frente a SPOT en regimenes de datos reducidos. La relevancia es metodologica: el autor documenta que, bajo el protocolo de evaluacion final, la afirmacion de la Tabla 5 queda falsificada, mientras que los mejores scores durante el entrenamiento de StBR reproducen casi exactamente los numeros publicados. Es, por tanto, material de investigacion reproducible, no un modelo de proposito general.

Cada checkpoint es una politica determinista (actor MLP) para el entorno Hopper de MuJoCo (estado de 11 dimensiones, accion de 3 dimensiones), acompanada de critico TD3 de 2 ensembles, modulos auxiliares (VIB en StBR) y optimizadores. El repositorio ocupa 0,4 GB y esta bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico TD3 (MLP determinista) con modulo State Belief Gaussian Fitting (VIB) en StBR; SPOT usa TD3 con actor MLP determinista y VAE solo en entrenamiento |
| Parametros totales | no disponible (no se publica el recuento de parametros de las MLPs) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de RL, estado de 11 dimensiones) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precision de entrenamiento) |
| Idiomas soportados | no aplica; la model card declara `language: en` para la documentacion |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, `torch.save`), 8 ficheros por checkpoint en StBR y 6 en SPOT |

## Arquitectura y entrenamiento

StBR se implementa como un agente TD3 con un critico de 2 ensembles y un actor determinista, al que se anade un modulo `vib` (State Belief Gaussian Fitting) con su optimizador; el checkpoint guarda `actor`, `actor_target`, `actor_optimizer`, `critic`, `critic_target`, `critic_optimizer`, `vib` y `vib_optimizer`, con sufijo de paso `_s1000000.pth`. El `latent_dim` del modulo VIB se fija como `int(11*1.2) = 13`, derivado de la dimensionalidad del estado. SPOT, por su parte, guarda solo los seis tensores estandar de TD3 y su actor es un MLP determinista que en evaluacion no requiere forward del VAE.

El entrenamiento se realizo sobre `hopper-medium-v2` de D4RL, filtrando trayectorias completas al 25 % y al 10 % (subsets a nivel de trayectoria, no de transicion), con 1 millon de pasos de gradiente, batch de 256, configuraciones y defaults de los autores, sobre GPUs Tesla T4 en Modal. Se usaron 5 semillas por configuracion. Hay una desviacion declarada: se empleo torch 2.4.1+cu121 en lugar del stack original de SPOT (torch 1.10 + cudatoolkit 10), que no funciona en GPUs actuales, manteniendo hiperparametros sin cambios. La normalizacion de estados usa la media y desviacion del subconjunto, recalculada por `main.py` a partir de `d4rl.qlearning_dataset(env)`.

## Capacidades

- Control continuo en el entorno Hopper de MuJoCo: politica determinista que mapea estados de 11 dimensiones a acciones de 3 dimensiones con `max_action=1.0`.
- Aprendizaje por refuerzo offline: entrenada exclusivamente con datos de D4RL, sin interaccion con el entorno durante el entrenamiento.
- Reproduccion de resultados: permite verificar la Tabla 5 del articulo StBR bajo el protocolo pre-registrado del hackathon.
- Comparacion algorítmica: incluye checkpoints de dos algoritmos (StBR y SPOT) y una ablacion con el VAE oficial de los autores de SPOT.
- Multiples semillas: 5 semillas por configuracion en StBR, lo que permite analisis de varianza.
- No soporta tool calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento; es una politica de RL especifica de dominio.

## Casos de uso

- Verificacion de reproducibilidad: cargar los checkpoints y replicar la evaluacion de la Tabla 5 para contrastar la afirmacion del articulo original frente al veredicto del hackathon.
- Investigacion en offline RL con datos reducidos: analizar el comportamiento de StBR y SPOT cuando solo se dispone del 10 % o 25 % de las trayectorias, un escenario realista en robotica donde la recoleccion es costosa.
- Estudio de divergencia de algoritmos: los logs y checkpoints de SPOT que activaron el kill switch (`if Q.mean().item() > 1e4: exit(0)`) permiten estudiar inestabilidad de criticos en TD3 con datos escasos.
- Ablacion de componentes: comparar los checkpoints con VAE de subconjunto frente a los de VAE oficial para aislar el efecto del modulo de representacion.
- Baseline para nuevos metodos: usar los scores por semilla como referencia cuantitativa al evaluar variantes de offline RL sobre `hopper-medium-v2`.
- Docencia y formacion: ejemplo completo y reproducible de pipeline TD3 + D4RL + MuJoCo con entorno dockerizado y versiones fijadas.
- Analisis de robustez entre semillas: la dispersion observada (por ejemplo, StBR 25 % semilla 1 con 16,7 frente a 97,6 en semilla 3) sirve para estudiar sensibilidad a la inicializacion.

## Benchmarks y rendimiento

Scores D4RL normalizados (0–100), formato final / mejor durante entrenamiento, segun la model card:

| Grupo de checkpoints | s0 | s1 | s2 | s3 | s4 |
|---|---|---|---|---|---|
| StBR 25 % | 60,7 / 100,8 | 16,7 / 101,8 | 76,9 / 102,0 | 97,6 / 101,2 | 93,8 / 101,4 |
| StBR 10 % | 86,4 / 101,0 | 92,3 / 100,4 | 53,1 / 99,8 | 100,2 / 101,2 | 100,4 / 101,2 |
| SPOT 25 % (VAE de subconjunto) | 89,2 / 100,4 | 67,0 / 85,5 | no disponible (proceso terminado) | 83,1 / 101,1 | 97,1 / 101,3 |
| SPOT 10 % (VAE de subconjunto) | 79,1 / 96,1 | no disponible | no disponible | no disponible | no disponible |
| SPOT ablacion (VAE oficial) | — | — | 25 %: 71,4 / 100,5 | 10 %: 78,2 / 101,3 | — |

Contexto del veredicto: bajo el protocolo de evaluacion final (primario), la afirmacion de la Tabla 5 del articulo queda falsificada; los mejores scores de StBR durante el entrenamiento reproducen casi exactamente los numeros publicados por los autores.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; las MLPs son de muy pocos parametros y caben holgadamente en cualquier GPU consumer, pero el entorno MuJoCo y el stack de evaluacion imponen el coste real.
- GPU utilizadas en el entrenamiento: Tesla T4 en Modal (1 millon de pasos de gradiente, batch 256).
- GPU recomendadas: cualquier GPU con CUDA compatible con torch 2.4.1+cu121; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, sin problema de memoria; la limitacion es de compatibilidad de software, no de VRAM.
- Despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI; la carga se hace con PyTorch (`StBR.StBR(...).load(dir, 1000000)` y `SPOT.SPOT_TD3(**kwargs).load(dir)`).
- Entorno: python 3.8.5, gym 0.18.3, mujoco-py 2.1.2.14 con MuJoCo 2.1.0 en `~/.mujoco/mujoco210`, d4rl en el commit `4aff6f8c46f62f9a57f79caa9287efefa45b6688`; hay `Dockerfile` y `setup_env.sh` en el repositorio de datos.
- Latencia y throughput: no disponibles; la inferencia es un forward de MLP por paso de entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stbr-hopper-policies (StBR) | no disponible | no aplica | hasta 100,4 en hopper-medium-v2 (10 %) | MIT | Hugging Face, 0,4 GB |
| SPOT (checkpoints incluidos) | no disponible | no aplica | hasta 97,1 en hopper-medium-v2 (25 %) | MIT (repositorio `thuml/SPOT`) | incluido en este repo |
| CQL / IQL (referencias D4RL) | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos comparativos adicionales con otros algoritmos de offline RL en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: son artefactos de investigacion entrenados sobre subconjuntos de trayectorias de `hopper-medium-v2`; no deben usarse como politicas fuera de ese entorno.
- Cobertura incompleta: 16 de 17 conjuntos de checkpoints estan presentes; `spot/fraction_0.25/seed_3` se perdio por una precaucion del contenedor y no se recupero.
- Checkpoints excluidos: las semillas 1–4 de SPOT al 10 % y la semilla 2 al 25 % activaron el kill switch de divergencia de los autores (`Q.mean() > 1e4`) bajo el protocolo primario; sus artefactos son de entrenamiento temprano y quedan fuera.
- Desviacion de entorno declarada: torch 2.4.1+cu121 en lugar del stack original de SPOT; hiperparametros sin cambios, pero es una diferencia relevante para reproducibilidad estricta.
- Alta varianza entre semillas: por ejemplo, StBR al 25 % oscila entre 16,7 y 97,6 en evaluacion final, lo que desaconseja conclusiones a partir de una sola semilla.
- Dependencia de la normalizacion: la carga correcta exige reconstruir el mismo subconjunto de trayectorias (recetas en `subsets/*.json`) o aportar media y desviacion propias; de lo contrario los resultados no son comparables.
- Stack fragil: gym 0.18.3, mujoco-py 2.1.2.14 y d4rl en commit fijo limitan la portabilidad a entornos modernos.
- Licencia MIT: permite uso comercial del codigo y pesos, pero el valor practico fuera de investigacion es nulo; verificar ademas las licencias de D4RL, MuJoCo y los repositorios de origen.
- Riesgo de sobreinterpretacion: el veredicto del hackathon (falsificacion de la Tabla 5 bajo evaluacion final) conviene leerlo junto con `RESULTS.md` y la regla pre-registrada antes de citar los numeros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggigelmo1/stbr-hopper-policies
- Resultados y protocolo: https://huggingface.co/datasets/ggigelmo1/hopper-medium-v2-subsets/RESULTS.md
- Recetas de subconjuntos y `results.json` por ejecucion: https://huggingface.co/datasets/ggigelmo1/hopper-medium-v2-subsets
- Paper StBR (arXiv:2610.38238): https://arxiv.org/abs/2610.38238
- Repositorio StBR: https://github.com/DarrenJum/StBR (commit `c47ebe2bf1c4bc801a225c8b86ae00917e7e706a`)
- Repositorio SPOT: https://github.com/thuml/SPOT (commit `4be91cce407e93a8631043328f868b1b7abb86ba`)
- D4RL: https://github.com/rail-berkeley/d4rl (commit `4aff6f8c46f62f9a57f79caa9287efefa45b6688`)
