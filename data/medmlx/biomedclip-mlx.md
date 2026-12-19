# MedMLX/biomedclip-mlx

## Resumen

BiomedCLIP es un modelo multimodal de visión y lenguaje desarrollado por Microsoft Research, diseñado para emparejar imágenes médicas bidimensionales con descripciones textuales y proyectar ambas modalidades en un espacio de embeddings común. Este repositorio concreto, `MedMLX/biomedclip-mlx`, es una conversión del checkpoint original de Microsoft a SafeTensors para su ejecución nativa con MLX sobre Apple Silicon (Metal), mantenida por el proyecto MedMLX. La tarea principal es la clasificación de imágenes zero-shot: dadas una imagen y un conjunto de descripciones candidatas, el modelo devuelve la probabilidad relativa de cada descripción.

El modelo combina un codificador visual ViT-Base con patch de 16 píxeles y resolución 224x224 con un codificador de texto PubMedBERT de 256 tokens de contexto, sumando aproximadamente 195,9 millones de parámetros. Fue entrenado sobre unos 15 millones de pares imagen-texto biomédicos, según el artículo original publicado en NEJM AI. Su relevancia radica en que permite realizar clasificación y recuperación de imágenes médicas sin reentrenamiento, algo útil en investigación clínica y pipelines de análisis de imagen donde escasean las etiquetas supervisadas.

La conversión a MLX está pensada para inferencia local en portátiles y equipos de sobremesa con chip de Apple, lo que facilita prototipado de investigación sin depender de GPU dedicadas. El repositorio tiene un tamaño de 0,8 GB y está publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (ViT-Base patch16 224 para imagen + PubMedBERT 256 para texto) |
| Parametros totales | 195.902.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (codificador de texto PubMedBERT) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors; MLX permite cuantizacion en tiempo de carga, no documentada en la ficha) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de dos torres: un codificador de imagen ViT-Base con parches de 16x16 a resolución 224x224 y un codificador de texto basado en PubMedBERT con ventana de 256 tokens. Ambos codificadores producen embeddings que se alinean en un espacio común mediante un objetivo contrastivo, de modo que la similitud entre la imagen y su descripción asociada es máxima frente a descripciones no relacionadas.

Según el artículo original de Microsoft Research, el entrenamiento se realizó sobre aproximadamente 15 millones de pares imagen-texto de dominio biomédico. La información disponible en esta ficha no detalla la composición exacta del dataset ni si se aplicaron fases de ajuste fino adicionales, RLHF o DPO; estos datos deben consultarse en el artículo original. La contribución de este repositorio concreto no es un nuevo entrenamiento, sino la conversión del checkpoint y el vocabulario originales a SafeTensors para ejecución nativa con MLX en Apple Silicon.

## Capacidades

- Clasificación de imágenes médicas zero-shot: asigna probabilidades a descripciones textuales candidatas para una imagen dada.
- Generación de embeddings de imagen y de texto en un espacio compartido, útil para búsqueda y recuperación multimodal.
- Emparejamiento imagen-texto para tareas de recuperación (image retrieval y text retrieval).
- Procesamiento de imágenes médicas 2D en 8 bits (radiografías, cortes de TC o RM, histopatología, entre otras).
- Capacidades multilingües limitadas al inglés, según los metadatos del modelo.
- No dispone de tool calling, modo de razonamiento, generación de texto libre ni capacidades de audio o vídeo.

## Casos de uso

- Clasificación zero-shot de modalidades de imagen: dado un conjunto de etiquetas como "chest X-ray", "brain MRI" o "histopathology slide", el modelo asigna la probabilidad relativa de cada una a una imagen, lo que permite etiquetar lotes de imágenes sin entrenamiento supervisado.
- Búsqueda y recuperación de imágenes médicas: generando embeddings de imagen y de texto en el mismo espacio, se pueden construir índices vectoriales para recuperar imágenes relevantes a partir de consultas en lenguaje natural.
- Curación de datasets de investigación: el modelo puede filtrar y organizar grandes colecciones de imágenes médicas no etiquetadas agrupándolas por similitud con descripciones textuales.
- Prototipado en portátiles Apple Silicon: al ejecutarse nativamente con MLX y Metal, permite experimentar con modelos biomédicos multimodales en equipos locales sin GPU dedicada.
- Integración en pipelines de análisis de imagen: la API de Python (`biomedclip_mlx.run`) y el servidor MCP del proyecto MedMLX permiten incorporar la clasificación a flujos automatizados de investigación.
- Exploración docente y reproducibilidad: al ser una conversión fiel del checkpoint de Microsoft con licencia MIT, sirve para reproducir resultados del artículo original en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artículo original de BiomedCLIP (NEJM AI, doi:10.1056/AIoa2400640) contiene las evaluaciones del modelo de referencia, pero esta ficha no reproduce cifras concretas al no estar incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en SafeTensors, por lo que la huella en memoria unificada es de aproximadamente 1-2 GB incluyendo activaciones y el codificador de texto.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon con Metal (chips M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- Cabe en equipos consumer con chip de Apple: sí, en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX nativo mediante el paquete `biomedclip-mlx`, la CLI de MedMLX (`medmlx run biomedclip ...`) y el servidor MCP del proyecto MedMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/biomedclip-mlx | 195,9 M | 256 tokens | MIT | Hugging Face, MLX |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | 195,9 M (mismo checkpoint) | 256 tokens | MIT | Hugging Face, PyTorch |
| Otros modelos CLIP biomédicos | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el checkpoint original de Microsoft, del que este repositorio es una conversión: mismos pesos y misma arquitectura, con la diferencia de que este está empaquetado para MLX en Apple Silicon. No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Uso previsto para investigación: la model card original de Microsoft desaconseja explícitamente el despliegue clínico.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con pares imagen-texto biomédicos, puede heredar sesgos de las fuentes de datos originales.
- Riesgo de alucinación: aunque el modelo no genera texto libre, las probabilidades asignadas son relativas al conjunto de descripciones proporcionado, por lo que una descripción incorrecta puede recibir una probabilidad alta si es la más cercana entre las candidatas.
- Limitaciones de entrada: solo acepta imágenes 2D de 8 bits; es necesario convertir radiografías de 16 bits y aplicar ventana a cortes de TC o RM antes de la inferencia.
- Limitaciones de idioma: el codificador de texto solo está entrenado y etiquetado para inglés.
- Restricciones de licencia: los pesos se distribuyen bajo MIT, pero la model card recomienda citar el artículo original de Microsoft Research y advierte contra el uso clínico.
- Caveat para producción: la inferencia está orientada a Apple Silicon con MLX; no se documentan rutas de despliegue en servidores con GPU NVIDIA en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MedMLX/biomedclip-mlx
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Página del modelo en MedMLX: https://medmlx.org/models/biomedclip-mlx/
- Repositorio GitHub de MedMLX biomedclip-mlx: https://github.com/MedMLX/biomedclip-mlx
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Artículo original (NEJM AI): https://doi.org/10.1056/AIoa2400640
- Preprint en arXiv: https://arxiv.org/abs/2303.00915
- Artículo de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Archivos del repositorio: https://huggingface.co/MedMLX/biomedclip-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/biomedclip-mlx/blob/main/NOTICE
