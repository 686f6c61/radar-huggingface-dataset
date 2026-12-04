# Mariusescul/byzantine-icon-style-sdxl-lora

## Resumen

Byzantine Icon Style – SDXL LoRA es un adaptador LoRA de rango 16 para Stable Diffusion XL 1.0, desarrollado por el usuario Mariusescul, que orienta la generacion de imagenes hacia la estetica de la pintura de iconos bizantinos y ortodoxos: fondos de pan de oro, textura de temple al huevo y figuras planas estilizadas. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de difusion de aproximadamente 0,1 GB de tamano de repositorio que se carga sobre los pesos de `stabilityai/stable-diffusion-xl-base-1.0`.

El modelo resuelve un problema acotado: obtener de forma consistente un estilo artistico concreto sin necesidad de describirlo con prompts largos, mediante la palabra de activacion `bzicon`. Es relevante para ilustradores, disenadores y desarrolladores que construyan herramientas de generacion de imagenes con una direccion artistica especifica, pero su alcance es deliberadamente limitado: se entreno con solo 18 imagenes y el propio autor lo describe como un proyecto de portafolio personal.

La informacion disponible no incluye datos de benchmarks, evaluaciones cuantitativas ni resultados de idiomas soportados; la ficha refleja exclusivamente lo publicado en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre Stable Diffusion XL 1.0 (UNet transformer de difusion latente con doble text encoder CLIP) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base SDXL 1.0 tiene 3,5 mil millones de parametros en la UNet y 817 millones en el text encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; limite practico de 77 tokens por text encoder en SDXL, ampliable con trucos de prompt weighting) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; se usa en fp16 segun el ejemplo de la model card) |
| Idiomas soportados | no disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | openrail++ |
| Formato de pesos | safetensors (compatible con la libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre SDXL 1.0 con el VAE fp16-fix de `madebyollin/sdxl-vae-fp16-fix`. La arquitectura subyacente es un modelo de difusion latente con una UNet de tipo transformer y dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), a la que se anaden matrices de bajo rango (LoRA de rank 16) en las capas de atencion y proyeccion. El entrenamiento se realizo con el script `train_dreambooth_lora_sdxl.py` de diffusers.

Los detalles de entrenamiento publicados son concretos: 18 imagenes con captions individuales prefijados con "bzicon, byzantine orthodox icon painting, ...", 1500 pasos, tamano de lote 1, tasa de aprendizaje constante de 1e-4, precision fp16, semilla 42, resolucion de 1024 px con recorte central y una sola RTX 4090 durante aproximadamente una hora. Las imagenes de entrenamiento proceden de colecciones de dominio publico o acceso abierto de museos (The Met, Princeton University Art Museum, entre otros), con las fuentes y licencias detalladas en `sources.csv`; las imagenes no se redistribuyen en el repositorio. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de estilo.

## Capacidades

- Generacion de imagenes text-to-image con estetica de icono bizantino: fondos de pan de oro, textura de temple al huevo y figuras planas estilizadas.
- Transferencia de estilo consistente mediante la palabra de activacion `bzicon`, que evita tener que describir el estilo en cada prompt.
- Composicion de figuras completas (por ejemplo, santos de cuerpo entero) cuando se usan prompts detallados y un prompt negativo que evite recortes.
- Compatibilidad con el ecosistema diffusers: carga mediante `load_lora_weights` sobre el pipeline `StableDiffusionXLPipeline`.
- Combinacion potencial con otros LoRA y con el prompt negativo para controlar composicion y evitar artefactos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de generacion de imagenes.
- Capacidades multilingues: no documentadas; los ejemplos usan prompts en ingles.

## Casos de uso

- Ilustracion editorial y de patrimonio: generar imagenes de estilo iconografico para articulos, libros o materiales divulgativos sobre arte bizantino, usando `bzicon` junto con descripciones de la figura y el fondo dorado.
- Prototipado de direccion artistica: un estudio de diseno puede generar rapidamente variaciones de una composicion con estetica de icono para presentar al cliente antes de encargar una ilustracion final.
- Creacion de assets para videojuegos o narrativa visual: generar retratos y escenas de ambientacion bizantina u ortodoxa para prototipos, con la advertencia de que las manos y proporciones suelen presentar errores y requieren retoque.
- Generacion de material para merchandising y decoracion: laminas, postales o estampas con estetica de icono, siempre que se respete la licencia openrail++ y no se presenten como iconos religiosos reales.
- Educacion y museistica: ilustrar explicaciones sobre tecnica de temple al huevo, pan de oro o composicion iconografica en materiales didacticos, con prompts que describan la escena y el estilo.
- Experimentacion artistica y docencia: usar el LoRA como ejemplo practico de fine-tuning de SDXL con DreamBooth LoRA en cursos de generacion de imagenes, dado que el autor documenta el pipeline completo y los hiperparametros.
- Investigacion sobre sesgos en datasets pequenos: el modelo sirve como caso de estudio de como 18 imagenes producen un estilo reconocible pero con sesgos de tono de piel y composicion, util para analisis de equidad en modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros adaptadores de estilo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa muy poco (0,1 GB de repositorio), pero requiere cargar SDXL 1.0 completo. En fp16, SDXL necesita aproximadamente 8-10 GB de VRAM para generar a 1024 px; con optimizaciones (attention slicing, VAE tiling) puede reducirse.
- GPU recomendadas: RTX 4090 (la usada para el entrenamiento), A100, H100 o cualquier GPU con al menos 10-12 GB de VRAM para inferencia comoda en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). En tarjetas de 8 GB puede funcionar con cuantizacion o con `enable_model_cpu_offload`, a costa de latencia.
- Opciones de despliegue: diffusers (el ejemplo oficial), ComfyUI, Automatic1111 / Forge, InvokeAI y otros frontends que acepten LoRA de SDXL. Tambien es posible convertirlo a otros formatos, aunque la model card solo documenta el uso con diffusers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo indica que el entrenamiento requirio aproximadamente una hora en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano del adaptador | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Byzantine Icon Style – SDXL LoRA (este) | LoRA de estilo | SDXL 1.0 | 0,1 GB de repo | 1024 px | openrail++ | Hugging Face |
| SDXL 1.0 base | Modelo fundacional text-to-image | — | varios GB | 1024 px | openrail++ | Hugging Face, muy extendido |
| Adaptadores LoRA de estilo para SDXL (genericos) | LoRA de estilo | SDXL 1.0 | variable | 1024 px | variable | Hugging Face, Civitai |
| Flux.1 LoRA (familia) | LoRA de estilo | Flux.1 | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Dataset muy pequeno (18 imagenes): el estilo se transfiere bien, pero la diversidad de composiciones y sujetos es limitada.
- El recorte central durante el entrenamiento hace que el modelo favorezca composiciones cerradas; se recomienda usar prompts de figura completa y un prompt negativo como "cropped, cut off, close-up, out of frame".
- Errores anatomicos frecuentes (manos, proporciones), habituales en LoRA entrenados con pocos datos.
- Sesgo de tono de piel: los tonos pueden salir demasiado oscuros por el desequilibrio del dataset; el autor lo reconoce y lo incluye como objetivo de la v2.
- El texto y las inscripciones generadas no son legibles.
- No es un sustituto de la iconografia real: imita unicamente el estilo visual, no el significado religioso ni las convenciones canonicas.
- Licencia openrail++: permite uso comercial con condiciones; conviene revisar los terminos completos antes de desplegarlo en produccion.
- Sin datos publicados de benchmarks, evaluaciones de sesgo sistematicas ni soporte multilingue documentado.
- Riesgo de alucinacion visual: el modelo puede generar elementos inexistentes o incoherentes en escenas complejas, como cualquier modelo de difusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mariusescul/byzantine-icon-style-sdxl-lora
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE fp16-fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Script de entrenamiento: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/train_dreambooth_lora_sdxl.py
- Libreria diffusers: https://github.com/huggingface/diffusers
- The Met (coleccion de acceso abierto): https://www.metmuseum.org/art/collection
- Princeton University Art Museum: https://artmuseum.princeton.edu/
