# amitha/molmo-dinov3-b16-olmo3

## Resumen
`amitha/molmo-dinov3-b16-olmo3` es un modelo vision-lenguaje (VLM) de arquitectura tipo Molmo que combina un codificador visual DINOv3 ViT-B/16 congelado, preentrenado sobre DataComp-medium (128M de imagenes, batch size 2048), con un conector multimodal entrenado y el modelo de lenguaje OLMo-3-7B (`Olmo3ForCausalLM`). Lo publica el usuario `amitha` en Hugging Face como adaptacion del recetario Molmo de AI2, orientada a tareas de image-text-to-text conversacionales.

El modelo resuelve el problema de dotar de capacidad visual a un LLM de 7B parametros mediante un conector ligero que proyecta tokens de imagen al espacio del lenguaje, manteniendo congelado el tower visual para reducir el coste de entrenamiento. Es relevante como ejemplo reproducible de integracion DINOv3 + OLMo-3 dentro del ecosistema `transformers` y como base experimental para investigacion en VLMs open source con licencia Apache-2.0.

El repositorio ocupa 117.8 GB e incluye el checkpoint final (`step14392`, tras 4 epocas) en la raiz y tres checkpoints intermedios en subcarpetas (`step7196`, `step13000`, `step14000`). Los pesos del codificador visual no se almacenan en este repo: se cargan en tiempo de ejecucion desde `amitha/dinov3-vitb16-datacomp-medium-128M-bs2048`, por lo que ese repositorio debe permanecer accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Molmo: DINOv3 ViT-B/16 congelado + conector SwiGLU con proyector CLS + OLMo-3-7B (`Olmo3ForCausalLM`, post-norm, YaRN RoPE) |
| Parametros totales | No disponible de forma verificada (el recuento del repo figura como sin verificar; el LLM base es OLMo-3-7B y el ViT-B/16 suma del orden de ~86M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ejemplos de la model card usan `torch.float32`; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargados con `transformers` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El pipeline visual procesa cada imagen con un unico recorte de 224x224 (redimensionado bicubico por el lado corto, center-crop a 224 y normalizacion con estadisticas ImageNet). El codificador DINOv3 ViT-B/16 emite 197 tokens de imagen (1 token CLS + 196 patches) sin pooling, que se insertan en el flujo de texto a traves de un conector formado por un proyector de imagen SwiGLU y un proyector CLS. Durante el entrenamiento el vision encoder permanecio congelado y solo se actualizaron el conector y el modelo de lenguaje, siguiendo la receta Molmo.

El decodificador es el `Olmo3ForCausalLM` nativo de OLMo-3, con vocabulario extendido a 100480 entradas; las 128 posiciones de logits correspondientes a placeholders de imagen se enmascaran durante la generacion. El entrenamiento duro 4 epocas (checkpoint final `step14392`), con checkpoints intermedios en `step7196` (2 epocas), `step13000` (~3.6 epocas) y `step14000` (~3.9 epocas). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset multimodal, ni si se aplico RLHF, DPO u otro ajuste por preferencias. La conversion desde los checkpoints nativos de Molmo al formato de Hugging Face se verifico para reproducir la inferencia original bit a bit (mismos input ids, layout de tokens de imagen y generaciones greedy identicas).

## Capacidades
- Generacion de texto condicionada por imagen (image-to-text) y respuesta conversacional multi-turno basica.
- Descripcion detallada de imagenes mediante el estilo `long_caption`, expuesto a traves del argumento `style` del processor.
- Transcripcion de contenido visual mediante el estilo `transcript`.
- Respuesta a preguntas sobre imagenes con los estilos `user_qa` y `synthetic_qa`.
- Procesamiento de una unica imagen por prompt (un crop de 224x224, sin resolucion dinamica ni multi-crop).
- Generacion con decodificacion greedy o muestreo estandar a traves de `model.generate`.
- Capacidad multilingue: no disponible en la informacion proporcionada (los idiomas del modelo figuran como "no disponibles").
- Tool calling / function calling: no disponible.
- Modo "thinking" / razonamiento explicito: no disponible (la model card no describe etiquetas think ni modo razonador).
- Vision mas alla de un crop fijo, audio o video: no disponible.

## Casos de uso
- Descripcion automatica de imagenes en catalogos: el modelo puede generar captions largos con `style="long_caption"` a partir de un recorte 224x224, util para enriquecer metadatos de productos en bases de datos internas.
- Preguntas y respuestas sobre imagenes en aplicaciones de soporte: usando `style="user_qa"`, se puede construir un asistente que responda preguntas concretas sobre una imagen enviada por el usuario (por ejemplo, incidencias con fotos de producto danado).
- Transcripcion de texto en imagenes: con `style="transcript"` sirve para extraer texto visible en recortes de fotos, capturas o etiquetas en pipelines documentales sencillos.
- Prototipado academico de VLMs: al combinar DINOv3 ViT-B/16 con OLMo-3-7B y ofrecer checkpoints intermedios, es util como banco de pruebas para estudiar el efecto de la congelacion del encoder o del conector.
- Generacion de datos sinteticos de QA visual: con `style="synthetic_qa"` se pueden producir pares pregunta-respuesta a partir de imagenes de un corpus propio para aumentar datasets de entrenamiento.
- Investigacion en adaptacion de encoders visuales: la separacion limpia entre encoder congelado, conector y LLM permite experimentos de ablation sustituyendo el tower visual sin reentrenar el LLM completo.
- Evaluacion comparativa de checkpoints: los subfolders `step7196`, `step13000` y `step14000` permiten medir el impacto de la duracion del entrenamiento en calidad de captions y QA sobre el mismo conjunto de imagenes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma verificada; el ejemplo de la model card carga el modelo en `torch.float32`, lo que situa los pesos del LLM de 7B en torno a 28 GB solo para el decodificador, mas el overhead del conector y del ViT-B/16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el orden de magnitud de los pesos en fp32, encajan A100 40/80 GB o H100, y en consumer GPUs seria necesario cuantizar (no se documentan variantes cuantizadas).
- Encaje en consumer GPU: no confirmado; en fp32 no cabe en GPUs de 24 GB como la RTX 4090, y no se ofrecen checkpoints en fp16/bf16 ni GGUF en el repositorio.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, requiriendo `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio ocupa 117.8 GB, por lo que conviene descargar solo el checkpoint necesario (raiz o un subfolder concreto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amitha/molmo-dinov3-b16-olmo3` | LLM base OLMo-3-7B + ViT-B/16 (total no verificado) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, 23 descargas |
| `allenai/OLMo-3-1025-7B` | 7B | no disponible en esta ficha | no disponible | Apache-2.0 (segun repositorio base) | Hugging Face (modelo base) |
| `amitha/dinov3-vitb16-datacomp-medium-128M-bs2048` | ViT-B/16 (~86M) | no aplica (encoder visual) | no disponible | no disponible en esta ficha | Hugging Face (dependencia obligatoria) |
| Molmo original de AI2 | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas VLM de la misma categoria.

## Limitaciones y advertencias
- Rendimiento no verificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible; no conviene asumir calidad de produccion.
- Dependencia externa: el codificador visual se carga en tiempo de ejecucion desde `amitha/dinov3-vitb16-datacomp-medium-128M-bs2048`; si ese repositorio desaparece o se restringe, el modelo no cargara.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Resolucion visual fija: un unico recorte de 224x224 sin pooling ni multi-crop, lo que limita la lectura de texto pequeno, detalles finos y escenas complejas.
- Contexto e idiomas no documentados: no se especifica la longitud maxima de contexto ni los idiomas de entrenamiento, lo que impide garantizar comportamiento en castellano u otras lenguas.
- Entrenamiento escaso en escala: 4 epocas sobre un recetario Molmo, sin detalle de dataset ni de ajustes por preferencias (RLHF/DPO), lo que aumenta el riesgo de alucinacion y de respuestas poco alineadas.
- Repositorio muy pesado (117.8 GB) con multiples checkpoints, lo que complica el despliegue y el almacenamiento.
- Licencia Apache-2.0 permite uso comercial, pero no exime de revisar las condiciones de los repositorios base (`allenai/OLMo-3-1025-7B` y el DINOv3 de `amitha`) antes de produccion.
- Uso profesional: la combinacion de ausencia de benchmarks, resolucion visual limitada y dependencia de codigo remoto desaconseja su uso en produccion sin una evaluacion interna previa.

## Enlaces
- Repositorio principal: https://huggingface.co/amitha/molmo-dinov3-b16-olmo3
- Codificador visual (dependencia): https://huggingface.co/amitha/dinov3-vitb16-datacomp-medium-128M-bs2048
- Modelo de lenguaje base: https://huggingface.co/allenai/OLMo-3-1025-7B
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
