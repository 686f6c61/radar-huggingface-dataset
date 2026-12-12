# nanozyme/PathoVerse

## Resumen

PathoVerse es un modelo generativo multimodal especializado en patología computacional, desarrollado por nanozyme (proyecto MAGIC-AI4Med). Toma como entrada una pregunta en lenguaje natural junto con características extraídas de imágenes de portaobjetos completos (whole-slide images, WSI) y devuelve respuestas categóricas (clasificación de tumores), puntuaciones continuas o predicciones de supervivencia. El modelo unifica múltiples tareas de perfilado tumoral en una sola arquitectura generativa, lo que evita entrenar cabezales separados para cada tarea.

Técnicamente, PathoVerse se construye sobre el modelo de lenguaje Qwen3.5-9B mediante adaptadores LoRA, a los que se añaden componentes específicos: un agregador de parches, proyectores de slide, cabezales de tarea y pesos de task-token. Las características de los parches provienen del extractor KEEP y los embeddings de slide de cuatro codificadores de referencia en patología (TITAN, PRISM, Prov-GigaPath y CHIEF). El checkpoint publicado ocupa 2,6 GB e incluye los adaptadores entrenados y todos los módulos auxiliares, mientras que el backbone se descarga por separado.

La relevancia del modelo radica en su enfoque unificado para tareas oncológicas heterogéneas (clasificación, regresión y supervivencia) sobre un mismo pipeline multimodal, con entrenamiento sobre el dataset PathoVerse-Atlas. Está publicado con licencia MIT y orientado al idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (Qwen3.5-9B) con adaptadores LoRA, agregador de parches, proyectores de slide y cabezales de tarea |
| Parametros totales | 1.274.650.633 (checkpoint publicado, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Extractor de caracteristicas | KEEP (parches); TITAN, PRISM, Prov-GigaPath, CHIEF (embeddings de slide) |
| Dataset de entrenamiento | nanozyme/PathoVerse-Atlas |
| Tamano del repo | 2,6 GB |
| Descargas | 223 |
| Fecha de creacion | 2026-11-28 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

PathoVerse es un modelo generativo multimodal que combina un backbone de lenguaje (Qwen3.5-9B) con un conjunto de módulos específicos para patología. Las imágenes de portaobjetos completos se procesan primero mediante el extractor de parches KEEP, y los embeddings de slide se obtienen con cuatro codificadores especializados (TITAN, PRISM, Prov-GigaPath y CHIEF). Estos embeddings se proyectan al espacio del modelo de lenguaje mediante proyectores de slide dedicados y un agregador de parches que resume la información de los múltiples parches de una WSI.

Sobre el backbone se aplican adaptadores LoRA entrenados junto con cabezales de tarea específicos y pesos de task-token que permiten al modelo alternar entre distintos tipos de salida: clasificación categórica, regresión continua y predicción de supervivencia. El checkpoint publicado incluye todos estos componentes entrenados (adaptadores, agregador, proyectores, cabezales, pesos de task-token y tokenizer), mientras que el backbone Qwen3.5-9B se carga por separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Perfilado tumoral multimodal: responde preguntas en lenguaje natural condicionadas por características de WSI.
- Clasificación categórica de tumores a partir de imágenes histológicas.
- Predicción de puntuaciones continuas (regresión) sobre biomarcadores o métricas clínicas.
- Predicción de supervivencia a partir de características de slide.
- Integración de múltiples codificadores de slide (TITAN, PRISM, Prov-GigaPath, CHIEF) como fuentes de embedding.
- Procesamiento de características de parches mediante KEEP.
- Generación de respuestas en inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (vision, audio, thinking mode): visión indirecta vía embeddings de WSI; sin audio ni thinking mode documentados.

## Casos de uso

- Clasificación de subtipos tumorales: dado un conjunto de características de WSI y una pregunta sobre el tipo histológico, el modelo devuelve la categoría tumoral correspondiente, aprovechando los embeddings de Prov-GigaPath o TITAN para representar el tejido.
- Predicción de supervivencia en cohortes TCGA: el modelo genera una estimación de supervivencia a partir de las características de slide, útil en estudios de investigación oncológica y análisis de cohortes retrospectivas.
- Regresión de biomarcadores: estimación de puntuaciones continuas (por ejemplo, índices de proliferación o expresión génica inferida) a partir de la morfología del tejido, como apoyo a la priorización de casos en investigación traslacional.
- Análisis unificado multi-tarea: sustitución de varios cabezales especializados por un único modelo generativo que atiende clasificación, regresión y supervivencia con el mismo pipeline, simplificando el mantenimiento en entornos de investigación.
- Investigación en patología computacional: banco de pruebas para comparar codificadores de slide (TITAN, PRISM, Prov-GigaPath, CHIEF) sobre una misma tarea, ya que el modelo acepta embeddings de los cuatro.
- Reproducción de experimentos académicos: el repositorio incluye un ejemplo TCGA con características de slide precalculadas que produce tres predicciones en `runs/prediction/predictions.json`, útil para validar la instalación y como base de nuevos experimentos.
- Enriquecimiento de pipelines de datos clínicos: generación de etiquetas o puntuaciones auxiliares sobre grandes volúmenes de WSI en estudios poblacionales, siempre en contexto de investigación y no de diagnóstico directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El checkpoint publicado ocupa 2,6 GB en safetensors, pero requiere cargar el backbone Qwen3.5-9B por separado, lo que eleva sustancialmente el consumo de memoria.
- GPU recomendadas: no disponible. Por el tamaño del backbone (9B), se necesitarán GPU de gama alta (A100, H100) o configuraciones multi-GPU para FP16; en cuantización de 4 bits podría caber en RTX 4090 (24 GB), aunque no hay confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado; probablemente solo con cuantización agresiva del backbone.
- Opciones de despliegue: el autor documenta inferencia mediante el script `test.py` del repositorio GitHub con `hf download` para obtener los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. PathoVerse se posiciona como un modelo generativo multi-tarea para patología, una categoría con pocos referentes públicos documentados en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PathoVerse | 1.274.650.633 (checkpoint) + backbone 9B | no disponible | MIT | Generativo multimodal multi-tarea en patología |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: no está validado para uso clínico ni diagnóstico; cualquier aplicación en entorno sanitario requiere validación regulatoria independiente.
- Idioma: solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Dependencia de extractores externos: requiere características de parches KEEP y embeddings de slide de TITAN, PRISM, Prov-GigaPath o CHIEF, lo que añade complejidad y dependencias al pipeline.
- Backbone separado: el checkpoint no incluye Qwen3.5-9B; hay que descargarlo aparte, con los requisitos de hardware asociados.
- Riesgo de alucinación: al ser un modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en tareas de regresión o supervivencia fuera de la distribución de entrenamiento.
- Sesgos: no documentados, pero el entrenamiento sobre PathoVerse-Atlas puede heredar sesgos de composición del dataset (poblaciones, centros, técnicas de tinción).
- Licencia MIT: permisiva para uso comercial, pero el aviso NOTICE incluye términos de terceros que deben revisarse (codificadores de slide y backbone pueden tener licencias propias).
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la evaluación objetiva.
- Contexto máximo no documentado: limita la planificación de inferencia con muchas características o preguntas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanozyme/PathoVerse
- Dataset PathoVerse-Atlas: https://huggingface.co/datasets/nanozyme/PathoVerse-Atlas
- Repositorio GitHub: https://github.com/MAGIC-AI4Med/PathoVerse
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/nanozyme/PathoVerse/blob/main/LICENSE
- Términos de terceros: https://huggingface.co/nanozyme/PathoVerse/blob/main/NOTICE
- Diagrama de arquitectura: https://huggingface.co/nanozyme/PathoVerse/blob/main/assets/architecture.pdf
