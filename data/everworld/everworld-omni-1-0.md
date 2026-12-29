# EverWorld/EverWorld-Omni-1.0

## Resumen

EverWorld-Omni-1.0 es un modelo generativo multimodal de vídeo y audio desarrollado por EverWorld y publicado bajo la licencia comunitaria MiniMax H3 Community License Agreement. Se trata de un ajuste fino (derivado) de MiniMax-H3, con 33.122.992.896 parámetros, que genera de forma conjunta vídeo a 24 fps y audio estéreo a 32 kHz a partir de condiciones compuestas: un primer fotograma, un par de fotogramas clave o referencias de imagen, vídeo y audio (técnica que el autor denomina Compose2VA / composed2va). Es un modelo de difusión compatible con `diffusers` mediante `MiniMaxH3ModularPipeline`.

Su relevancia radica en tres factores: la generación sincronizada de vídeo y audio en un único modelo de 33B, un sistema de condicionamiento compuesto con múltiples referencias (personajes, voces, fotogramas), y la disponibilidad de pesos Turbo de 6 pasos con poda AdaLN sin pérdida de aproximadamente 19,68 GiB que caben en una GPU de consumo como la RTX 5090. Existe también un flujo de trabajo listo para ComfyUI.

El acceso está restringido por territorio: la licencia excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, por lo que su uso desde España queda legalmente vetado según los términos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión multimodal para vídeo con audio sincronizado (pipeline `MiniMaxH3ModularPipeline`), derivado de MiniMax-H3 |
| Parametros totales | 33.122.992.896 (33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; existe una variante podada AdaLN de 6 pasos Turbo de ~19,68 GiB) |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (licencia "other"; territorio aplicable excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors (librería `diffusers`; también hay pesos Turbo single-file para ComfyUI) |
| Tamano del repositorio | 66,4 GB |
| Modelo base | MiniMaxAI/MiniMax-H3 (relación: finetune) |
| Modalidad de salida | Vídeo 24 fps + audio estéreo 32 kHz |
| Pipeline en Hugging Face | image-text-to-video |

## Arquitectura y entrenamiento

El modelo es un derivado de tipo finetune de MiniMax-H3, un modelo de difusión generativa de vídeo de 33B de parámetros. EverWorld añade un sistema de condicionamiento compuesto, Compose2VA, que permite combinar un primer fotograma o un par de fotogramas clave con referencias adicionales de imagen, vídeo o audio; las referencias se identifican en el prompt mediante marcadores como `<Picture 1>`, `<Picture 2>` y `<Picture 3>`. La generación es conjunta: un solo paso de difusión produce imagen (24 fps) y sonido (32 kHz estéreo) sincronizados.

El repositorio proponen dos regímenes de inferencia: 50-step Base, recomendado para planos con ambos extremos fijados y varias referencias, y una variante 6-step Turbo. La versión Turbo distribuida en el repositorio ComfyUI incorpora una poda AdaLN sin pérdida que reduce los pesos de un solo archivo a aproximadamente 19,68 GiB (12,02 GiB menos que la versión sin podar). No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El modelo base MiniMax-H3 está referenciado como fuente de los pesos originales.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), de una imagen (image-to-video) o de imagen y texto (image-text-to-video).
- Generación conjunta de vídeo y audio sincronizado: text-to-audio-video, image-to-audio-video y reference-to-audio-video.
- Condicionamiento compuesto Compose2VA: primer fotograma, último fotograma y referencias de imagen, vídeo o audio en un mismo plano.
- Fijación de dos fotogramas clave para controlar el inicio y el final de un plano.
- Casting de personajes mediante referencias de retrato y de voz independientes.
- Integración con ComfyUI mediante un workflow JSON arrastrable y desplegable (v1.0.1) que ejecuta Compose2VA de extremo a extremo.
- Compatible con `diffusers` a través de `MiniMaxH3ModularPipeline`, con opción de offloading a CPU (`--cpu-offload`) para ejecución con memoria limitada.
- Generación con control de semilla y duración, con resolución de salida configurable (ejemplo documentado: 1344×768, 5 segundos).
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingües: no disponibles (no aplica ni se documentan en un modelo de difusión de vídeo).

## Casos de uso

- **Previsualización de escenas cinematográficas**: fijar un primer y un último fotograma y generar el plano intermedio con audio ambiente sincronizado, útil para boards y animáticas antes de rodar.
- **Casting digital de personajes**: usar un retrato de referencia como primer fotograma y una foto separada del actor invitado para que el modelo lo introduzca en el plano; el ejemplo documentado ("Two portraits, one shot") sirve como plantilla directa.
- **Doblaje y referencias de voz**: condicionar con un retrato y un audio de voz (`--ref audio:voice.wav`) para generar una locución sincronizada con el vídeo sin necesidad de una pista de audio externa.
- **Prototipado de vídeo en ComfyUI**: cargar el workflow `everworld_omni_compose2va.json` para iterar sobre la composición de un plano (fotogramas clave, referencias, prompt) con el modelo Turbo de 6 pasos en una GPU de consumo.
- **Generación de clips para redes o videojuegos**: producir clips de 5 segundos a 24 fps con sonido integrado, reduciendo la necesidad de pipelines separados de vídeo y audio.
- **Investigación sobre generación audio-vídeo conjunta**: el modelo expone un pipeline modular de `diffusers` y un archivo de evaluación de 300 pares ("Original 300-pair archive"), útil como referencia comparativa en investigación.
- **Pruebas de concepto de doblaje y montaje**: combinar fotograma inicial, referencias visuales y audio para validar planos con diálogo antes de producir el material definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo de evaluación propio de 300 pares (EverWorld-Omni-1.0-Evaluation-Explorer) y una comparativa ilustrativa en el vídeo introductorio entre 6-step Turbo y 50-step Base, pero no se detallan métricas cuantitativas en la información proporcionada.

## Requisitos de hardware

- **Pesos completos Base**: 33B en safetensors, repo de 66,4 GB; la inferencia a precisión completa requiere GPUs de alta gama (décenas de GB de VRAM), con opción `--cpu-offload` para descomponer la inferencia sin memoria suficiente.
- **Variante Turbo podada (AdaLN)**: ~19,68 GiB, lo que según el autor cabe completamente en los 32 GB de VRAM de una RTX 5090; es la ruta práctica para GPUs de consumo de gama alta.
- **GPU recomendadas**: RTX 5090 (32 GB) para Turbo; GPUs de mayor memoria (A100 80GB, H100) para el Base completo; no se especifican GPUs concretas adicionales.
- **Opciones de despliegue**: `diffusers` (`MiniMaxH3ModularPipeline`), CLI `everworld-omni` (variantes `--variant base`, `--cpu-offload`), ComfyUI con workflow JSON (v1.0.1), y el repo correspondiente `EverWorld-Omni-1.0-ComfyUI`.
- **Latencia y throughput**: no disponibles en la información proporcionada; solo se indica que Turbo usa 6 pasos frente a los 50 pasos del Base, lo que reduce el coste de muestreo.
- **Resolución de ejemplo**: 1344×768 a 24 fps con audio 32 kHz estéreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0 | 33B (finetune de MiniMax-H3) | Vídeo 24 fps + audio 32 kHz; duración configurable (ejemplo: 5 s) | Texto/imagen/referencias → vídeo + audio | MiniMax H3 Community License (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Hugging Face: EverWorld/EverWorld-Omni-1.0; variante Turbo y ComfyUI |
| MiniMax-H3 (modelo base) | no disponible en la información | no disponible | Generación de vídeo (modelo base) | MiniMax H3 Community License | Hugging Face: MiniMaxAI/MiniMax-H3 |
| EverWorld-Omni-1.0-Turbo (6 pasos) | Derivado del Base; pesos podados AdaLN | ~19,68 GiB en single-file | Vídeo + audio (6 pasos) | MiniMax H3 Community License | Hugging Face: EverWorld/EverWorld-Omni-1.0-Turbo |
| Otros modelos comparables de vídeo+audio abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Restricción territorial grave para España**: la licencia excluye la Unión Europea (junto con Reino Unido, Corea del Sur y EE. UU.); descargar el modelo implica declarar que el usuario se encuentra en el territorio aplicable, lo que no se cumple en España. Uso comercial o académico desde la UE puede vulnerar la licencia.
- **Dependencia de licencia de terceros**: los pesos son un derivado de MiniMax-H3 bajo la MiniMax H3 Community License Agreement; se debe revisar también el NOTICE de atribución.
- **Riesgo de alucinación / artefactos**: al ser un modelo generativo de difusión de vídeo, pueden aparecer artefactos visuales, incoherencias temporales y desincronías entre audio y vídeo; no hay métricas publicadas que acoten la tasa de fallos.
- **Sesgos**: no se documentan análisis de sesgo demográfico ni de contenido; el propio autor restringe el uso mediante una Acceptable Use Policy.
- **Idiomas**: no se especifican idiomas soportados ni la calidad multilingüe de las descripciones o diálogos generados.
- **Uso de datos de referencia**: la model card pide explícitamente permiso propio para usar audios de voz de referencia; las imágenes de ejemplo provienen de MultiRef-Compass bajo CC BY 4.0.
- **Evaluación limitada**: la discusión pública de calidad se apoya en ejemplos del autor (film de presentación y archivo de 300 pares), no en benchmarks independientes.
- **Estado de versión**: v1.0.1 se publicó el 2026-12-28, apenas cinco días después de la fecha de creación del modelo (2026-12-23), por lo que la ecosistema de herramientas (CLI, ComfyUI, diffusers) es aún muy reciente.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/EverWorld/EverWorld-Omni-1.0)
- [Licencia y NOTICE](https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/LICENSE)
- [Variante 6-step Turbo](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo)
- [Repositorio ComfyUI (19,68 GiB, v1.0.1)](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI)
- [Compose2VA JSON para ComfyUI](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_compose2va.json?download=true)
- [Demo Space](https://huggingface.co/spaces/hugging-apps/everworld-omni-1-0)
- [Archivo de evaluación de 300 pares](https://huggingface.co/spaces/EverWorld/EverWorld-Omni-1.0-Evaluation-Explorer)
- [GitHub](https://github.com/everworld-games/EverWorld-Omni)
- [Release v1.0.1](https://github.com/everworld-games/EverWorld-Omni/releases/tag/v1.0.1)
- [Modelo base MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Dataset MultiRef-Compass (CC BY 4.0)](https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass)
- [Proyecto EverWorld Omni](https://everworld.games/en/omni/)
- [Vídeo de presentación (EN)](https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.en.mp4)
- [Ejemplo Compose2VA: prompt](https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/compose2va/portraits.txt) · [imagen generada](https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/compose2va/portraits.webp)
