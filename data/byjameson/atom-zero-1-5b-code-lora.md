# byjameson/atom-zero-1.5b-code-lora

## Resumen

Atom Zero 1.5B Code LoRA (version 4.3.0) es un adaptador LoRA de codigo, desarrollado por el usuario byjameson, que se aplica sobre el modelo base byjameson/atom-zero-1.5b, un transformer de la familia Qwen2 con 1.500 millones de parametros aproximados. El adaptador esta especializado en tareas de generacion y reparacion de codigo Python: recibe prompts con la forma de un arreglo de archivo ("Fix this Python file... Test failure: ...") y escribe el archivo completo corregido. No es un modelo de codigo de proposito general: el propio autor lo califica de candidato de investigacion y producto.

La relevancia del modelo esta en la metodologia de evaluacion: todos los resultados se miden ejecutando `python -m pytest` en un sandbox determinista sobre un split OOD de MBPP (IDs 11-40) y seis tareas de agente retenidas, con tres semillas de entrenamiento (13, 17 y 23) para comprobar replicacion. El adaptador publicado alcanza 9/30 en MBPP OOD (semilla 13) y 4/6 en tareas frescas, frente a 0-1/30 de la linea SFT de 287M y 8/30 del control de 1.5B especializado en codigo.

El adaptador es ligero: repo de 0,1 GB, LoRA de rango 16 y alpha 32, con licencia Apache 2.0. Se distribuye como pesos PEFT y requiere cargar el modelo base, que no se incluye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen2 (adaptador LoRA sobre byjameson/atom-zero-1.5b) |
| Parametros totales | 1,5B aproximadamente (modelo base); adaptador LoRA de rango 16 y alpha 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Tokenizador de 8k/32k tokens segun el modelo base; entrenamiento con secuencia de 512 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT / LoRA, subcarpeta `adapter`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre byjameson/atom-zero-1.5b, un transformer de la familia Qwen2 de 1,5B parametros con tokenizador de 8k/32k tokens. El LoRA tiene rango 16 y alpha 32, se entrena durante 600 pasos con learning rate 1e-4, secuencia de 512, batch size 1, grad-accum 8, y se replica con tres semillas (13, 17 y 23). El adaptador publicado corresponde a la semilla 13.

El dataset de entrenamiento comprende 9.949 filas: 8.532 filas de codigo e instrucciones en Python (CodeFeedback y MBPP) mas 1.417 filas de reparacion MBPP. El formato incluye prompts de arreglo de archivo (`Fix this Python file ... File: buggy.py ... Test failure: ...`) y pares instruccion-codigo. El split OOD MBPP 11-40 se excluyo explicitamente del entrenamiento. La evaluacion se hizo de forma determinista: el modelo lee la prueba y escribe el archivo completo, y despues se ejecuta `python -m pytest test_buggy.py -q` en sandbox. Como control, la linea SFT de 287M con preentrenamiento de 6B obtiene 0-1/30 en el mismo split, mientras que un control de 1.5B especializado en codigo obtiene 8/30.

## Capacidades

- Generacion de codigo Python a partir de instrucciones.
- Reparacion de archivos buggy completos a partir de una descripcion de fallo de test (formato file-fix prompt).
- Produccion de archivos completos validos: 30/30 validos, limpios y con patch en los tres seeds evaluados.
- Cumplimiento de tool gate en la evaluacion determinista (pass en los tres seeds).
- Generacion de texto segun el pipeline `text-generation` del modelo base.
- No hay informacion sobre soporte de function calling, agentes multi-paso, capacidades multilingues, vision o audio.

## Casos de uso

- Reparacion automatizada de archivos Python en pipelines de CI: dado un fallo de pytest, el modelo genera un archivo completo corregido que se valida ejecutando la suite; la salida 30/30 valida/limpia/patch lo hace apto para un paso de verificacion automatica.
- Evaluacion interna de LoRA sobre modelos base Qwen2: el repositorio sirve como caso reproducible de entrenamiento y evaluacion con tres semillas y split OOD, util para investigar replicacion de ganancias en tareas de codigo.
- Prototipado de asistentes de arreglo de errores acotados: en prompts del tipo "File: buggy.py" con una descripcion del fallo, el adaptador escribe el archivo corregido, aunque siempre debe ejecutarse el codigo antes de aceptarlo.
- Investigacion sobre generalizacion OOD: el split MBPP 41-70, nunca usado en entrenamiento ni seleccion de receta, obtuvo 10/30 con la semilla 13, lo que permite estudiar la transferencia del adaptador a tareas nuevas.
- Benchmarking de adaptadores PEFT de bajo coste: con 0,1 GB y 600 pasos, es un punto de comparacion para experimentos de LoRA en modelos de 1,5B.
- Educacion y revision de codigo asistida en entornos controlados: para explicar o proponer correcciones a funciones Python cortas, integrandolo tras un verificador que ejecute los tests.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion determinista con pytest en sandbox):

| Metrica | Semilla 13 (publicada) | Semilla 17 | Semilla 23 |
|---|---|---|---|
| OOD MBPP 11-40 | 9/30 | 11/30 | 5/30 |
| Fresh (6 tareas de agente) | 4/6 | 4/6 | 5/6 |
| Valid / clean / patch | 30/30, 30/30, 30/30 | 30/30, 30/30, 30/30 | 30/30, 30/30, 30/30 |
| Tool gate | pass | pass | pass |

Comprobacion posterior a la distribucion sobre MBPP 41-70 (nunca usado en entrenamiento ni receta): semilla 13 obtiene 10/30 (tareas 43, 44, 51, 52, 53, 58, 62, 64, 65, 66), con mbpp clean/patch 30/30.

Controles indicados en la model card: la linea SFT de 287M con preentrenamiento de 6B obtiene 0-1/30 en el mismo split OOD; el control de 1.5B especializado en codigo obtiene 8/30.

## Requisitos de hardware

- VRAM estimada en inferencia: el modelo base tiene aproximadamente 1,5B parametros; en float16 se situa alrededor de 3-4 GB de pesos mas overhead de activaciones y KV cache. La model card no publica cifras de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU consumer de 8 GB o superior deberia ser suficiente en float16, y una de 4 GB con cuantizacion, pero no es un dato confirmado por el autor.
- Cabe en GPU consumer: previsiblemente si por el tamano de 1,5B, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` con la subcarpeta `adapter`), tal como indica la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: la carga requiere `trust_remote_code=True` segun el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD MBPP 11-40 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byjameson/atom-zero-1.5b-code-lora | Adaptador LoRA sobre base Qwen2 1,5B (rango 16, alpha 32) | Tokenizador 8k/32k del base; entrenamiento a 512 tokens | 9/30 (seed 13), 11/30 (seed 17), 5/30 (seed 23) | Apache-2.0 | Hugging Face, ModelScope, PyPI y GitHub |
| Linea SFT de 287M con preentrenamiento de 6B (byjameson) | 287M | No disponible | 0-1/30 | No disponible | No disponible |
| Control 1.5B especializado en codigo (byjameson) | 1,5B | No disponible | 8/30 | No disponible | No disponible |

No se han facilitado comparativas frente a modelos de codigo publicos (por ejemplo, de la familia Qwen2.5-Coder); los unicos controles disponibles son los internos del propio autor.

## Limitaciones y advertencias

- Ganancia pequena y especifica de benchmark: 5-11 de 30 tareas OOD MBPP segun el seed, segun el propio autor.
- Capacidad de 1,5B y generacion limitada a 512 tokens: programas largos o interaccion sobre multiples archivos quedan fuera de alcance.
- El autor indica explicitamente que no es un modelo de codigo general ni una afirmacion de ASI/RSI; no hay evidencia de mejora recursiva.
- El codigo generado no debe usarse sin ejecutarlo: el propio autor recomienda ejecutar los tests y no confiar a ciegas.
- Entrenado con codigo e instrucciones publicos de Python; se aplican las licencias y procedencia del modelo base y de los datos.
- Numero de descargas y likes cero en el momento de la consulta: proyecto poco contrastado, sin validacion externa independiente.
- Idiomas y sesgos: no disponibles.
- Para uso comercial, la licencia Apache-2.0 del adaptador no cubre necesariamente el modelo base; hay que revisar la licencia del base byjameson/atom-zero-1.5b y de los datos de entrenamiento.
- El repositorio solo contiene el adaptador (0,1 GB); es obligatorio descargar y cargar el modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- PyPI (version 4.3.0): https://pypi.org/project/atomzero/4.3.0/
- GitHub (release v4.3.0): https://github.com/byjameson/atom-zero/releases/tag/v4.3.0
- Blog en dev.to: https://dev.to/mycute_97b39c4e34027570f9/atom-zero-430-the-first-coding-gain-that-survived-three-seeds-2n1m
- ModelScope: https://modelscope.cn/models/byjameson/atom-zero-1.5b-code-lora
- Compute supporters: https://www.hessian.ai/ y https://lium.io/
