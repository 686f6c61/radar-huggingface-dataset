# MVRL/Sat2Cap

## Resumen

Sat2Cap es un modelo de visión por computador desarrollado por el Multimodal Vision Research Laboratory (MVRL) de la Universidad de Washington en San Luis, presentado en el workshop EarthVision 2024 (IEEE/ISPRS), donde obtuvo el premio al mejor artículo. Su propósito es generar descripciones textuales detalladas y de grano fino a partir de imágenes de satélite, una tarea conocida como *remote sensing image captioning* o mapeo de descripciones textuales sobre imágenes aéreas.

El modelo se publica como pesos para la librería `transformers` con arquitectura `clip_vision_model`, lo que indica que se apoya en un codificador visual tipo CLIP para extraer representaciones de las imágenes satelitales y un decodificador de texto para producir las descripciones. El repositorio ocupa aproximadamente 0,7 GB y contiene 87.849.216 parámetros, lo que lo sitúa en la categoría de modelos de tamaño medio, aptos para inferencia en GPU de consumo.

Su relevancia actual radica en que aborda una tarea con aplicaciones directas en teledetección, cartografía automática y análisis geoespacial, donde la generación de descripciones textuales precisas y granulares de escenas satelitales permite indexar, buscar y resumir grandes volúmenes de imagery. El modelo se distribuye con código abierto en GitHub y está asociado al artículo arXiv:2307.15904.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `clip_vision_model` (codificador visual tipo CLIP con decodificador de texto) |
| Parametros totales | 87.849.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,7 GB |
| Descargas en Hugging Face | 1.487 |
| Likes | 1 |

## Arquitectura y entrenamiento

Sat2Cap se implementa sobre la arquitectura `clip_vision_model` de la librería `transformers`, lo que implica un codificador visual basado en CLIP para procesar las imágenes de satélite y un módulo de generación de texto que produce descripciones. El artículo asociado (arXiv:2307.15904) describe la tarea como el mapeo de descripciones textuales de grano fino desde imágenes satelitales, es decir, no solo etiquetas de clase sino frases descriptivas detalladas de la escena.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de la combinación codificador visual CLIP más decodificador de texto. Para obtener esos detalles sería necesario consultar el artículo y el repositorio de código del proyecto.

## Capacidades

- Generación de descripciones textuales de grano fino a partir de imágenes de satélite.
- Codificación visual de imágenes aéreas mediante un codificador tipo CLIP.
- Tarea de *image captioning* especializada en teledetección (remote sensing).
- No se ha documentado soporte de tool calling, function calling ni de agentes.
- No se ha documentado capacidad multilingüe específica; los idiomas soportados figuran como no disponibles.
- No se ha documentado modo de razonamiento (*thinking mode*), visión general, audio ni otras modalidades más allá de la imagen satelital de entrada.

## Casos de uso

- Indexación y búsqueda semántica de imagery satelital: el modelo genera descripciones textuales de escenas que pueden almacenarse en un índice de búsqueda, permitiendo consultas en lenguaje natural sobre catálogos de imágenes de satélite sin etiquetado manual previo.
- Cartografía automática asistida: a partir de imágenes aéreas, el modelo produce descripciones que ayudan a identificar elementos del terreno (edificios, carreteras, vegetación) y a documentar mapas de forma semiautomática.
- Análisis de cambios urbanos: al describir escenas de una misma zona en distintas fechas, las descripciones generadas pueden compararse para detectar cambios en el uso del suelo o en la infraestructura.
- Generación de metadatos para archivos de teledetección: bibliotecas y agencias que almacenan grandes volúmenes de imágenes satelitales pueden enriquecer sus catálogos con descripciones textuales generadas automáticamente.
- Investigación en visión multimodal geoespacial: el modelo sirve como línea base reproducible (con código y pesos abiertos) para experimentos de captioning en teledetección y para comparar con otros enfoques.
- Monitorización medioambiental: descripciones automáticas de escenas pueden apoyar la detección de incendios, deforestación o cambios en masas de agua, siempre con revisión humana por el riesgo de alucinación.
- Docencia y divulgación: al estar disponible en `transformers` con pesos safetensors, es adecuado para demostraciones prácticas de captioning satelital en cursos de visión por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo tiene 87,8 millones de parámetros y un repositorio de 0,7 GB en safetensors, por lo que la inferencia en precisión completa (fp32) requiere aproximadamente 0,35 GB de pesos más el overhead de activaciones; en fp16/bf16 el peso ronda los 0,18 GB.
- Cabe holgadamente en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en GPUs de datacenter (A100, H100) sin necesidad de paralelismo.
- También es viable su ejecución en CPU para inferencia por lotes pequeños, dado el tamaño moderado del modelo.
- Opciones de despliegue: al cargarse con `transformers`, puede servirse mediante pipelines de Hugging Face, TGI o envoltorios propios; no se ha documentado compatibilidad con llama.cpp, Ollama o vLLM en la información disponible.
- No se dispone de datos de latencia ni throughput estimados en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría de *remote sensing image captioning* incluye enfoques basados en CLIP y en modelos de visión-lenguaje, pero no se han aportado datos de rendimiento ni especificaciones de alternativas en la información disponible para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, por lo que el uso comercial debe verificarse antes de adoptar el modelo en producción.
- Los idiomas soportados no están documentados; se desconoce si las descripciones generadas son únicamente en inglés.
- La longitud de contexto y los tipos de cuantización no están documentados.
- Al ser un modelo de generación de texto a partir de imágenes, existe riesgo de alucinación: puede describir elementos ausentes en la escena satelital, por lo que conviene validar sus salidas en aplicaciones críticas.
- No se han documentado sesgos específicos, pero al entrenarse presumiblemente sobre datasets de teledetección, puede heredar sesgos geográficos y de cobertura de las regiones representadas en esos datos.
- El modelo está especializado en imágenes de satélite; su uso fuera de ese dominio no está respaldado por la documentación.
- No se ha documentado soporte de tool calling ni de agentes, por lo que no debe asumirse su integración en pipelines agénticos sin validación previa.
- El número de descargas y likes es bajo, lo que sugiere una adopción limitada y menos validación comunitaria que modelos más populares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MVRL/Sat2Cap
- Artículo (arXiv): https://arxiv.org/abs/2307.15904
- Código en GitHub: https://github.com/mvrl/Sat2Cap
- Laboratorio (MVRL): https://mvrl.washu.edu
