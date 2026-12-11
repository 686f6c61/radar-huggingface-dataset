# empiriolabsai/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario empiriolabsai. Se ha generado con NVIDIA Model Optimizer, la herramienta de compresión y cuantización de NVIDIA, aplicando una combinación de formatos NVFP4 (4 bits en coma flotante para pesos) y MXFP8/FP8 en distintas partes del modelo. El resultado es un artefacto de aproximadamente 42,5 GiB que incluye 23,4 GiB de pesos en GPU y una tabla FP8 de n-gramas PLE de 19,1 GiB.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parámetros nominales y 3B activos por token, heredando la arquitectura qwen4_moe. El checkpoint mantiene la licencia Apache-2.0 del modelo original y el pipeline image-text-to-text, lo que indica capacidades multimodales de entrada. Su relevancia radica en reducir el coste de despliegue del modelo completo mediante cuantización agresiva (4 bits) sin perder la estructura MoE ni las capacidades de visión.

La ficha se basa exclusivamente en los metadatos del repositorio de Hugging Face y en la model card del autor; no se dispone de información publicada sobre benchmarks, composición del dataset de entrenamiento ni detalles del proceso de alineación del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de visión (pipeline image-text-to-text) |
| Parametros totales | 39.858.509.680 (≈39,86B) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits FP), MXFP8, FP8; esquema modelopt_mixed |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería Model Optimizer) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, etiquetado internamente como qwen4_moe. El pipeline image-text-to-text indica que el modelo base incorpora una torre de visión para entrada de imágenes junto con el decodificador de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación principal de este artefacto es la cuantización de precisión mixta realizada con NVIDIA Model Optimizer: pesos en NVFP4, componentes en MXFP8 y una tabla FP8 de n-gramas PLE (probablemente una tabla de predicción de n-gramas usada para decodificación especulativa o para el mecanismo de decodificación multi-token). La model card menciona soporte de decodificación especulativa con método MTP (multi-token prediction) y tres tokens especulativos, así como caché KV en FP8 y un indexer de atención en FP8. Estos elementos apuntan a optimizaciones de inferencia orientadas a latencia y throughput en vLLM.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de entrada (image-text-to-text): procesamiento de imágenes junto con texto.
- Soporte de tool calling / function calling, con parser `qwen4` configurable en vLLM (`--enable-auto-tool-choice`).
- Soporte de razonamiento con parser dedicado (`--reasoning-parser qwen4`), lo que sugiere modo de razonamiento o cadenas de pensamiento.
- Decodificación especulativa mediante MTP con tres tokens especulativos, orientada a reducir latencia.
- Soporte de atención con caché KV en FP8 y prefix caching.
- Capacidades multilingües: no disponibles en los metadatos.

## Casos de uso

- Despliegue de inferencia multimodal en producción: el checkpoint permite servir un modelo image-text-to-text de 35B en una sola GPU con vLLM, gracias a la cuantización NVFP4 y al tamaño de pesos en GPU de 23,4 GiB, lo que encaja en GPUs de 48 GB o superiores.
- Asistentes con razonamiento y tool calling: la combinación de parser de razonamiento y de tool calling en vLLM permite construir agentes que alternan cadenas de pensamiento con llamadas a funciones externas.
- Atención al cliente con contexto multimodal: el modelo puede procesar capturas de pantalla o documentos escaneados junto con texto, útil en soporte técnico que requiere interpretar imágenes del usuario.
- Generación de código asistida: el modelo base Qwen4 incorpora capacidades de código; el checkpoint cuantizado permite integrarlo en pipelines de CI/CD con tool calling para tareas de revisión y generación.
- Procesamiento de documentos con visión: extracción de información de facturas, formularios o gráficos combinando la torre de visión con el decodificador de texto.
- Despliegue con latencia reducida: el uso de decodificación especulativa MTP y caché KV en FP8 lo hace adecuado para aplicaciones interactivas donde la latencia por token es crítica.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de NVFP4 y MXFP8 en un MoE multimodal de 35B, comparándolo con el modelo base en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en GPU ocupan 23,4 GiB; la tabla FP8 de n-gramas PLE añade 19,1 GiB, por lo que el checkpoint completo requiere aproximadamente 42,5 GiB solo en pesos. Con caché KV en FP8 y overhead de ejecución, se recomienda un mínimo de 48 GB de VRAM y, para contexto largo, 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, L40S 48 GB (ajustado), RTX 6000 Ada 48 GB. El despliegue indicado en la model card usa `--tensor-parallel-size 1`, lo que sugiere que cabe en una sola GPU de 48-80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el tamaño de pesos más la tabla PLE. Requeriría tensor parallelism o descarga parcial de la tabla PLE.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y cuantización `modelopt_mixed`, tal como indica la model card. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda decodificación especulativa MTP con tres tokens y caché KV en FP8, lo que indica que estas optimizaciones están pensadas para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 39,86B totales / 3B activos | no disponible | Apache-2.0 | safetensors NVFP4/MXFP8 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors BF16/FP16 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros checkpoints cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 y MXFP8 puede introducir degradación de precisión respecto al modelo base en tareas sensibles, como matemáticas o razonamiento de varios pasos. No se han publicado evaluaciones que cuantifiquen esta pérdida.
- El checkpoint no incluye información sobre sesgos del modelo base; se heredan los sesgos de Qwen4-35B-A3B, no documentados en esta ficha.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización agresiva puede incrementarlo en dominios de baja frecuencia.
- La tabla FP8 de n-gramas PLE añade 19,1 GiB y puede requerir ajustes de memoria específicos; no se documenta cómo desactivarla o descargarla parcialmente.
- El despliegue está documentado únicamente para vLLM con la imagen `qwen4`; no hay soporte verificado en llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10; se trata de un artefacto reciente sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen/Qwen4-35B-A3B, ya que este checkpoint los hereda.
- Los idiomas soportados no están documentados en los metadatos; no se puede confirmar cobertura multilingüe más allá de la del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/empiriolabsai/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Documentación del tokenizer del checkpoint: https://huggingface.co/empiriolabsai/Qwen4-35B-A3B-NVFP4/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/empiriolabsai/Qwen4-35B-A3B-NVFP4/blob/main/LICENSE
