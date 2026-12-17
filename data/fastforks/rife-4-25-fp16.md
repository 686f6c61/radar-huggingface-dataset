# fastforks/rife-4-25-fp16

## Resumen

`fastforks/rife-4-25-fp16` es una conversion a precision mixta FP16/FP32 en formato safetensors de RIFE 4.25 (Real-Time Intermediate Flow Estimation), un modelo de interpolacion de fotogramas desarrollado por hzwer y colaboradores dentro del proyecto Practical-RIFE. No es un modelo de lenguaje: su tarea es estimar el flujo optico entre dos imagenes consecutivas para sintetizar fotogramas intermedios, lo que permite aumentar la tasa de fotogramas de video (por ejemplo, de 30 a 60 fps) sin recapturar.

La conversion la firma el usuario fastforks y se publica bajo licencia MIT, sin reentrenamiento alguno: se parte de los pesos oficiales de Practical-RIFE, se extrae `train_log/flownet.pkl`, se eliminan las claves exclusivas de entrenamiento y se pliegan los 40 escalados residuales en los pesos y sesgos de convolucion en FP32 antes del redondeo a FP16. El resultado reduce el checkpoint de 24,64 MB a 11,36 MB, lo que disminuye el almacenamiento y el coste de transferencia, aunque la propia model card aclara que no implica ninguna mejora de velocidad en inferencia.

El interes practico de esta ficha es limitado: el repositorio tiene 0 descargas y 0 likes, no declara pipeline ni idiomas, y el propio autor indica que para precision completa debe usarse el checkpoint original. Aun asi, documenta un caso concreto de conversion reproducible de un modelo de vision por computador a FP16 con verificacion de equivalencia funcional en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de estimacion de flujo optico (RIFE, Real-Time Intermediate Flow Estimation) con escalados residuales plegados |
| Parametros totales | No disponible (el checkpoint ocupa 11,36 MB en FP16/FP32 mixto; el original 24,64 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16/FP32 mixto (safetensors); el checkpoint original esta en precision completa |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (prevision mixta FP16/FP32); el original es `.pth` (PyTorch) |

## Arquitectura y entrenamiento

RIFE es una arquitectura convolucional disenada para interpolacion de fotogramas en tiempo real. Estima el flujo optico bidireccional entre dos fotogramas de entrada y lo refina de forma iterativa mediante escalados residuales, de los cuales esta conversion pliega 40 en los pesos y sesgos de convolucion en FP32. El modelo no se ha reentrenado en esta publicacion: la model card indica explicitamente que la conversion se hizo "without retraining" a partir de los pesos oficiales de Practical-RIFE.

La innovacion tecnica de esta ficha no esta en el modelo sino en el proceso de conversion: se eliminan las claves de entrenamiento, se pliegan los escalados residuales en FP32 y solo despues se redondea a FP16, generando un safetensors de 11,36 MB con SHA-256 esperado `ddd3b21e0bb3ee985d7bb70a43c34e615cabf7d62111e84eabc60ace4761ce2a`. Las herramientas de conversion se publican bajo Apache-2.0 y el procedimiento se reproduce con tres scripts (`flatten_checkpoint.py`, `fold_rife.py`, `convert_fp16.py`) sobre torch 2.14.1+cu130, safetensors 0.8.0 y NumPy 2.5.4.

## Capacidades

- Interpolacion de fotogramas entre dos imagenes consecutivas mediante estimacion de flujo optico.
- Generacion de fotogramas intermedios para aumentar la tasa de fotogramas de video (por ejemplo, 30 a 60 fps).
- Inferencia en CUDA con precision media (FP16) mediante el runner de FastForks.
- Equivalencia funcional verificada frente al checkpoint original: mismos tensores de salida, mismas llamadas golden y mismos resultados en DAVIS en cada modo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision semantica, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Postproduccion de video a 60 fps: el modelo sintetiza fotogramas intermedios entre fotogramas originales a 30 fps, reduciendo el coste frente a recapturar o renderizar el doble de imagenes.
- Restauracion de material de archivo: permite duplicar la tasa de fotogramas de grabaciones antiguas de baja cadencia antes de su reedicion o reedicion.
- Videojuegos y render en tiempo real: la interpolacion por flujo optico se usa para suavizar animaciones renderizadas a baja tasa sin recalcular la escena completa.
- Aceleracion de video para modelos de vision: generar fotogramas intermedios antes de pasar un video por un detector o tracker puede mejorar la continuidad temporal de las detecciones.
- Prototipado de pipelines de vision: el checkpoint reducido a 11,36 MB facilita distribuir y cargar el modelo en entornos de pruebas con CUDA y el runner de FastForks.
- Verificacion de conversiones FP16: sirve como caso de referencia reproducible para validar que una conversion a media precision no altera las salidas de un modelo convolucional en CUDA, comparando tensores, llamadas golden y muestras DAVIS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una validacion de equivalencia funcional frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden | Muestras DAVIS |
|---|---:|---:|---:|
| portable | 158 | 1 | 5 |
| kernels | 164 | 2 | 5 |

La comparacion es de cada modo consigo mismo (checkpoint original en CUDA FP16 frente a esta copia), no frente a otros modelos de interpolacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint pesa 11,36 MB, por lo que el modelo en si cabe holgadamente en cualquier GPU moderna, pero no se detalla el consumo de memoria de activaciones.
- GPU recomendadas: la unica GPU mencionada en la validacion es una RTX 5060 Ti; no se indican otras.
- Cabe en GPU de consumo: si, el checkpoint es de 11,36 MB y la validacion se hizo en una GPU de gama media de consumo, aunque no se publican requisitos minimos.
- Opciones de despliegue: runner CUDA de FastForks (modos `portable` y `kernels`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card aclara que la reduccion de tamano "no implica ninguna mejora de velocidad en inferencia".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/rife-4-25-fp16 | No disponible (11,36 MB en FP16/FP32) | No aplica | Equivalente al checkpoint original en CUDA FP16 (validacion propia) | MIT | Hugging Face, 0 descargas |
| Practical-RIFE (checkpoint original) | No disponible (24,64 MB en `.pth`) | No aplica | Precision completa; referencia de la conversion | MIT | Repositorio GitHub y pesos en Drive |
| Otras variantes de RIFE (RIFE 4.x) | No disponible | No aplica | No disponible | No disponible | Repositorio Practical-RIFE |

No se dispone de datos comparativos con otros modelos de interpolacion de fotogramas (por ejemplo, DAIN o FILM) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, contexto, tool calling ni generacion de texto; cualquier evaluacion como LLM carece de sentido.
- La conversion no aporta mejora de velocidad; solo reduce el tamano del checkpoint de 24,64 MB a 11,36 MB.
- Para precision completa debe usarse el checkpoint original de Practical-RIFE, no esta copia.
- La validacion se limita a una RTX 5060 Ti, dos modos del runner y cinco muestras DAVIS; no hay evaluacion en otros hardwares ni sobre conjuntos de datos mas amplios.
- El repositorio tiene 0 descargas y 0 likes, y no declara pipeline ni idiomas; su madurez y soporte comunitario son nulos.
- La licencia MIT se aplica al modelo; las herramientas de conversion se publican bajo Apache-2.0, por lo que hay que respetar ambas licencias segun el uso.
- No se publican sesgos, tasas de alucinacion ni limitaciones de dominio; en interpolacion de video, los artefactos tipicos de RIFE (occlusiones, movimiento rapido, texturas repetitivas) no se documentan en esta ficha.
- El SHA-256 del checkpoint original debe verificarse contra `base_model_sha256` en `config.json` antes de reproducir la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rife-4-25-fp16
- Practical-RIFE (repositorio original): https://github.com/hzwer/Practical-RIFE
- Pesos originales: https://drive.usercontent.google.com/download?id=1ZKjcbmt1hypiFprJPIKW0Tt0lr_2i7bg&export=download&confirm=t
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/b8bd34908/tools
