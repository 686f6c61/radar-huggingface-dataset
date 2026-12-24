# DexForceAI/embodichain_model

## Resumen
EmbodiChain Model es un repositorio de paquetes de politicas preentrenadas para EmbodiChain, un framework de simulacion y entrenamiento de robots. Lo publica DexForceAI y contiene 12 politicas PPO para tareas de locomocion y seguimiento de movimiento en robots simulados como ANYmal-C, G1, Go1, Go2, H1_2 y MicroDuck. Cada robot incluye configuraciones fisicas `default` y `newton`.

El repositorio tambien incluye bundles de modelos de dinamica neural (NeRD) para Cartpole y Ant, con pesos en formato tensor-only, manifiestos de codec y fisica, avisos de licencia y resumenes de evaluacion. Las politicas PPO se han validado durante 1.000 pasos de control (20 segundos simulados) con FastRT, usando los paquetes publicos DexSim 0.5.0, Warp 1.15.0 y Newton 1.4.0.

Es relevante para investigadores en robotica y aprendizaje por refuerzo que necesiten politicas de locomocion listas para evaluar en simulacion sin entrenar desde cero. No es un modelo de lenguaje: es un conjunto de artefactos de inferencia para control robotico. La licencia de los pesos PPO no esta declarada, lo que limita su uso comercial directo. El tamano del repositorio es de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas PPO (redes neuronales de control) y bundles de dinamica neural NeRD; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelos de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no declarada para los pesos PPO; los bundles de dinamica neural incluyen declaracion Apache-2.0 en sus carpetas versionadas |
| Formato de pesos | ONNX, PyTorch checkpoint y pesos tensor-only segun el bundle |

## Arquitectura y entrenamiento
Las 12 politicas de locomocion estan entrenadas con PPO (Proximal Policy Optimization) mediante aprendizaje por refuerzo. El repositorio no detalla la arquitectura de red de cada politica (numero de capas, dimensiones, funciones de activacion) ni los hiperparametros de entrenamiento. Cada politica se distribuye con un RunManifest, snapshots de configuracion y evidencia de evaluacion, incluyendo `evaluation.json` con contadores de entrenamiento y versiones de runtime.

El bundle H1 de seguimiento de movimiento (dexforce-h1-motion-rwm-dexuni) incluye un checkpoint de PyTorch y un actor ONNX con entrada de referencia externa, y realiza seguimiento de 40 clips retargeted de LAFAN1. Los modelos de dinamica neural (NeRD) para Cartpole y Ant se distribuyen como pesos tensor-only con manifiestos de codec y fisica, y sus datasets HDF5 asociados estan en DexForceAI/embodichain_datasets. Las evaluaciones se realizaron con EmbodiChain main en el commit `1b23ea0a`, FastRT, DexSim 0.5.0, Warp 1.15.0 y Newton 1.4.0.

## Capacidades
- Locomocion simulada para robots cuadrupedos y humanoides: ANYmal-C, G1 (flat locomotion), Go1, Go2, H1_2 y MicroDuck.
- Dos configuraciones fisicas por robot: `default` y `newton`.
- Seguimiento de movimiento del robot H1 con 40 clips retargeted de LAFAN1 mediante el bundle RWM.
- Inferencia de dinamica neural para Cartpole y Ant con bundles NeRD versionados.
- Exportacion a ONNX para integracion en runtimes de simulacion.
- Evaluacion reproducible con manifiestos, snapshots de configuracion y evidencias por bundle.
- No incluye capacidades de lenguaje, vision, tool calling ni agentes conversacionales.

## Casos de uso
- Evaluacion de politicas de locomocion en simulacion: cargar una politica PPO de G1 o ANYmal-C y ejecutar 1.000 pasos de control con FastRT para reproducir los resultados publicados.
- Comparacion de backends fisicos: ejecutar la misma politica con las configuraciones `default` y `newton` para medir diferencias de estabilidad y rendimiento.
- Investigacion en aprendizaje por refuerzo: usar los checkpoints como linea base para fine-tuning o para estudiar tecnicas de PPO en control continuo.
- Desarrollo de pipelines de simulacion robotica: integrar los actores ONNX en un bucle de control con DexSim y Warp para prototipar controladores.
- Seguimiento de movimiento humanoide: emplear el bundle RWM de H1 con la biblioteca de referencias LAFAN1 para evaluar tecnicas de retargeting y tracking.
- Modelado de dinamica neuronal: usar los bundles NeRD de Cartpole y Ant y sus datasets HDF5 para entrenar y validar modelos de dinamica.
- Reproducibilidad de experimentos: aprovechar los RunManifest y `evaluation.json` para auditar versiones de runtime y contadores de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evidencia de rendimiento es que las 12 politicas PPO completaron 1.000 pasos de control (20 segundos simulados) con FastRT, y que G1 se evaluo tambien en modo headless en ambos backends partiendo de caches vacias. Para los modelos NeRD, la documentacion indica que el drift a largo plazo en Ant sigue siendo significativo y que no se ha establecido la reproduccion de la precision del paper.

## Requisitos de hardware
- Los modelos son de control robotico, no de lenguaje; la VRAM depende del tamano de cada politica, no disponible en la informacion.
- El repositorio completo ocupa 0,3 GB, por lo que los pesos caben en cualquier GPU consumer con poca memoria.
- La carga computacional dominante es la simulacion fisica con DexSim, Warp y Newton, no la inferencia de la red.
- No se especifican GPU recomendadas; el requisito principal es compatibilidad con Warp 1.15.0 y Newton 1.4.0.
- Opciones de despliegue: runtime nativo de EmbodiChain, exportacion ONNX y ejecucion headless (evaluada en G1).
- Latencia y throughput no disponibles; las evaluaciones se miden en pasos de control simulados, no en tokens por segundo.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Las politicas PPO de EmbodiChain podrian compararse con otros repositorios de politicas de locomocion entrenadas con RL (por ejemplo, soluciones de Sim2Real para cuadrupedos), pero no hay datos de parametros, contexto ni rendimiento de alternativas en la informacion disponible.

## Limitaciones y advertencias
- Los pesos de las politicas PPO no declaran licencia; la licencia del codigo de EmbodiChain no establece sus terminos de redistribucion. El uso comercial no esta claro.
- El bundle H1 RWM esta declarado para investigacion en simulacion; no se garantiza su transferencia a robots reales.
- Los modelos NeRD son releases de investigacion; en Ant el drift a largo plazo es significativo y no se ha reproducido la precision del paper.
- No se documentan sesgos ni riesgos de alucinacion, al no ser modelos de lenguaje.
- El soporte automatico `--pretrained` en EmbodiChain estaba en preparacion; los bundles usan el layout RUN nativo.
- Los assets de robot se distribuyen por separado en DexForceAI/embodichain_data, por lo que la evaluacion requiere descargarlos.
- No hay datos de cuantizacion, parametros ni idiomas; no aplica a modelos de control.

## Enlaces
- Hugging Face: https://huggingface.co/DexForceAI/embodichain_model
- Indice de modelos: https://huggingface.co/DexForceAI/embodichain_model/blob/main/index.json
- Bundle H1 RWM: https://huggingface.co/DexForceAI/embodichain_model/tree/main/policies/dexforce-h1-motion-rwm-dexuni
- Indice de dinamica neural: https://huggingface.co/DexForceAI/embodichain_model/blob/main/neural_dynamics/index.json
- Datasets: https://huggingface.co/datasets/DexForceAI/embodichain_datasets
- Repositorio EmbodiChain: https://github.com/DexForce/EmbodiChain
- Documentacion de evaluacion de politicas: https://github.com/DexForce/EmbodiChain/blob/main/docs/source/guides/cli.md#policy-evaluation
