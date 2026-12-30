# HugMinjun/MotionJEPA3-DiT-checkpoints

## Resumen

MotionJEPA3-DiT-checkpoints es un repositorio de checkpoints intermedios de entrenamiento publicados por el usuario HugMinjun, obtenidos mediante ajuste fino (fine-tuning) del modelo generativo de vídeo NVIDIA Cosmos-Predict2.5-2B. El modelo trabaja en el espacio de prediccion de movimiento y posiciones 3D futuras, combinando un backbone DiT (Diffusion Transformer) de 2.000 millones de parametros con cabeceras adicionales de mascara y flujo (mask y flow heads).

El repositorio no distribuye un modelo final, sino checkpoints parciales del proceso de entrenamiento: en el momento de la ficha, solo el paso 50.000 esta disponible para descarga verificada, mientras que los pasos 51.000 y 52.000 estan pendientes de subida y verificacion. El objetivo declarado del entrenamiento es de 56.000 pasos con un tamano de lote global de 16, repartiendo los datos entre un 70% de muestras condicionadas por historial (variante A) y un 30% de muestras de imagen unica con control externo de posiciones 3D y movimiento (variante B).

Es relevante ahora por su caracter de investigacion abierta sobre memoria dinamica en generacion de video y movimiento, aunque su estado es experimental: no hay pipeline declarado, no hay descargas ni likes, no hay resultados de benchmarks publicados y los propios checkpoints requieren reemplazar rutas de maquina originales antes de reanudar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) derivada de NVIDIA Cosmos-Predict2.5-2B, con cabeceras adicionales de mascara y flujo (mask y flow heads) |
| Parametros totales | aproximadamente 2.000 millones (heredados del modelo base Cosmos-Predict2.5-2B) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en PyTorch FP32/FP16 sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo de generacion de video/movimiento, no de texto) |
| Licencia | NVIDIA Open Model License (license_name: nvidia-open-model-license, license: other) |
| Formato de pesos | PyTorch (.pt), checkpoints completos de aproximadamente 24,8 GB con pesos, cabeceras, estado AdamW, paso y argumentos de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) heredado de NVIDIA Cosmos-Predict2.5-2B, un modelo generativo de video de 2.000 millones de parametros. Sobre ese backbone, el autor ha anadido cabeceras de mascara y flujo, lo que sugiere un entrenamiento multiobjetivo orientado a predecir simultaneamente movimiento, posiciones 3D futuras y estructura de mascara. El nombre "MotionJEPA3" remite a una formulacion de prediccion en el espacio latente inspirada en JEPA (Joint Embedding Predictive Architecture), aplicada aqui a trayectorias de movimiento en video.

El entrenamiento se realiza con fine-tuning desde Cosmos-Predict2.5-2B, con un tamano de lote global de 16 y un objetivo de 56.000 pasos. La distribucion de datos mezcla un 70% de muestras de la variante A (condicionadas por historial) y un 30% de la variante B (imagen unica con control externo de posiciones 3D y movimiento futuros). Cada checkpoint incluye el estado completo del optimizador AdamW, el numero de paso y los argumentos de entrenamiento, lo que permite reanudar la ejecucion. No se documentan el numero total de tokens o clips de entrenamiento, la composicion detallada del dataset, ni si se empleo RLHF o DPO. El codigo de entrenamiento, los datos originales y las entradas de validacion se distribuyen por separado y no forman parte de este repositorio.

## Capacidades

- Generacion y prediccion de movimiento en video a partir de historial o de una imagen unica, segun la variante de condicionamiento (A o B).
- Prediccion de posiciones 3D y movimiento futuros mediante control externo en la variante B.
- Prediccion de mascaras y flujo optico mediante las cabeceras adicionales de mask y flow.
- Reanudacion de entrenamiento: los checkpoints incluyen el estado AdamW, el paso y los argumentos, lo que permite continuar el ajuste fino.
- Verificacion de integridad: el script `get_52k.py` comprueba el SHA-256 remoto de LFS y el tamano local de cada archivo.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas ni tool calling, al ser un modelo de difusion para video y movimiento.
- No se documentan capacidades multilingues ni modos thinking.

## Casos de uso

- Investigacion en prediccion de movimiento: usar los checkpoints para reproducir o continuar el entrenamiento hasta el paso 56.000 y analizar la evolucion de la perdida en las variantes A y B.
- Control de trayectorias 3D en video sintetico: emplear la variante B con posiciones 3D y movimiento externos como condicionamiento para generar clips con trayectorias controladas.
- Generacion condicionada por historial: aplicar la variante A (70% del entrenamiento) para predecir la continuacion de movimiento a partir de fotogramas previos.
- Extraccion de flujo y mascaras: aprovechar las cabeceras de flow y mask para tareas auxiliares de segmentacion y estimacion de movimiento en pipelines de vision por computador.
- Estudio de memoria dinamica en DiT: el nombre del proyecto sugiere evaluar mecanismos de memoria a largo plazo en la generacion de secuencias, comparando checkpoints intermedios (50k frente a 51k y 52k).
- Base para fine-tuning posterior: partir del checkpoint 50.000 verificado como inicializacion para tareas especificas de video, sustituyendo las rutas de maquina originales por rutas locales antes de reanudar.
- Reproducibilidad de experimentos: el receipt con SHA-256 y el script de descarga permiten fijar una revision concreta del repositorio y verificar la integridad de los pesos en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 2.000 millones de parametros, lo que en FP16 requeriria del orden de 4-5 GB solo para pesos, mas el coste de activaciones y del proceso de difusion, no cuantificado en la model card.
- Los checkpoints completos ocupan aproximadamente 24,8 GB cada uno porque incluyen pesos, cabeceras, estado AdamW, paso y argumentos; el espacio en disco para entrenamiento supera ampliamente el de inferencia.
- GPU recomendadas: no disponibles en la documentacion; para el ajuste fino de un DiT de 2B con lote global 16 se requieren habitualmente GPUs de centro de datos (A100, H100) o, como minimo, GPUs de gama alta con suficiente VRAM para el estado del optimizador.
- Compatibilidad con GPU de consumo: no confirmada; el estado AdamW y las activaciones de un DiT de 2B hacen improbable el entrenamiento en GPUs de consumo sin tecnicas de ahorro de memoria.
- Opciones de despliegue: no se documentan; al tratarse de checkpoints PyTorch intermedios de investigacion, no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionJEPA3-DiT-checkpoints | aproximadamente 2.000 millones | no disponible | sin benchmarks publicados | NVIDIA Open Model License | checkpoints intermedios en HF (50k verificado) |
| nvidia/Cosmos-Predict2.5-2B | aproximadamente 2.000 millones | no disponible | no disponible en esta ficha | NVIDIA Open Model License | modelo base en Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Son checkpoints intermedios de entrenamiento, no un modelo final: el propio autor indica que el objetivo es de 56.000 pasos y que los pasos 51.000 y 52.000 estan pendientes de subida y verificacion.
- Los checkpoints contienen rutas de maquina originales que deben sustituirse por rutas locales antes de reanudar el entrenamiento.
- El codigo de entrenamiento, los datos originales y las entradas de validacion se distribuyen por separado y no estan incluidos en el repositorio, lo que limita la reproducibilidad completa.
- No hay pipeline declarado en Hugging Face, ni descargas ni likes, por lo que no existe evidencia publica de uso en produccion.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de generacion.
- Licencia NVIDIA Open Model License: es necesario revisar los terminos del PDF de licencia y el NOTICE antes de cualquier uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al tratarse de un modelo generativo de video y movimiento, existe riesgo de artefactos y de trayectorias fisicamente inconsistentes.
- El script de descarga original apunta a una ubicacion anterior; hay que usar la version publica del repositorio para los pasos 50k, 51k y 52k y fijar la revision con `--revision`.
- El repositorio pesa 24,8 GB, lo que exige espacio en disco y ancho de banda considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HugMinjun/MotionJEPA3-DiT-checkpoints
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Checkpoint paso 50.000: checkpoints/step_050000.pt (dentro del repositorio)
- Receipt SHA-256 del paso 50.000: checkpoints/step_050000.pt.json (dentro del repositorio)
- Script de descarga y verificacion: get_52k.py (dentro del repositorio)
- Licencia local: LICENSE-NVIDIA.pdf (dentro del repositorio)
- Aviso legal: NOTICE.txt (dentro del repositorio)
