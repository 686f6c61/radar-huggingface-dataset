# eyadshami/CoSAE

## Resumen

CoSAE (Consistent Semantic Autoencoder, por sus siglas en la nomenclatura del autor) es un conjunto de checkpoints de autoencoders dispersos (sparse autoencoders, SAE) diseñados para interpretar las representaciones internas de CLIP ViT-B/16 a nivel de parche. Lo desarrolla eyadshami y se publica bajo licencia MIT. El modelo no es un modelo generativo: es una herramienta de interpretabilidad que descompone las activaciones de 512 dimensiones de CLIP en 4096 conceptos dispersos, permitiendo analizar qué características visuales activa cada región de una imagen.

La aportación principal de CoSAE frente a un SAE convencional es la incorporación de una supervisión de consistencia semántica durante el entrenamiento, usando un profesor congelado DINOv3 ViT-B/16. El repositorio incluye además dos checkpoints de referencia (Vanilla MSAE y MonoLoss MSAE) entrenados con la misma configuración Matryoshka, lo que permite comparar el efecto de la supervisión semántica sobre la reconstrucción y la calidad de los códigos dispersos.

Es relevante para investigadores en interpretabilidad mecanicista de modelos visión-lenguaje, ya que ofrece pesos listos para usar sobre un backbone (CLIP ViT-B/16) muy extendido, con código de entrenamiento y evaluación público, y con métricas de reconstrucción reportadas sobre el split de validación de CC3M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder Matryoshka con BatchTopK sobre features de CLIP ViT-B/16 |
| Parametros totales | no disponible (el repo pesa 0,1 GB e incluye tres checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (opera sobre 196 parches por imagen, features de 512 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | en (etiquetas y dataset de entrenamiento en inglés) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), con `config.json`, `model.json` y `.hydra/config.yaml` asociados |

## Arquitectura y entrenamiento

CoSAE es un SAE de tipo Matryoshka: un autoencoder disperso con 512 dimensiones de entrada, 4096 conceptos latentes y agrupaciones (group sizes) de 256, 512, 1024 y 2304, entrenado con BatchTopK con k = 20. La entrada son las features post-proyección de CLIP ViT-B/16 sin normalización L2, con forma [196, 512] por imagen (una feature por parche de 14×14). El decoder reconstruye las 512 dimensiones originales y los códigos se pueden reordenar a un mapa de conceptos de 14×14×4096.

El entrenamiento se realizó sobre CC3M (google-research-datasets/conceptual_captions) durante tres épocas. CoSAE añade una pérdida de consistencia semántica supervisada por un profesor DINOv3 ViT-B/16 congelado: se supervisan los tres primeros prefijos acumulativos del SAE Matryoshka con pesos 4/7, 2/7 y 1/7, un peso de pérdida semántica de 10, márgenes de 0,7 y 0,1 y un umbral de afinidad del profesor de 0,2. El checkpoint MonoLoss usa embeddings de parche de la capa final de DINOv3 con peso 10 sobre los mismos tres prefijos y pesos. Solo CLIP y el SAE son necesarios en inferencia; el profesor DINOv3 no se distribuye.

## Capacidades

- Extracción de conceptos dispersos interpretables a partir de features de CLIP ViT-B/16, con 4096 conceptos latentes por parche.
- Generación de mapas espaciales de conceptos de 14×14×4096 a partir de una imagen RGB.
- Reconstrucción de features de CLIP con R² del 52,23 % en CoSAE y del 60,52 % y 60,16 % en Vanilla y MonoLoss respectivamente (validación CC3M).
- Estructura Matryoshka: permite truncar los códigos a prefijos de distinto tamaño (256, 512, 1024, 2304) para análisis a varias granularidades.
- Umbral de inferencia guardado por checkpoint para obtener códigos dispersos (0,556318 en CoSAE; 0,429286 en Vanilla; 0,423158 en MonoLoss).
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es una herramienta de análisis, no un modelo de lenguaje.
- Capacidad multilingüe: no aplica; el modelo opera sobre features visuales y su dataset está en inglés.

## Casos de uso

- Interpretabilidad mecanicista de CLIP: descomponer las activaciones de un ViT-B/16 en 4096 conceptos para auditar qué features visuales codifica cada neurona o dirección, usando el mapa 14×14×4096 por imagen.
- Análisis de sesgos visuales: identificar qué conceptos se activan de forma diferencial ante distintas categorías de imágenes y detectar asociaciones espurias en las representaciones de CLIP antes de desplegarlo en un pipeline multimodal.
- Depuración de sistemas visión-lenguaje: localizar qué regiones de la imagen activan conceptos anómalos cuando un pipeline de captioning o retrieval produce resultados incorrectos.
- Investigación en SAE comparados: usar los tres checkpoints (CoSAE, Vanilla, MonoLoss) como línea base reproducible para estudiar el efecto de la supervisión semántica sobre la reconstrucción y la dispersión.
- Segmentación no supervisada aproximada: aprovechar los mapas de conceptos por parche para agrupar regiones con activación similar y generar pseudo-máscaras en tareas de exploración.
- Docencia y divulgación: ilustrar el funcionamiento de un sparse autoencoder Matryoshka con pesos ligeros (repo de 0,1 GB) y código público, sin necesidad de GPUs de gran tamaño.
- Auditoría de modelos de visión en producción: monitorizar la distribución de conceptos activados sobre un flujo de imágenes para detectar derivas de dominio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las puntuaciones de reconstrucción individuales sobre el split de validación de CC3M, evaluadas con BatchTopK y lotes de 1024 imágenes:

| Checkpoint | Umbral de inferencia | Reconstrucción R² (%) |
|---|---:|---:|
| CoSAE | 0,556318 | 52,23 |
| Vanilla MSAE | 0,429286 | 60,52 |
| MonoLoss MSAE | 0,423158 | 60,16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes visuales como zero-shot retrieval) en la información disponible. El autor advierte que son puntuaciones de checkpoints individuales, no medias sobre varias ejecuciones de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el SAE es pequeño (512→4096 con k = 20); el coste dominante es CLIP ViT-B/16, que ocupa aproximadamente 1,5 GB en fp16. Con el SAE y los buffers de inferencia, cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; para evaluación a gran escala sobre CC3M se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 8 GB o más.
- Opciones de despliegue: el código de referencia usa PyTorch y el paquete `dictionary_learning`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Conceptos latentes | Supervisión extra | Reconstrucción R² (CC3M val) | Licencia |
|---|---|---:|---|---:|---|
| CoSAE | CLIP ViT-B/16 | 4096 | DINOv3 ViT-B/16 (consistencia semántica) | 52,23 | MIT |
| Vanilla MSAE | CLIP ViT-B/16 | 4096 | ninguna | 60,52 | MIT |
| MonoLoss MSAE | CLIP ViT-B/16 | 4096 | DINOv3 (capa final, MonoLoss) | 60,16 | MIT |

No se dispone de comparación con otros SAE públicos sobre CLIP (por ejemplo, SAEs de interpretabilidad de OpenAI o Anthropic, que operan sobre modelos de lenguaje) en la información proporcionada; la comparativa se limita a los tres checkpoints del mismo repositorio.

## Limitaciones y advertencias

- La reconstrucción R² de CoSAE (52,23 %) es inferior a la de los baselines (60,52 % y 60,16 %): la supervisión semántica mejora la consistencia de conceptos a costa de fidelidad de reconstrucción, y el autor no reporta métricas de interpretabilidad que compensen esa pérdida.
- Las puntuaciones son de checkpoints individuales, no medias sobre varias semillas; la varianza entre ejecuciones no está documentada.
- Entrenado solo sobre CC3M durante tres épocas: la cobertura de conceptos y dominios visuales es limitada y puede no generalizar a imágenes médicas, satelitales o de otros dominios alejados de Conceptual Captions.
- El modelo está atado a CLIP ViT-B/16 con features post-proyección sin normalización L2; usar otra variante de CLIP o normalizar las features invalida los pesos.
- El profesor DINOv3 no se distribuye y conserva su licencia upstream; para reproducir el entrenamiento hay que obtenerlo por separado.
- Riesgo de alucinación de conceptos: un SAE puede activar conceptos espurios ante entradas fuera de distribución; los mapas de conceptos deben interpretarse con cautela y validarse con métricas de reconstrucción y coherencia.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- Licencia MIT para los pesos, pero CLIP y DINOv3 mantienen sus licencias originales, lo que puede condicionar el uso comercial del pipeline completo.

## Enlaces

- Hugging Face: https://huggingface.co/eyadshami/CoSAE
- Repositorio de código e instalación: https://github.com/eyad-al-shami/CoSAE
- Dataset de entrenamiento: https://huggingface.co/datasets/google-research-datasets/conceptual_captions
- CLIP ViT-B/16 (backbone): https://huggingface.co/openai/clip-vit-base-patch16
