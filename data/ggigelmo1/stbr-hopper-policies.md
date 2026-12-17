# ggigelmo1/stbr-hopper-policies

## Resumen

`ggigelmo1/stbr-hopper-policies` es un repositorio de checkpoints de politicas de aprendizaje por refuerzo offline (offline RL) entrenadas sobre el entorno MuJoCo `hopper-medium-v2` del benchmark D4RL. Lo publica Guillermo Garcia Igelmo (ggigelmo1) como artefacto de reproduccion para el NeurIPS 2026 MLIntern Repro Hackathon, replicando la Tabla 5 del articulo "Variational Consequence-Driven Offline Reinforcement Learning" (StBR, arXiv:2610.38238), que compara StBR frente a SPOT con subconjuntos aleatorios a nivel de trayectoria (25 % y 10 %) y 5 semillas.

No es un modelo de lenguaje ni un modelo fundacional: son pesos de redes neuronales (actor y critico TD3, mas un modulo de ajuste gaussiano de creencia de estado `vib` en StBR) que generan acciones continuas de 3 dimensiones a partir de observaciones de 11 dimensiones del agente Hopper. Su relevancia es metodologica: permite verificar de forma independiente las puntuaciones publicadas y documenta que, bajo el protocolo de evaluacion final, la afirmacion principal de la Tabla 5 del articulo queda refutada, aunque las mejores puntuaciones de StBR reproducen casi exactamente los numeros del paper.

El repositorio ocupa 0,4 GB, incluye 17 conjuntos de checkpoints (algunos marcados como ablacion o excluidos) y se distribuye bajo licencia MIT con fines de reproduccion e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico TD3 (MLP determinista) con modulo adicional de ajuste gaussiano de creencia de estado (`vib`) en StBR; critico con ensemble de 2 redes |
| Parametros totales | No disponible (no se reporta el numero de parametros; el repositorio ocupa 0,4 GB con 17 conjuntos de checkpoints) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (politica de RL: observacion de 11 dimensiones, accion de 3 dimensiones) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision de entrenamiento, sin versiones cuantizadas) |
| Idiomas soportados | No aplica (modelo de control continuo, no de lenguaje); la model card declara `language: en` |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pth` (`*_s1000000.pth`), 8 ficheros por carpeta en StBR y 6 en SPOT |

## Arquitectura y entrenamiento

StBR emplea un esquema actor-critico TD3 con un critico formado por un ensemble de dos redes, actores y criticos objetivo, y optimizadores guardados junto a los pesos. Sobre esa base incorpora un modulo `vib` (State Belief Gaussian Fitting) con su propio optimizador, que modela una creencia gaussiana sobre el estado con dimension latente 13 (calculada como `int(11 * 1.2)`). SPOT, el metodo comparado, usa un actor MLP determinista y un VAE que solo interviene durante el entrenamiento; en evaluacion basta el actor determinista. Las politicas se entrenaron durante 1 millon de pasos de gradiente con batch 256, usando los hiperparametros y configuraciones por defecto de los autores.

Los datos de entrenamiento son subconjuntos aleatorios a nivel de trayectoria del dataset D4RL `hopper-medium-v2`, en proporciones del 25 % y del 10 %, con 5 semillas por configuracion. El entrenamiento se ejecuto en Modal sobre GPU Tesla T4 con torch 2.4.1+cu121 bajo el entorno derivado de StBR; la model card declara como desviacion que el stack original de SPOT (torch 1.10 y cudatoolkit 10) no funciona en GPUs actuales, sin cambiar hiperparametros. Un detalle tecnico importante es que la normalizacion de estados usa la media y desviacion tipica del subconjunto, no del dataset completo, por lo que para cargar los checkpoints hay que reconstruir el mismo subconjunto o aportar la normalizacion correcta.

## Capacidades

- Generacion de acciones continuas de 3 dimensiones para el agente Hopper de MuJoCo a partir de observaciones de 11 dimensiones.
- Control de politica determinista en inferencia (el VAE de SPOT no se necesita en evaluacion).
- Evaluacion reproducible sobre D4RL `hopper-medium-v2` con normalizacion D4RL en rango 0-100.
- Entrenamiento offline sobre subconjuntos reducidos de datos (25 % y 10 % de trayectorias), lo que permite estudiar robustez frente a escasez de datos.
- Soporte de carga de checkpoints con estado completo de entrenamiento (actor, critico, objetivos, optimizadores y modulo `vib`) para reanudar o auditar el entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion y verificacion de resultados de investigacion: cargar los checkpoints y reevaluar las politicas sobre `hopper-medium-v2` para comprobar las puntuaciones de la Tabla 5 del articulo StBR y el veredicto documentado en `RESULTS.md`.
- Auditoria de protocolos de evaluacion en offline RL: comparar la evaluacion final frente a la mejor puntuacion durante el entrenamiento, que es precisamente la discrepancia que lleva a refutar la afirmacion del paper.
- Estudio de estabilidad del entrenamiento: analizar los casos en que SPOT activa su interruptor de divergencia (`Q.mean() > 1e4`) y por que las semillas afectadas quedan excluidas.
- Ablaciones de componentes: comparar StBR con y sin el modulo `vib`, y SPOT con VAE entrenado sobre subconjunto frente al VAE oficial de los autores (ejecuciones etiquetadas como ablacion).
- Punto de partida para experimentos de offline RL con datos limitados: reutilizar los checkpoints y las recetas de subconjuntos (`subsets/*.json`) para probar variantes de algoritmo o de normalizacion.
- Docencia y formacion en RL: usar politicas preentrenadas de Hopper para ilustrar el ciclo entrenamiento offline, evaluacion normalizada D4RL y analisis de varianza entre semillas.
- Referencia de infraestructura reproducible: el `Dockerfile` y `setup_env.sh` del repositorio de datos permiten reconstruir el entorno exacto (python 3.8.5, gym 0.18.3, mujoco-py 2.1.2.14, MuJoCo 2.1.0, d4rl en commit fijado).

## Benchmarks y rendimiento

Puntuaciones D4RL normalizadas (0-100), formato final / mejor durante el entrenamiento, segun la model card:

| Grupo de checkpoints | s0 | s1 | s2 | s3 | s4 |
|---|---|---|---|---|---|
| StBR 25 % | 60,7 / 100,8 | 16,7 / 101,8 | 76,9 / 102,0 | 97,6 / 101,2 | 93,8 / 101,4 |
| StBR 10 % | 86,4 / 101,0 | 92,3 / 100,4 | 53,1 / 99,8 | 100,2 / 101,2 | 100,4 / 101,2 |
| SPOT 25 % (VAE de subconjunto) | 89,2 / 100,4 | 67,0 / 85,5 | no disponible (proceso terminado dos veces) | 83,1 / 101,1 | 97,1 / 101,3 |
| SPOT 10 % (VAE de subconjunto) | 79,1 / 96,1 | no disponible | no disponible | no disponible | no disponible |
| SPOT ablacion (VAE oficial) | no disponible | no disponible | 25 %: 71,4 / 100,5 | 10 %: 78,2 / 101,3 | no disponible |

Contexto del veredicto: bajo evaluacion final (protocolo primario), la afirmacion de la Tabla 5 del articulo queda refutada; las mejores puntuaciones de StBR reproducen casi exactamente los numeros del paper. El analisis completo y la regla preregistrada estan en `RESULTS.md` del repositorio de datos.

## Requisitos de hardware

- Inferencia: no se reporta VRAM especifica; se trata de MLPs pequenos sobre observaciones de 11 dimensiones, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- Entrenamiento: se ejecuto en GPU Tesla T4 (Modal), 1 millon de pasos de gradiente con batch 256; una T4 o superior es suficiente.
- GPU recomendadas: cualquier GPU con CUDA compatible con torch 2.4.1+cu121; no se requiere A100 ni H100.
- Despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). La carga se hace con los repositorios `DarrenJum/StBR` y `thuml/SPOT` en los commits fijados, dentro del entorno python 3.8.5 con MuJoCo 2.1.0 y d4rl.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (hopper-medium-v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stbr-hopper-policies (StBR) | No disponible | No aplica | Mejor: ~100-102 en todas las semillas; final variable (16,7-100,4) | MIT | Hugging Face, 0 descargas |
| SPOT (checkpoints incluidos en el mismo repo) | No disponible | No aplica | Mejor: 85,5-101,3; final 67,0-97,1 en las ejecuciones validas | MIT (repositorio) | Incluido en el mismo repo |
| Politicas D4RL de referencia (CQL, IQL, TD3+BC) | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Son artefactos de investigacion para reproduccion y verificacion, no politicas de proposito general; solo funcionan en `hopper-medium-v2` con la normalizacion de estados del subconjunto correspondiente.
- La normalizacion usa media y desviacion tipica del subconjunto; si se carga con la normalizacion del dataset completo, las puntuaciones no seran validas.
- Falta 1 de los 17 conjuntos: `spot/fraction_0.25/seed_3` se perdio por una preemption del contenedor y las escrituras del reintento no llegaron al volumen.
- Las semillas 1-4 de SPOT al 10 % y la semilla 2 de SPOT al 25 % activaron el interruptor de divergencia de los autores (`Q.mean() > 1e4`) y sus checkpoints estan excluidos por ser artefactos de entrenamiento temprano; los reintentos reprodujeron la divergencia de forma determinista.
- Desviacion declarada: se entreno con torch 2.4.1+cu121 en lugar del stack original de SPOT (torch 1.10 + cudatoolkit 10), sin cambiar hiperparametros.
- Alta varianza entre semillas en evaluacion final (por ejemplo, StBR 25 % va de 16,7 a 97,6), lo que desaconseja usar una sola semilla como referencia.
- La licencia MIT cubre el repositorio, pero los repositorios de origen (StBR y SPOT) y D4RL tienen sus propias condiciones que conviene revisar antes de un uso derivado.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; la etiqueta `language: en` de la model card es meramente administrativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggigelmo1/stbr-hopper-policies
- Resultados y protocolo (RESULTS.md): https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/hopper-medium-v2-subsets/blob/main/RESULTS.md
- Articulo StBR: arXiv:2610.38238
- Repositorio StBR: https://github.com/DarrenJum/StBR (commit c47ebe2bf1c4bc801a225c8b86ae00917e7e706a)
- Repositorio SPOT: https://github.com/thuml/SPOT (commit 4be91cce407e93a8631043328f868b1b7abb86ba)
- Perfil del autor en Hugging Face: https://huggingface.co/ggigelmo1
- Perfil del autor en GitHub: https://github.com/ggigelmo
