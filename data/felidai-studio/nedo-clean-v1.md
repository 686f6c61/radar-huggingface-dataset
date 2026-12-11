# felidai-studio/nedo-clean-v1

## Resumen

NeDO Clean v1 (`nedo-clean-v1`) es un checkpoint del optimizador neuronal de simulacion de deformables NeDO (Neural Deformable Optimizer), publicado por felidai-studio. No es un modelo de lenguaje: es una red neuronal pequena (113.574 parametros en fp32) que actua como solver de fisica para simulacion de telas y cuerpos deformables, sustituyendo o complementando un solver clasico de energias. Su interes es que se ha reentrenado desde cero sin activos con licencias restrictivas (SMPL, SMPL-X, STAR, HOOD, ContourCraft, VTO-Dataset, AMASS), de modo que todo el pipeline queda bajo Apache-2.0 y es apto para uso comercial.

El modelo mantiene la arquitectura del NeDO original: ancho 96, profundidad 1, 30 iteraciones por paso, `dt=1/300`, caracteristicas de vertice de 9 canales y un unico `MeanGraphBlock` con agregacion por media de vecinos. Se distribuye junto con pesos empaquetados en binario plano little-endian listos para un SSBO de Vulkan, un JSON con offsets y formas, vectores de referencia dorados y una especificacion matematica autocontenida para reimplementar el bucle de inferencia en GLSL.

Es relevante para desarrolladores de graficos e investigacion en simulacion porque ofrece un solver neuronal de deformables con licencia limpia, verificable numericamente (error maximo por debajo de 1e-9 en los vectores de referencia) y con artefactos pensados para portarlo a compute shaders, algo poco habitual en este nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de optimizacion de deformables NeDO: `width=96`, `depth=1`, 30 iteraciones, `dt=1/300`, 9 canales por vertice, 1 `MeanGraphBlock` con agregacion por media de vecinos, `LayerNorm`, `direction_head` con `tanh`, `scale_head` con `2*tanh(q/2) - 1`, `MIN_LOG_SCALE=-20.0` |
| Parametros totales | 113.574 (fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publican pesos fp32) |
| Idiomas soportados | no disponible (no aplica; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`nedo_clean_v1.pt`), binario plano little-endian `float32` (`weights/nedo_weights.bin`, 454.296 bytes) y JSON de offsets (`weights/nedo_weights.json`) |

## Arquitectura y entrenamiento

La arquitectura es la del NeDO original sin cambios: una red de un solo bloque que opera sobre caracteristicas de vertice de 9 canales, con agregacion por media de vecinos en un `MeanGraphBlock`, normalizacion `LayerNorm` y dos cabezas de salida, una de direccion con `tanh` y otra de escala con `2*tanh(q/2) - 1` acotada por `MIN_LOG_SCALE=-20.0`. El bucle de inferencia ejecuta 30 iteraciones por paso con `dt=1/300`. El checkpoint se entreno durante 500.000 pasos.

El entrenamiento se hizo desde cero sin activos con licencias problematicas: no usa cuerpos SMPL/SMPL-X/STAR, ni prendas HOOD/ContourCraft, ni VTO-Dataset, ni movimientos AMASS. En su lugar emplea un humanoide parametrico procedural original de 22 articulaciones (espacio de forma de 8 dimensiones, 3.401 vertices), una suite de 17 prendas procedurales (14 de una capa y 3 multicapa con `StitchEnergy`) y 60 secuencias de captura de movimiento de CMU Graphics Lab a 30 Hz convertidas a BVH. La documentacion incluye `LICENSES.md` con la procedencia completa y las clausulas textuales de uso comercial. No se mencionan fases de RLHF ni DPO, propias por otra parte de modelos de lenguaje.

## Capacidades

- Simulacion de telas y cuerpos deformables mediante optimizacion neuronal de energias fisicas.
- Resolucion de escenas con colision y penetracion, con verificacion de divergencia sobre 15 escenas de referencia.
- Soporte de prendas multicapa con energia de costura (`StitchEnergy`).
- Ejecucion en runtime propio: pesos empaquetados para un unico SSBO de Vulkan y especificacion para reimplementar el bucle en GLSL.
- Verificacion numerica mediante vectores de referencia dorados (3 pasos x 30 iteraciones por escena para `cloth_sphere_small` y `tet_beam_small`, error maximo por debajo de 1e-9).
- Integracion con PyTorch mediante `state_dict` para prototipado e investigacion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Simulacion de telas en tiempo real en motores graficos: el modelo se integra como compute shader de Vulkan cargando `nedo_weights.bin` en un SSBO y ejecutando 30 iteraciones por frame con `dt=1/300`, lo que encaja con la cadencia de un solver de fisica por subpaso.
- Prototipado de investigacion en simulacion de deformables: el `state_dict` de PyTorch permite reproducir el solver, comparar contra el NeDO original y experimentar con nuevas energias sin depender de activos con licencia restrictiva.
- Productos comerciales con requisitos de licencia limpia: al no incluir SMPL, AMASS, HOOD ni VTO-Dataset, el checkpoint y sus datos de entrenamiento quedan bajo Apache-2.0, lo que facilita su inclusion en software propietario.
- Validacion de portes a otros runtimes: los vectores de referencia dorados y el `INFERENCE.md` permiten comprobar paso a paso que una reimplementacion en GLSL, CUDA u otro backend reproduce el comportamiento numerico esperado.
- Generacion de contenido de vestuario virtual: la suite de 17 prendas procedurales y el humanoide de 3.401 vertices permiten simular caida y ajuste de ropa sobre cuerpos sinteticos en pipelines de render.
- Pruebas de regresion en motores de fisica: las 15 escenas de benchmark y los videos lado a lado sirven como suite de evaluacion para detectar divergencias o aumentos de energia de estiramiento tras cambios en el solver.
- Educacion y demostraciones tecnicas: el tamano reducido (113.574 parametros, 454.296 bytes de pesos) permite desplegar el modelo en entornos con recursos limitados y mostrar el funcionamiento de un optimizador neuronal de fisica en una sola GPU integrada.

## Benchmarks y rendimiento

Resultados publicados en `EVAL_REPORT.md` sobre las 15 escenas de benchmark del README, comparando con el checkpoint upstream `2026-12-05.pt`:

| Metrica | Resultado |
|---|---|
| Escenas sin divergencia | 15 de 15 |
| Escenas iguales o mejores que upstream | 13 de 15 |
| Escena `basketball` | Superada; upstream divergia a energia 9,88e4 |
| Escena `breakdancing` | Penetraciones reducidas un 44% |
| Escena `teapot-random` | Mejora de 21x frente a upstream |
| Escenas `kick` y `two-layers` | Mayor energia de estiramiento que upstream, con 0 penetraciones y sin divergencia |
| Vectores de referencia | Error maximo de actualizacion por debajo de 1e-9 verificado en NumPy puro |

No se han publicado resultados de benchmarks estandar de simulacion (tipo MMLU, HumanEval o GSM8K, que no aplican) mas alla de la comparacion contra el checkpoint upstream en las 15 escenas indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en fp32 (454.296 bytes); el consumo real lo domina el estado de la simulacion (vertices, restricciones y buffers), no la red.
- GPU recomendadas: cualquier GPU con soporte de Vulkan compute shaders para el runtime empaquetado; para el checkpoint PyTorch, cualquier GPU con CUDA es suficiente dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en GPUs integradas con Vulkan, por el reducido numero de parametros.
- Opciones de despliegue: runtime Vulkan/GLSL propio a partir de `weights/nedo_weights.bin`; PyTorch cargando `nedo_clean_v1.pt`; reimplementaciones en otros backends guiadas por `INFERENCE.md`.
- Latencia y throughput estimados: no disponibles. El coste depende del numero de vertices y de las 30 iteraciones por paso, no del tamano de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeDO Clean v1 | 113.574 | Solver neuronal de deformables, sin activos restrictivos | Apache-2.0 | Hugging Face (`felidai-studio/nedo-clean-v1`) |
| NeDO upstream (`zhojyu/nedo`, checkpoint `2026-12-05.pt`) | 113.574 (misma arquitectura) | Solver neuronal de deformables con datos de entrenamiento originales | Apache-2.0 | GitHub `zhojyu/nedo` |
| Solver clasico de energias (referencia conceptual) | no disponible | Optimizacion fisica iterativa sin red neuronal | depende de implementacion | no disponible |

No se dispone de datos de benchmarks comparativos con otros solvers neuronales de deformables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en ese sentido es un error de categoria.
- El checkpoint se entrena con cuerpos y prendas procedurales; puede generalizar peor que el upstream en escenas con morfologias o telas fuera de esa distribucion.
- Dos escenas (`kick` y `two-layers`) presentan mayor energia de estiramiento que el upstream, aunque sin penetraciones ni divergencia; conviene revisarlas en produccion.
- La licencia Apache-2.0 cubre el checkpoint y los activos originales, pero los datos CMU MoCap tienen su propia clausula: permiten uso comercial e inclusion en productos, pero prohiben revender el dataset directamente, incluso convertido.
- El uso comercial del codigo y checkpoint upstream requiere conservar `LICENSE` y `NOTICE`; el checkpoint upstream y `nedo-examples` se usaron solo para evaluacion.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque el modelo no procesa lenguaje.
- El repo es muy reciente (creado el 2026-12-11) y no registra descargas ni likes, por lo que la validacion por parte de la comunidad es practicamente nula.
- El rendimiento en runtime depende de la correcta implementacion del bucle de inferencia en GLSL; divergencias en la implementacion pueden producir inestabilidad fisica no atribuible al modelo.

## Enlaces

- Hugging Face: https://huggingface.co/felidai-studio/nedo-clean-v1
- Repositorio upstream NeDO: https://github.com/zhojyu/nedo
- Conversion BVH de CMU MoCap: https://github.com/una-dinosauria/cmu-mocap
- CMU Graphics Lab Motion Capture Database: http://mocap.cs.cmu.edu/
- Artefactos incluidos en el repo: `nedo_clean_v1.pt`, `weights/nedo_weights.bin`, `weights/nedo_weights.json`, `reference.tar.gz`, `INFERENCE.md`, `LICENSES.md`, `EVAL_REPORT.md`, `videos/*_side_by_side.mp4`, `LICENSE`, `NOTICE`
