# fastforks/sea-raft-m-things-fp16

## Resumen

sea-raft-m-things-fp16 es un checkpoint de inferencia en FP16 del modelo SEA-RAFT (Scalable and Efficient Architecture for RAFT), una red neuronal para estimacion de flujo optico desarrollada por Wang et al. en el Princeton Vision & Learning Lab. La version publicada por fastforks deriva del checkpoint MemorySlices/Tartan-C-T432x960-M y no implica reentrenamiento: se trata de una conversion de precision que pliega 58 capas BatchNorm y reduce el peso del fichero de 78,78 MB a 40,43 MB.

El modelo resuelve el problema de estimar el campo de movimiento denso entre dos fotogramas consecutivos, una tarea fundamental en vision por computador para video, conduccion autonoma, seguimiento de objetos y estabilizacion. Su relevancia practica radica en que es un checkpoint ligero (decenas de MB) que cabe en GPU de consumo y puede ejecutarse en tiempo real, y en que la conversion a FP16 con plegado de BatchNorm mantiene la precision bit a bit respecto a la ejecucion original en FP16.

La ficha describe un modelo de vision especializado, no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y sus especificaciones deben interpretarse en el contexto de inferencia de flujo optico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (red convolucional para flujo optico, basada en RAFT con iteraciones de refinamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (checkpoint publicado); FP32 en el checkpoint original |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (40,43 MB en FP16; 78,78 MB en el original) |

## Arquitectura y entrenamiento

SEA-RAFT es una arquitectura convolucional para estimacion de flujo optico que sigue el paradigma de RAFT: extrae caracteristicas de dos imagenes, construye un volumen de correlacion y refina iterativamente el campo de flujo mediante un bloque de actualizacion. El checkpoint base es Tartan-C-T432x960-M, entrenado sobre el dataset TartanAir con resolucion de trabajo 432x960 y variante de tamano M.

La version fp16 de fastforks no reentrena el modelo: aplica plegado de 58 capas BatchNorm a las convoluciones adyacentes y mantiene en FP32 los vectores y las capas sensibles a la precision (la primera convolucion de flujo, los filtros depthwise y las dos proyecciones combinadas por el runner de kernels). El proceso se documenta con un script de redondeo bajo Apache-2.0 y se valida comparando bit a bit con la ejecucion original en FP16 sobre una RTX 5060 Ti. No se incluyen datos de entrenamiento en el repositorio.

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes o fotogramas consecutivos.
- Inferencia en precision FP16 con plegado de BatchNorm, manteniendo equivalencia bit a bit con el checkpoint original en FP16 segun la validacion del autor.
- Ejecucion en dos modos CUDA documentados: portable (162 tensores, 1 llamada de referencia) y kernels (156 tensores, 2 llamadas de referencia).
- No soporta generacion de texto, codigo, matematicas, vision generativa, tool calling, agentes, capacidades multilingues ni modo de razonamiento.
- Requiere un loader de FastForks que lea los metadatos de plegado; para precision completa debe usarse el fichero original.

## Casos de uso

- Estimacion de movimiento en video: el modelo calcula el campo de flujo entre fotogramas consecutivos para tareas de interpolacion, estabilizacion o analisis de movimiento, con un peso de 40,43 MB que facilita el despliegue en dispositivos con recursos limitados.
- Conduccion autonoma y robotica: la estimacion de flujo optico alimenta modulos de percepcion para detectar movimiento de obstaculos y estimar velocidad relativa a partir de pares de imagenes.
- Seguimiento de objetos y video analitico: el flujo optico sirve como senal auxiliar para trackers y para segmentacion de movimiento en pipelines de vigilancia o analisis deportivo.
- Efectos visuales y postproduccion: interpolacion de fotogramas y retiming de video usando el flujo estimado como guia.
- Investigacion en vision por computador: reproduccion de resultados de SEA-RAFT en FP16 con menor huella de memoria, util para experimentos en GPU de consumo.
- Prototipado en GPU de consumo: al caber en tarjetas como la RTX 5060 Ti empleada en la validacion, permite iterar en local antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia bit a bit entre la version fp16 y la ejecucion original en FP16 sobre una RTX 5060 Ti, en los modos portable y kernels, sin cifras de error de flujo (EPE) ni de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 40,43 MB en FP16, por lo que la huella de pesos es inferior a 0,1 GB y el consumo dominante sera el de las activaciones a la resolucion de trabajo (432x960 en el checkpoint base).
- GPU recomendadas: cualquier GPU CUDA con soporte FP16; el autor valida sobre una RTX 5060 Ti.
- Cabe en GPU de consumo: si, al tratarse de un modelo de decenas de MB.
- Opciones de despliegue: loader de FastForks con soporte de metadatos de plegado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sea-raft-m-things-fp16 | Flujo optico (SEA-RAFT, FP16) | no disponible | no aplica | BSD-3-Clause | Hugging Face (fastforks) |
| MemorySlices/Tartan-C-T432x960-M | Flujo optico (SEA-RAFT, checkpoint original) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| RAFT original (princeton-vl) | Flujo optico | no disponible | no aplica | BSD-3-Clause (segun aviso del publicador) | GitHub / Hugging Face |

La comparativa se limita a variantes de la misma familia SEA-RAFT y al RAFT original; no se dispone de datos de otros estimadores de flujo optico en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Requiere un loader de FastForks que interprete los metadatos de plegado; con loaders genericos el fichero puede no cargar correctamente.
- Para precision completa debe usarse el checkpoint original (78,78 MB), no esta version FP16.
- La validacion bit a bit se realizo en una unica GPU (RTX 5060 Ti) y con versiones concretas de software (PyTorch 2.14.1+cu130 y kernels CUDA); no se garantiza equivalencia en otras configuraciones.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero el aviso del publicador y la licencia del proyecto original deben respetarse.
- No se incluyen datos de entrenamiento ni informacion sobre sesgos o dominios de aplicacion; el rendimiento fuera de escenas similares a las de entrenamiento (TartanAir) no esta documentado.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de estimaciones de flujo erroneas en escenas con oclusiones, movimiento no rigido o cambios de iluminacion, sin metricas publicadas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sea-raft-m-things-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T432x960-M
- Checkpoint original (safetensors): https://huggingface.co/MemorySlices/Tartan-C-T432x960-M/resolve/0ab5da9ac5e6b9c174f420b876ae3d85449c07dd/model.safetensors
- README del modelo base: https://huggingface.co/MemorySlices/Tartan-C-T432x960-M/blob/0ab5da9ac5e6b9c174f420b876ae3d85449c07dd/README.md
- Repositorio SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Licencia del publicador: https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Herramientas FastForks: https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
