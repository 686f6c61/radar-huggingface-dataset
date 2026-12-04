# Chungulus/Qwen4-35B-A3B-Q4_K_S-GGUF

## Resumen

Qwen4-35B-A3B-Q4_K_S-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una conversión directa realizada con llama.cpp sobre los pesos originales de Qwen, en concreto la variante Q4_K_S, que reduce el peso del modelo manteniendo un equilibrio razonable entre tamaño en disco y calidad de inferencia. El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts), desarrollado por el equipo Qwen (Alibaba), con 35 mil millones de parámetros nominales de los que aproximadamente 3 mil millones se activan por token, según indica el sufijo A3B del nombre.

El interés de esta publicación radica en que permite ejecutar localmente un modelo multimodal de gran tamaño en hardware de consumo mediante llama.cpp, sin necesidad de infraestructura de GPU de datacenter. Al estar cuantizado a Q4_K_S, el peso total se reparte en cuatro shards GGUF más un fichero separado para los embeddings n-gram del modelo original y un proyector multimodal (mmproj) en F16 para entrada de imágenes.

La licencia Apache 2.0 del modelo base se mantiene en esta cuantización, lo que facilita su uso comercial y su integración en pipelines propios. No obstante, la información publicada por el autor es mínima: no se detallan idiomas, benchmarks ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (según safetensors del modelo base); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S (esta publicación); el modelo base admite otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards Q4_K_S, fichero PLE Q5_0, mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto y salida texto. El nombre indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La cuantización publicada conserva la estructura de pesos del modelo original y añade un fichero independiente para los embeddings n-gram (PLE, *positional language embeddings* o similar según la nomenclatura del autor), lo que permite colocarlos en disco de forma separada y gestionar la memoria de forma más flexible.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El proceso de cuantización se realizó con llama.cpp (commit 59b7165) y el autor indica que verificó las codificaciones de tensores, la estructura de ficheros y los digests SHA-256, además de ejecutar una prueba corta de generación de texto con éxito.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen4.
- Entrada multimodal de imágenes mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf` y el flag `--image` de llama.cpp.
- Modo de razonamiento activable o desactivable con `--reasoning on|off` en llama-cli.
- Soporte de contexto largo (longitud exacta no disponible).
- Capacidades multilingües no detalladas en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.

## Casos de uso

- Inferencia local de un modelo multimodal de gran tamaño: gracias al formato GGUF y a la cuantización Q4_K_S, se puede ejecutar en estaciones de trabajo con GPU de consumo o incluso en CPU con suficiente RAM, usando llama.cpp como runtime.
- Análisis de imágenes en local: con el proyector mmproj en F16 se pueden procesar capturas, diagramas o fotografías sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de asistentes conversacionales: el modelo permite conversaciones multi-turno con contexto amplio, útil para validar productos antes de escalar a infraestructura dedicada.
- Investigación y evaluación de cuantizaciones: esta publicación sirve para comparar la calidad de Q4_K_S frente a otras cuantizaciones del mismo modelo base en tareas de texto e imagen.
- Despliegue en pipelines de CI/CD: la separación del fichero PLE y los shards permite integrar el modelo en flujos automatizados con llama.cpp o herramientas compatibles.
- Generación de documentación técnica a partir de capturas o diagramas: el modelo puede describir imágenes y redactar texto asociado, útil para equipos que documentan sistemas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 35,1 GB en total, repartidos entre los cuatro shards Q4_K_S, el fichero PLE en Q5_0 y el mmproj en F16. Para cargar el modelo completo en GPU se necesitan al menos ~36-40 GB de VRAM, dependiendo del backend y del contexto configurado.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o dos RTX 4090 (24 GB cada una) con reparto de capas entre GPUs.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) con todos los shards; sí es posible con offloading parcial a RAM o con configuraciones mixtas CPU+GPU en llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (previa importación del GGUF), y otros runtimes compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original sin cuantizar |
| Qwen4-35B-A3B-Q4_K_S-GGUF (esta publicación) | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_S | Cuantización para llama.cpp |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización Q4_K_S introduce pérdida de precisión respecto a los pesos originales; la degradación exacta en tareas multimodales y de razonamiento no está medida en la información disponible.
- El autor no publica benchmarks ni evaluaciones comparativas, por lo que no se puede verificar el impacto de la cuantización en la calidad.
- No se detallan los idiomas soportados ni el comportamiento en castellano.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta publicación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente y sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales.
- El uso de `--reasoning off` en el ejemplo del autor sugiere que el modo de razonamiento puede consumir muchos tokens; en producción conviene medir el coste por consulta.
- No se confirma soporte de tool calling ni de agentes multi-paso en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q4_K_S-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
