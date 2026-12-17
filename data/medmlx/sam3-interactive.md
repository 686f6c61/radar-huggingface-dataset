# MedMLX/sam3-interactive

## Resumen

MedMLX/sam3-interactive es un repositorio de pesos en formato MLX (float32 nativo para Apple Silicon) que contiene unicamente la cabeza interactiva de segmentacion por prompts (point, box y mask) del modelo SAM 3 de Meta AI. Lo publica MedMLX, un proyecto centrado en inferencia de imagen medica en dispositivo para chips de Apple, y complementa a los pesos de imagen de `mlx-community/sam3-image`, que no incluyen esta cabeza interactiva.

Tecnicamente no es un modelo nuevo ni reentrenado: es una conversion de los tensores del prompt encoder, el mask decoder y el `no_mem_embed` del tracker de `sam3.pt` (commit `3c879f39826c281e95690f02c7821c4de09afae7` de `facebook/sam3`), renombrados a `inst_interactive_predictor.model.*` y con los kernels de convolucion en layout channels-last de MLX. El repositorio declara 4.221.841 parametros totales en los metadatos del Hub y un tamano de repo de 0.0 GB (redondeado).

Su relevancia es acotada pero concreta: permite ejecutar segmentacion interactiva al estilo SAM 1 (un clic o una caja sobre la imagen) sobre Apple Silicon sin depender de PyTorch, algo que los pesos de imagen de SAM 3 en MLX no cubrían. La validacion publicada es una comprobacion de conversion, no una evaluacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza interactiva de SAM 3: prompt encoder + mask decoder + `no_mem_embed` del tracker (transformer con decodificador de mascaras; requiere el backbone de imagen de SAM 3 aparte) |
| Parametros totales | 4.221.841 (solo la cabeza interactiva; no incluye el backbone de imagen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float32 nativo MLX; no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades de texto) |
| Licencia | SAM License (`license: other`, `license_name: sam-license`) |
| Formato de pesos | safetensors para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: los pesos son una conversion directa de los tensores de `sam3.pt` de Meta. La model card indica explicitamente que "no han sido reentrenados" y que cada valor convertido es igual al tensor correspondiente en `sam3.pt`. La cabeza cubre el prompt encoder (puntos, cajas y mascaras), el mask decoder y el `no_mem_embed` del tracker, con los kernels de convolucion transpuestos al layout channels-last que usa MLX.

La validacion realizada compara la cabeza MLX con SAM 3 en PyTorch (commit `2814fa6`) alimentados con las mismas features de imagen, sobre tres imagenes medicas y con prompts de punto, caja y combinados: los scores de IoU predichos coinciden, los logits de baja resolucion difieren como maximo 3e-4 y las mascaras difieren como maximo en un pixel. El propio autor advierte que se trata de una comprobacion de conversion y no de una validacion clinica. No se documentan datos de entrenamiento, composicion del dataset, ni fases de RLHF/DPO, porque el modelo subyacente es de Meta y este repo solo redistribuye una parte convertida.

## Capacidades

- Segmentacion interactiva de imagenes a partir de prompts: puntos positivos o negativos, cajas delimitadoras y mascaras, con el estilo de la API `predict_inst` de SAM 1.
- Prediccion de mascaras con scores de confianza (IoU predicho) y logits de baja resolucion, tal como se usa en el flujo `Sam3Processor`.
- Combinacion de prompts (punto + caja) en una misma llamada, segun la validacion descrita en la model card.
- Integracion con el flujo de grounding de SAM 3 cuando se usa junto a los pesos de imagen de `mlx-community/sam3-image`.
- Ejecucion nativa en Apple Silicon mediante la libreria `mlx` y el paquete `sam3-mlx` (version >= 0.5.0).
- No dispone de generacion de texto, tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un modulo de vision.

## Casos de uso

- Segmentacion asistida en imagen medica de investigacion: sobre CT abdominal, la model card muestra mascaras de higado y rinon generadas con prompts de punto y caja; el modelo es adecuado porque reproduce el comportamiento de SAM 3 sin salir del ecosistema MLX, aunque los resultados requieren revision humana.
- Anotacion rapida de datasets: un anotador marca un punto o dibuja una caja sobre la region de interes y obtiene la mascara, reduciendo el tiempo frente a la anotacion poligonal manual; la cabeza interactiva esta pensada exactamente para ese bucle.
- Prototipado en portatiles Mac: al ejecutarse en Apple Silicon con MLX, permite probar segmentacion interactiva en un MacBook sin GPU NVIDIA ni entorno CUDA.
- Herramientas de edicion y retoque de imagen en local: segmentar objetos con un clic para aplicar recortes, fondos o rellenos, manteniendo la imagen en el dispositivo.
- Pipelines de analisis de imagen cientifica: pre-segmentar estructuras en lotes con prompts derivados de detecciones previas (por ejemplo, cajas de un detector) y pasar las mascaras a etapas posteriores de medicion.
- Educacion y demostraciones: el repositorio sirve para ensenar el funcionamiento de los prompts en modelos tipo SAM con un ejemplo ejecutable en Python y sin dependencias de PyTorch.
- Integracion en aplicaciones medicas de investigacion: el paquete `sam3-mlx` expone `build_sam3_image_model(enable_inst_interactivity=True)` y la cabeza se descarga automaticamente en el primer uso, lo que simplifica el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion descrita es la comprobacion de equivalencia numerica frente a SAM 3 en PyTorch: scores de IoU identicos, logits de baja resolucion con diferencia maxima de 3e-4 y mascaras con diferencia maxima de un pixel, sobre tres imagenes medicas con prompts de punto, caja y combinados.

## Requisitos de hardware

- VRAM/unified memory: la cabeza interactiva pesa 4.221.841 parametros en float32 (aproximadamente 17 MB), pero requiere cargar ademas el backbone de imagen de SAM 3 desde `mlx-community/sam3-image`; el consumo total depende de esos pesos, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: el modelo esta disenado para Apple Silicon (serie M); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: si, en equipos Mac con chip de Apple; no se indica un minimo de memoria unificada.
- Opciones de despliegue: libreria `mlx` con el paquete `sam3-mlx` (>= 0.5.0) y la CLI `medmlx run sam3` para el flujo de grounding con los pesos base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/sam3-interactive | 4.221.841 (solo cabeza interactiva) | no aplica | Equivalencia numerica con SAM 3 en PyTorch (3 imagenes medicas) | SAM License | Hugging Face, MLX |
| mlx-community/sam3-image | no disponible | no aplica | no disponible | SAM License (derivada de SAM 3) | Hugging Face, MLX; sin cabeza interactiva |
| facebook/sam3 | no disponible | no aplica | Modelo original de Meta; sin cifras en la informacion disponible | SAM License | Hugging Face y GitHub de Meta |
| SAM 1 (referencia de API) | no disponible | no aplica | no disponible | Licencia de SAM | No evaluado en esta ficha |

La diferencia clave frente a `mlx-community/sam3-image` es que este ultimo no contiene la cabeza interactiva; ambos se usan conjuntamente. Frente a `facebook/sam3`, el repositorio de MedMLX solo aporta la conversion a MLX de una parte del modelo.

## Limitaciones y advertencias

- No es un modelo reentrenado: hereda cualquier sesgo o limitacion de SAM 3 de Meta.
- La precision de SAM 3 en imagenes medicas no esta establecida; la propia model card lo indica y restringe el uso a investigacion y educacion, con revision humana obligatoria de las salidas.
- La validacion publicada es una comprobacion de conversion sobre tres imagenes, no una evaluacion de calidad de segmentacion.
- Licencia SAM License: es una licencia "other" con obligacion de reconocer a SAM en publicaciones; conviene revisar el texto de `LICENSE` antes de cualquier uso comercial.
- El repositorio no es un modelo autonomo: sin los pesos de imagen de SAM 3 en MLX no puede ejecutarse.
- No hay soporte de texto, idiomas ni razonamiento; no debe evaluarse con criterios de un LLM.
- El proyecto no esta afiliado a Meta.
- El numero de descargas (74) y de likes (0) indica un uso muy incipiente; no hay evidencia de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/sam3-interactive
- Pagina del modelo en MedMLX: https://medmlx.org/models/sam3-mlx/
- GitHub de sam3-mlx: https://github.com/MedMLX/sam3-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/sam3-interactive/tree/main
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- DOI del paper: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original de SAM 3: https://github.com/facebookresearch/sam3
- Pesos originales de SAM 3: https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7
- Pesos de imagen de SAM 3 en MLX: https://huggingface.co/mlx-community/sam3-image
