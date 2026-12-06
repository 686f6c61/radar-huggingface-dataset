# agentic-learning-ai-lab/jepa-cpp-umaze-parity

## Resumen

`jepa-cpp-umaze-parity` es un conjunto de artefactos de prueba publicado por el laboratorio agentic-learning-ai-lab para validar jepa.cpp, un runtime de inferencia escrito sobre ggml para modelos de mundo JEPA condicionados por accion. No es un modelo de lenguaje ni un checkpoint de referencia para resultados de planificacion: es un modelo de mundo pequeno, entrenado por el propio autor, cuyo unico proposito es comprobar la paridad numerica entre la implementacion en PyTorch y la implementacion en C++/ggml.

El modelo subyacente es un `dino_wm` de tipo `dino_channel`, compuesto por un codificador DINOv2 ViT-S/14, un proyector de canales y un predictor ViT. Se entreno con una perdida de enderezamiento temporal (temporal-straightening loss) sobre el entorno PointMaze umaze, un laberinto en forma de U con observaciones visuales. El repositorio incluye los pesos en tres precisiones (F16, F32 y BF16) en formato GGUF con esquema v2, ademas de activaciones de referencia y estadisticas de normalizacion.

Su relevancia es acotada pero clara: sirve como banco de pruebas reproducible para quien desarrolle o audite runtimes de modelos de mundo en ggml, y permite verificar que la inferencia en C++ produce resultados equivalentes a los de PyTorch dentro de tolerancias numericas. Con 24,8 millones de parametros y 0,4 GB de repositorio, es un artefacto ligero orientado a tests, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA de mundo condicionado por accion: DINOv2 ViT-S/14 (codificador) + proyector de canales + predictor ViT |
| Parametros totales | 24.821.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, F32 y BF16 (pesos GGUF); no se documentan cuantizaciones de menor precision |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (esquema v2), mas NPZ para activaciones de referencia y JSON para estadisticas |
| Entorno de entrenamiento | PointMaze umaze |
| Perdida de entrenamiento | Temporal-straightening loss |
| Runtime de inferencia | jepa.cpp sobre ggml |

## Arquitectura y entrenamiento

La arquitectura sigue el patron de los modelos de mundo JEPA condicionados por accion: un codificador visual DINOv2 ViT-S/14 procesa la observacion, un proyector de canales transforma la representacion latente y un predictor ViT modela la transicion hacia el siguiente estado latente dada una accion. El entrenamiento se realizo sobre PointMaze umaze con una perdida de enderezamiento temporal, que penaliza la curvatura de las trayectorias en el espacio latente para favorecer representaciones con dinamica mas lineal y predecible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; en un modelo de mundo de este tipo esas etapas no serian el mecanismo habitual. La innovacion tecnica relevante no esta en el modelo sino en el ecosistema que lo acompana: el esquema GGUF v2 documentado en `docs/gguf-schema.md`, las herramientas `tools/dump_reference.py` y `tools/dataset_stats.py` para extraer activaciones de referencia y estadisticas de normalizacion, y el benchmark de latencia de rollout `bench/rollout_metric.sh`. El modelo incluye trazas del planificador CEM y del planificador Gauss-Newton en el fichero de referencia, lo que permite comparar no solo la salida del modelo sino tambien el comportamiento del bucle de planificacion.

## Capacidades

- Prediccion de estados latentes futuros condicionada por acciones en un entorno de laberinto 2D (PointMaze umaze).
- Codificacion visual de observaciones mediante DINOv2 ViT-S/14.
- Soporte de planificacion con CEM (cross-entropy method) y con Gauss-Newton, segun las trazas de referencia incluidas.
- Verificacion de paridad numerica entre PyTorch y ggml en tres precisiones de pesos.
- Normalizacion de acciones y propiocepcion mediante estadisticas embebidas en los GGUF.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes conversacionales, vision general ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Validacion de paridad de un runtime ggml: comparar las activaciones de `umaze_ref_gn.npz` con las producidas por jepa.cpp para detectar desviaciones numericas en capas concretas.
- Desarrollo de kernels ggml: usar los tres ficheros GGUF (F16, F32, BF16) para aislar errores de redondeo y de implementacion en operaciones de atencion y convolucion.
- Benchmark de latencia de rollout: ejecutar `bench/rollout_metric.sh` para medir el coste de planificacion multi-paso en un modelo pequeno antes de escalar a checkpoints mayores.
- Pruebas de integracion continua: incorporar el modelo al pipeline de CI del runtime para detectar regresiones en el esquema GGUF v2 o en la carga de pesos.
- Docencia e investigacion sobre modelos de mundo: servir como ejemplo minimo y reproducible de un `dino_wm` con planificador CEM y Gauss-Newton.
- Depuracion de normalizacion: validar que las estadisticas de acciones y propiocepcion embebidas coinciden con las generadas por `tools/dataset_stats.py`.
- Evaluacion de portabilidad: comprobar el comportamiento del mismo modelo en distintas plataformas y backends de ggml sin depender de un checkpoint grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark de latencia de rollout (`bench/rollout_metric.sh`), pero no incluye cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de las tres variantes, dado el tamano de 24,8 millones de parametros (unos 50 MB en F16 y BF16, unos 100 MB en F32, mas overhead de activaciones).
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con soporte ggml; tambien es viable en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU y en GPU de gama baja.
- Opciones de despliegue: jepa.cpp sobre ggml; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El propio autor indica que es un modelo de prueba autentrenado para comprobar paridad numerica y que no es un checkpoint de referencia para resultados de planificacion.
- Entrenado unicamente en PointMaze umaze; no se espera generalizacion a otros entornos, tareas o dominios visuales.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes conversacionales.
- No se documentan sesgos, pero al ser un modelo visual entrenado en un entorno sintetico, cualquier uso fuera de ese entorno carece de garantias.
- Riesgo de alucinacion no aplicable en el sentido habitual; el riesgo real es de divergencia numerica entre implementaciones, que es precisamente lo que el artefacto pretende detectar.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado para produccion y su valor comercial es practicamente nulo.
- Las trazas de planificacion incluidas corresponden a una unica configuracion (Gauss-Newton y CEM) y no cubren otros planificadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentic-learning-ai-lab/jepa-cpp-umaze-parity
- Repositorio jepa.cpp: https://github.com/agentic-learning-ai-lab/jepa.cpp
- Esquema GGUF v2: docs/gguf-schema.md dentro del repositorio jepa.cpp
- Herramienta de volcado de referencia: tools/dump_reference.py dentro del repositorio jepa.cpp
- Herramienta de estadisticas de dataset: tools/dataset_stats.py dentro del repositorio jepa.cpp
- Benchmark de latencia de rollout: bench/rollout_metric.sh dentro del repositorio jepa.cpp
