# lightseekorg/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una conversión cuantizada a NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario lightseekorg el 28 de diciembre de 2026. Se trata de un checkpoint de tercera parte (no oficial de Qwen) que aplica cuantización NVFP4 mediante NVIDIA ModelOpt sobre los expertos enrutados de todas las capas del modelo de lenguaje. El objetivo es reducir el coste de memoria y acelerar la inferencia en hardware NVIDIA Blackwell, que es el que soporta de forma nativa el formato FP4.

El modelo base es un MoE de arquitectura Qwen4 con 40 capas de lenguaje, módulo de predicción multi-token (MTP), encoder de visión y expertos compartidos, según se desprende de la descripción de las partes que la model card indica que conservan sus pesos originales. El checkpoint ocupa 46,9 GB en el repositorio y mantiene la licencia Apache 2.0 del modelo original. No se proporcionan datos de benchmarks, idiomas soportados ni especificaciones detalladas de parámetros en la información disponible, y el recuento de descargas es de 1, lo que indica que es una publicación muy reciente y sin validación comunitaria extensa.

Su relevancia radica en que ofrece una vía de despliegue en precisión de 4 bits (NVFP4) para un MoE de gran tamaño, con cuantización selectiva: solo los expertos enrutados se cuantizan, mientras que la atención, el router, los expertos compartidos, el encoder de visión y el módulo MTP mantienen sus pesos originales, lo que preserva la calidad en las partes más sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con modulo de prediccion multi-token (MTP) y encoder de vision |
| Parametros totales | No disponible (el identificador sugiere 35B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (el identificador sugiere 3B, pero no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones, group size 16) en expertos enrutados; FP8 E4M3 en embeddings n-gram; pesos originales en atencion, router, expertos compartidos, encoder de vision y modulo MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion ModelOpt, etiqueta 8-bit en metadatos del repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas de lenguaje. La model card de esta conversión detalla qué componentes se cuantizan y cuáles no: los expertos enrutados de las 40 capas usan NVFP4 tanto en pesos como en activaciones con group size de 16; el embedding n-gram usa FP8 E4M3; y la atención, el enrutamiento, los expertos compartidos, el encoder de visión y el módulo de predicción multi-token (MTP) conservan sus pesos originales. El checkpoint no solicita cuantización de la caché KV.

No hay información disponible sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) ni sobre innovaciones técnicas adicionales más allá de la existencia del módulo MTP y del encoder de visión. La cuantización se realizó con NVIDIA ModelOpt y es una conversión independiente no oficial. El tokenizer y la plantilla de chat son idénticos a los del modelo base; la model card remite a una guía de tokenizer para el formato de entrada.

## Capacidades

- Generacion de texto: el modelo es de tipo lenguaje, aunque no se detallan capacidades específicas en la información disponible.
- Razonamiento y matematicas: no confirmado en la información disponible.
- Generacion de codigo: no confirmado en la información disponible.
- Vision: el checkpoint conserva el encoder de vision sin cuantizar, lo que indica soporte multimodal del modelo base, aunque no se detallan tareas concretas.
- Tool calling / function calling: no confirmado en la información disponible.
- Agentes y razonamiento multi-paso: no confirmado; existe un modulo MTP (prediccion multi-token) que puede asociarse a generacion especulativa o decodificacion acelerada, pero no se detalla su uso.
- Capacidades multilingues: no disponible.
- Capacidad especial: cuantizacion NVFP4 selectiva que preserva en precision original las partes sensibles del modelo.

## Casos de uso

- Despliegue de un MoE de gran tamano en hardware NVIDIA Blackwell: al usar NVFP4 en los expertos enrutados, el checkpoint reduce la huella de memoria frente a pesos en BF16/FP16, lo que permite servirlo en GPUs con menos VRAM que las necesarias para el modelo base.
- Serving de alto rendimiento con vLLM en GPUs Blackwell: el formato NVFP4 está pensado para las GPUs de ultima generación de NVIDIA, donde acelera la inferencia en escenarios de alta concurrencia.
- Aplicaciones multimodales que requieran visión: el encoder de visión mantiene sus pesos originales, por lo que tareas de razonamiento sobre imágenes conservan la precisión del modelo base.
- Generación acelerada con MTP: el módulo de predicción multi-token conserva sus pesos, lo que permite explorar decodificacion especulativa o prediccion multi-token en el serving.
- Experimentación e investigación sobre cuantización selectiva: el checkpoint sirve como referencia para comparar NVFP4 en expertos enrutados frente a cuantización completa o a BF16.
- Evaluación de calidad de cuantización: al ser una conversión no oficial con descargas mínimas, puede usarse en pipelines internos de validación antes de adoptar pesos cuantizados en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 46,9 GB, por lo que hay que prever al menos esa cantidad de almacenamiento y una VRAM similar si se cargan todos los pesos sin offload.
- El formato NVFP4 requiere hardware NVIDIA Blackwell para aprovechar la aceleración nativa; en GPUs anteriores no hay soporte nativo del formato.
- No se han publicado requisitos de VRAM, GPU recomendadas ni si cabe en GPUs de consumo (la model card indica "8-bit" en los metadatos del repo, que puede relacionarse con el almacenamiento del checkpoint).
- Opciones de despliegue: no confirmadas en la información disponible; por el formato safetensors y NVFP4 se orienta a servidores como vLLM con soporte Blackwell, pero no hay documentación.
- Latencia y throughput estimados: no disponible.
- Atención: la estimación de VRAM debe basarse en el tamano real del repositorio (46,9 GB) y no en el número de parámetros del identificador, cuyo recuento no está verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | No verificado (ID sugiere 35B total, 3B activos) | No disponible | NVFP4 selectiva + FP8 en embeddings | Apache 2.0 | HF, 1 descarga |
| Qwen/Qwen4-35B-A3B (base) | Mismo base, no verificado | No disponible | Pesos originales | Apache 2.0 | HF oficial de Qwen |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; las alternativas de la misma categoría (otros MoE cuantizados a 4 bits de Qwen u otros fabricantes) no están documentadas aquí.

## Limitaciones y advertencias

- Es una conversión no oficial, independiente de Qwen, publicada por lightseekorg; no hay validación comunitaria (1 descarga, 0 likes).
- Los pesos y la configuración de cuantización han sido modificados respecto al modelo base, con el riesgo de degradación de calidad asociado a la cuantización, no medida en la información disponible.
- No hay datos de benchmarks que permitan verificar la calidad frente al modelo base.
- El reparto de cuantización es selectivo: los expertos enrutados se cuantizan a NVFP4, por lo que el rendimiento puede diferir del modelo base en tareas sensibles a la precisión.
- El formato NVFP4 depende de GPU NVIDIA Blackwell; en hardware anterior no se aprovecha la aceleración y puede requerir conversión.
- La model card indica que el checkpoint no solicita cuantización de la caché KV, lo que afecta la memoria requerida para contextos largos.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y distribución de la licencia; el aviso de licencia original está incluido.
- No se recomienda su uso en producción sin validación previa en las tareas objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/lightseekorg/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de tokenizer (referenciada en la model card): https://huggingface.co/lightseekorg/Qwen4-35B-A3B-NVFP4/blob/main/README-tokenizer.md
- Licencia: https://huggingface.co/lightseekorg/Qwen4-35B-A3B-NVFP4/blob/main/LICENSE
