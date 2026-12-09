# bluesky6486/eqc-qwen35-target-gptq-w4a16-g128

## Resumen

Este repositorio contiene una reproducción independiente de la receta de cuantización del modelo objetivo del reto AdaptFM Efficient Qwen Challenge (ICML'26), ganado por el equipo que documentó su receta en el repositorio `sai-samarth/qwen35-4b-fast-inference`. Se trata de un checkpoint del modelo Qwen3.5-4B (4.205.751.296 parámetros) cuantizado con GPTQ en configuración W4A16 con `group_size=128`, generado con la herramienta `llm-compressor` y empaquetado en formato `compressed-tensors` (`pack-quantized`).

El autor, bluesky6486, aclara que este checkpoint no es el que produjo las cifras de latencia publicadas en su repositorio `eqc-optimization` (esas se obtuvieron con la imagen Docker del equipo ganador y su cuantización original). Este es un trabajo desde cero, construido para una línea de exploración paralela centrada en destilación on-policy y reentrenamiento de drafters para decodificación especulativa.

Su relevancia es acotada pero específica: sirve como referencia reproducible de una receta de cuantización de precisión mixta (4 bits en pesos, 16 bits en activaciones) aplicada a un modelo de 4B, útil para quienes quieran replicar el pipeline de compresión con `llm-compressor` o experimentar con inferencia acelerada sobre Qwen3.5-4B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), cuantizado con GPTQ |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ W4A16, `group_size=128`, formato `compressed-tensors` (`pack-quantized`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizado, empaquetado con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer de 4.205.751.296 parámetros. Sobre él se aplica una cuantización post-entrenamiento GPTQ con pesos de 4 bits y activaciones de 16 bits (W4A16), agrupando los parámetros en grupos de 128 para calcular escalas de cuantización. El resultado se empaqueta en el formato `pack-quantized` de la librería `compressed-tensors`, que permite cargar los pesos cuantizados directamente en frameworks compatibles.

La receta concreta se implementó con `llm-compressor` siguiendo los hiperparámetros documentados por el equipo ganador del reto (GPTQModifier, W4A16, `group_size=128`); el repositorio incluye el archivo `recipe.yaml` con la receta exacta utilizada. No se dispone de información sobre el dataset de calibración, el número de muestras empleadas ni si hubo etapas adicionales de ajuste o alineación más allá de la cuantización del checkpoint base. No se documentan innovaciones arquitectónicas propias: la contribución es exclusivamente el proceso de compresión.

## Capacidades

- Las capacidades funcionales heredan las del modelo base Qwen3.5-4B, pero no están documentadas en la información disponible.
- Generación de texto y razonamiento: presumiblemente conservadas tras la cuantización, sin datos de evaluación que lo confirmen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de recetas de cuantización: sirve como referencia práctica para validar un pipeline GPTQ W4A16 con `group_size=128` sobre un transformer de 4B usando `llm-compressor`, comparando el `recipe.yaml` incluido con implementaciones propias.
- Investigación en destilación on-policy: el autor indica que el checkpoint se construyó para una línea de exploración de destilación on-policy y reentrenamiento de drafters, por lo que encaja como modelo objetivo en experimentos de decodificación especulativa.
- Despliegue con memoria reducida: al ocupar 3,1 GB en el repositorio, permite servir un modelo de 4B en GPUs con VRAM limitada donde la versión en FP16 no cabría con holgura.
- Evaluación de degradación por cuantización: útil para medir la pérdida de calidad frente al Qwen3.5-4B original en tareas concretas antes de adoptar W4A16 en producción.
- Prototipado de pipelines de inferencia acelerada: como pieza de un stack que combine cuantización de pesos con decodificación especulativa para reducir latencia.
- Estudio comparativo de formatos: permite comparar el formato `pack-quantized` de compressed-tensors frente a alternativas como GGUF o AWQ en términos de velocidad de carga y compatibilidad con frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni cifras de latencia o throughput para este checkpoint; además, el autor aclara explícitamente que las cifras de latencia publicadas en `eqc-optimization` corresponden a otro checkpoint y no a este.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para los pesos cuantizados (W4A16), más el overhead de activaciones y caché KV, que depende de la longitud de contexto y del tamaño de lote; no se dispone de cifras medidas.
- GPU recomendadas: no documentadas. Por tamaño, cualquier GPU con al menos 8 GB de VRAM debería poder cargar el modelo en W4A16.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores, aunque no hay confirmación del autor.
- Opciones de despliegue: el formato `compressed-tensors` es compatible con vLLM y con el ecosistema de `llm-compressor`; no se documenta soporte para llama.cpp u Ollama, que requerirían conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bluesky6486/eqc-qwen35-target-gptq-w4a16-g128 | 4.205.751.296 | no disponible | GPTQ W4A16, g128 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible | FP16/BF16 (original) | Apache-2.0 (según modelo base) | Hugging Face |
| Checkpoint del equipo ganador del reto | no disponible | no disponible | GPTQ W4A16, g128 | no disponible | no publicado como checkpoint |

La comparación con alternativas de la misma categoría (otros checkpoints cuantizados de Qwen3.5-4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización a 4 bits, es esperable cierta degradación de calidad frente al modelo base en tareas sensibles a la precisión numérica (matemáticas, código), aunque no se han publicado mediciones que la cuantifiquen.
- El autor advierte que este checkpoint no es el utilizado para las cifras de latencia publicadas en su repositorio `eqc-optimization`; no debe citarse como responsable de esos resultados.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma o contexto más allá de las heredadas del modelo base, que no se detallan.
- La licencia es Apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B antes de desplegarlo en producción.
- El repositorio no incluye una model card con evaluación de calidad, dataset de calibración ni instrucciones de uso; su adopción en producción exigiría una validación propia.
- El formato `compressed-tensors` limita la portabilidad: no es directamente utilizable en herramientas que esperan GGUF u otros formatos sin conversión previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bluesky6486/eqc-qwen35-target-gptq-w4a16-g128
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del equipo ganador con la receta: https://github.com/sai-samarth/qwen35-4b-fast-inference
- Write-up del autor: https://github.com/bluesky0418/eqc-optimization
