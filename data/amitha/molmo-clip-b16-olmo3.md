# amitha/molmo-clip-b16-olmo3

## Resumen

`amitha/molmo-clip-b16-olmo3` es un modelo vision-lenguaje de tipo Molmo que combina un codificador visual CLIP ViT-B/16 congelado (preentrenado en DataComp-medium), un conector multimodal entrenable y el modelo de lenguaje OLMo-3 de 7B parámetros de AllenAI. Lo publica el usuario `amitha` en Hugging Face bajo licencia Apache 2.0 y está pensado para tareas de imagen-a-texto conversacionales (descripción de imágenes, transcripción de texto en imagen y respuesta a preguntas visuales).

El modelo sigue la receta de entrenamiento de Molmo: la torre de visión permanece congelada y solo se entrenan el proyector SwiGLU de imagen y el LLM. El repositorio incluye únicamente los pesos del conector y del LLM (7.364.808.704 parámetros totales según los metadatos del Hub); los pesos de visión se cargan en tiempo de ejecución desde `amitha/clip-vit-b16-datacomp-medium`, por lo que ese repositorio debe seguir siendo accesible. El checkpoint raíz corresponde al paso final tras 4 épocas de entrenamiento (`step14392`), con tres checkpoints intermedios disponibles en subcarpetas.

Es relevante ahora porque demuestra un flujo completo de conversión desde checkpoints nativos de Molmo a formato Hugging Face con reproducción bit a bit de la inferencia original, y ofrece una alternativa abierta y de licencia permisiva para experimentación con modelos vision-lenguaje de escala 7B sobre una base OLMo-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo Molmo: codificador visual CLIP ViT-B/16 congelado + conector multimodal (SwiGLU + proyector CLS) + LLM OLMo-3 (`Olmo3ForCausalLM`, post-norm, YaRN RoPE) |
| Parametros totales | 7.364.808.704 (metadatos del Hub; no incluye la torre de visión, que se referencia externamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (la model card usa `dtype=torch.float32` en el ejemplo de carga) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Molmo con un codificador visual CLIP ViT-B/16 congelado durante el entrenamiento. La imagen se procesa como un único recorte de 224×224 (redimensionado con lado corto 224, recorte central 224 y normalización con estadísticas de OpenAI CLIP) sin pooling y con el token CLS incluido, lo que produce 197 tokens de imagen (1 CLS + 196 parches) que se insertan en el flujo de texto. El conector multimodal consta de un proyector de imagen SwiGLU y un proyector CLS. El LLM es el `Olmo3ForCausalLM` nativo de AllenAI, con vocabulario ampliado a 100480 entradas; los 128 logits de marcador de imagen se enmascaran durante la generación.

El entrenamiento duró 4 épocas (paso final 14392), solo sobre el conector y el LLM. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Se exponen varios estilos de prompt usados durante el entrenamiento (`long_caption`, `transcript`, `user_qa`, `synthetic_qa`) que el procesador puede prefijar automáticamente. La conversión desde los checkpoints nativos de Molmo al formato Hugging Face se verificó reproduciendo la inferencia original bit a bit (mismos input ids y disposición de tokens de imagen, features de visión y logits coincidentes salvo ruido de ordenación en coma flotante, generaciones greedy idénticas).

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) de forma conversacional.
- Descripcion de imagenes en estilo caption largo (`long_caption`).
- Transcripcion de texto contenido en imagenes (`transcript`).
- Respuesta a preguntas sobre la imagen en estilo usuario (`user_qa`) y estilo QA sintetico (`synthetic_qa`).
- Procesamiento de una imagen por prompt en un unico recorte de 224×224 que produce 197 tokens visuales.
- Soporte de generacion greedy determinista (ejemplo con `do_sample=False`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de thinking mode, vision multi-crop, video o audio: no disponible en la informacion proporcionada (solo imagen unica).

## Casos de uso

- Descripcion automatica de imagenes para catalogos: el modelo genera captions largos con el estilo `long_caption`, util para indexar productos o activos visuales en bases de datos.
- Extraccion de texto en imagenes (OCR ligero): con el estilo `transcript` puede transcribir carteles, capturas o documentos escaneados simples, aunque la resolucion viene limitada por el recorte unico de 224×224.
- Asistente visual para preguntas y respuestas: integrado con el estilo `user_qa`, permite construir un chat que responde preguntas concretas sobre una imagen aportada por el usuario.
- Generacion de datos sinteticos de vision-lenguaje: usando el estilo `synthetic_qa`, sirve para producir pares pregunta-respuesta sobre imagenes como paso previo a otros entrenamientos.
- Prototipado e investigacion: al ser un modelo Molmo con pesos abiertos y licencia Apache 2.0 y con checkpoints intermedios accesibles, es adecuado para estudiar el efecto de distintos pasos de entrenamiento sobre las capacidades emergentes.
- Integracion en pipelines de accesibilidad: descripcion de imagenes publicadas en webs o redes para generar texto alternativo automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 7.364.808.704 parametros totales, la carga en `float32` (como en el ejemplo de la model card) ronda los 29,5 GB solo en pesos, sin contar activaciones ni la torre de vision. En `bfloat16`/`float16` bajaría a unos 14,7 GB, pero la model card no confirma soporte de estos tipos de dato.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamaño, una A100 40GB o H100 permitiría la carga en `float32` sin problemas.
- ¿Cabe en consumer GPU? En `float32` no cabe en tarjetas de 24 GB (RTX 3090/4090); sería necesario usar precisiones menores, no documentadas.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True`; no hay referencias a vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amitha/molmo-clip-b16-olmo3` | 7.364.808.704 (sin vision) | no disponible | no publicado | Apache 2.0 | Hugging Face (24 descargas) |
| Molmo nativo (AllenAI) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `allenai/OLMo-3-1025-7B` (base LLM) | ~7B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone en la informacion proporcionada de otras alternativas comparables con datos verificados de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La torre de visión no se almacena en el repositorio: es obligatorio que `amitha/clip-vit-b16-datacomp-medium` siga público para poder cargar el modelo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- La imagen se procesa como un único recorte de 224×224 sin pooling ni multi-crop, lo que limita la resolucion efectiva y probablemente empeora el rendimiento en texto pequeno o imagenes complejas frente a modelos con segmentacion.
- La model card no documenta composicion del dataset de entrenamiento, tokens, sesgos, ni evaluaciones de alucinacion; no hay evidencia publicada de calidad frente a benchmarks.
- No consta soporte multilingue; los idiomas no estan especificados.
- El vocabulario esta ampliado a 100480 entradas y los 128 logits de marcador de imagen se enmascaran en generacion; un uso incorrecto del procesador o del tokenizer podria producir deriva de logits.
- Licencia Apache 2.0 permite uso comercial, pero al combinar componentes de terceros conviene revisar las licencias de `amitha/clip-vit-b16-datacomp-medium` y de `allenai/OLMo-3-1025-7B` por separado.
- Modelo con muy pocas descargas y sin likes (24 descargas, 0 likes en el momento de la consulta), sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/amitha/molmo-clip-b16-olmo3
- Repositorio del codificador visual: https://huggingface.co/amitha/clip-vit-b16-datacomp-medium
- Modelo base LLM: https://huggingface.co/allenai/OLMo-3-1025-7B
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
