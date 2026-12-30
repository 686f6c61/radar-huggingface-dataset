# litetune/pi05-libero-onnx

## Resumen

π0.5 LIBERO en formato ONNX es una conversion del checkpoint `lerobot/pi05_libero_finetuned_v044`, un fine-tune de LeRobot del modelo Vision-Language-Action π0.5 de Physical Intelligence entrenado y evaluado sobre las tareas del benchmark LIBERO. El modelo original combina PaliGemma (`gemma_2b`) como tronco de lenguaje visual con un "action expert" basado en `gemma_300m`, y recibe imagenes de camara, un estado de robot de 8 valores y una instruccion en lenguaje natural para devolver un bloque de 50 acciones de 7 valores cada una mediante flow matching.

La relevancia de esta publicacion es la portabilidad: el autor (litetune) ha convertido la politica a ONNX en cuatro precisiones (fp32, fp16, int8, int4) y ha troceado el grafo en cuatro subgrafos (`embed`, `vision`, `prefix` y `step`) que pueden ejecutarse con los providers de CPU, WebGPU y CUDA de ONNX Runtime. Esto permite desplegar una politica robotica de ~2.600 millones de parametros en hardware de consumo, incluidos portatiles Apple, sin depender de PyTorch.

El repo ocupa 24,8 GB en total y las descargas individuales van de 12,98 GB (fp32) a 2,23 GB (int4), una reduccion de casi 6x respecto a la version en coma flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (transformer): tronco PaliGemma `gemma_2b` + action expert `gemma_300m` con flow matching |
| Parametros totales | ~2.600 millones (2B tronco + 300M action expert) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prompt de 200 tokens (ids) + 512 tokens de imagen (dos camaras de 256 tokens) + 256 tokens de la tercera camara vacia; ventana total en el prefijo de 1.024 posiciones |
| Tipos de cuantizacion | fp32 (12,98 GB), fp16 (6,49 GB), int8 (3,59 GB, receta `matmul_nbits_int8_b32`), int4 (2,23 GB) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural para tareas de manipulacion) |
| Licencia | Gemma |
| Formato de pesos | ONNX (cuatro grafos: `embed`, `vision`, `prefix`, `step`) con pesos en `.onnx.data` |

## Arquitectura y entrenamiento

π0.5 es un modelo Vision-Language-Action co-entrenado por Physical Intelligence con demostraciones de robot y datos multimodales a gran escala, orientado a generalizacion en entornos abiertos. Este checkpoint concreto es un fine-tune de LeRobot sobre `lerobot/pi05_libero_base`, entrenado y evaluado sobre `HuggingFaceVLA/libero`. La arquitectura es un transformer con un tronco de vision-lenguaje PaliGemma (`gemma_2b`) y un modulo experto en acciones `gemma_300m` que genera trayectorias mediante flow matching.

El proceso de inferencia tiene dos fases bien separadas en los grafos ONNX: primero se codifican las imagenes (`vision`) y el prompt (`embed`), se concatenan con el estado del robot (normalizado en 256 bins) y la instruccion tokenizada con el tokenizador de `google/paligemma-3b-pt-224`, y se calcula el prefijo (`prefix`), que devuelve las claves y valores (keys/values) de atencion. Despues el host ejecuta 10 pasos de Euler de flow matching mediante el grafo `step`, que integra de t = 1 a t = 0 partiendo de ruido normal estandar `(1, 50, 32)` y devuelve el bloque de 50 acciones de 7 valores cada una. La salida viene normalizada y se desnormaliza con `policy_postprocessor.json` y su `.safetensors`.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en esta publicacion, que se limita a la conversion de formato.

## Capacidades

- Generacion de trayectorias de accion: produce bloques de 50 acciones de 7 valores (posicion/orientacion y pinza) en una sola pasada.
- Control guiado por lenguaje: acepta instrucciones en lenguaje natural tokenizadas como prompt.
- Percepcion visual multi-camara: procesa dos camaras activas (`observation.images.image` y `image2`) a 224 x 224 con padding y una tercera camara vacia.
- Condicionamiento por estado del robot: incorpora un vector de estado de 8 valores normalizado en 256 bins dentro del prompt.
- Flow matching con 10 pasos de Euler, configurable desde el host (el bucle vive en codigo de usuario, no en el grafo).
- Despliegue portable en CPU, WebGPU y CUDA via ONNX Runtime, con providers estandar.
- Inferencia determinista: el mismo ruido inicial produce las mismas acciones.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso, vision general ni capacidades multimodales fuera de la tarea VLA.

## Casos de uso

- Manipulacion robotica en laboratorio con LIBERO: servir como politica de referencia para reproducir los resultados del benchmark (4 suites, 40 tareas x 10 episodios) en un portatil con ejecucion CPU o WebGPU, sin GPU dedicada.
- Despliegue en robot de bajo coste: usar la carpeta `int4/` (2,23 GB) o `int8/` (3,59 GB) sobre un ordenador embebido con ONNX Runtime CPU para tareas pick-and-place donde la precisión de accion tolera el ruido de cuantizacion (0,016–0,028 de diferencia media).
- Prototipado web de politicas roboticas: ejecutar las carpeta `int8/` en navegador mediante ONNX Runtime WebGPU para demos interactivas o simulaciones de teleoperacion sin backend.
- Validacion de conversiones: utilizar `convert.json` y los `.safetensors` del procesador para generar un test de regresion que compare las acciones del ONNX frente al checkpoint PyTorch original (diferencias medidas de 1e-7 en fp32 a 0,54 maximo en int4).
- Integracion en pipelines de control en tiempo real: los grafos separados (`embed`, `vision`, `prefix`, `step`) permiten cachear el prefijo (keys/values) y reutilizarlo durante varios pasos de flow matching, reduciendo el coste por accion en lazos de control a decenas de Hz.
- Investigacion en VLA: base cuantizada para experimentos de fine-tuning o destilacion en entornos con memoria limitada, ya que el checkpoint fp32 completo requiere 12,98 GB de almacenamiento.
- Evaluacion comparativa de cuantizacion: usar las medidas publicadas por precision (diferencias medias de 3,1e-7 en fp32, 3,4e-5 en fp16, 3,8e-3 en int8 y 0,0284 en int4) como guia para elegir el compromiso tamano/precision en un despliegue concreto.

## Benchmarks y rendimiento

El autor publica dos tipos de medidas: fidelidad numerica de la cuantizacion frente a la politica original en PyTorch (float32, CPU) sobre los 10 primeros chunks de accion de los 2 primeros episodios de `lerobot/libero`, y tasa de exito en LIBERO con la receta int8.

| Carpeta | Tamano | Diferencia media / maxima (normalizada) | Provider |
|---|---|---|---|
| `fp32/` | 12,98 GB | 3,1e-7 / 3,6e-6 | Apple M5 Pro CPU |
| `fp32/` | 12,98 GB | 3,0e-7 / 3,8e-6 | Apple M5 Pro WebGPU |
| `fp32/` | 12,98 GB | 1,7e-7 / 1,9e-6 | NVIDIA L4 CUDA |
| `fp16/` | 6,49 GB | 3,4e-5 / 3,6e-4 | Apple M5 Pro CPU y WebGPU |
| `fp16/` | 6,49 GB | 3,4e-5 / 3,6e-4 | NVIDIA L4 CUDA |
| `int8/` | 3,59 GB | 3,8e-3 / 0,028 (CPU); 1,6e-3 / 0,016 (WebGPU) | Apple M5 Pro |
| `int4/` | 2,23 GB | 0,0284 / 0,544 | Apple M5 Pro CPU y WebGPU |

Tasa de exito en LIBERO (4 suites, 40 tareas x 10 episodios = 400 episodios por lado, emparejados por tarea y semilla):

| Version | Exito |
|---|---|
| `int8/` (ONNX Runtime CPU) | 0,9650 |
| Politica original en PyTorch | 0,9600 |
| Diferencia | −0,0050 ±0,0170 (95%, McNemar; 12 de 400 episodios discordantes) |

No hay resultados publicados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo es una politica robotica y no un modelo de chat generalista.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,23 GB (int4) y 12,98 GB (fp32) solo para pesos; hay que sumar el estado de activaciones de ONNX Runtime y el prefijo de claves/valores (dos camaras + prompt, 1.024 posiciones), por lo que en CPU conviene al menos 2x el tamano de pesos en memoria.
- GPU recomendadas: NVIDIA L4 validada con fp32 y fp16 via CUDA provider; cualquier GPU con soporte CUDA y al menos 16 GB de VRAM puede ejecutar fp32, y 8 GB bastan para fp16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) tanto fp32 como int8/int4; en portatiles Apple M5 Pro con ejecucion en CPU y WebGPU; el repo se ha probado explicitamente en Apple M5 Pro y NVIDIA L4.
- Opciones de despliegue: ONNX Runtime 1.32.0 con providers CPU, WebGPU y CUDA; `pip install onnxruntime numpy huggingface_hub` y descarga con `hf download litetune/pi05-libero-onnx --include "int8/*"`. No hay exportaciones GGUF ni soporte directo de vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de texto generativo.
- Latencia y throughput: no se publican cifras numericas de latencia o fps en la informacion disponible; el coste por accion depende del bucle de 10 pasos de flow matching ejecutado en el host, con el prefijo calculado una vez por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/pi05-libero-onnx` | ~2,6B (2B + 300M) | 200 tokens de prompt + 2 camaras 224x224 + estado de 8 valores | ONNX (fp32/fp16/int8/int4) | Gemma | Hugging Face (0 descargas, 0 likes) |
| `lerobot/pi05_libero_finetuned_v044` | ~2,6B | Igual que el anterior | Safetensors (PyTorch) | no disponible en la informacion | Hugging Face |
| `lerobot/pi05_libero_base` | ~2,6B | Igual que el anterior | Safetensors (PyTorch) | no disponible en la informacion | Hugging Face |
| Otras politicas LIBERO (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes de la misma familia π0.5, ya que no se han encontrado en la informacion proporcionada otros modelos VLA en formato ONNX para LIBERO.

## Limitaciones y advertencias

- Licencia Gemma: el uso comercial esta sujeto a los terminos de la Gemma License, que incluyen restricciones de uso aceptable y obligaciones de atribucion; hay que revisarla antes de desplegar en producto.
- Sesgo de dominio: el modelo esta fine-tuneado exclusivamente para el benchmark LIBERO; no hay evidencia de generalizacion a robots, camaras o entornos fuera de esas tareas.
- Precision en int4: la diferencia maxima normalizada alcanza 0,544, lo que puede degradar tareas de manipulacion fina; int8 es la opcion cuantizada recomendada si se necesita mantener el rendimiento de la politica original.
- Determinismo y ruido: el mismo vector de ruido produce las mismas acciones, pero la politica es estocastica por diseno (flow matching); en produccion hay que gestionar la semilla de ruido.
- Contexto fijo: el pipeline espera exactamente 200 tokens de prompt y dos camaras de 224 x 224; instrucciones mas largas o resoluciones distintas requieren re-tokenizacion y resize con padding como en el preprocesador de LeRobot.
- Idiomas: no hay informacion sobre idiomas soportados en la model card; las instrucciones se procesan con el tokenizador de PaliGemma, entrenado principalmente en ingles.
- Riesgo de alucinacion: no aplica al texto, pero la politica puede ejecutar acciones incorrectas si la percepcion visual no corresponde al estado del entorno.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/pi05-libero-onnx
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Pagina del modelo en litetune: https://litetune.dev/models/robots/pi05
- Mediciones de litetune: https://litetune.dev/measurements#a-robot-policy-π05-in-libero
- Mediciones en Mac: https://litetune.dev/measurements#π05-on-a-mac-cpu-metal-gpu-and-webgpu
- Mediciones en Linux con CUDA: https://litetune.dev/measurements#π05-on-linux-onnx-runtimes-cuda-provider
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Web de litetune: https://litetune.dev
- Dataset LIBERO en Hugging Face: https://huggingface.co/HuggingFaceVLA/libero
