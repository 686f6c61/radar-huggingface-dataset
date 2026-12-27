# Fungshing/DriveReferee

## Resumen

DriveReferee es un conjunto de checkpoints para modelos de accion-mundo (world-action models) orientados a conduccion autonoma, desarrollado por Fungshing (Fengcheng Yu y colaboradores) y publicado en arXiv (2609.22762). Se trata de un fine-tuning de nvidia/Cosmos3-Nano sobre el split navtrain del benchmark NAVSIM, sin datos externos de entrenamiento, que resuelve el problema de generar trayectorias de conduccion seguras y geometricamente coherentes a partir de observaciones de camara.

El modelo recibe una unica camara frontal (4 fotogramas de historial mas el fotograma actual), el estado del ego y el comando de conduccion, y produce conjuntamente una trayectoria de 4 segundos y el video futuro correspondiente. La aportacion principal del trabajo es un mecanismo de "veredicto geometrico de seguridad" (referee) que no requiere ser aprendido, aplicado mediante destilacion y seleccion con compuerta (gated selection) sobre multiples candidatos de trayectoria.

Es relevante ahora porque demuestra que se pueden mejorar metricas de seguridad en planificacion de conduccion (PDMS y EPDMS) sobre un world-action model preentrenado de gran escala sin datos adicionales, y porque publica los checkpoints y las trayectorias de evaluacion (formato de submision NAVSIM v1.1) para reproducibilidad. El repositorio ocupa 63.0 GB y contiene dos carpetas de checkpoints de aproximadamente 31.5 GB cada una.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model derivado de nvidia/Cosmos3-Nano (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 4 fotogramas de historial + fotograma actual, estado del ego y comando de conduccion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal de conduccion; no se especifican idiomas) |
| Licencia | OpenMDW-1.1 (openmdw1.1-license) |
| Formato de pesos | no disponible (checkpoints en carpetas `h4_80k_merged/` y `distilled_merged/`; descarga via `hf download`) |

## Arquitectura y entrenamiento

DriveReferee se construye como un fine-tuning de nvidia/Cosmos3-Nano sobre el split navtrain de NAVSIM, sin datos de entrenamiento externos. El modelo es un world-action model: genera de forma conjunta una trayectoria de 4 segundos (8 poses a 2 Hz) y el video futuro, condicionado por una camara frontal con 4 fotogramas de historial y el fotograma actual, el estado del ego y el comando de conduccion. La libreria asociada es `cosmos`.

El proceso de entrenamiento consta de dos fases principales documentadas en el paper: una politica base entrenada solo por imitacion durante 80.000 pasos (checkpoint `h4_80k_merged/`), y una segunda fase de destilacion del referee (checkpoint `distilled_merged/`) que incorpora veredictos geometricos de seguridad que, segun el titulo del trabajo, no necesitan ser aprendidos. La evaluacion final anade una seleccion con compuerta (gated selection) entre K = 2 trayectorias candidatas. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion conjunta de trayectoria de conduccion (4 s, 8 poses a 2 Hz) y video futuro a partir de camara frontal, estado del ego y comando de conduccion.
- Planificacion de trayectorias con veredictos geometricos de seguridad integrados mediante destilacion.
- Seleccion con compuerta entre multiples candidatos de trayectoria (K = 2 en la configuracion evaluada).
- Evaluacion estandarizada en NAVSIM (PDMS con devkit v1.1 y EPDMS con devkit v2).
- Exportacion de trayectorias en formato de submision NAVSIM v1.1 (`trajectories/*.pkl`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Investigacion en planificacion para conduccion autonoma: el modelo permite reproducir los resultados del paper sobre NAVSIM navtest (12.146 escenas) usando los checkpoints y las trayectorias publicadas, lo que facilita la comparacion con otras politicas.
- Evaluacion de seguridad geometrica: el mecanismo de referee destilado puede emplearse para filtrar trayectorias candidatas generadas por politicas base, mejorando PDMS de 91.08 a 91.96 y EPDMS de 90.69 a 91.61.
- Generacion de video futuro condicionada por acciones: al producir video y trayectoria de forma conjunta, el modelo sirve para simulacion y analisis contrafactual de maniobras en escenarios NAVSIM.
- Baseline para fine-tuning posterior: los checkpoints `h4_80k_merged` y `distilled_merged` pueden usarse como punto de partida para nuevas politicas en el dominio de conduccion sin repetir el entrenamiento.
- Validacion de pipelines de evaluacion: las trayectorias en `trajectories/*.pkl` permiten verificar la integracion con el devkit oficial de NAVSIM (`run_pdm_score_from_submission.py`) antes de desplegar modelos propios.
- Estudio de destilacion de restricciones geometricas: el trabajo puede replicarse sobre otros world-action models para evaluar si los veredictos de seguridad no aprendidos mejoran metricas de planificacion en otros entornos.

## Benchmarks y rendimiento

Resultados sobre el split completo de NAVSIM navtest (12.146 escenas). Las dos primeras filas usan una trayectoria muestreada por escena (seed 0); la tercera anade seleccion con compuerta entre dos candidatos. PDMS con devkit oficial NAVSIM v1.1 y EPDMS con devkit v2.

| Modelo | PDMS | EPDMS | Checkpoint | Trayectorias |
|---|---|---|---|---|
| Politica base (solo imitacion, 80k pasos) | 91.08 | 90.69 | `h4_80k_merged/` | `trajectories/base.pkl` |
| + destilacion del referee | 91.96 | 91.61 | `distilled_merged/` | `trajectories/distilled.pkl` |
| + seleccion con compuerta (K = 2), metodo completo | 92.02 | 91.56 | `distilled_merged/` | `trajectories/distilled_gated.pkl` |

No se han publicado en la informacion disponible comparativas con otros modelos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Cada carpeta de checkpoint ocupa aproximadamente 31.5 GB, lo que da una referencia del peso en disco; no se especifica el requisito de memoria en GPU.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria asociada es `cosmos`; la evaluacion se realiza con los scripts del repositorio de codigo (`scripts/08_evaluate.sh`, `scripts/_dump_sharded.sh`) y con el devkit oficial de NAVSIM v1.1 y v2. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | PDMS (navtest) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DriveReferee (metodo completo) | nvidia/Cosmos3-Nano | no disponible | no disponible | 92.02 | OpenMDW-1.1 | Hugging Face (Fungshing/DriveReferee) |
| DriveReferee (politica base) | nvidia/Cosmos3-Nano | no disponible | no disponible | 91.08 | OpenMDW-1.1 | Hugging Face (Fungshing/DriveReferee) |
| nvidia/Cosmos3-Nano (base sin fine-tuning) | - | no disponible | no disponible | no disponible | no disponible | Hugging Face (nvidia/Cosmos3-Nano) |

No se dispone de datos de otros modelos comparables de planificacion en NAVSIM en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en conduccion autonoma sobre NAVSIM; su entrada se limita a una camara frontal, estado del ego y comando de conduccion, por lo que no es un modelo de proposito general.
- Las metricas se reportan unicamente sobre NAVSIM navtest (12.146 escenas) y con el protocolo descrito; no hay evidencia de generalizacion a otros conjuntos o entornos reales en la informacion disponible.
- El metodo completo con seleccion con compuerta (K = 2) mejora PDMS pero reduce ligeramente EPDMS respecto a la destilacion sin compuerta (91.56 frente a 91.61), lo que debe considerarse al elegir configuracion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al generar video futuro y trayectorias, la coherencia con escenarios fuera de distribucion no esta documentada.
- Restricciones de licencia: los checkpoints derivan de Cosmos3-Nano y se publican bajo la misma licencia OpenMDW-1.1; deben revisarse los terminos de dicha licencia para uso comercial.
- La informacion disponible no incluye parametros del modelo, cuantizaciones ni requisitos de memoria en GPU, lo que dificulta estimar costes de despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-27, por lo que se trata de una publicacion muy reciente sin validacion externa registrada.

## Enlaces

- Hugging Face: https://huggingface.co/Fungshing/DriveReferee
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Paper: https://arxiv.org/abs/2609.22762
- Codigo: https://github.com/ffengc/drivereferee
- Pagina del proyecto: https://ffengc.github.io/drivereferee/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
