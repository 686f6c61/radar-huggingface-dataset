# IteraCompute/InternVL3-1B-NVFP4

## Resumen
InternVL3-1B-NVFP4 es una cuantización de solo pesos en formato NVFP4 (W4A16, `compressed-tensors`) del modelo multimodal InternVL3-1B, publicado por IteraCompute. El modelo original es un VLM de 1B de OpenGVLab con licencia Apache-2.0, y esta versión mantiene sin tocar las capas sensibles en su precisión nativa mientras reduce el tamaño del peso.

El objetivo de la cuantización es desplegar un modelo visión-lenguaje muy ligero en equipos de borde y portátiles con una GPU de 2-4 GB. Según la model card, el artefacto pasa de 1,75 GiB a 1,27 GiB (-27,4%) manteniendo 1,08 GiB de módulos sensibles en BF16/FP32, y las 168 matrices lineales cuantizadas alcanzan un SQNR medio de 20,502 dB.

Es relevante porque permite ejecutar un VLM con arquitectura InternVL3 en hardware muy limitado, aunque el propio autor no declara evaluación de tareas y sólo aporta métricas de reconstrucción de pesos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternVL3 (`InternVLChatModel`): vision encoder InternViT + MLP connector + LLM 1B |
| Parámetros totales | no disponible (el recuento sin verificar no se debe usar para inferir tamaño) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 W4A16 (`compressed-tensors`), 168 matrices lineales; vision encoder, connector, embeddings, lm_head y normas en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1 shard, 1,4 GB de repo; 1,27 GiB medidos) |

## Arquitectura y entrenamiento
El modelo base es OpenGVLab/InternVL3-1B, un VLM conversacional de la familia InternVL3 con encoder visual InternViT, conector vision-lenguaje `mlp1` y un LLM compacto de 1B. Esta publicación no reentrena el modelo: aplica una cuantización de solo pesos NVFP4 (W4A16) con `compressed-tensors` sobre 168 matrices lineales, preservando en BF16/FP32 el encoder de visión, el conector, los embeddings, `lm_head` y las normas.

La verificación declarada es offline por tensor: SQNR de reconstrucción de pesos de 20,502 dB de media (mínimo 20,39 dB, equivalente a RMSE del 9,44%), comprobaciones de integridad estructural, cero NaN/Inf y sumas SHA256 sobre la revisión fijada `4415a3b810e636d11dfa86b0e9ba40bb00535aa8` del upstream. No se aportan datos de tokens de entrenamiento, RLHF/DPO ni innovaciones adicionales.

## Capacidades
- Conversación multimodal imagen-texto y generación de texto a partir de imágenes (pipeline `image-text-to-text`).
- Comprensión visual básica: descripción de imágenes y respuesta a preguntas sobre escenas.
- Extracción de características (`feature-extraction` según los tags del repo).
- Soporte de instrucciones conversacionales multi-turno en inglés y chino.
- Formato compatible con `transformers` (`custom_code`) y con `compressed-tensors`/vLLM según los tags.
- No se documentan: tool calling, function calling, agentes, visión de vídeo/audio, modo thinking ni capacidades de razonamiento multietapa.

## Casos de uso
- Clasificación y etiquetado de imágenes en el borde: desplegar el VLM en un portátil con GPU de 2-4 GB para describir o clasificar lotes de imágenes localmente sin subir datos a la nube.
- Accesibilidad y descripción de escenas: integrar el modelo en una aplicación de escritorio para generar descripciones legibles de capturas o imágenes cámara en tiempo real.
- Asistencia a operarios en dispositivos limitados: conectar una cámara a un equipo industrial con GPU de gama baja para responder preguntas sobre una pieza o etiqueta.
- Preprocesado visual en pipelines CI/MLOps: usar el modelo para enriquecer metadatos de conjuntos de imágenes con descripciones automáticas antes de entrenar otros modelos.
- Prototipado de asistentes visuales locales: su tamaño reducido permite iterar rápido en demos de escritorio (por ejemplo, integración con herramientas locales tipo IteraBot) sin acceso a la nube.
- Búsqueda semántica de imágenes: aprovechar la extracción de características para indexar imágenes en un espacio común y recuperar candidatas por texto.
- Filtrado de contenido en el borde: revisar capturas o miniaturas en un dispositivo embebido por palabras clave y descripción visual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas en la información disponible. El model-index no incluye resultados y la model card declara únicamente métricas de reconstrucción de pesos: SQNR medio de 20,502 dB (mínimo 20,39 dB, RMSE equivalente del 9,44%), integridad estructural y ausencia de NaN/Inf.

## Requisitos de hardware
- VRAM estimada: el autor indica GPU de borde o portátil con 2-4 GB como objetivo mínimo; el peso cuantizado ocupa 1,27 GiB (1,36 GB) y los módulos sensibles en BF16/FP32 suman 1,08 GiB.
- GPU recomendadas: GPU de borde o portátil con 2-4 GB; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Consumer GPU: incluida en el objetivo declarado de 2-4 GB; no se concretan modelos.
- Despliegue: `transformers` con `compressed-tensors`; los tags mencionan compatibilidad con vLLM. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3-1B-NVFP4 (IteraCompute) | no disponible | no disponible | NVFP4 W4A16 | Apache-2.0 | Hugging Face, 1,4 GB |
| OpenGVLab/InternVL3-1B (upstream) | no disponible | no disponible | BF16 nativo (1,75 GiB) | Apache-2.0 | Hugging Face |
| InternVL3-1B-MXFP4 (IteraCompute) | no disponible | no disponible | MXFP4 | Apache-2.0 | Hugging Face (enlace en la model card) |

Comparativa funcional: el modelo upstream consume 1,75 GiB frente a 1,27 GiB de esta variante (-27,4%), y la variante MXFP4 cubre una alternativa de formato OCP para el mismo modelo base. No se disponen datos de rendimiento de tarea para comparar.

## Limitaciones y advertencias
- La evaluación no cubre precisión en tareas: el autor recomienda ejecutar evaluación downstream en el hardware objetivo antes de producción.
- La cuantización introduce error de reconstrucción (RMSE del 9,44%), que puede degradar tareas visuales finas en comparación con el BF16 upstream.
- Sin resultados de benchmarks publicados; no hay evidencia cuantitativa de calidad en MMLU, OCR o razonamiento visual.
- Idiomas limitados a inglés y chino; no se garantiza rendimiento en castellano.
- La ventana de contexto no está documentada; no debe asumirse soporte de contexto largo.
- Licencia Apache-2.0 heredada del upstream: requisitos habituales de atribución y avisos; no se documentan restricciones comerciales adicionales.
- El formato NVFP4 requiere soporte de `compressed-tensors`/vLLM; no todos los motores de inferencia lo admiten.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta y la fecha de creación/actualización es la misma; conviene verificar la integridad con SHA256SUMS antes de usar en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/InternVL3-1B-NVFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Variante MXFP4: https://huggingface.co/IteraCompute/InternVL3-1B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma API de IteraCompute: https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
- Pricing: https://iteracompute.com/pricing/
- IteraBot: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
