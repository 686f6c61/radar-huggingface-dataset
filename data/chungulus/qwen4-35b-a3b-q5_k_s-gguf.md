# Chungulus/Qwen4-35B-A3B-Q5_K_S-GGUF

## Resumen

Qwen4-35B-A3B-Q5_K_S-GGUF es una cuantización en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una conversión directa realizada con llama.cpp que preserva la arquitectura original del modelo base, un transformer de tipo mezcla de expertos (MoE) con capacidades de entrada de imagen y texto, tal como indica su pipeline `image-text-to-text`. El repositorio tiene un tamaño de 40,5 GB y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 desarrollada por Alibaba (equipo Qwen). La nomenclatura "35B-A3B" sugiere 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, aunque los datos reales de safetensors del repositorio cuantizado declaran 20.480.458.752 parámetros, una discrepancia que conviene tener en cuenta. La cuantización Q5_K_S busca un equilibrio entre calidad y tamaño, siendo adecuada para despliegue en hardware con VRAM limitada mediante llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de gran tamaño con cuantización de 5 bits, lo que facilita su uso en entornos sin GPUs de datacenter. No obstante, la información publicada por el autor es muy escasa: no se detallan benchmarks, idiomas soportados ni composición del entrenamiento, por lo que muchos apartados quedan marcados como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (según pipeline del modelo base) |
| Parámetros totales | 20.480.458.752 (dato real de safetensors del repo cuantizado); la nomenclatura del modelo base indica 35B, discrepancia no aclarada |
| Parámetros activos | Aproximadamente 3B según la nomenclatura "A3B" del modelo base (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_S (GGUF); el mmproj se distribuye en F16; existe un shard PLE en Q5_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards principales + shard PLE independiente + mmproj F16) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base más allá de su naturaleza multimodal (imagen-texto) y su condición de MoE inferida por la nomenclatura. El repositorio cuantizado incluye un "n-gram embedding" original de Qwen4 almacenado en un fichero propio (PLE, presumiblemente "prompt lookup embedding" o similar), lo que permite colocarlo de forma independiente en disco. Esta es una particularidad técnica destacable: el shard PLE se separa del resto de pesos para facilitar la gestión de memoria y almacenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La cuantización se realizó con llama.cpp en un commit concreto, y el autor afirma haber verificado todas las codificaciones de tensores, la estructura de ficheros y los digests SHA-256, además de una prueba corta de generación de texto.

## Capacidades

- Generación de texto y razonamiento, según las capacidades del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Entrada multimodal imagen-texto: soporta imágenes mediante el fichero `mmproj-Qwen4-35B-A3B-F16.gguf` y el flag `--image` de llama-cli.
- Modo de razonamiento configurable: la model card menciona el flag `--reasoning off`, lo que indica que el modelo base incorpora etiquetas think y un modo de razonamiento activable.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local de un modelo multimodal en estaciones de trabajo: gracias al formato GGUF y a la cuantización Q5_K_S, se puede ejecutar con llama.cpp en equipos con VRAM moderada, enviando imágenes junto a prompts de texto para tareas de descripción o análisis visual.
- Análisis de documentos con imágenes: el modelo puede procesar capturas, diagramas o figuras junto a preguntas en texto, útil para extracción de información de informes técnicos o material educativo.
- Prototipado de asistentes conversacionales con contexto visual: al ser un modelo imagen-texto, permite construir demos de chat que acepten imágenes del usuario y respondan en lenguaje natural, sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el shard PLE independiente y la separación de ficheros facilitan experimentar con distintas colocaciones en disco y medir el impacto en latencia y calidad frente al modelo base en precisión completa.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, lo que habilita su integración en productos propietarios sin obligaciones de copyleft.
- Investigación en eficiencia de MoE: al ser un modelo de mezcla de expertos con pocos parámetros activos, sirve para estudiar el equilibrio entre calidad y coste computacional en inferencia local con llama.cpp.
- Generación de texto con razonamiento desactivable: el flag `--reasoning off` permite alternar entre respuestas directas y respuestas con etiquetas think, útil para comparar latencia y calidad en pipelines de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que se superó una "prueba corta de generación de texto" con llama.cpp, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 40,5 GB en disco; con cuantización Q5_K_S se necesita aproximadamente esa cantidad de VRAM para cargar todos los shards en GPU, aunque el shard PLE independiente y el mmproj pueden colocarse en disco o en RAM según la configuración de llama.cpp.
- GPU recomendadas: para carga completa en GPU se requieren tarjetas con 48 GB o más (A6000, A100 80 GB, H100). Con offloading parcial a CPU es posible usar GPUs de 24 GB (RTX 4090, RTX 3090) manteniendo parte de las capas en RAM del sistema.
- ¿Cabe en GPU de consumo? No de forma completa en tarjetas de 24 GB; sí con offloading parcial o en configuraciones con 32 GB o más (RTX 5090, si está disponible).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio, siempre que soporten la arquitectura Qwen4 y el shard PLE independiente. vLLM y TGI no se mencionan en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B (según nomenclatura) | no disponible | Apache 2.0 | safetensors | Modelo original en precisión completa; referencia de calidad |
| Qwen4-35B-A3B-Q5_K_S-GGUF (este) | 20,48B (safetensors del repo) | no disponible | Apache 2.0 | GGUF Q5_K_S | Cuantización de 5 bits para inferencia local |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría (mismo tamaño o misma tarea) en términos de rendimiento medido.

## Limitaciones y advertencias

- Discrepancia de parámetros: la nomenclatura del modelo base indica 35B, pero los safetensors del repositorio cuantizado declaran 20,48B; no se aclara si se debe a la cuantización, a un error de etiquetado o a otra causa.
- Información muy escasa: no se documentan idiomas, contexto, benchmarks ni composición del entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos sobre tasas de alucinación en este modelo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y la licencia del modelo base por si hubiera condiciones adicionales.
- Dependencia de llama.cpp: el shard PLE independiente y el mmproj requieren versiones de llama.cpp compatibles con la arquitectura Qwen4; versiones antiguas pueden no cargar el modelo.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q5_K_S-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado para la cuantización: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
