# nanozyme/PathoVerse

## Resumen

PathoVerse es un modelo generativo multimodal especializado en patología computacional, desarrollado por nanozyme, que unifica múltiples tareas de perfilado tumoral sobre imágenes de portaobjetos completos (whole-slide images, WSI). El modelo recibe una pregunta en lenguaje natural junto con características histológicas extraídas de la WSI y devuelve respuestas categóricas, puntuaciones continuas o predicciones de supervivencia, cubriendo así clasificación, regresión y análisis de supervivencia en un único checkpoint.

Técnicamente, PathoVerse se construye como un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, al que se añaden componentes específicos de dominio: un agregador de parches (patch aggregator), proyectores de slide, cabezas de tarea (task heads) y pesos de task-token. El checkpoint publicado contiene estos adaptadores y módulos entrenados, mientras que el backbone se carga por separado desde Qwen3.5-9B. Los pesos del repositorio suman aproximadamente 1.274 millones de parámetros (unos 1,27 B) en formato safetensors, con un tamaño de repo de 2,6 GB.

Su relevancia radica en que integra en un solo modelo tareas que habitualmente requieren pipelines separados en patología computacional (clasificación tumoral, scoring continuo y supervivencia), apoyándose en características de parche KEEP y embeddings de slide procedentes de TITAN, PRISM, Prov-GigaPath y CHIEF. Está publicado bajo licencia MIT y acompañado del dataset PathoVerse-Atlas y de código de inferencia en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3.5-9B) con agregador de parches, proyectores de slide, cabezas de tarea y task tokens |
| Parametros totales | 1.274.650.633 (checkpoint publicado, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PathoVerse combina un backbone de lenguaje Qwen3.5-9B con una rama de entrada multimodal específica para patología. Las características de parche (KEEP) y los embeddings de slide (TITAN, PRISM, Prov-GigaPath, CHIEF) se procesan mediante un agregador de parches y proyectores de slide que las alinean con el espacio del modelo base. Sobre esa representación, cabezas de tarea específicas producen salidas categóricas, continuas o de supervivencia, y los task tokens permiten al modelo distinguir el tipo de tarea solicitada. El checkpoint publicado incluye adaptadores LoRA entrenados, el agregador, los proyectores, las cabezas y el tokenizer; el backbone Qwen3.5-9B se carga aparte.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo se asocia al dataset nanozyme/PathoVerse-Atlas, que presumiblemente constituye la base de entrenamiento, pero sus características internas no se especifican. Tampoco se documentan innovaciones de decodificación o atención más allá del uso de adaptadores LoRA y de la agregación de características de múltiples extractores de patología.

## Capacidades

- Respuesta a preguntas en lenguaje natural condicionadas por características de whole-slide image.
- Clasificación categórica de tareas de perfilado tumoral.
- Predicción de puntuaciones continuas (scoring).
- Predicción de supervivencia.
- Integración de múltiples extractores de características de patología: KEEP (parches), TITAN, PRISM, Prov-GigaPath y CHIEF (embeddings de slide).
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito más allá del uso de etiquetas think del modelo base.

## Casos de uso

- Clasificación de subtipos tumorales: el modelo recibe una pregunta sobre el diagnóstico y las características de la WSI, y devuelve la categoría tumoral correspondiente, aprovechando las cabezas de clasificación entrenadas sobre PathoVerse-Atlas.
- Puntuación continua de biomarcadores o grados histológicos: útil para tareas de regresión como estimación de índices de proliferación o scores morfológicos, donde se requiere una salida numérica en lugar de una etiqueta.
- Análisis de supervivencia en cohortes clínicas: permite generar predicciones de supervivencia a partir de las características de la slide, adecuado para estudios retrospectivos con datos tipo TCGA.
- Investigación traslacional multi-tarea: al unificar clasificación, regresión y supervivencia en un solo checkpoint, facilita experimentos comparativos sobre un mismo conjunto de slides sin mantener pipelines separados.
- Validación de extractores de características: al integrar TITAN, PRISM, Prov-GigaPath y CHIEF, sirve para evaluar el impacto de distintos embeddings de slide en el rendimiento de tareas downstream.
- Reproducción de experimentos académicos: el repositorio incluye un ejemplo TCGA y scripts de inferencia, lo que permite reproducir resultados y servir de base para nuevas investigaciones en patología computacional.
- Prototipado en entornos de investigación con recursos moderados: al ser un adaptador de ~1,27 B de parámetros sobre un backbone de 9 B, el checkpoint es manejable en infraestructura de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint publicado ocupa 2,6 GB en safetensors, a lo que hay que sumar el backbone Qwen3.5-9B cargado por separado.
- GPU recomendadas: no disponible. Por el tamaño del backbone (9 B), se requerirían GPUs con memoria suficiente para el modelo base completo, aunque no se especifica.
- ¿Cabe en GPU de consumo? No disponible; dependerá de la cuantización del backbone, que no se documenta.
- Opciones de despliegue: el autor proporciona código propio de inferencia (test.py con configuraciones YAML) y descarga vía huggingface-cli. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (patología multimodal generativa) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado presumiblemente sobre datos de patología; su uso fuera de ese dominio no está validado.
- Solo soporta inglés, lo que limita su uso en entornos clínicos en castellano.
- No se documentan sesgos conocidos, pero al derivar de un backbone de lenguaje general y de datasets de patología, puede heredar sesgos de ambos.
- Riesgo de alucinación inherente a los modelos generativos; en contexto clínico, las salidas no deben usarse como diagnóstico sin validación humana.
- La licencia es MIT para el checkpoint, pero existen términos de terceros recogidos en el archivo NOTICE que deben revisarse antes de uso comercial.
- El backbone Qwen3.5-9B se carga por separado y puede tener su propia licencia y condiciones.
- No se especifican limitaciones de longitud de contexto ni el comportamiento con slides de gran tamaño o características faltantes.
- El número de descargas (189) y likes (1) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanozyme/PathoVerse
- Repositorio GitHub: https://github.com/MAGIC-AI4Med/PathoVerse
- Dataset PathoVerse-Atlas: https://huggingface.co/datasets/nanozyme/PathoVerse-Atlas
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/nanozyme/PathoVerse/blob/main/LICENSE
- Términos de terceros: https://huggingface.co/nanozyme/PathoVerse/blob/main/NOTICE
- Arquitectura (PDF): https://huggingface.co/nanozyme/PathoVerse/blob/main/assets/architecture.pdf
