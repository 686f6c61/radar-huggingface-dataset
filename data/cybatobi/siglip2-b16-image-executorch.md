# CybaTobi/siglip2-b16-image-executorch

## Resumen

SigLIP 2 ViT-B/16 image encoder for ExecuTorch es una exportación del codificador de imágenes del modelo SigLIP 2 de Google (ViT-B/16), originalmente publicado en timm como `timm/ViT-B-16-SigLIP2`. El autor de esta conversión es CybaTobi, que lo ha empaquetado en formato ExecuTorch (`.pte`) para su ejecución en dispositivos móviles a través de la librería React Native ExecuTorch. El modelo resuelve la extracción de embeddings de imagen en el dispositivo, sin necesidad de servidor, y es relevante porque permite integrar búsqueda visual o clasificación zero-shot en aplicaciones móviles nativas.

La arquitectura subyacente es un Vision Transformer base con parches de 16x16 (ViT-B/16) y 768 dimensiones de embedding, entrenado por Google sobre el dataset WebLI dentro del marco SigLIP 2 (imagen-texto con pérdida sigmoidea). Esta exportación incluye únicamente la torre de imagen, con la normalización de entrada y la normalización L2 final integradas en el grafo, y cuantiza las capas lineales de los bloques transformer a int8 mediante el cuantizador XNNPACK de ExecuTorch.

El resultado es un fichero de 117 MB que produce embeddings de 768 dimensiones comparables por producto escalar con los embeddings de texto del mismo modelo SigLIP 2, lo que habilita casos de uso multimodales en el borde. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), torre de imagen de SigLIP 2 |
| Parametros totales | no disponible (repo de 0.1 GB; fichero .pte de 117 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | int8 dinámica por canal en capas `nn.Linear` (XNNPACK); cabeza de attention-pooling en float32 |
| Idiomas soportados | no disponible (modelo de imagen; el espacio texto asociado es multilingüe en SigLIP 2, pero esta exportación solo incluye la torre de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (backend XNNPACK); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `timm/ViT-B-16-SigLIP2`, el codificador de imagen de SigLIP 2 de Google, un Vision Transformer con parches de 16x16 y 768 dimensiones de embedding, entrenado sobre el dataset WebLI con la pérdida sigmoidea imagen-texto característica de la familia SigLIP. La información disponible no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de la referencia a WebLI.

Esta exportación concreta aplica varias modificaciones sobre el original: se elimina la torre de texto y se conserva solo la de imagen; se integran en el grafo la normalización de entrada de SigLIP (media 0.5, desviación 0.5) y la normalización L2 final; se cuantizan a int8 (dinámica, por canal, con el cuantizador XNNPACK) las capas `nn.Linear` de los bloques transformer, manteniendo en float32 la cabeza de attention-pooling; y se exporta con `executorch==1.4.1`, `torch 2.15` y `open_clip_torch 4.3`. Según el autor, sobre 64 fotos de prueba los embeddings presentan una similitud coseno media de 0.998 (mínimo 0.992) respecto al modelo PyTorch en float32.

## Capacidades

- Extracción de features de imagen: produce un vector float32 de 768 dimensiones, L2-normalizado, a partir de una imagen RGB de 224x224.
- Búsqueda y recuperación visual: los embeddings son comparables por producto escalar con los embeddings de texto de SigLIP 2 (OpenCLIP `ViT-B-16-SigLIP2`, variante `webli`), lo que permite búsqueda imagen-texto y clasificación zero-shot si se dispone del codificador de texto correspondiente.
- Inferencia en el dispositivo: empaquetado para React Native ExecuTorch mediante el hook `useImageEmbedder` con modelo personalizado.
- Preprocesado integrado: normalización de entrada y normalización L2 incluidas en el grafo, lo que simplifica la integración.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un codificador de imagen.
- No incluye capacidades de visión generativa ni detección/segmentación; solo representación vectorial global de la imagen.

## Casos de uso

- Búsqueda visual en aplicaciones móviles: indexar las fotos del dispositivo con embeddings de 768 dimensiones y permitir búsquedas por similitud o por texto (usando el codificador de texto SigLIP 2 en servidor o en el mismo dispositivo), todo sin enviar imágenes a la nube.
- Clasificación zero-shot en el borde: comparar el embedding de una imagen con embeddings de texto de etiquetas candidatas para categorizar fotos (por ejemplo, tipos de producto o escenas) sin entrenamiento adicional.
- Moderación de contenido en cliente: calcular embeddings de imágenes subidas por el usuario y compararlos contra un conjunto de referencia de contenido no permitido antes de enviarlas al servidor.
- Organización automática de galerías: agrupar fotos por similitud visual (clustering sobre embeddings) para crear álbumes o detección de duplicados en aplicaciones de galería.
- Recomendación visual en retail: extraer features de imágenes de producto capturadas con la cámara del móvil y buscar artículos similares en un catálogo vectorizado.
- Filtrado previo en pipelines de visión: usar el embedding como etapa de recuperación rápida (retrieval) antes de un modelo más pesado en servidor, reduciendo el tráfico y la latencia percibida.
- Accesibilidad: describir o etiquetar imágenes localmente combinando el embedding con un clasificador ligero entrenado sobre categorías predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (ImageNet, retrieval, etc.) en la información disponible. El único dato de rendimiento proporcionado es la fidelidad de la cuantización: similitud coseno media de 0.998 (mínimo 0.992) frente al modelo float32 de PyTorch sobre 64 fotos de prueba.

## Requisitos de hardware

- VRAM/RAM: el fichero `.pte` ocupa 117 MB; la inferencia en dispositivo requiere un presupuesto de memoria del orden de unos cientos de MB incluyendo activaciones y runtime de ExecuTorch.
- GPU recomendadas: no aplica para el caso de uso principal (móvil y edge). Para ejecución en escritorio con ExecuTorch, cualquier CPU moderna es suficiente; el backend XNNPACK está optimizado para CPU.
- Cabe en GPU consumer: sí, con enorme holgura, aunque el formato `.pte` está pensado para CPU/NPU móvil más que para CUDA.
- Opciones de despliegue: React Native ExecuTorch (hook `useImageEmbedder`), runtime ExecuTorch con backend XNNPACK. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje y usa formato `.pte`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| CybaTobi/siglip2-b16-image-executorch | no disponible (ViT-B/16) | 768 | ExecuTorch `.pte`, XNNPACK int8 | Apache 2.0 | Solo torre de imagen, cuantizado int8, para móvil |
| timm/ViT-B-16-SigLIP2 (original) | ViT-B/16 | 768 | PyTorch/safetensors | Apache 2.0 | Modelo completo imagen-texto en float32; no optimizado para edge |
| CLIP ViT-B/32 (OpenAI) | ViT-B/32 | 512 | PyTorch, ONNX | MIT | Referencia clásica imagen-texto; menor resolución de parche y dimensión |
| MobileCLIP (Apple) | variable (S0-S2) | variable | Core ML, PyTorch | no disponible en esta ficha | Diseñado para móvil, pero familia distinta y sin exportación ExecuTorch equivalente documentada aquí |

La comparativa se limita a características estructurales; no hay datos de benchmarks en la información disponible para comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Solo incluye la torre de imagen: no puede generar texto ni producir embeddings de texto por sí mismo; para búsqueda imagen-texto se necesita el codificador de texto SigLIP 2 correspondiente.
- Entrada fija de 224x224 RGB con valores 0..1 y `resizeMode: 'stretch'`; no soporta resolución variable ni otros formatos sin reexportación.
- La cuantización int8 introduce una pequeña degradación (similitud coseno mínima de 0.992 frente a float32), aceptable para retrieval pero no idéntica al modelo original.
- Riesgo de sesgo heredado del entrenamiento sobre WebLI: posibles sesgos demográficos y culturales en los embeddings, no evaluados en esta exportación.
- No hay información sobre evaluación de robustez, sesgos ni rendimiento en dominios específicos (médico, industrial, etc.).
- Licencia Apache 2.0 permite uso comercial, pero el autor aclara que la exportación no está afiliada ni respaldada por Google; conviene conservar el aviso de licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Fechas de creación y actualización del repositorio (2026) sugieren un artefacto reciente; verificar compatibilidad con la versión concreta de React Native ExecuTorch antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CybaTobi/siglip2-b16-image-executorch
- Modelo base en timm: https://huggingface.co/timm/ViT-B-16-SigLIP2
- React Native ExecuTorch: https://github.com/software-mansion/react-native-executorch
- ExecuTorch (Meta): https://github.com/pytorch/executorch
- OpenCLIP: https://github.com/mlfoundations/open_clip
- Paper de SigLIP 2: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
