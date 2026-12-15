# Gredss/indobert-clickbait-models

## Resumen

IndoBERT Clickbait Models es una colección de 15 modelos de clasificación de texto fine-tuneados sobre la familia IndoBERT para la detección de titulares clickbait en indonesio. Los desarrolla el usuario Gredss como parte de una tesis sobre la robustez de IndoBERT frente a cambios de dominio y perturbaciones a nivel de palabra. El repositorio agrupa 3 tamaños (lite, base y large) por 5 dominios informativos (Educación, Salud, Política, Deporte y Tecnología), sumando un total de 15 checkpoints independientes.

Cada checkpoint es un clasificador binario (0 = no clickbait, 1 = clickbait) que se aplica sobre titulares con una longitud máxima de 128 tokens. La relevancia actual radica en que el repositorio no solo publica los modelos, sino también un pipeline de evaluación y un panel Streamlit para analizar el rendimiento bajo cambio de dominio y sustituciones de sinónimos contextuales, lo que lo convierte en un recurso útil para estudiar robustez en clasificación de texto de bajo recurso. El tamaño total del repositorio es de 9,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder IndoBERT (transformer) + dropout 0,1 + capa lineal sobre el token [CLS] |
| Parametros totales | No disponible de forma explícita; depende del tamaño: lite (~129 MB por checkpoint), base (~1,4 GB) y large (~3,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` en archivos `.pt` (no es formato `from_pretrained()`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder IndoBERT (variantes `indobert-lite-base-p1`, `indobert-base-p1` e `indobert-large-p1`) seguido de dropout con tasa 0,1 y una capa lineal de dos clases aplicada sobre la representación del token [CLS]. El entrenamiento usa AdamW con scheduler lineal y early stopping, con hiperparámetros por defecto de learning rate 2e-5, batch size 32, hasta 4 épocas y semilla 42.

Los datos de entrenamiento consisten en 5.000 titulares (1.000 por dominio) extraídos de medios indonesios (CNN Indonesia, Kompas, Detik, Tempo y Tribun News) publicados entre 2022 y 2026, etiquetados manualmente como clickbait o no clickbait. Cada dominio se dividió en 70/15/15 (entrenamiento/validación/prueba) de forma estratificada. Cada modelo de dominio se entrenó únicamente con los titulares de ese dominio, lo que implica un escenario de pocos datos (aproximadamente 700 titulares de entrenamiento por dominio). El dataset no se redistribuye en el repositorio.

## Capacidades

- Clasificación binaria de titulares en indonesio: clickbait (1) frente a no clickbait (0).
- Detección específica por dominio informativo: Educación, Salud, Política, Deporte y Tecnología.
- Evaluación de robustez frente a cambio de dominio (matriz cruzada 5×5).
- Evaluación de robustez frente a perturbaciones léxicas mediante sustitución de sinónimos contextuales al 10 %, 20 % y 30 % de intensidad.
- Tres tamaños de modelo (lite, base y large) para ajustar el compromiso entre coste computacional y rendimiento.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de titulares en agregadores de noticias indonesios: el modelo permite puntuar titulares entrantes y marcar como clickbait aquellos con probabilidad alta, usando el checkpoint del dominio correspondiente (por ejemplo, `base/Health/best_model.pt` para noticias de salud).
- Estudio académico de robustez bajo cambio de dominio: la matriz 5×5 permite medir la caída de Macro-F1 cuando un modelo entrenado en un dominio se evalúa en otro, útil para investigación en responsible AI.
- Análisis de sensibilidad a perturbaciones léxicas: la sustitución de sinónimos al 10 %, 20 % y 30 % permite cuantificar la degradación del clasificador ante variaciones de redacción.
- Monitorización editorial en redacciones: los medios pueden usar el clasificador para auditar la proporción de titulares clickbait publicados por sección y detectar tendencias por dominio.
- Investigación en clasificación de texto de bajo recurso: con ~700 ejemplos de entrenamiento por dominio, sirve como línea base para comparar técnicas de aumento de datos o adaptación de dominio.
- Construcción de un panel de evaluación reproducible: el repositorio incluye pipeline y dashboard Streamlit, de modo que un equipo puede reproducir los resultados y adaptarlos a nuevos dominios o idiomas.
- Detección de clickbait en titulares de redes sociales o boletines: al ser un modelo ligero (lite ~129 MB), puede desplegarse en entornos con recursos limitados para clasificar titulares compartidos.

## Benchmarks y rendimiento

Resultados en dominio de prueba, Macro-F1 por dominio y tamaño:

| Dominio | lite | base | large |
|---|---|---|---|
| Education | 0,923 | 0,931 | 0,933 |
| Health | 0,877 | 0,906 | 0,878 |
| Politics | 0,898 | 0,916 | 0,943 |
| Sport | 0,874 | 0,921 | 0,882 |
| Technology | 0,919 | 0,907 | 0,919 |

Los resultados de dominio cruzado (matriz 5×5) y de robustez ante perturbaciones están en el repositorio de GitHub y en su panel Streamlit. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, los checkpoints van de ~129 MB (lite) a ~1,4 GB (base) y ~3,7 GB (large) en disco, por lo que la inferencia en CPU es viable para lotes pequeños.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con 4-8 GB de VRAM debería poder cargar las variantes lite y base en fp32.
- Cabe en GPU consumer: sí, previsiblemente en las tres variantes, aunque la variante large (~3,7 GB) requiere más memoria.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor proporciona un script de carga con PyTorch, `transformers` y `huggingface_hub` (`hf_hub_download` + `torch.load` + `load_state_dict`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, la propia colección permite comparar sus tres tamaños (lite, base y large) y sus cinco dominios, con los resultados de Macro-F1 mostrados en la sección de benchmarks.

## Limitaciones y advertencias

- Entrenado con aproximadamente 700 titulares de entrenamiento por dominio, lo que constituye un escenario de pocos datos y limita la generalización.
- Solo se usan titulares, no el cuerpo de la noticia, por lo que el modelo no captura contexto más allá del titular.
- El rendimiento cae en dominios distintos al de entrenamiento y ante texto perturbado; los detalles están en la tesis del autor.
- Las etiquetas provienen de un grupo reducido de anotadores, por lo que reflejan su juicio subjetivo.
- Es código de investigación, no una herramienta de moderación lista para producción.
- Los archivos `.pt` son `state_dict` de un clasificador personalizado y no se cargan con `from_pretrained()`; es necesario reconstruir la clase `IndoBERTClassifier` tal como indica el autor.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los modelos base de IndoBERT (indobenchmark) antes de desplegar en producción.
- Riesgo de alucinación no aplica directamente al ser un clasificador binario, pero sí existe riesgo de falsos positivos y falsos negativos en titulares ambiguos o con ironía.

## Enlaces

- Hugging Face: https://huggingface.co/Gredss/indobert-clickbait-models
- Repositorio de código, pipeline de evaluación y dashboard: https://github.com/gredss/responsible-ai-toolkit
- Modelo base IndoBERT base: https://huggingface.co/indobenchmark/indobert-base-p1
- Modelo base IndoBERT large: https://huggingface.co/indobenchmark/indobert-large-p1
- Modelo base IndoBERT lite: https://huggingface.co/indobenchmark/indobert-lite-base-p1
