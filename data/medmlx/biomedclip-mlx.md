# MedMLX/biomedclip-mlx

## Resumen

BiomedCLIP-MLX es una conversión a MLX del checkpoint BiomedCLIP de Microsoft Research, un modelo multimodal de tipo CLIP especializado en imágenes biomédicas y texto. El modelo original (microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) fue desarrollado por Sheng Zhang, Yanbo Xu, Naoto Usuyama, Hoifung Poon y coautores, y publicado en NEJM AI (arXiv:2303.00915). El repositorio MedMLX/biomedclip-mlx, mantenido por MedMLX, únicamente convierte los pesos y el vocabulario originales a SafeTensors para su ejecución nativa en Apple Silicon mediante MLX.

La tarea principal es la clasificación zero-shot de imágenes médicas 2D: el modelo proyecta imágenes y descripciones textuales a un mismo espacio de embeddings y calcula la probabilidad relativa de cada descripción para una imagen dada. El checkpoint contiene 195.902.721 parámetros y el repositorio ocupa aproximadamente 0,8 GB. Está orientado a investigación y no a despliegue clínico.

Su relevancia actual radica en que permite ejecutar un modelo biomédico de visión-lenguaje localmente en hardware Apple Silicon (Metal), sin depender de GPU NVIDIA ni de servicios en la nube, lo que facilita prototipos de análisis de imagen médica en entornos de investigación con portátiles o equipos Mac.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (torre de visión ViT-B/16 a 224 px + torre de texto PubMedBERT de 256 tokens) |
| Parámetros totales | 195.902.721 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens para la torre de texto (PubMedBERT_256); imágenes de 224×224 píxeles |
| Tipos de cuantización | No disponible (pesos en SafeTensors; cuantización no especificada en la información proporcionada) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (formato nativo MLX) |

## Arquitectura y entrenamiento

BiomedCLIP sigue la arquitectura CLIP de dos torres: una torre de visión ViT-B/16 con resolución de entrada de 224×224 píxeles y una torre de texto basada en PubMedBERT con longitud máxima de 256 tokens. Ambas torres proyectan sus representaciones a un espacio de embeddings compartido, lo que permite calcular similitudes coseno entre imágenes y descripciones textuales.

El modelo original fue entrenado por Microsoft Research a partir de quince millones de pares imagen-texto biomédicos, según el artículo publicado en NEJM AI («A Multimodal Biomedical Foundation Model Trained from Fifteen Million Image–Text Pairs»). La información proporcionada no detalla la composición exacta del dataset, el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El repositorio MedMLX no reentrena el modelo: solo convierte el checkpoint y el vocabulario liberados por Microsoft a SafeTensors para MLX en Apple Silicon.

## Capacidades

- Clasificación zero-shot de imágenes médicas 2D mediante comparación con descripciones textuales.
- Generación de embeddings de imagen y de texto en un espacio compartido, útiles para búsqueda y recuperación multimodal.
- Cálculo de probabilidades relativas de cada descripción para una imagen dada (las probabilidades son relativas al conjunto de textos proporcionados).
- Procesamiento de imágenes 2D de 8 bits; requiere ventanear cortes de CT o MRI y convertir radiografías de 16 bits antes de la inferencia.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI y el servidor MCP de MedMLX, así como con el paquete independiente `biomedclip-mlx`.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso; el modelo es un encoder multimodal, no un modelo generativo.

## Casos de uso

- Clasificación zero-shot de modalidades de imagen: dada una radiografía de tórax, un corte de MRI cerebral o una diapositiva histopatológica, el modelo asigna probabilidades a descripciones como «chest X-ray», «brain MRI» o «histopathology slide» sin reentrenamiento.
- Búsqueda y recuperación de imágenes médicas por texto: indexar embeddings de imagen de un archivo de casos y recuperar las más similares a una consulta textual en inglés.
- Etiquetado asistido en investigación: generar etiquetas candidatas para grandes lotes de imágenes 2D en estudios retrospectivos, con revisión humana posterior.
- Prototipado en portátiles Apple Silicon: ejecutar un modelo biomédico de visión-lenguaje localmente en un Mac con Metal, sin GPU NVIDIA ni servicios en la nube.
- Filtrado y control de calidad de datasets: descartar imágenes que no coincidan con la modalidad o descripción esperada antes de entrenar otros modelos.
- Demostraciones y docencia: ilustrar el funcionamiento de CLIP en dominio biomédico con ejemplos interactivos mediante la CLI o el servidor MCP de MedMLX.
- Integración en pipelines de investigación con Python 3.13: usar la función `run()` del paquete `biomedclip-mlx` para obtener predicciones y detalles en un flujo reproducible con revisión fijada de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa aproximadamente 0,8 GB y el modelo tiene 195,9 millones de parámetros; en SafeTensors a precisión completa se estima del orden de 0,8 GB de pesos, más overhead de activaciones e inferencia (estimación no confirmada en la información proporcionada).
- GPU recomendadas: hardware Apple Silicon con Metal (la librería es MLX; no se mencionan GPU NVIDIA).
- Cabe en equipos consumer Apple Silicon: sí, por el tamaño del checkpoint (0,8 GB), aunque no se especifican modelos concretos de chip ni requisitos mínimos de memoria unificada.
- Opciones de despliegue: MLX nativo en Apple Silicon, CLI de MedMLX (`medmlx run`), servidor MCP de MedMLX y paquete Python `biomedclip-mlx` (Python 3.13). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiomedCLIP-MLX (este) | 195,9 M | Texto 256 tokens; imagen 224×224 | Clasificación zero-shot de imagen médica | MIT | Hugging Face (MLX, Apple Silicon) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | 195,9 M | Texto 256 tokens; imagen 224×224 | Clasificación zero-shot de imagen médica | No disponible en la información proporcionada | Hugging Face (checkpoint original) |
| Otros modelos CLIP biomédicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable documentada es el checkpoint original de Microsoft, del que este repositorio es una conversión a MLX; no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación: la model card de Microsoft desaconseja el despliegue clínico.
- Las probabilidades devueltas son relativas al conjunto de descripciones proporcionadas, no probabilidades calibradas absolutas.
- Solo admite imágenes 2D de 8 bits; hay que ventanear cortes de CT o MRI y convertir radiografías de 16 bits antes de la inferencia.
- Idioma soportado únicamente inglés; las descripciones textuales deben redactarse en inglés.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo de investigación biomédica debe validarse antes de cualquier uso real.
- Licencia MIT para los pesos de esta conversión; deben respetarse los avisos del repositorio (NOTICE) y las condiciones del modelo original de Microsoft.
- Requiere Apple Silicon con Metal y Python 3.13; no hay soporte documentado para otras plataformas.
- Los pesos se descargan en una revisión fijada del repositorio; conviene fijar la revisión para reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/biomedclip-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/biomedclip-mlx/
- GitHub de MedMLX/biomedclip-mlx: https://github.com/MedMLX/biomedclip-mlx
- GitHub de MedMLX (CLI y servidor MCP): https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/biomedclip-mlx/tree/main
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Artículo original (NEJM AI): https://doi.org/10.1056/AIoa2400640
- Artículo original (arXiv): https://arxiv.org/abs/2303.00915
- Artículo de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/LICENSE
- Avisos: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/NOTICE
