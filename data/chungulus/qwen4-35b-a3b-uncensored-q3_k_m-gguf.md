# Chungulus/Qwen4-35B-A3B-Uncensored-Q3_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q3_K_M-GGUF es una cuantización en formato GGUF del modelo multimodal OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante "uncensored" (sin el ajuste de seguridad habitual) de la familia Qwen4, con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según indica el propio nombre del modelo. El pipeline declarado es image-text-to-text, lo que confirma capacidades de visión además de generación de texto.

La relevancia de esta ficha reside en su formato: al ser un GGUF cuantizado en Q3_K_M, está pensado para ejecutarse con llama.cpp en hardware de consumo, reduciendo drásticamente los requisitos de VRAM frente al modelo original en precisión completa. Incluye además artefactos separados para el proyector multimodal (mmproj) y para el embedding n-gram original de Qwen4, lo que permite una colocación flexible en disco y memoria.

Conviene señalar que el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y que buena parte de los metadatos (idiomas, benchmarks, composición del dataset de entrenamiento) no están disponibles en la información proporcionada. Los datos de parámetros totales reales en safetensors (20.480.458.752) no coinciden con el "35B" del nombre, lo que sugiere que la nomenclatura comercial del modelo base no refleja el recuento exacto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 20.480.458.752 (safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (este repositorio); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 3 archivos), mas mmproj F16 y embedding n-gram en Q4_0 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4, con un total nominal de 35.000 millones de parámetros y alrededor de 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos MoE eficientes en cómputo de inferencia. El pipeline image-text-to-text indica que incorpora un codificador visual y un proyector multimodal, empaquetado aquí como un archivo mmproj independiente en precisión F16. Una particularidad destacable es la inclusión del embedding n-gram original de Qwen4 en un archivo propio cuantizado en Q4_0, lo que permite cargarlo de forma separada mediante el flag `--shard` de llama-cli.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El calificativo "Uncensored" sugiere que el modelo base fue sometido a un proceso de eliminación o atenuación de los ajustes de seguridad, pero no se detalla la metodología. La cuantización Q3_K_M se generó directamente con llama.cpp (commit 59b7165) y el autor afirma haber verificado todas las codificaciones de tensores, la estructura de archivos y los digests SHA-256 subidos.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto combinados (image-text-to-text): acepta entradas visuales mediante el proyector mmproj.
- Modo de razonamiento explícito, desactivable con el flag `--reasoning off` en llama-cli (etiquetas think).
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Al ser una variante "uncensored", se espera una menor resistencia a generar contenido que los modelos alineados rechazarían, aunque no se documenta el alcance exacto.

## Casos de uso

- Inferencia local en hardware de consumo: la cuantización Q3_K_M reduce el peso a aproximadamente 29,4 GB en disco (repartido en tres shards), lo que permite ejecutar un MoE de 35B nominales en estaciones de trabajo con GPU de 24 GB o en configuraciones con offloading a CPU.
- Análisis de imágenes con descripción textual: usando `--mmproj` y `--image`, el modelo puede procesar fotografías y generar descripciones, útil para prototipos de accesibilidad o etiquetado semiautomático.
- Experimentación con modelos sin alineación: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar esta variante para comparar respuestas frente a la versión alineada.
- Despliegue en pipelines de llama.cpp: integrable en scripts y servicios que ya usan llama-cli o llama-server, con control fino sobre shards y offloading de capas.
- Prototipado rápido de asistentes multimodales: al caber en un solo equipo, permite iterar sobre prompts y flujos sin depender de APIs externas.
- Evaluación de cuantizaciones: sirve como referencia para medir la degradación de calidad de Q3_K_M frente a precisiones mayores en tareas de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,4 GB en disco; con la cuantización Q3_K_M y el mmproj F16 más el embedding n-gram Q4_0, se requiere aproximadamente 26-30 GB de memoria total, repartible entre VRAM y RAM.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada o configuraciones multi-GPU. En una RTX 4090 (24 GB) sería necesario offloading parcial a CPU.
- Cabe en GPU de consumo: sí, con offloading parcial; en GPUs de 24 GB (RTX 3090/4090) o 16 GB (RTX 4080) habrá que descargar capas a RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión entornos compatibles con GGUF como Ollama o LM Studio, aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q3_K_M (este) | 35B nominales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante sin alinear, multimodal |
| Modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales / ~3B activos | no disponible | Apache 2.0 | safetensors | Precisión completa, referencia de calidad |
| Otras cuantizaciones del mismo base | 35B nominales / ~3B activos | no disponible | Apache 2.0 | GGUF | Q4, Q5, Q8 no confirmadas en la información disponible |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El calificativo "uncensored" implica que el modelo puede generar contenido sensible, ofensivo o ilegal sin los filtros habituales; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación, agravado por la cuantización Q3_K_M, que degrada la calidad respecto a precisiones mayores.
- La cuantización Q3_K_M puede afectar especialmente a tareas de razonamiento y visión; no se documenta la pérdida de calidad.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar su comportamiento en contextos largos o multilingües.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria ni evidencia de uso en producción.
- Los parámetros totales reales (20,48B) no coinciden con el "35B" del nombre, lo que puede inducir a error en el dimensionamiento de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- llama.cpp: https://github.com/ggml-org/llama.cpp
