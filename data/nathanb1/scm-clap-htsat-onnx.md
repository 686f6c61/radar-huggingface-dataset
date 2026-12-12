# nathanb1/scm-clap-htsat-onnx

## Resumen

scm-clap-htsat-onnx es una exportación a formato ONNX del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION, concretamente de la variante `laion/clap-htsat-unfused` en su revisión `8fa0f1c6`. El modelo original, desarrollado por LAION y presentado en el artículo arXiv:2211.06687 de Wu et al. (2022), implementa un espacio de embeddings conjunto audio-texto mediante aprendizaje contrastivo, de forma análoga a lo que CLIP hace para imagen y texto.

Esta exportación concreta, publicada por el usuario nathanb1 bajo la librería `scm`, contiene únicamente la torre de audio más la proyección lineal, con una entrada `input_features` de forma `[batch, 1, 1001, 64]` y una salida `audio_embeds` de forma `[batch, 512]` (la proyección previa a la normalización L2). No incluye la torre de texto, por lo que su uso se limita a la generación de embeddings de audio.

El interés de esta ficha radica en que facilita el despliegue de CLAP en entornos de inferencia sin dependencia de PyTorch, gracias al formato ONNX, con un tamaño de repositorio de 0,1 GB y licencia Apache-2.0. Es relevante para pipelines de búsqueda audio-texto, clasificación zero-shot de audio y sistemas de recuperación multimodal donde se prefiera un runtime ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTSAT (Hierarchical Token-Semantic Audio Transformer) como torre de audio, con proyección lineal a 512 dimensiones (modelo base CLAP) |
| Parametros totales | no disponible (el repositorio pesa 0,1 GB en formato ONNX; el modelo base CLAP completo ronda los 150 M de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de espectrograma `[batch, 1, 1001, 64]`) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo base CLAP es audio-texto; esta exportación solo incluye la torre de audio) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base `laion/clap-htsat-unfused` combina una torre de audio basada en HTSAT (Hierarchical Token-Semantic Audio Transformer) con una torre de texto tipo RoBERTa, entrenadas de forma contrastiva sobre pares audio-texto a gran escala. La variante "unfused" se refiere a que la fusión de características entre modalidades no se realiza de forma temprana, sino que cada torre produce su embedding y la similitud se calcula en el espacio conjunto. El artículo de referencia (Wu et al., 2022) describe el uso de feature fusion y keyword-to-caption augmentation como innovaciones técnicas del entrenamiento.

Esta exportación concreta conserva únicamente la torre de audio y la capa de proyección, produciendo un vector de 512 dimensiones por entrada de audio. La entrada esperada es un espectrograma mel de forma `[batch, 1, 1001, 64]`, que corresponde a la representación estándar de CLAP para ventanas de audio de aproximadamente 10 segundos a 48 kHz. No se dispone de información sobre el proceso de exportación más allá de la referencia a `manifest.json` en el repositorio, ni sobre datos de entrenamiento específicos de esta exportación (que hereda los del modelo base).

## Capacidades

- Generación de embeddings de audio de 512 dimensiones a partir de espectrogramas mel de entrada.
- Recuperación audio-texto cuando se combina con la torre de texto del modelo base CLAP (no incluida en esta exportación).
- Clasificación zero-shot de audio mediante comparación de embeddings con descripciones textuales precalculadas.
- Búsqueda por similitud en espacios de embeddings de audio (audio-to-audio).
- Etiquetado automático de audio y detección de eventos sonoros.
- No incluye tool calling, capacidades de agente ni generación de texto.
- No soporta visión ni audio en bruto directamente: requiere el preprocesado a espectrograma mel.

## Casos de uso

- Búsqueda semántica de audio en archivos multimedia: indexar una fonoteca calculando embeddings con este modelo ONNX y recuperar fragmentos por similitud con embeddings de texto precalculados con la torre de texto del modelo base, útil en productoras y archivos sonoros.
- Clasificación zero-shot de eventos sonoros: generar descripciones textuales de categorías (por ejemplo, "ladrido de perro", "sirena de ambulancia") y comparar sus embeddings con los del audio para etiquetar sin entrenamiento supervisado.
- Moderación de contenido en plataformas de audio: detectar patrones sonoros problemáticos comparando embeddings contra un conjunto de referencia etiquetado, con despliegue en ONNX Runtime para baja latencia.
- Deduplicación y clustering de audio: agrupar fragmentos similares en grandes catálogos musicales o de podcasts mediante similitud coseno sobre los vectores de 512 dimensiones.
- Sistemas de recomendación musical: usar los embeddings como características para modelos de recomendación o para búsqueda por similitud entre pistas.
- Pipelines de anotación automática: preetiquetar grandes volúmenes de audio en herramientas de anotación humana, reduciendo el coste de etiquetado manual.
- Integración en aplicaciones móviles o edge: el formato ONNX y el tamaño reducido (0,1 GB) permiten ejecución en dispositivos sin GPU dedicada mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación de esta exportación ni del modelo base, y no se dispone de datos verificables de rendimiento (recall@k, mAP, etc.) para CLAP en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,1 GB, por lo que la inferencia en FP32 requiere del orden de 0,5-1 GB de memoria incluyendo activaciones, estimación orientativa no confirmada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3060 o superiores son suficientes.
- Cabe en GPU consumer: sí, con margen amplio, al tratarse de una exportación de una sola torre.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO; no aplica vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| scm-clap-htsat-onnx (esta ficha) | no disponible (repo 0,1 GB) | entrada fija 1001x64 | solo audio (torre de audio) | Apache-2.0 | ONNX |
| laion/clap-htsat-unfused | ~150 M (no confirmado) | entrada fija 1001x64 | audio + texto | Apache-2.0 | PyTorch (safetensors/bin) |
| laion/clap-htsat-fused | no disponible | entrada fija | audio + texto | Apache-2.0 | PyTorch |
| OpenAI CLIP (referencia conceptual) | ~150 M (ViT-B/32) | no aplica | imagen + texto | MIT | PyTorch |

La comparación más directa es con el modelo base `laion/clap-htsat-unfused`, del que esta exportación deriva: la diferencia principal es el formato (ONNX frente a PyTorch) y la ausencia de la torre de texto. Frente a la variante `fused`, el modelo base difiere en la estrategia de fusión de características. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Esta exportación solo incluye la torre de audio y la proyección; no puede generar embeddings de texto por sí sola, lo que limita su uso directo en tareas audio-texto sin la torre de texto del modelo base.
- No se especifican los idiomas cubiertos por el modelo base; el rendimiento multilingüe es incierto.
- CLAP, como modelo contrastivo, puede presentar sesgos en la asociación audio-texto derivados de la distribución del dataset de entrenamiento de LAION, no documentados en esta exportación.
- Riesgo de falsos positivos en clasificación zero-shot cuando las descripciones textuales son ambiguas o el audio contiene eventos superpuestos.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia y los términos del modelo base y del dataset de entrenamiento original.
- No se documentan procesos de verificación exhaustivos más allá de la referencia a `manifest.json`; conviene validar la exportación contra el modelo original antes de usarla en producción.
- El número de descargas (16) y de likes (0) indica un uso muy limitado, sin validación comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-clap-htsat-onnx
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Artículo de referencia: https://arxiv.org/abs/2211.06687
- Repositorio LAION CLAP (referencia del proyecto): https://github.com/LAION-AI/CLAP
