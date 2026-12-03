# Essid/Unlimited-SVG-FP8

## Resumen

Unlimited-SVG FP8 es un checkpoint cuantizado en FP8 del modelo Unlimited-SVG desarrollado por el equipo ERNIE Multimodal de Baidu. El modelo original resuelve la conversion de imagenes raster en graficos vectoriales SVG editables, una tarea de vectorizacion que tradicionalmente requiere herramientas de trazado geometrico o pipelines especializados. Esta version, publicada por el usuario Essid, aplica cuantizacion post-entrenamiento sobre los pesos de los expertos enrutados del modelo base sin reentrenamiento ni dataset de calibracion.

El checkpoint conserva la arquitectura del modelo original: un modelo de lenguaje con mezcla de expertos (MoE) acoplado a un codificador visual, con un total de 3.336.108.609 parametros. La cuantizacion afecta a 2.112 pesos lineales de los expertos enrutados, almacenados en formato E4M3FN FP8 con escalas FP32 por tensor, mientras que el codificador visual y la cabeza del modelo de lenguaje permanecen en BF16. El resultado es un archivo de pesos de 4,25 GB frente a los 6,67 GB del checkpoint BF16 original, una reduccion del 36,3%.

La relevancia de esta release es practica: permite ejecutar la conversion de imagen a SVG en GPUs de consumo con 8 GB de VRAM, como demuestra el test realizado en una RTX 5060 Laptop, manteniendo una calidad de salida muy cercana a la del modelo en BF16. La licencia MIT del modelo original se preserva en esta distribucion derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y codificador visual (deepseek_vl_v2) |
| Parametros totales | 3.336.108.609 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN (pesos de expertos enrutados), BF16 (resto de pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (estado TorchAO con metadatos de reconstruccion) |

## Arquitectura y entrenamiento

El modelo base Unlimited-SVG emplea una arquitectura de mezcla de expertos combinada con un codificador visual, identificada en los metadatos como `deepseek_vl_v2`, lo que sugiere un diseno de vision-lenguaje con atencion sobre tokens de imagen y generacion autoregresiva de la secuencia SVG. Esta release no entrena el modelo: aplica cuantizacion post-entrenamiento sobre 2.112 pesos lineales de los expertos enrutados, almacenandolos en FP8 E4M3FN con escalas FP32 por tensor. Las activaciones de los expertos se cuantizan dinamicamente a FP8 durante la inferencia, mientras que el codificador visual y la cabeza del modelo de lenguaje se mantienen en BF16 para preservar la calidad de la representacion visual y de la decodificacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO. La model card indica explicitamente que no se ha utilizado dataset de calibracion para la cuantizacion. El checkpoint se distribuye con un loader especifico y codigo de arquitectura empaquetado, y el autor advierte que solo debe habilitarse el codigo incluido tras revisarlo.

## Capacidades

- Conversion de imagenes raster a SVG editable, incluyendo diagramas de flujo, esquemas y figuras con texto y geometria.
- Procesamiento image-to-text con salida estructurada en formato SVG.
- Generacion autoregresiva de secuencias SVG con control del limite de tokens de salida para imagenes complejas.
- Preprocesado de imagen a 2048 x 2048 y atencion visual por chunks configurables (por ejemplo, 512 queries) para acotar el consumo de memoria.
- Ejecucion local en GPU de consumo mediante TorchAO y Transformers.
- Interfaz web opcional con Gradio para subir imagen, previsualizar y descargar el SVG.
- Soporte de tool calling, agentes y modo thinking: no disponible.

## Casos de uso

- Digitalizacion de diagramas tecnicos: convertir capturas o escaneos de diagramas de flujo en SVG editables para documentacion, manteniendo etiquetas y estructura, como demuestra el smoke test con un flowchart sintetico.
- Vectorizacion de logotipos e iconos: transformar imagenes raster de marca en SVG escalables para web y aplicaciones, con revision manual de geometria y colores.
- Migracion de material grafico legacy: convertir graficos antiguos en formato bitmap a vectores editables en herramientas de diseno, reduciendo el trabajo manual de retrazado.
- Generacion de assets para publicacion tecnica: producir figuras vectoriales para papers y manuales a partir de bocetos o capturas, con salida en un formato que escala sin perdida.
- Automatizacion en pipelines de documentacion: integrar la conversion en flujos que procesan imagenes y generan SVG de forma desatendida, usando la CLI con limites de tokens ajustables.
- Prototipado en equipos de diseno: desplegar la app Gradio local para que disenadores conviertan referencias visuales en SVG sin depender de servicios externos, aprovechando que cabe en 8 GB de VRAM.
- Educacion y demostraciones: ejecutar el modelo en portatiles con GPU de gama media para ilustrar tecnicas de vectorizacion y cuantizacion FP8 en entornos docentes.

## Benchmarks y rendimiento

La model card solo publica un smoke test con una imagen sintetica (flowchart) convertida de forma greedy a 2048 x 2048, con chunks de atencion visual de 512 queries y sin contar la carga del checkpoint:

| Precision | Tiempo de conversion | Memoria CUDA reservada pico |
|---|---:|---:|
| BF16 | 27,3 s | 8,78 GiB |
| FP8 | 30,8 s | 6,48 GiB |
| NVFP4 | 129,7 s | 5,56 GiB |

El checkpoint FP8 recargado en un proceso nuevo reprodujo el mismo SVG byte a byte. La salida FP8 conservo etiquetas y estructura del diagrama, con cambios menores de geometria y color respecto a BF16; la variante NVFP4 produjo un valor de color invalido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GiB de memoria CUDA reservada pico en FP8 con el preprocesado y chunking del smoke test; en BF16, unos 8,8 GiB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP8; el autor valido el modelo en una NVIDIA GeForce RTX 5060 Laptop GPU de 8 GB.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM en FP8; en BF16 requiere algo mas de margen.
- Opciones de despliegue: TorchAO 0.18.0 con Transformers 4.46.3 y Safetensors 0.8.0; CLI incluida (`experiment.py`) y app Gradio opcional (`app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,8 s por imagen en FP8 y 27,3 s en BF16 en la configuracion probada, excluyendo la carga del checkpoint. No hay datos de throughput por lotes ni de otras GPUs.
- Entorno probado: AMD Ryzen 7 260, 32 GiB de RAM, Windows 11 Pro Insider Preview, Python 3.12.10, PyTorch 2.12.1+cu130.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Essid/Unlimited-SVG-FP8 | 3.336.108.609 | no disponible | FP8 E4M3FN + BF16 | MIT | Hugging Face |
| baidu/Unlimited-SVG (BF16) | 3.336.108.609 | no disponible | BF16 | MIT | Hugging Face |
| Alternativas especializadas en vectorizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el checkpoint BF16 del que deriva: mismo numero de parametros, misma licencia y misma tarea, con una reduccion del 36,3% en tamano de pesos y un pico de memoria un 26% menor en el smoke test, a costa de un tiempo de conversion ligeramente superior (30,8 s frente a 27,3 s). No se dispone de informacion sobre otros modelos comparables de vectorizacion en la documentacion proporcionada.

## Limitaciones y advertencias

- Los resultados publicados corresponden a un unico smoke test con una imagen sintetica; diagramas complejos, salidas largas, otras GPUs y otros runtimes de servicio no han sido evaluados.
- La salida FP8 presenta pequenas diferencias de geometria y color respecto a BF16; debe verificarse el texto, la geometria y los colores generados contra la imagen de origen antes de reutilizarlos.
- La cuantizacion se aplico sin dataset de calibracion, por lo que el comportamiento en dominios visuales alejados del smoke test no esta caracterizado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto; la model card no los documenta.
- El checkpoint incluye codigo de arquitectura personalizado (`custom_code`) que el autor recomienda revisar antes de habilitarlo.
- El loader especifico es necesario para reconstruir los tensores cuantizados; no se garantiza compatibilidad con otros runtimes de inferencia.
- La licencia MIT del modelo original permite uso comercial, pero se recomienda conservar el aviso de copyright y permiso incluido en el archivo LICENSE.
- El modelo base pertenece al equipo ERNIE Multimodal de Baidu; esta release es una derivacion empaquetada de forma independiente, no una publicacion oficial.
- Fecha de creacion del repositorio: 2026-12-01; con 75 descargas y 0 likes, la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Checkpoint FP8: https://huggingface.co/Essid/Unlimited-SVG-FP8
- Modelo base BF16: https://huggingface.co/baidu/Unlimited-SVG
- Revision upstream referenciada: https://huggingface.co/baidu/Unlimited-SVG/tree/b75458ab68df9088cbb3ad64db7ea59ac6d062d6
- Paper, blog o repositorio adicional: no disponible
