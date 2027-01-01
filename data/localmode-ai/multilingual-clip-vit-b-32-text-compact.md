# LocalMode-AI/multilingual-clip-vit-b-32-text-compact

## Resumen

`LocalMode-AI/multilingual-clip-vit-b-32-text-compact` es un codificador de texto multilingüe de 62,8 millones de parámetros publicado por LocalMode-AI, derivado por cuantización y compactación de `GrayPikachu/multilingual-clip-distill`. Su propósito es generar vectores de texto de 512 dimensiones compatibles con el índice de imágenes ya creado con CLIP ViT-B/32, permitiendo búsqueda de fotos por consultas escritas en 12 idiomas sin reindexar la colección de imágenes.

La relevancia del modelo reside en su tamaño: el archivo de texto en 8 bits ocupa aproximadamente 50 MB (frente a los 135 MB del modelo base con su tokenizador), lo que lo hace apto para ejecutarse íntegramente en el navegador mediante Transformers.js sobre WebAssembly o WebGPU, mediante la librería LocalMode, o en Python con Sentence Transformers sobre pesos de precisión completa. El modelo conserva una calidad media de Recall@10 de 72,7 frente a los 73,3 del modelo multilingüe original, con una pérdida media de 0,6 puntos porcentuales.

Su único ámbito de aplicación es la parte textual: las imágenes deben codificarse con el modelo visual de CLIP ViT-B/32 (`Xenova/clip-vit-base-patch32` o `sentence-transformers/clip-ViT-B-32`). No incorpora capacidad de generación de texto ni de clasificación; la tarea declarada en el Hub es `feature-extraction`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12) con proyección CLIP a 512 dimensiones |
| Parametros totales | 62.788.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 64 tokens por texto |
| Tipos de cuantizacion | pesos en precisión completa (252 MB) y archivo de 8 bits para navegador (aprox. 50 MB con tokenizador); ONNX y safetensors |
| Idiomas soportados | inglés, español, francés, alemán, portugués, italiano, ruso, árabe, hindi, chino, japonés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un codificador de texto de arquitectura Transformer con 12 capas y dimensión oculta de 384, basado en `minilm-l12-multi-eu`, la arquitectura del modelo base `GrayPikachu/multilingual-clip-distill`. Produce un vector de 512 dimensiones mediante una cabeza de proyección compatible con CLIP ViT-B/32, lo que garantiza que los embeddings de texto sean comparables por similitud coseno con los embeddings de imagen generados por cualquier implementación de CLIP ViT-B/32. El tokenizador acepta texto plano sin prefijos ni plantillas de prompt, hasta un máximo de 64 tokens con truncado.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o supervisión contrastiva) no están disponibles en la información proporcionada. Tampoco se documentan innovaciones técnicas en el proceso de destilación del modelo base. La documentación indica únicamente que se trata de una versión compacta del modelo multilingüe original, que conserva la compatibilidad de vectores con CLIP ViT-B/32 y que su archivo de 8 bits mantiene un rendimiento medio de 72,7 en Recall@10 frente a 73,3 del original. La ficha del Hub señala la relación `base_model_relation: quantized`.

## Capacidades

- Generación de embeddings de texto para recuperación texto-a-imagen (text-to-image retrieval) mediante similitud coseno con vectores de imagen CLIP ViT-B/32.
- Búsqueda semántica multilingüe en 12 idiomas con consultas en lenguaje natural sin prefijos.
- Compatibilidad directa con índices de fotografías ya construidos con CLIP ViT-B/32, sin necesidad de reindexar.
- Ejecución en navegador con Transformers.js sobre WebAssembly y WebGPU, y en servidores con Sentence Transformers.
- Inferencia por lotes mediante tokenización con padding y truncado.
- Compatible con la API de Text Embeddings Inference y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de cuantización a 8 bits para reducir el huella de memoria a unos 50 MB.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni uso como agente.

## Casos de uso

- Buscador de fotos locales en el navegador: la aplicación indexa las imágenes del usuario con CLIP ViT-B/32 y este modelo vectoriza las consultas en 12 idiomas; al ocupar unos 50 MB en 8 bits y ejecutarse sobre WebAssembly, todo el flujo queda en el dispositivo sin llamadas a servidor.
- Galería fotográfica personal multilingüe: el usuario busca "ein weißer Welpe", "cachorro blanco" o "白い子犬" sobre la misma colección de fotos, porque los vectores de este modelo son compatibles con los del modelo visual original.
- PWA de búsqueda de imágenes sin backend: con Transformers.js y `device: 'webgpu'` o WebAssembly, la aplicación puede ofrecer búsqueda semántica offline y funcional en dispositivos sin GPU dedicada.
- Migración de índices existentes en producción: equipos que ya indexaron su catálogo con CLIP ViT-B/32 pueden adoptar este modelo de texto sin reprocesar millones de imágenes, lo que reduce costes de migración y tiempos de paso a producción.
- Búsqueda en catálogos de comercio electrónico con usuarios de idiomas minoritarios dentro del conjunto soportado (hindi, árabe, coreano): la degradación frente al modelo original es de 0,6 puntos de media, por lo que el ahorro de 85 MB de descarga no compromete la calidad de recuperación.
- Prototipado rápido con LocalMode: usando `@localmode/core` y `@localmode/transformers` con `quantized: true`, se puede montar una demostración de búsqueda multimodal en JavaScript sin infraestructura de servidor.

## Benchmarks y rendimiento

Recall@10 (escala 0 a 100, mayor es mejor) sobre 2.600 fotografías de Crossmodal-3600, con una leyenda por foto e idioma. Este modelo se ejecutó en 8 bits sobre WebAssembly en Chromium; los otros dos, en precisión completa.

| Idioma | Este modelo | Modelo multilingüe original | CLIP ViT-B/32 en inglés |
|---|---|---|---|
| Inglés | 73.6 | 73.8 | **77.1** |
| Español | 70.3 | 70.5 | 46.4 |
| Francés | 76.0 | 77.4 | 50.8 |
| Alemán | 81.7 | 81.7 | 32.8 |
| Portugués | 68.3 | 68.7 | 34.2 |
| Italiano | 78.5 | 79.3 | 28.5 |
| Ruso | 79.7 | 80.4 | 2.0 |
| Árabe | 67.4 | 68.0 | 0.7 |
| Hindi | 55.7 | 56.5 | 0.5 |
| Chino | 76.5 | 77.0 | 2.5 |
| Japonés | 78.7 | 79.5 | 9.7 |
| Coreano | 65.8 | 66.7 | 0.4 |
| **Media** | **72.7** | **73.3** | 23.8 |

Datos complementarios comunicados por el autor:

- La pérdida media frente al modelo original es de 0,6 puntos (intervalo del 95 %: 0,4 a 0,8), con un máximo de 1,4 puntos en francés.
- Sobre WebGPU en Chromium la media es también de 72,7, con una pérdida máxima de 1,2 puntos en francés.
- El archivo de 8 bits del modelo original promedia 71,6; `clip-ViT-B-32-multilingual-v1` en precisión completa, 62,8.
- Con vectores de imagen generados por el modelo visual en 8 bits, este modelo promedia 71,4; el original, 71,9; CLIP en inglés, 76,2 en inglés.
- El archivo de 8 bits del modelo de texto CLIP en inglés obtuvo solo 69,0 en inglés en navegadores.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 50 MB en formato de 8 bits con tokenizador; alrededor de 252 MB con pesos de precisión completa; aproximadamente 0,2-0,5 GB con el runtime de ONNX y los tensores intermedios.
- GPU recomendadas: el modelo no requiere GPU de centro de datos; cualquier GPU integrada o discreta sirve. Funciona en CPU mediante WebAssembly, en GPU de navegador mediante WebGPU y en GPU de servidor (A100, H100, RTX 3080, RTX 4090) sin aprovechar de forma significativa sus recursos, dado el tamaño reducido.
- Cabe en cualquier GPU de consumo: incluso en GPUs integradas y en móviles con WebAssembly.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), LocalMode (`@localmode/core` y `@localmode/transformers`), Sentence Transformers en Python, Text Embeddings Inference y endpoints compatibles de Hugging Face.
- Latencia y throughput: no se han publicado mediciones de latencia ni de tokens por segundo. La documentación indica que, para una búsqueda cada vez, WebAssembly resultó más rápido que WebGPU, y requiere `device: 'webgpu'` como segundo argumento de `from_pretrained` para usar WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de texto | Calidad (media Recall@10, 12 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LocalMode-AI/multilingual-clip-vit-b-32-text-compact` | 62.788.224 | 64 tokens | 72,7 (8 bits, WASM) | MIT | Hub (Transformers.js, ONNX, safetensors) |
| `GrayPikachu/multilingual-clip-distill` | no disponible (base MiniLM-L12 multilingüe) | no disponible | 73,3 | no disponible en la información | Hub; archivo de 8 bits de 135 MB con tokenizador |
| `Xenova/clip-vit-base-patch32` (lado texto) | no disponible | no disponible | 77,1 en inglés; 23,8 de media en 12 idiomas | no disponible en la información | Hub (Transformers.js) |
| `sentence-transformers/clip-ViT-B-32-multilingual-v1` | no disponible | no disponible | 62,8 (precisión completa) | no disponible en la información | Hub (Sentence Transformers) |

## Limitaciones y advertencias

- Es únicamente el codificador de texto: las imágenes deben vectorizarse con CLIP ViT-B/32; no sirve como modelo visual ni como generador.
- En inglés, el CLIP original obtiene 77,1 frente a 73,6 de este modelo, por lo que para consultas exclusivamente en inglés resulta preferible el modelo original.
- Si el idioma objetivo no está entre los 12 soportados, es necesario el modelo multilingüe original.
- El contexto máximo es de 64 tokens: las consultas largas se truncan, lo que puede degradar la recuperación.
- La cuantización a 8 bits introduce pérdidas de precisión (hasta 1,4 puntos en francés), aunque la media se mantiene en 72,7.
- Los repositorios cuantizados del modelo de texto CLIP en inglés pierden precisión en navegadores (69,0 en inglés), por lo que las comparativas deben hacerse en condiciones equivalentes.
- Riesgo de sesgo inherente a los datos de entrenamiento multilingües del modelo base; no se documenta un análisis de sesgos en la información proporcionada.
- No se documentan medidas de alucinación ni de robustez frente a consultas adversarias.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales de los datos de entrenamiento subyacentes.
- El archivo de 8 bits es obligatorio en LocalMode (`quantized: true`), ya que no existe versión completa para navegador.
- En Python con Sentence Transformers se emite un aviso por pesos `pooler` ausentes; el modelo no los utiliza.
- No se han publicado mediciones de latencia ni throughput que permitan estimar rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LocalMode-AI/multilingual-clip-vit-b-32-text-compact
- Modelo base multilingüe: https://huggingface.co/GrayPikachu/multilingual-clip-distill
- Modelo visual CLIP ViT-B/32 en Transformers.js: https://huggingface.co/Xenova/clip-vit-base-patch32
- Modelo multilingüe de Sentence Transformers: https://huggingface.co/sentence-transformers/clip-ViT-B-32-multilingual-v1
- Modelo CLIP ViT-B/32 de Sentence Transformers: https://huggingface.co/sentence-transformers/clip-ViT-B-32
- Dataset Crossmodal-3600: https://google.github.io/crossmodal-3600/
- Plataforma LocalMode: https://localmode.dev
- Paper CLIP (arXiv:2205.12522): https://arxiv.org/abs/2205.12522
- Paper MiniLM (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
