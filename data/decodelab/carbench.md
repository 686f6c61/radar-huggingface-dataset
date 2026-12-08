# DeCoDELab/CarBench

## Resumen

CarBench es un conjunto de pesos preentrenados para modelos subrogados neuronales que predicen la presion superficial sobre geometrias 3D completas de automoviles, sustituyendo costosas simulaciones de CFD (dinamica de fluidos computacional) por inferencia neuronal. Lo desarrolla el laboratorio DeCoDELab (MIT) y se publica junto al articulo homonimo en *Communications Engineering* (2026). El repositorio agrupa nueve checkpoints de arquitecturas distintas (Transolver-Large, Transolver, Transolver++, TripNet, Point Transformer, RegDGCNN, PointMAE, FNO y PointNet) entrenados sobre el dataset DrivAerNet++ con el mismo split, muestreo y metricas, lo que permite comparar arquitecturas de forma justa.

El modelo resuelve un problema concreto de ingenieria: evaluar la aerodinamica de un diseno de carroceria requiere horas de simulacion CFD de alta fidelidad; un subrogado neuronal predice el campo de presion en segundos con un error relativo L2 en torno al 0,15 para el mejor checkpoint. Es relevante porque estandariza la evaluacion de modelos physics-ML sobre geometrias reales de automocion y libera pesos con licencia MIT, algo poco habitual en este dominio.

No es un modelo de lenguaje: trabaja con nubes de puntos y mallas de superficie, y su salida es un campo escalar de presion cinematica (p/rho, en m2/s2). El contexto, los idiomas y los parametros totales no aplican en el sentido habitual de un LLM; se detallan en la tabla segun la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: Transolver-Large, Transolver, Transolver++, TripNet, Point Transformer, RegDGCNN, PointMAE, FNO, PointNet (subrogados neuronales sobre nubes de puntos/mallas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = geometria 3D) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | MIT (pesos y codigo); dataset DrivAerNet++ CC BY-NC 4.0 |
| Formato de pesos | `.pth` y `.pt` (PyTorch); TripNet usa dos ficheros (`tripnet.pt` + `tripnet_decoder.pt`) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo sino una familia de arquitecturas de aprendizaje profundo geometrico. Transolver y Transolver++ emplean atencion sobre "slices" fisicos para aproximar operadores; TripNet combina un encoder con un decoder separado; Point Transformer y PointMAE son transformers sobre nubes de puntos; RegDGCNN es una red de convolucion dinamica sobre grafos; FNO es un operador neuronal de Fourier; y PointNet es la linea base clasica. Todos reciben la geometria del vehiculo y predicen la presion superficial punto a punto.

El entrenamiento usa DrivAerNet++: 8.121 disenos parametricos de coche simulados con CFD de alta fidelidad, con split disjunto por geometria de 5.819 entrenamiento / 1.148 validacion / 1.154 test. El split, el muestreo y las metricas son identicos para todos los modelos, lo que garantiza comparabilidad. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa (no aplican a este dominio). La presion se expresa en forma cinematica (p/rho).

## Capacidades

- Prediccion del campo de presion superficial sobre geometrias 3D completas de automoviles.
- Inferencia sobre mallas/nubes de puntos en formato VTK (ejemplo incluido `app.smoke_test`).
- Evaluacion estandarizada sobre el split de test de DrivAerNet++ (1.154 disenos).
- Multiples arquitecturas intercambiables con la misma interfaz de evaluacion.
- Verificacion de integridad de pesos mediante SHA-256 (`MANIFEST.json`).
- No soporta tool calling, agentes, vision generica ni capacidades multilingues: es un subrogado fisico especializado.

## Casos de uso

- Optimizacion aerodinamica en fase de diseno: sustituir simulaciones CFD costosas por inferencia del subrogado para explorar rapidamente variantes de carroceria y filtrar candidatos antes de la simulacion de alta fidelidad.
- Estudios de sensibilidad parametrica: evaluar como cambia la presion superficial ante modificaciones de la geometria (estateback, notchback, fastback, bajos lisos o detallados) usando los checkpoints como aproximacion rapida.
- Benchmarking de arquitecturas physics-ML: usar los nueve checkpoints y el split fijo para comparar nuevos modelos geometricos bajo condiciones identicas.
- Docencia e investigacion en CFD asistido por ML: disponer de pesos listos y metricas reproducibles para practicas y validacion de metodos.
- Preentrenamiento y transferencia: partir de un checkpoint (por ejemplo Transolver-Large) y ajustar fino sobre geometrias propias o condiciones de contorno distintas.
- Integracion en pipelines de ingenieria: descargar pesos via `huggingface_hub`, ejecutar inferencia sobre ficheros VTK y encadenar con herramientas CAD/CAE existentes.
- Validacion de integridad en produccion: comprobar hashes SHA-256 contra `MANIFEST.json` antes de desplegar el modelo en un flujo automatizado.

## Benchmarks y rendimiento

Resultados sobre el split de test de DrivAerNet++ (1.154 disenos), reproducidos por cada checkpoint:

| Checkpoint | Modelo | Rel L2 (menor mejor) | R2 (mayor mejor) | MAE (m2/s2) | RMSE (m2/s2) |
|---|---|---|---|---|---|
| `transolver_large.pth` | Transolver-Large | 0,1457 | 0,9595 | 12,18 | 24,1 |
| `transolver.pth` | Transolver | 0,1503 | 0,9577 | 12,75 | 24,6 |
| `transolver_plus.pth` | Transolver++ | 0,1573 | 0,9543 | 13,65 | 25,6 |
| `tripnet.pt` + `tripnet_decoder.pt` | TripNet | 0,1623 | 0,9537 | 13,53 | 25,7 |
| `point_transformer.pth` | Point Transformer | 0,1909 | 0,9359 | 17,05 | 30,3 |
| `regdgcnn.pth` | RegDGCNN | 0,2006 | 0,9327 | 17,41 | 30,9 |
| `pointmae.pth` | PointMAE | 0,2713 | 0,8791 | 22,58 | 41,4 |
| `fno.pth` | FNO | 0,3016 | 0,8503 | 25,02 | 46,2 |
| `pointnet.pth` | PointNet | 0,3803 | 0,7639 | 31,12 | 57,9 |

Nota: PointNet-Large (Rel L2 0,2436, R2 0,9025) no incluye pesos; su codigo y configuracion estan en el repositorio de GitHub para reentrenarlo. Rel L2 es la media sobre geometrias de test; R2 es agrupado sobre todos los puntos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el tamano del repo es de 0,1 GB, lo que sugiere checkpoints ligeros, pero no se documenta el consumo de memoria por modelo.
- GPU recomendadas: no disponibles. Al ser modelos PyTorch de tamano reducido, es probable que quepan en GPU consumer, pero no se confirma en la model card.
- Cabe en GPU consumer: no confirmado; por el tamano del repositorio es plausible, pero no se aporta dato.
- Opciones de despliegue: inferencia via PyTorch y el codigo del repositorio de GitHub (`python -m app.smoke_test`, `scripts/run_single_model.py`); descarga con `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (Rel L2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CarBench Transolver-Large | Subrogado CFD (atencion por slices) | no disponible | no aplica | 0,1457 | MIT | Pesos en HF |
| CarBench Transolver | Subrogado CFD | no disponible | no aplica | 0,1503 | MIT | Pesos en HF |
| CarBench PointNet | Subrogado CFD (linea base) | no disponible | no aplica | 0,3803 | MIT | Pesos en HF |
| PointNet-Large (mismo benchmark) | Subrogado CFD | no disponible | no aplica | 0,2436 | MIT (codigo) | Solo codigo, sin pesos |

La comparativa mas directa la ofrece el propio benchmark, que enfrenta nueve arquitecturas bajo el mismo split. No se dispone de datos de modelos subrogados externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo predice presion superficial sobre geometrias de coche similares a DrivAerNet++; no generaliza a otras formas o condiciones fisicas sin validacion.
- Dependencia del dataset: entrenado sobre DrivAerNet++ (CC BY-NC 4.0); el uso comercial de los pesos MIT puede verse condicionado por la licencia no comercial del dataset de entrenamiento.
- Error no despreciable: el mejor modelo tiene Rel L2 de 0,1457, por lo que no sustituye a una simulacion CFD de alta fidelidad en decisiones criticas.
- Pesos incompletos: PointNet-Large no se libera; hay que reentrenarlo con el codigo del repositorio.
- Sin datos de sesgo, alucinacion ni comportamiento multilingue: no aplican, pero tampoco se documentan analisis de robustez fuera de la distribucion de test.
- Requisitos de hardware y latencia no documentados: conviene medirlos antes de desplegar en produccion.
- Fecha de creacion futura en la ficha de HF (2026-12-07): verificar la version efectiva de los pesos y hashes antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/DeCoDELab/CarBench
- Paper (Communications Engineering, 2026): https://doi.org/10.1038/s44172-026-00805-2
- Codigo: https://github.com/Mohamedelrefaie/CarBench
- Leaderboard: https://web.mit.edu/decode/www/carbench/
- Dataset DrivAerNet++: https://dataverse.harvard.edu/dataverse/DrivAerNet
