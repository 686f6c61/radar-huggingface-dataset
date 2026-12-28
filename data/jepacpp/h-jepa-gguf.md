# jepacpp/h-jepa-GGUF

## Resumen

H-JEPA-GGUF es la conversion a formato GGUF de los checkpoints oficiales de H-JEPA (Hierarchical Joint Embedding Predictive Architecture), un conjunto de modelos del mundo (*world models*) condicionados por accion publicados por Zhang, Terver, Rabbat, LeCun y Balestriero (arXiv 2610.06805) bajo el repositorio jepa-world-models/h-jepa. La conversion la mantiene el usuario jepacpp y esta pensada para ejecutarse con jepa.cpp, un motor C/C++ basado en ggml que no requiere Python ni PyTorch en tiempo de ejecucion.

El modelo no es un modelo de lenguaje: es un planificador latente para robotica. Entrena de forma jerarquica una pila de modelos JEPA condicionados por accion, donde el nivel 1 predice el siguiente estado en el espacio latente de un codificador de imagenes ViT y cada nivel superior recodifica cada estado *stride* del nivel inferior y predice un macro-paso condicionado por una macro-accion latente. El repositorio incluye 23.603.282 parametros de pesos en metadatos del Hub y un tamano total de 7,7 GB repartido entre multiples ficheros cuantizados (fp32, fp16 y q8_0) de configuraciones L1 a L4 para los entornos OGBench Cube y Visual AntMaze, ademas de los baselines HWM y LeWM.

Su relevancia ahora radica en que permite ejecutar planificacion por gradiente descendente top-down sobre un modelo del mundo en una CPU, dentro de un nodo ROS 2, con paridad numerica verificada frente a la implementacion PyTorch de los autores (coseno minimo de 1.0000000 en fp32). Es un caso poco comun de modelo de robotica distribuido en GGUF y ejecutable sin stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerarquia de modelos JEPA condicionados por accion (codificador ViT + codificadores de estado por nivel + codificador de accion + predictor latente); no es un transformer de lenguaje |
| Parametros totales | 23.603.282 (metadatos del Hub); el numero exacto varia por configuracion L1-L4 y por entorno |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica como ventana de tokens; el horizonte se define por niveles y horizontes de planificacion, p. ej. `--horizons 2,2,5`) |
| Tipos de cuantizacion | f32 (fp32), f16 (fp16), q8_0 (GGUF) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | GGUF (para jepa.cpp / ggml) |

## Arquitectura y entrenamiento

H-JEPA entrena de extremo a extremo una jerarquia de modelos del mundo JEPA condicionados por accion. El nivel 1 predice un paso hacia delante en el espacio latente de un codificador de imagenes ViT. Cada nivel superior recodifica cada *stride*-esimo estado del nivel inferior y predice uno de sus propios pasos, condicionado por una macro-accion latente. El repositorio incluye tres familias: `hjepa_l{N}` (H-JEPA con N niveles), `hwm_l{N}` (baseline HWM con codificadores superiores identidad) y `lewm` (baseline plano de un solo nivel).

Los checkpoints son los publicados por los autores, convertidos a GGUF e integrados en jepa.cpp, que implementa el codificador, los codificadores de estado de cada nivel, el codificador de accion, el predictor, el rollout latente y el planificador por gradiente top-down del articulo (`jepa_hjepa_*` en `include/jepa.h`). Se distribuye una semilla de cada configuracion publicada: semilla 42 para entornos simulados y semilla 1 para DROID. La paridad numerica con PyTorch se verifico con `test-predictor --hjepa` contra activaciones volcadas de los modulos originales (`scripts/parity/hjepa_reference.py`), comparando tokens del codificador, estados por nivel, acciones latentes, embeddings de accion, predicciones teacher-forced, rollouts autorregresivos y la cadena completa de fotogramas a estados de nivel superior. No se dispone de datos sobre el numero de tokens o episodios de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Planificacion latente en robotica: genera acciones a partir de una observacion actual y una imagen objetivo con `jepa-plan`.
- Rollout latente autorregresivo y prediccion teacher-forced multinivel.
- Planificacion por gradiente descendente top-down sobre la jerarquia completa.
- Condicionamiento por accion y por macro-accion latente en cada nivel de la jerarquia.
- Bucle cerrado look-plan-execute en ROS 2 sobre CPU: observar, planificar, ejecutar diez pasos y volver a observar.
- Procesamiento de imagenes como objetivo: la meta se especifica como una imagen, no como una recompensa escalar.
- Entrada de estado articular opcional (el robot del laberinto recibe su estado articular actual y en la meta, pero no su posicion).
- No soporta generacion de texto, tool calling, function calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Planificacion de manipulacion en OGBench Cube: con dos ficheros GGUF y el bucle cerrado de jepa.cpp se resuelven 22 de las 50 tareas de evaluacion usando la configuracion del articulo pero con 200 muestras de nivel 2 en lugar de 800.
- Navegacion de un robot cuadrupedo en Visual AntMaze: el fichero `ant/ant_hjepa_l3-seed42-f16.gguf` resuelve 3 de las 4 tareas probadas con un cuarto de las muestras del articulo, integrando estado articular actual y de meta.
- Control de robotica en un nodo ROS 2: `ros2/jepa_demo` demuestra el bucle observar-planificar-ejecutar-ejecutar diez pasos sobre CPU, sin Python ni PyTorch en produccion.
- Prototipado en estaciones de trabajo sin GPU: los ficheros q8_0 de 18 a 68 MB permiten ejecutar el planificador en portatiles y equipos embebidos para validar politicas antes de pasar a hardware robotico.
- Evaluacion academica de arquitecturas jerarquicas frente a baselines: el repositorio incluye H-JEPA, HWM y LeWM con la misma semilla y configuracion, lo que permite reproducir comparativas controladas en Cube y AntMaze.
- Despliegue embebido en robots con recursos limitados: al no requerir stack de Python ni dependencias de gran tamano, el binario jepa.cpp mas un fichero q8_0 de decenas de megabytes cabe en sistemas empotrados.
- Investigacion en world models latentes: los scripts de paridad (`scripts/parity/hjepa_reference.py`) permiten auditar cada etapa frente a la referencia PyTorch antes de entrenar variantes propias.

## Benchmarks y rendimiento

Resultados de tareas resueltas en bucle cerrado con jepa.cpp (planificador en nodo ROS 2 sobre CPU) frente a la configuracion completa del articulo:

| Fichero | Entorno | Resueltas con jepa.cpp | Articulo (configuracion completa) |
|---|---|---|---|
| `cube/cube_hjepa_l3-seed42-f16.gguf` | OGBench Cube | 22 de 50 | 60 % |
| `ant/ant_hjepa_l3-seed42-f16.gguf` | Visual AntMaze | 3 de 4 tareas probadas (muestra insuficiente para tasa) | 73 % |

Paridad numerica frente a PyTorch (activaciones del codificador, estados por nivel, acciones latentes, embeddings de accion, predicciones teacher-forced, rollouts autorregresivos y cadena completa):

| Fichero | Niveles | Tamano | cos min | rel max |
|---|---|---|---|---|
| `ant_hjepa_l2-seed42-f32` | 2 | 94,4 MB | 1.0000000 | 1,3e-06 |
| `ant_hjepa_l2-seed42-f16` | 2 | 55,0 MB | 0.9999910 | 3,1e-03 |
| `ant_hjepa_l2-seed42-q8_0` | 2 | 36,6 MB | 0.9933167 | 1,1e-01 |
| `ant_hjepa_l3-seed42-f32` | 3 | 139,3 MB | 1.0000000 | 7,7e-07 |
| `ant_hjepa_l3-seed42-f16` | 3 | 81,9 MB | 0.9999981 | 1,3e-03 |
| `ant_hjepa_l3-seed42-q8_0` | 3 | 55,0 MB | 0.9983362 | 4,8e-02 |
| `ant_hjepa_l4-seed42-f32` | 4 | 184,2 MB | 1.0000000 | 3,1e-06 |
| `ant_hjepa_l4-seed42-f16` | 4 | 108,7 MB | 0.9999975 | 2,4e-03 |
| `ant_lewm-seed42-q8_0` | 1 | 18,1 MB | 0.9984276 | 3,4e-02 |
| `cube_hjepa_l2-seed42-f32` | 2 | 93,0 MB | 1.0000000 | 8,9e-07 |
| `cube_hjepa_l3-seed42-f16` | 3 | 79,2 MB | 0.9999998 | 7,2e-04 |
| `cube_hjepa_l4-seed42-q8_0` | 4 | 67,7 MB | 0.9998970 | 1,5e-02 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; los tamanos de fichero (18 MB para LeWM q8_0 hasta 188,6 MB para configuraciones L4 fp32) sugieren ejecucion holgada en memoria de sistema o VRAM modesta.
- El planificador de referencia se ejecuta en una CPU dentro de un nodo ROS 2 sin GPU, lo que establece un suelo de requisitos muy bajo.
- Cabe en cualquier GPU de consumo y en sistemas sin GPU; no se especifican modelos concretos (A100, H100, RTX 4090) porque no resultan necesarios para estos tamanos.
- Opciones de despliegue: jepa.cpp (motor C/C++ con ggml, sin Python ni PyTorch), descarga via `hf download jepacpp/h-jepa-GGUF`, y el nodo ROS 2 en `ros2/jepa_demo`; llama.cpp, vLLM, Ollama y TGI no aplican a este formato de modelo.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor indica que el planificador corre en CPU y que los videos muestran pausas de planificacion recortadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jepacpp/h-jepa-GGUF (este) | 23,6 M (Hub) | no disponible | 22/50 en Cube; 3/4 en AntMaze con ajustes reducidos | MIT | Hugging Face |
| jepa-world-models/h-jepa (H-JEPA, HWM, LeWM originales) | no disponible | no disponible | 60 % en Cube; 73 % en AntMaze (configuracion completa) | no disponible | Hugging Face, PyTorch |
| LeWM (baseline plano incluido en este repo) | no disponible | no disponible | no disponible | MIT (heredada) | GGUF dentro de este repo |
| Otros world models latentes condicionados por accion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto ni responde instrucciones: cualquier expectativa de LLM, agentes conversacionales o tool calling es erronea.
- El rendimiento del bundle GGUF es inferior al del articulo no solo por cuantizacion, sino porque se usan menos muestras de planificacion (200 en lugar de 800 en nivel 2, y un cuarto de muestras en AntMaze); no se debe confundir el resultado de 22/50 con una perdida de calidad implicita de las cuantizaciones.
- La cuantizacion q8_0 introduce desviaciones apreciables en el peor caso (cos min de 0,9933 y rel max de 0,11 en `ant_hjepa_l2-seed42-q8_0`); para paridad estricta con la referencia deben usarse f32 o f16.
- El planificador requiere una imagen objetivo en contexto, por lo que las tareas deben expresarse como alcanzar un estado visual concreto.
- Se distribuye una sola semilla por configuracion (42 en simulacion, 1 en DROID), lo que limita el analisis de varianza entre ejecuciones.
- Los resultados en AntMaze son con 3 de 4 tareas y muestras reducidas: no existe tasa fiable publicada para este bundle.
- No hay datos sobre generalizacion fuera de los entornos de entrenamiento (OGBench Cube y Visual AntMaze), sesgos, composicion del dataset ni riesgos de alucinacion (no aplica el concepto en sentido linguistico).
- La licencia MIT es permisiva para uso comercial, pero el modelo base pertenece a jepa-world-models/h-jepa y conviene verificar la licencia del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/jepacpp/h-jepa-GGUF
- Modelo base: https://huggingface.co/jepa-world-models/h-jepa
- Articulo: https://arxiv.org/abs/2610.06805
- Codigo de los autores: https://github.com/kevinghst/H-JEPA
- Motor jepa.cpp: https://github.com/aselimc/jepa.cpp
- Demo ROS 2: https://github.com/aselimc/jepa.cpp/tree/main/ros2/jepa_demo
