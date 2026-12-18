# fastforks/memfof-fp16

## Resumen

`fastforks/memfof-fp16` es un checkpoint de inferencia en FP16 del modelo de flujo optico MEMFOF (Bargatin et al., MSU Graphics & Media Lab), derivado de SEA-RAFT y publicado originalmente por `egorchistov` como `optical-flow-MEMFOF-Tartan-T-TSKH`. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal de vision por computador que estima el campo de movimiento denso (forward flow) entre un par de fotogramas.

FastForks ha realizado una conversion sin reentrenamiento que pliega 58 capas BatchNorm en las convoluciones adyacentes y mantiene los vectores en FP32, reduciendo el fichero de pesos de 303,17 MB a 151,63 MB. El objetivo es acelerar la inferencia en GPU CUDA en precision FP16 sin perdida de fidelidad: segun la validacion del autor, cada modo CUDA reproduce bit a bit la ejecucion original en FP16 sobre una RTX 5060 Ti.

Su relevancia es practica: ofrece una version mas ligera y rapida de un estimador de flujo optico de referencia para pipelines de video (interpolacion de fotogramas, estabilizacion, analisis de movimiento), con licencia permisiva BSD-3-Clause y empaquetado listo para el runtime FastForks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para flujo optico basada en SEA-RAFT (MEMFOF) |
| Parametros totales | no disponible (peso del checkpoint: 151,63 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada por par de fotogramas) |
| Tipos de cuantizacion | FP16 (checkpoint convertido); el original esta en precision completa |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause (incluye aviso de torchvision para la implementacion ResNet) |
| Formato de pesos | safetensors (requiere loader FastForks que lea los metadatos de plegado) |

## Arquitectura y entrenamiento

MEMFOF es un estimador de flujo optico denso construido sobre SEA-RAFT, una variante de RAFT que emplea un backbone convolucional tipo ResNet con modulos de correlacion y refinamiento iterativo del campo de flujo. La version publicada por FastForks no introduce cambios arquitectonicos: pliega 58 capas BatchNorm en las convoluciones previas y conserva los vectores en FP32, de modo que el grafo resultante es matematicamente equivalente al original en inferencia.

No se ha realizado reentrenamiento ni se incluyen datos de entrenamiento en el paquete. El modelo base fue entrenado por el MSU Graphics & Media Lab (dataset Tartan, segun el nombre del checkpoint) y la conversion de FastForks se limita a la transformacion de pesos y a la validacion de equivalencia numerica. La validacion reportada cubre dos modos CUDA (portable con 165 tensores y 1 llamada de referencia; kernels con 171 tensores y 2 llamadas de referencia), ambos coincidentes bit a bit con la ejecucion original en FP16.

## Capacidades

- Estimacion de flujo optico denso (forward flow) entre dos fotogramas consecutivos o arbitrarios de una secuencia de video.
- Salida de campo de movimiento vectorial por pixel, utilizable para warp de imagen, interpolacion y analisis de escena.
- Ejecucion en GPU CUDA en FP16 con dos modos de kernel (portable y kernels optimizados).
- Compatible con el runtime FastForks, que selecciona automaticamente este fichero en descargas CUDA FP16.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Interpolacion de fotogramas en video: el campo de flujo estimado entre dos fotogramas permite sintetizar fotogramas intermedios para aumentar la tasa de refresco o crear camara lenta, con un coste de 151,63 MB de pesos y ejecucion FP16 en GPU.
- Estabilizacion de video: el flujo denso por par de fotogramas alimenta algoritmos de compensacion de movimiento para eliminar vibraciones en grabaciones de mano.
- Analisis de movimiento en video vigilancia: cuantificar direccion y magnitud del movimiento por region para deteccion de eventos sin necesidad de modelos generativos.
- Postproduccion y efectos visuales: generacion de mapas de flujo para retiming, morphing y composicion de capas.
- Vision por robotica y vehiculos: estimacion de movimiento relativo entre fotogramas para odometria visual o seguimiento de objetos en tiempo real.
- Pipelines de investigacion en vision: punto de partida reproducible (SHA-256 y scripts de conversion fijados) para comparar estimadores de flujo optico en entornos CUDA FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia numerica: en una RTX 5060 Ti, los modos CUDA `portable` (165 tensores, 1 llamada de referencia) y `kernels` (171 tensores, 2 llamadas de referencia) coinciden bit a bit con la ejecucion original en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 151,63 MB en FP16, por lo que la huella de pesos es inferior a 0,2 GB y el consumo dominante sera el de las activaciones del par de fotogramas.
- GPU recomendadas: cualquier GPU CUDA con soporte FP16; el autor valido en una RTX 5060 Ti.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer NVIDIA con CUDA y FP16 (la validacion se hizo en una RTX 5060 Ti).
- Opciones de despliegue: runtime FastForks (libreria `fastforks`) con PyTorch 2.14.1+cu130 y kernels CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / peso | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/memfof-fp16 | Flujo optico (CNN, SEA-RAFT) | 151,63 MB (FP16) | no aplica | BSD-3-Clause | Hugging Face, runtime FastForks |
| egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH | Flujo optico (CNN, SEA-RAFT) | 303,17 MB (precision completa) | no aplica | BSD-3-Clause | Hugging Face |
| SEA-RAFT (referencia) | Flujo optico (CNN) | no disponible | no aplica | no disponible | Repositorio de investigacion |

La comparativa se limita al modelo base y a su ancestro SEA-RAFT, ya que no se dispone de datos de otros estimadores de flujo optico en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en flujo optico: no genera texto, no razona y no tiene capacidades linguisticas ni de agentes.
- Requiere un loader FastForks que interprete los metadatos de plegado de BatchNorm; no es un safetensors generico cargable por cualquier runtime.
- Para precision completa debe usarse el checkpoint original; esta version esta pensada para CUDA FP16.
- La validacion bit a bit se realizo en una RTX 5060 Ti con PyTorch 2.14.1+cu130; el comportamiento en otras GPU o versiones de CUDA no esta documentado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la precision del flujo depende de la calidad del modelo base y de las condiciones del video (oclusiones, movimiento rapido, cambios de iluminacion).
- Licencia BSD-3-Clause permisiva para uso comercial, con obligacion de conservar el aviso de copyright; el paquete incluye ademas el aviso de torchvision para la implementacion ResNet.
- El autor no publica datos de sesgos, dominios de entrenamiento detallados ni metricas de error (EPE) en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/memfof-fp16
- Modelo base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH
- Checkpoint original (safetensors): https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH/resolve/6c6c9aa3ad64f93aee8efbc2f7a6e4535814ee96/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Aviso de licencia MEMFOF: https://raw.githubusercontent.com/msu-video-group/memfof/a51de9fc59c6fe20ba08e079372c7b583d58a712/LICENSE
- Configuracion del modelo: https://huggingface.co/fastforks/memfof-fp16/blob/main/config.json
