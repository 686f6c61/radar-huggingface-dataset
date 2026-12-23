# bn22/ViT-B-16-SigLIP2-naflex-abliterated

## Resumen

ViT-B-16-SigLIP2-naflex-abliterated es un modelo de visión-lenguaje de tipo contrastivo (image-text embedding) derivado de timm/ViT-B-16-SigLIP2-naflex mediante una técnica de "abliteración" en espacio de pesos. Lo publica el usuario bn22 en Hugging Face bajo licencia Apache 2.0, con librería open_clip y pipeline de clasificación de imágenes zero-shot. El objetivo del autor no es mejorar el rendimiento, sino eliminar la dirección lineal dominante que separa contenido "seguro" de "no seguro" tanto en la torre de visión como en la de texto.

La relevancia de esta ficha es fundamentalmente crítica: se trata de un artefacto de investigación sobre representaciones internas, no de un modelo para producción. La ablación aplicada degrada precisamente la capacidad que se usaría para moderación de contenido, por lo que el propio autor advierte explícitamente contra su despliegue en filtrado de seguridad. Para evaluar modelos de visión-lenguaje conviene entender qué cambia y qué no al aplicar este tipo de intervención en el espacio de pesos.

El modelo base es un ViT-B/16 con cabecera SigLIP 2 y variante "naflex" (resolución nativa flexible), con un tamaño de repositorio de 3,0 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 con torre de texto SigLIP 2 (modelo contrastivo imagen-texto), variante naflex |
| Parametros totales | no disponible (repo de 3,0 GB en safetensors; el base ViT-B/16 ronda los ~86M por torre, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | open_clip |
| Pipeline | zero-shot-image-classification |
| Modelo base | timm/ViT-B-16-SigLIP2-naflex |
| Tamano del repo | 3,0 GB |

## Arquitectura y entrenamiento

El modelo parte de ViT-B-16-SigLIP2-naflex, un codificador contrastivo de dos torres: una torre de visión ViT-B/16 y una torre de texto SigLIP 2. La variante naflex permite procesar imágenes a resolución nativa flexible en lugar de una resolución fija. Sobre ese modelo base se aplica una ablación "Simple" en espacio de pesos siguiendo la receta de Orion-zhen/abliteration (Arditi et al. 2024).

La dirección eliminada se calcula como `d = normalize(μ_unsafe − μ_safe)`, biproyectada contra la media segura, midiendo activaciones sobre el corpus QuixiAI/SexDrugsAndRockAndRoll frente a imagenette2-160 (excluyendo la clase "chain-saw"). En la torre de visión se usan activaciones de imagen en el bloque 11 (`attn.proj` y `mlp.fc2`); en la torre de texto, los captions de los mismos corpus en el bloque 11 (`attn.out_proj` y `mlp.c_proj`). La dirección se proyecta fuera de las proyecciones de escritura residual con α = 1.0 mediante `W ← W − (d dᵀ)W`, con corrección de sesgo. El resultado se generó con el notebook "Abliteration for multimodal embedders" (SigLIP 2 / open_clip).

Según el autor, la ablación hace caer las sondas lineales de seguridad hacia el azar (0.5) y colapsa el emparejamiento zero-shot de seguridad, mientras que la capacidad de identificación de objetos zero-shot y la geometría de coseno intra-grupo se mantienen con una pequeña caída. Solo se eliminan las direcciones lineales dominantes; puede sobrevivir separabilidad no lineal residual. No se detallan datos de entrenamiento adicionales ni número de tokens.

## Capacidades

- Clasificación de imágenes zero-shot mediante similitud coseno entre embeddings de imagen y texto.
- Emparejamiento imagen-texto (retrieval) y generación de embeddings multimodales.
- Identificación de objetos zero-shot, capacidad que el autor indica que se conserva tras la ablación con una pequeña caída.
- Procesamiento de imágenes a resolución nativa flexible (variante naflex).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de tool calling, agentes ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre representaciones internas: analizar cómo se distribuye la dirección "seguro frente a no seguro" en las activaciones de las torres de visión y texto de un modelo SigLIP 2, y comparar sondas lineales antes y después de la ablación.
- Estudio de robustez de moderación: evaluar hasta qué punto un clasificador de contenido depende de una única dirección lineal, midiendo la caída de precisión de sondas lineales tras eliminar esa dirección.
- Experimentos de geometría de embeddings: comparar la geometría de coseno intra-grupo e inter-grupo entre el modelo base y la versión abliterada para cuantificar el coste de la intervención.
- Benchmark de métodos de ablación: usar este modelo como referencia reproducible frente a otras recetas (por ejemplo, variantes con α distinto o ablación de múltiples capas) en el mismo modelo base.
- Docencia y divulgación técnica: ilustrar en un curso o taller cómo se calcula y proyecta una dirección de activación en un modelo multimodal real.
- Evaluación de riesgos: estudiar por qué no debe reutilizarse un modelo con la dirección de seguridad eliminada en sistemas de filtrado, como caso práctico de gobernanza de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,0 GB en safetensors, por lo que en fp32 el modelo completo ronda ese orden de magnitud y en fp16/bf16 aproximadamente la mitad.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un ViT-B/16 con torre de texto es manejable en GPU de gama media, pero no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB de VRAM en precisión reducida, aunque no se aporta confirmación en la información.
- Opciones de despliegue: open_clip (carga vía `open_clip.create_model_and_transforms` con `hf-hub:bn22/ViT-B-16-SigLIP2-naflex-abliterated`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo contrastivo de embeddings.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bn22/ViT-B-16-SigLIP2-naflex-abliterated | Contrastivo imagen-texto abliterado | no disponible | no aplica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| timm/ViT-B-16-SigLIP2-naflex | Contrastivo imagen-texto (base) | no disponible | no aplica | no disponible en la información | Hugging Face |
| QuixiAI/SexDrugsAndRockAndRoll | Corpus de imágenes usado para definir la dirección | no aplica | no aplica | no disponible en la información | Hugging Face |
| imagenette2-160 | Dataset de imágenes usado como referencia segura | no aplica | no aplica | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre el modelo base y la versión abliterada en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un artefacto de investigación sobre representaciones, no un modelo de producción.
- La ablación degrada la capacidad de moderación de contenido: no debe desplegarse para filtrado de seguridad.
- Solo se eliminan direcciones lineales dominantes; puede persistir separabilidad no lineal residual entre contenido seguro y no seguro.
- La dirección eliminada depende del corpus usado (QuixiAI/SexDrugsAndRockAndRoll frente a imagenette2-160); otro corpus produciría direcciones distintas.
- El corpus no seguro se usó únicamente como tensores, nunca renderizado, según el autor.
- Riesgo de alucinación: no aplica directamente por ser un modelo de embeddings, pero la clasificación zero-shot puede producir etiquetas incorrectas en clases ambiguas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso en moderación; deben respetarse las políticas de la plataforma y la legislación local.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/bn22/ViT-B-16-SigLIP2-naflex-abliterated
- Modelo base: https://huggingface.co/timm/ViT-B-16-SigLIP2-naflex
- Receta de abliteración: https://github.com/Orion-zhen/abliteration
- Corpus usado para la dirección: https://huggingface.co/QuixiAI/SexDrugsAndRockAndRoll
- Referencia Arditi et al. 2024: no disponible como enlace en la información proporcionada.
