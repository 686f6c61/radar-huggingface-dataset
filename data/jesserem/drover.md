# jesserem/DROVER

## Resumen

DROVER (Diffusion-Based Routing with Verbal Preferences) es un conjunto de checkpoints entrenados para resolver problemas de optimizacion combinatoria sobre grafos, concretamente el problema del viajante (TSP), el problema de rutas de vehiculos con capacidad (CVRP) y el conjunto independiente maximo (MIS). Lo desarrolla Jesse van Remmerden junto a Yaoxin Wu, Yingqian Zhang y Zaharah Bukhsh, y se publica en el marco de AAAI-27. El modelo aborda una limitacion clasica de los solvers neuronales de routing: la imposibilidad de expresar preferencias en lenguaje natural sobre la solucion, que aqui se incorporan mediante un encoder de texto congelado.

Tecnicamente es un modelo generativo de difusion condicionado por lenguaje, no un transformer autoregresivo de proposito general. Cada fichero del repositorio contiene los pesos de un modelo especializado en un tamano y familia de problema concretos (TSP50, TSP100, TSP500, TSP1000, CVRP50 a CVRP500, MIS 200-300 y MIS 800-1200), con configuracion de arquitectura embebida en los metadatos del fichero. El repositorio pesa 3,7 GB en total y se distribuye bajo licencia MIT.

Es relevante para investigadores en optimizacion combinatoria neuronil y para desarrolladores que quieran integrar un solver generativo sensible a instrucciones verbales en pipelines de planificacion de rutas. No es un modelo de lenguaje: no genera texto ni mantiene conversaciones, y su uso requiere el codigo del repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion condicionado por lenguaje (encoder de texto congelado google/gemma-4-E2B-it) |
| Parametros totales | no disponible (depende del checkpoint; el repo completo pesa 3,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por instruccion de texto, no por ventana de contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (las instrucciones se procesan con el encoder de Gemma; el paper no detalla cobertura linguistica) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos `config` en JSON embebidos) |

## Arquitectura y entrenamiento

DROVER es un modelo de difusion que genera soluciones a problemas de routing y de seleccion sobre grafos, condicionado por una descripcion textual de preferencias. La condicion de lenguaje se inyecta a traves de un encoder de texto congelado, `google/gemma-4-E2B-it`, que no se incluye en el repositorio y que el codigo descarga por separado. Cada checkpoint contiene unicamente los pesos del modelo de difusion correspondiente a un problema y tamano, y su fichero incluye en los metadatos `config` los ajustes de arquitectura (validados al cargar) y de entrenamiento.

El entrenamiento se realizo por etapas con inicializacion progresiva: los modelos de mayor tamano arrancan desde los pesos (crudos o EMA) de un modelo menor ya entrenado. Por ejemplo, `tsp_500` parte del run de `tsp_100` en la epoca 33 con pesos crudos, `tsp_1000` parte de `tsp_500` con pesos EMA, y `cvrp_100` en adelante encadenan desde el tamano anterior. Las configuraciones de GPU y batch varian por checkpoint: desde 1 GPU × 256 en MIS 200-300 hasta 4 GPU × 64 en CVRP500, con batches de 1024 en TSP50. El numero de epocas oscila entre 11 (CVRP500) y 83 (TSP500). No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de soluciones para TSP en tamanos 50, 100, 500 y 1000 nodos.
- Generacion de soluciones para CVRP en tamanos 50, 100, 200 y 500 nodos.
- Generacion de soluciones para MIS en grafos RB de 200-300 y 800-1200 nodos.
- Condicionamiento por preferencias expresadas en lenguaje natural mediante el encoder de texto congelado.
- Inicializacion y entrenamiento incremental entre tamanos (transferencia de pesos crudos o EMA).
- Carga directa de checkpoints individuales y reanudacion de entrenamiento con `--resume_weight_only`.
- Verificacion de integridad mediante `MD5SUMS.txt`.
- No soporta tool calling, agentes multi-paso, vision, audio ni generacion de texto libre.

## Casos de uso

- Planificacion de rutas de reparto a escala media: cargar `cvrp_200.safetensors` o `cvrp_500.safetensors` para generar rutas con capacidad de vehiculo en instancias de hasta 500 clientes, condicionando la solucion con instrucciones verbales sobre prioridades de servicio.
- Optimizacion de rutas de ultima milla con preferencias operativas: usar el condicionamiento por lenguaje para expresar restricciones cualitativas (por ejemplo, evitar ciertas zonas o priorizar entregas tempranas) sin reentrenar el modelo.
- Seleccion de subconjuntos en grafos de gran escala: aplicar `mis_800_1200.safetensors` a problemas de seleccion de nodos en redes de hasta 1200 vertices, util en planificacion de infraestructura o seleccion de candidatos.
- Investigacion en optimizacion combinatoria neuronil: reproducir los resultados del paper AAAI-27 con los scripts `test.sh` por checkpoint y comparar variantes de difusion condicionada.
- Generacion de soluciones iniciales para solvers exactos: emplear las rutas generadas por el modelo como solucion de arranque (warm start) para un solver MIP o de programacion de restricciones en instancias TSP de hasta 1000 nodos.
- Entrenamiento incremental de solvers a medida: partir de un checkpoint existente con `--resume_weight_only` para adaptar el modelo a una distribucion de instancias propia sin entrenar desde cero.
- Benchmarking de metodos de difusion frente a heuristicas clasicas en routing, usando los checkpoints como linea base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada por checkpoint; el repositorio completo ocupa 3,7 GB en disco, por lo que cada checkpoint individual es sustancialmente menor y cabe en GPUs de consumo para inferencia.
- GPU de entrenamiento empleadas en el paper: configuraciones de 1 a 4 GPU con batches entre 32 y 1024 segun checkpoint (por ejemplo, 2 × 1024 en TSP50 y 4 × 64 en CVRP500), sin especificar el modelo de GPU.
- GPU recomendadas para inferencia: no disponible; por el tamano de los checkpoints, una RTX 4090 o superior es suficiente en la mayoria de casos, aunque no se confirma en la documentacion.
- Despliegue: el codigo oficial del repositorio GitHub (scripts `test.sh` y `train.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (solvers neuronales de routing condicionados por lenguaje) ni sus metricas, por lo que no es posible establecer una comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- Modelo especializado: solo resuelve TSP, CVRP y MIS en los tamanos cubiertos por los checkpoints; no generaliza a otros problemas de optimizacion sin reentrenamiento.
- Dependencia externa: requiere descargar `google/gemma-4-E2B-it` como encoder de texto congelado, lo que anade una dependencia y posibles condiciones de uso adicionales ajenas a la licencia MIT del modelo.
- Cobertura linguistica no documentada: no se especifica en que idiomas funcionan las instrucciones verbales; asumir solo ingles es la opcion conservadora.
- Riesgo de soluciones suboptimas: al ser un modelo generativo, las rutas o selecciones producidas no garantizan optimalidad y deben validarse con un solver exacto o heuristicas de comprobacion.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni INT8/INT4, lo que limita el despliegue en entornos con restricciones de memoria estrictas.
- Licencia MIT permisiva para uso comercial, pero conviene revisar la licencia del encoder de texto asociado antes de distribuir un producto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado fuera del paper.
- Sin datos publicados de sesgos, alucinacion o robustez frente a instrucciones ambiguas; en produccion conviene definir plantillas de instruccion y validar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesserem/DROVER
- Codigo: https://github.com/jesserem/DROVER
- Encoder de texto: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: el autor referencia un repositorio de dataset en la model card sin URL resuelta (`<HF_DATASET_REPO>`); no disponible como enlace directo.
- Paper: DROVER: Diffusion-Based Routing with Verbal Preferences, AAAI-27 (van Remmerden, Wu, Zhang, Bukhsh); sin URL de paper en la informacion disponible.
