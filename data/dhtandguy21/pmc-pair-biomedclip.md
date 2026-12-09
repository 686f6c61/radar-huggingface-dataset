# dhtandguy21/PMC-PaIR-BiomedCLIP

## Resumen

PMC-PaIR-BiomedCLIP es un ajuste fino de BiomedCLIP, el modelo vision-lenguaje de Microsoft entrenado sobre literatura biomédica, especializado en recuperación de imágenes médicas clínicamente similares. Lo desarrolla el usuario dhtandguy21 y se publica bajo licencia MIT. El problema que resuelve es concreto: dada una imagen radiológica (o una imagen más una descripción textual del hallazgo), devolver imágenes del mismo corpus que compartan modalidad de imagen, región anatómica y tipo de anomalía.

El modelo parte de `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`, un CLIP con vision tower ViT-B/16 a 224 píxeles y text encoder PubMedBERT con contexto de 256 tokens, y lo reentrena sobre la partición de entrenamiento de PMC-PaIR, un conjunto de 86.144 pares de imágenes médicas similares extraídas de informes de caso de PubMed Central. Se distribuyen dos checkpoints: uno solo con el codificador visual para recuperación imagen-a-imagen y otro con el modelo completo para consultas imagen-más-texto a imagen.

Ambos checkpoints generan embeddings de imagen de 512 dimensiones. No es un modelo generativo ni un `transformers` estándar: se carga con `open_clip`. Su relevancia actual está en el nicho de recuperación visual biomédica, donde los CLIP genéricos rinden peor por el dominio tan específico de la radiología y la histología. Es un checkpoint de investigación, no validado para decisión clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 vision tower + PubMedBERT text encoder) |
| Parametros totales | no disponible (repo de 1,1 GB; checkpoint i2i de 345 MB, checkpoint completo de 784 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens en el text encoder (PubMedBERT); imágenes a 224 × 224 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (`image_to_image.safetensors`, `image_text_to_image.safetensors`) |
| Dimension del embedding | 512 |
| Pipeline | image-feature-extraction |
| Modelo base | microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 (revision 9f341de) |

## Arquitectura y entrenamiento

La arquitectura es la de BiomedCLIP sin cambios estructurales: un transformer visual ViT-B/16 que procesa parches de 16 × 16 sobre entradas de 224 × 224 y un codificador de texto PubMedBERT limitado a 256 tokens, alineados en un espacio común mediante contraste imagen-texto. El ajuste fino se hace sobre PMC-PaIR, un dataset de 86.144 pares de imágenes médicas clínicamente similares procedentes de informes de caso de PubMed Central. El objetivo es que las imágenes del mismo tipo (misma modalidad, región y anomalía) queden próximas en el espacio de embeddings.

Una innovación práctica del pipeline es el procesado de tres vistas por imagen: se redimensiona la imagen para que el lado corto mida 224 píxeles y se toman tres recortes de 224 × 224 al inicio, centro y final del lado largo, lo que cubre figuras anchas y multipanel típicas de las publicaciones médicas. Los tres embeddings se normalizan L2, se promedian y se vuelven a normalizar. El checkpoint imagen-a-imagen contiene solo el codificador visual (151 tensores); el checkpoint imagen-más-texto contiene el modelo completo (351 tensores). No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de features visuales: genera embeddings de 512 dimensiones para imágenes médicas.
- Recuperación imagen-a-imagen (i2i): dada una imagen de consulta, devuelve imágenes del corpus con modalidad, región anatómica y tipo de anomalía similares.
- Recuperación imagen-más-texto a imagen ((i+t)2i): combina la imagen de consulta con descripciones cortas del hallazgo, con la plantilla `"{diagnosis} in the {anatomy} on {modality}."`, sumando la puntuación textual a la visual.
- Similitud coseno entre embeddings para ranking de candidatos.
- Manejo de figuras anchas y multipanel mediante el esquema de tres vistas.
- Sin soporte de tool calling, agentes, generación de texto, razonamiento multi-paso, visión generativa ni audio.
- Multilingüe limitado al inglés, por herencia del text encoder PubMedBERT.

## Casos de uso

- Recuperación de casos similares en literatura médica: dado un hallazgo radiológico, recuperar imágenes de informes de caso de PubMed Central con la misma modalidad y anomalía, útil para revisión bibliográfica y educación médica.
- Búsqueda visual en repositorios de imágenes clínicas: indexar un archivo hospitalario de imágenes anonimizadas y permitir consultas por imagen de referencia para localizar estudios comparables.
- Enriquecimiento de datasets de entrenamiento: localizar pares de imágenes clínicamente similares para aumentar corpus de investigación en visión médica.
- Búsqueda multimodal en informes: combinar una imagen con una descripción textual del hallazgo para afinar la recuperación cuando la imagen de consulta es ambigua.
- Control de calidad de anotaciones: detectar imágenes etiquetadas de forma inconsistente comparando su embedding con el de su vecindario esperado.
- Sistemas de apoyo a la docencia: construir interfaces de búsqueda por similitud visual para residentes que quieran ver variantes de una misma patología.
- Preprocesado para pipelines de clasificación: usar los embeddings de 512 dimensiones como features congeladas para clasificadores ligeros sobre datos médicos con pocas etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de validación almacenadas en los ficheros `image_to_image.json` e `image_text_to_image.json` (época seleccionada y métricas de validación), pero no se incluyen sus valores en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint i2i (345 MB) y el completo (784 MB) caben holgadamente en cualquier GPU consumer; con overhead de PyTorch y procesado por lotes de tres vistas, se estima un uso de 2-4 GB de VRAM, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la práctica el cuello de botella será el preprocesado de imágenes.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más.
- Despliegue: se carga con `open_clip` y `safetensors`; no es un modelo `transformers`, por lo que no es compatible directamente con vLLM, TGI o llama.cpp. Para servir en producción habría que envolverlo en un servicio propio (FastAPI, TorchServe) o exportarlo a ONNX/TorchScript.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Embedding | Licencia | Uso |
|---|---|---|---|---|---|
| PMC-PaIR-BiomedCLIP | no disponible (ViT-B/16 + PubMedBERT) | 256 tokens | 512 | MIT | Recuperación de imágenes médicas |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | ViT-B/16 + PubMedBERT | 256 tokens | 512 | MIT | Vision-lenguaje biomédico general |
| openai/clip-vit-base-patch16 | ViT-B/16 + transformer texto | 77 tokens | 512 | MIT | Vision-lenguaje general |
| openai/clip-vit-large-patch14 | ViT-L/14 + transformer texto | 77 tokens | 768 | MIT | Vision-lenguaje general |

Frente a BiomedCLIP base, este ajuste está especializado en similitud clínica entre imágenes de informes de caso, no en alineación imagen-texto genérica. Frente a CLIP de OpenAI, la ventaja es el dominio biomédico y el esquema de tres vistas; la desventaja es que solo entiende inglés y no está pensado para tareas fuera de recuperación de imágenes médicas. No se dispone de comparaciones cuantitativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: no validado para decisión clínica ni diagnóstico; la model card lo advierte explícitamente.
- Solo inglés: el text encoder PubMedBERT y las descripciones de la plantilla están en inglés, lo que limita consultas en castellano.
- Contexto de texto corto: 256 tokens, insuficiente para informes completos; las descripciones deben ser frases breves con el formato indicado.
- No es un modelo `transformers`: requiere `open_clip` y código propio; no funciona con pipelines estándar de Hugging Face.
- Riesgo de sesgo de dominio: entrenado sobre informes de caso de PubMed Central, que sobrerrepresentan ciertas modalidades y patologías publicadas; puede recuperar peor imágenes de rutina clínica no publicada.
- Sin cuantizaciones publicadas: no hay GGUF ni ONNX, lo que complica el despliegue en entornos sin PyTorch.
- Sin garantías de calibración de similitud: las puntuaciones coseno no están calibradas como probabilidades de relevancia clínica.
- Alucinación no aplica en sentido generativo, pero sí puede devolver imágenes irrelevantes con puntuaciones altas si la consulta cae fuera de la distribución de entrenamiento.
- Licencia MIT para los pesos, con la nota de licencia de Microsoft para BiomedCLIP incluida en el fichero `LICENSE`; conviene revisarla antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhtandguy21/PMC-PaIR-BiomedCLIP
- Modelo base: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Dataset PMC-PaIR: https://huggingface.co/datasets/dhtandguy21/PMC-PaIR
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.23439169
- Código de entrenamiento y evaluación: https://github.com/GuyShmueli/pmc-pair-retrieval
- Release v1.0.3 con los pesos: https://github.com/GuyShmueli/pmc-pair-retrieval/releases/tag/v1.0.3
- Paper: https://arxiv.org/abs/2611.31465 (DOI: 10.48550/arXiv.2611.31465)
- open_clip: https://github.com/mlfoundations/open_clip
