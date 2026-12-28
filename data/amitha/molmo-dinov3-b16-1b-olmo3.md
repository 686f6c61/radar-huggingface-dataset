# amitha/molmo-dinov3-b16-1b-olmo3

## Resumen
amitha/molmo-dinov3-b16-1b-olmo3 es un modelo de vision-lenguaje (VLM) de estilo Molmo que combina un codificador visual DINOv3 ViT-B/16 congelado con un conector multimodal entrenado y el modelo de lenguaje OLMo-3 de 7B (Olmo3ForCausalLM). Lo publica el usuario amitha en Hugging Face y sigue la receta de entrenamiento de Molmo: solo se entrenan el conector (un proyector de imagen SwiGLU y un proyector de CLS) y el modelo de lenguaje, mientras que el codificador visual permanece congelado.

El modelo resuelve tareas de image-text-to-text: descripcion de imagenes, transcripcion de texto en imagenes y respuesta a preguntas visuales. Es relevante porque demuestra un pipeline completo y reproducible de entrenamiento multimodal sobre la pila abierta de OLMo 3, con pesos en formato safetensors y compatible con transformers mediante `trust_remote_code=True`. El repositorio ocupa 117,8 GB e incluye varios checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: DINOv3 ViT-B/16 congelado + conector (proyector SwiGLU de imagen y proyector CLS) + OLMo-3 7B |
| Parametros totales | No disponible (recuento presente en los metadatos de Hugging Face sin verificar: 1B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (los pesos de vision se referencian, no se almacenan) |

## Arquitectura y entrenamiento
El componente visual es un ViT-B/16 de DINOv3, congelado durante todo el entrenamiento, preentrenado sobre el subconjunto medium de DataComp-1B (128M de muestras, batch size 2048) y publicado en el repositorio `amitha/dinov3-vitb16-datacomp-1b-medium-subset-128M-bs2048`. La imagen se redimensiona para que el lado corto mida 224 píxeles (interpolacion bicubica), se recorta al centro a 224x224 y se normaliza con estadisticas de ImageNet. Se genera un unico crop sin pooling, incluyendo el token CLS: 197 tokens de imagen (1 CLS + 196 patches) que se insertan en el flujo de texto.

El modelo de lenguaje es el nativo `Olmo3ForCausalLM` de OLMo-3 (7B), con post-norm y RoPE con YaRN, y vocabulario ampliado a 100480; durante la generacion se enmascaran los 128 logits de marcador de imagen. El entrenamiento duro 4 epocas, y la raiz del repositorio corresponde al checkpoint final (`step14392`); tambien hay checkpoints intermedios en las subcarpetas `step7196` (2 epocas), `step13000` (~3,6 epocas) y `step14000` (~3,9 epocas), cargables con el argumento `subfolder`. El modelo se convirtio desde checkpoints nativos de Molmo con un convertidor verificado para reproducir la inferencia original bit a bit (ids de entrada y disposicion de tokens de imagen identicos; caracteristicas de vision y logits coincidentes salvo ruido de ordenacion en coma flotante; generaciones greedy identicas). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset empleado en las 4 epocas ni si se aplicaron RLHF o DPO.

## Capacidades
- Generacion de texto condicionada por imagen (image-text-to-text) con un prompt de texto y una imagen.
- Descripcion detallada de imagenes mediante el estilo `long_caption`.
- Transcripcion de texto presente en imagenes mediante el estilo `transcript`.
- Respuestas a preguntas visuales mediante los estilos `user_qa` y `synthetic_qa`; el processor expone un argumento opcional `style` que antepone `"{style}: "` para coincidir con el formato de entrenamiento.
- Inferencia determinista con decodificacion greedy (`do_sample=False`).
- Generacion autoregresiva nativa de OLMo-3 como modelo de lenguaje; el modelo no usa el modo thinking de OLMo-3 de forma documentada, y no se ha indicado soporte de etiquetas think.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, multi-step reasoning, vision de alta resolucion (mas alla de un unico crop 224x224), audio ni capacidades multilingues especificas.

## Casos de uso
- Descripcion automatica de imagenes en catalogos: el modelo genera descripciones largas con el estilo `long_caption` a partir de un crop 224x224, util para enriquecer metadatos de productos o contenidos.
- Accesibilidad: generar texto alternativo para imagenes de una aplicacion web o intranet, ejecutando la inferencia en local con `trust_remote_code=True`.
- Transcripcion de texto en imagenes: usando el estilo `transcript` se puede extraer el texto visible en fotos de carteles, tickets o capturas para pipelines de digitalizacion.
- Sistemas de pregunta-respuesta sobre imagenes en un dominio concreto: con el estilo `user_qa` o `synthetic_qa`, el modelo responde preguntas en castellano o en el idioma del prompt sobre la escena representada.
- Prototipado de investigacion multimodal: el pipeline reproducible (DINOv3 congelado + conector + OLMo-3) sirve para estudiar el efecto de sustituir el codificador visual o de reentrenar el conector sobre una base abierta.
- Evaluacion de pipelines de entrenamiento: los checkpoints intermedios (`step7196`, `step13000`, `step14000`) permiten analizar la dinamica de aprendizaje y la estabilidad de las generaciones a lo largo del entrenamiento.
- Integracion en herramientas de anotacion semiautomatica: el modelo puede preetiquetar captions o respuestas de QA antes de la revision humana, reduciendo el coste de construccion de datasets.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada; los metadatos del repo indican un recuento de parametros sin verificar de 1B, pero el modelo base de lenguaje es OLMo-3 7B y el repositorio ocupa 117,8 GB, por lo que no se puede estimar la VRAM a partir del campo de parametros. No se documentan opciones de cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; no se indican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, cargando con `trust_remote_code=True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional de red: el tokenizador y el processor se descargan del mismo repositorio, y los pesos de vision se cargan en tiempo de ejecucion desde `amitha/dinov3-vitb16-datacomp-1b-medium-subset-128M-bs2048`, por lo que ese repositorio debe permanecer accesible.

## Comparativa con modelos similares

| Modelo | Codificador visual | LLM base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amitha/molmo-dinov3-b16-1b-olmo3 | DINOv3 ViT-B/16 congelado (224x224, 197 tokens de imagen) | OLMo-3 7B | No disponible | Apache 2.0 | Hugging Face, 23 descargas, 0 likes |
| Molmo (original del que deriva la receta) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| allenai/OLMo-3-1025-7B | No aplica (solo texto) | OLMo-3 7B | No disponible | No disponible | Hugging Face |
| amitha/dinov3-vitb16-datacomp-1b-medium-subset-128M-bs2048 | DINOv3 ViT-B/16 | No aplica (solo vision) | No aplica | No disponible | Hugging Face |

En la informacion disponible no hay resultados de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Alucinacion: no se documenta ninguna evaluacion de alucinacion; como modelo generativo de texto condicionado por imagen, puede producir descripciones que no se correspondan con la imagen.
- Resolucion visual limitada: un unico crop de 224x224 sin pooling (197 tokens de imagen), lo que limita la lectura de texto pequeno, imagenes de alta resolucion o escenas con muchos detalles.
- Idiomas: no se indica en la model card que idiomas estan soportados; no se puede asumir cobertura multilingue.
- Contexto: no se documenta la longitud maxima de contexto del modelo de lenguaje.
- Licencia: Apache 2.0, con permiso para uso comercial segun el texto de la licencia; el codigo personalizado cargado con `trust_remote_code=True` debe revisarse antes de desplegar en produccion.
- Dependencia externa: los pesos de vision no estan en el repositorio principal y se cargan desde otro repositorio en tiempo de ejecucion; si ese repositorio se elimina o se hace privado, el modelo no se puede cargar.
- Proceso experimental: el modelo lo publica un usuario individual, tiene 0 likes y 23 descargas, y no aporta cifras de entrenamiento ni de evaluacion, por lo que no hay evidencia publicada de calidad en produccion.
- Tamano del repositorio: 117,8 GB, lo que implica requisitos de almacenamiento significativos y descargas largas.
- Estilos de prompt: el rendimiento depende de usar los prefijos de estilo con los que se entrenó (`long_caption`, `transcript`, `user_qa`, `synthetic_qa`); otros formatos no estan documentados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/amitha/molmo-dinov3-b16-1b-olmo3
- Codificador visual (DINOv3 ViT-B/16 entrenado sobre DataComp-1B medium subset): https://huggingface.co/amitha/dinov3-vitb16-datacomp-1b-medium-subset-128M-bs2048
- Modelo de lenguaje base OLMo-3 7B: https://huggingface.co/allenai/OLMo-3-1025-7B
- Imagen de ejemplo usada en el snippet de la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
