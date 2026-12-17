# Journey9ni/ViewNeXt

## Resumen

ViewNeXt es un modelo de síntesis de vistas novedosas (novel view synthesis) desarrollado por PHAI Lab (Texas A&M University) en colaboración con 2077AI, UW-Madison, Google DeepMind, Amazon, Adobe y Stanford. A partir de una o varias imágenes con pose conocida de una escena, genera la escena desde nuevos puntos de vista de cámara: un único modelo produce tanto imágenes en poses objetivo (vistas dispersas) como un vídeo que sigue una trayectoria de cámara fotograma a fotograma.

Técnicamente, ViewNeXt se distribuye como un adaptador LoRA sobre el modelo base MiniMaxAI/MiniMax-H3, un modelo de difusión de vídeo de gran escala. El adaptador se publica en dos variantes: `viewnext.safetensors` (50 pasos, la versión del artículo con todos los resultados reportados) y `viewnext-6step.safetensors` (6 pasos, destilada con PDMD para el modo vídeo rápido). El repositorio ocupa 5,5 GB y el adaptador se libera bajo licencia Apache 2.0, aunque el modelo base queda sujeto a la MiniMax-H3 Community License.

Su relevancia radica en unificar en un solo modelo la generación de vistas dispersas y la generación de vídeo con control de cámara, algo que habitualmente requiere pipelines separados (NeRF, Gaussian Splatting o modelos de difusión específicos). La publicación del artículo (arXiv:2612.06207), página de proyecto, código en GitHub y demo en Hugging Face Spaces facilitan la reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión de vídeo (MiniMax-H3); el adaptador no incluye el modelo base |
| Parámetros totales | No disponible (el adaptador LoRA no declara su número de parámetros; el modelo base se descarga aparte) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 para los adaptadores; MiniMax-H3 Community License para el modelo base |
| Formato de pesos | safetensors (`viewnext.safetensors`, `viewnext-6step.safetensors`) |

## Arquitectura y entrenamiento

ViewNeXt es un adaptador LoRA entrenado sobre MiniMax-H3, un modelo de difusión de vídeo. El adaptador modifica el transformer del modelo base (`FL2VA/transformer`) y se usa junto con el VAE de vídeo (`FL2VA/video_vae`) y el codificador de texto (`Ref2VA/text_encoder`) del modelo base. La inferencia se realiza mediante el paquete de código del repositorio GitHub (`python -m inference generate`), que recibe una especificación de escena (`scene.json`), un fichero de caption y la ruta al adaptador.

El modelo se entrena para dos modos de operación: modo imagen (vistas dispersas en poses de cámara objetivo) y modo vídeo (trayectoria de cámara fotograma a fotograma). La variante de 6 pasos se obtiene por destilación con PDMD (probablemente Progressive Diffusion Model Distillation, aunque el artículo no se detalla en la información disponible) para acelerar el muestreo en modo vídeo. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Síntesis de vistas novedosas a partir de una o varias imágenes con pose conocida.
- Generación de imágenes en poses de cámara objetivo (modo imagen, vistas dispersas).
- Generación de vídeo siguiendo una trayectoria de cámara fotograma a fotograma (modo vídeo).
- Control de cámara explícito mediante especificación de escena (`scene.json`).
- Muestreo rápido en 6 pasos (modo imagen con `viewnext.safetensors` y `--steps 6`; modo vídeo con `viewnext-6step.safetensors` y `--steps 6`).
- Condicionamiento por texto (caption) a través del codificador de texto del modelo base.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling, agentes y razonamiento multi-paso: no aplicables (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción de escenas para robótica y conducción autónoma: a partir de unas pocas imágenes con pose, generar vistas desde ángulos no observados para aumentar datos de entrenamiento o validar percepción.
- Producción de vídeo con cámara virtual: generar un plano continuo que sigue una trayectoria de cámara definida a partir de una fotografía fija, útil para previsualización de planos en cine y publicidad.
- E-commerce y visualización de producto: sintetizar vistas de un objeto desde ángulos arbitrarios a partir de una o pocas fotos, para fichas de producto o configuradores 3D sin necesidad de escaneo.
- Realidad aumentada y virtual: generar fondos o vistas de escena coherentes con la pose de la cámara del dispositivo para composición en tiempo real (con la variante de 6 pasos para reducir latencia).
- Aumento de datos para visión por computador: producir pares imagen-pose adicionales para entrenar modelos de profundidad, detección o segmentación en dominios con pocos datos.
- Previsualización arquitectónica e inmobiliaria: recorridos virtuales por interiores a partir de fotografías existentes, con control de la trayectoria de cámara.
- Investigación en síntesis de vistas: línea base reproducible (código, pesos y artículo) para comparar métodos de difusión frente a NeRF o Gaussian Splatting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 5,5 GB, pero el modelo base MiniMax-H3 (transformer, VAE y codificador de texto) se descarga por separado y no se indica su tamaño en la información disponible.
- VRAM estimada para inferencia: no disponible; depende del modelo base y de la resolución y duración del vídeo generado.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tipo de modelo (difusión de vídeo de gran escala) se requiere previsiblemente una GPU de datacenter (A100, H100) o, como mínimo, una GPU consumer de gama alta con suficiente VRAM; no se confirma en la documentación.
- Opciones de despliegue: el autor proporciona un script de inferencia propio (`python -m inference generate`) en el repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un adaptador de difusión de vídeo).
- Latencia y throughput: no disponibles. El modo de 6 pasos está diseñado para reducir el número de pasos de muestreo y acelerar la generación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría (síntesis de vistas novedosas) se pueden citar métodos como NeRF, 3D Gaussian Splatting o modelos de difusión de vistas, pero no se incluyen cifras comparativas verificables en la documentación disponible.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViewNeXt | Adaptador LoRA sobre difusión de vídeo | No disponible | No disponible | Apache 2.0 (adaptador) / MiniMax-H3 Community License (base) | Hugging Face, GitHub, demo |
| NeRF | Representación implícita | No aplica | No aplica | Varía | Múltiples implementaciones |
| 3D Gaussian Splatting | Representación explícita | No aplica | No aplica | Varía | Múltiples implementaciones |

## Limitaciones y advertencias

- El adaptador no incluye el modelo base: es obligatorio descargar MiniMax-H3 por separado y aceptar su licencia.
- La licencia del modelo base (MiniMax-H3 Community License) se aplica a cualquier uso de los adaptadores junto con él; revisar sus términos antes de uso comercial.
- El modelo declara únicamente inglés como idioma soportado; los captions en otros idiomas pueden degradar el condicionamiento.
- Riesgo de artefactos y alucinación visual en vistas muy alejadas de las poses de entrada o en escenas con oclusiones complejas; no se reportan métricas en la información disponible.
- Requiere imágenes de entrada con pose de cámara conocida y un formato de escena específico (`scene.json`), lo que limita su uso directo sin preprocesado.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta; es un modelo reciente con poca validación comunitaria.
- El modo de 6 pasos es una destilación y puede ofrecer menor calidad que la versión de 50 pasos; el autor recomienda usar `viewnext.safetensors` con `--steps 6` en modo imagen y `viewnext-6step.safetensors` con `--steps 6` en modo vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/Journey9ni/ViewNeXt
- Artículo (arXiv): https://arxiv.org/abs/2612.06207
- Página de proyecto: https://phai-lab.github.io/ViewNext/
- Repositorio GitHub: https://github.com/phai-lab/ViewNext
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/Journey9ni/ViewNeXt
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
