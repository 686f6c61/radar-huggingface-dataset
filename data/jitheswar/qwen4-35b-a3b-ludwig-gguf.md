# Jitheswar/Qwen4-35B-A3B-Ludwig-GGUF

## Resumen

Qwen4-35B-A3B-Ludwig-GGUF es una cuantización en formato GGUF de una modificación del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jitheswar. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje (pipeline image-text-to-text), diseñado para generación de texto, razonamiento, código y procesamiento de imágenes. La modificación aplicada, denominada Heretic, elimina el comportamiento de rechazo (refusal) mediante una técnica de ablación en el espacio de pesos sin entrenamiento adicional, conocida como PASTE.

La relevancia de esta ficha radica en que combina dos aspectos: por un lado, las capacidades multimodales y de razonamiento de un modelo MoE de gran tamaño; por otro, una alteración deliberada del comportamiento de seguridad que elimina las salvaguardas del modelo original. Esto lo hace útil para investigación sobre alineación y para casos donde se requiere un modelo sin restricciones de rechazo, pero también introduce riesgos importantes que deben evaluarse antes de cualquier uso en producción.

El modelo se distribuye bajo licencia Apache 2.0, con cuantizaciones que van desde Q8_0 hasta IQ1_M, lo que permite su despliegue en hardware muy diverso, desde GPUs de consumo hasta servidores de alta gama. No se han publicado resultados de benchmarks en la información disponible, y la model card indica explícitamente que las evaluaciones están pendientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), vision-language |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ2_M, IQ2_XXS, IQ1_M |
| Idiomas soportados | inglés, telugu, hindi, chino, español, francés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); BF16 para el checkpoint fusionado original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 mil millones de parámetros totales y 3 mil millones activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación elevada. Incorpora capacidades de visión y lenguaje, lo que permite procesar entradas de imagen y texto de forma conjunta. La model card no detalla la composición del dataset de entrenamiento original ni el número de tokens utilizados, por lo que estos datos no están disponibles.

La modificación Heretic se aplicó sobre los pesos originales en BF16 sin entrenamiento adicional, mediante una técnica de ablación arbitraria de rango (ARA) denominada PASTE. Se realizó una búsqueda multiobjetivo con Optuna TPE durante 200 ensayos, minimizando simultáneamente la tasa de rechazo y la divergencia KL respecto al modelo original. Los parámetros de la ablación incluyen `preserve_row_magnitudes=true`, `lora_rank=64`, `n_optimization_steps=8`, `max_iter=25` y semilla 42. El checkpoint resultante de la mejor frontera de Pareto se exportó fusionado en BF16, y las cuantizaciones GGUF se generaron posteriormente de forma independiente usando un corpus de calibración imatrix que abarca razonamiento, código y cinco idiomas.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think) según el modelo base.
- Generación de código y resolución de problemas matemáticos.
- Procesamiento de imágenes y texto de forma conjunta (image-text-to-text), con capacidad de describir y razonar sobre contenido visual.
- Soporte multilingüe en inglés, telugu, hindi, chino, español y francés, según la model card.
- Generación MoE con activación eficiente de expertos.
- Comportamiento de rechazo eliminado mediante ablación de pesos, lo que permite respuestas sin las restricciones de seguridad del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de pesos afecta al comportamiento de rechazo y a la calidad general, comparando las respuestas con el modelo original para analizar la frontera entre capacidad y seguridad.
- Generación de contenido creativo sin restricciones: para proyectos de escritura, guiones o narrativa donde se requiere un modelo que no rechace temas sensibles, con la advertencia de revisión humana posterior.
- Análisis de imágenes en entornos controlados: el pipeline image-text-to-text permite describir y razonar sobre imágenes en aplicaciones de investigación, como análisis de documentos visuales o datasets de imágenes.
- Evaluación comparativa de cuantizaciones: al ofrecer desde Q8_0 hasta IQ1_M, permite estudiar el impacto de la cuantización en la calidad de un modelo MoE multimodal de 35B, útil para investigaciones sobre eficiencia de inferencia.
- Despliegue en hardware de consumo: las cuantizaciones bajas (IQ2, IQ3) permiten ejecutar un modelo de 35B en GPUs con VRAM limitada, adecuado para prototipado y experimentación local.
- Procesamiento multilingüe en seis idiomas: para tareas de traducción, generación o análisis en inglés, telugu, hindi, chino, español y francés, aprovechando la cobertura lingüística declarada.
- Generación de código en pipelines de desarrollo: aunque no se confirma tool calling, el modelo base está orientado a código y puede integrarse en asistentes de programación con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Benchmarks pending" y remite a un archivo `benchmarks/capability_benchmark.json` en el repositorio, pero no se proporcionan cifras en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 35B en GGUF, Q8_0 requiere aproximadamente 37-40 GB; Q6_K unos 28-30 GB; Q5_K_M unos 24-26 GB; Q4_K_M unos 20-22 GB; IQ4_XS unos 18-20 GB; IQ3_M unos 15-17 GB; IQ2_M unos 12-14 GB; IQ2_XXS unos 10-12 GB; IQ1_M unos 9-11 GB. Estas cifras son estimaciones basadas en el tamaño del modelo y deben verificarse con la implementación concreta.
- GPU recomendadas: A100 80GB o H100 para Q8_0 sin compromisos; A100 40GB o RTX 4090 24GB para Q5_K_M y Q4_K_M; RTX 3090 24GB o RTX 4080 16GB para cuantizaciones IQ4 e IQ3.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ3_M o inferiores en GPUs de 16-24 GB; las cuantizaciones IQ2 e IQ1 permiten su uso en GPUs de 10-12 GB con posible offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la model card menciona `endpoints_compatible`. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ludwig-GGUF (este) | 35B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | BF16 |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada. La comparación principal es con el modelo base Qwen4-35B-A3B, del que este se diferencia únicamente por la ablación Heretic y la cuantización GGUF.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el comportamiento de rechazo, por lo que puede generar contenido inseguro, ofensivo o dañino. La model card advierte explícitamente sobre este riesgo.
- No se realizó fine-tuning con datos dañinos; la modificación es exclusivamente en el espacio de pesos mediante ablación sin entrenamiento, pero el efecto sobre la seguridad es real.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una modificación de pesos, puede alterar la calibración del modelo original.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los idiomas declarados son seis, pero no se especifica su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas puede incumplir políticas de plataformas o normativas locales; se recomienda revisión legal.
- Las cuantizaciones bajas (IQ2, IQ1) pueden degradar notablemente la calidad, especialmente en tareas de razonamiento y visión.
- No hay benchmarks publicados que permitan validar la preservación de capacidades tras la ablación; la model card solo indica que se ejercitaron lado a lado con el original.
- El modelo fue creado por un autor individual (Jitheswar) con 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jitheswar/Qwen4-35B-A3B-Ludwig-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic (fork comunitario): https://github.com/Vinay-Umrethe/heretic
- Repositorio Heretic original: https://github.com/p-e-w/heretic
