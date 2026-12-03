# cipherxsnier/ocean-blue-blue20-awq

## Resumen

Ocean Blue Blue-20 AWQ es una versión cuantizada a 4 bits mediante AWQ (Activation-aware Weight Quantization) del modelo base cipherxsnier/ocean-blue-blue20, publicado por el mismo autor (cipherxsnier). El objetivo declarado en la model card es reducir el peso del modelo lo suficiente como para servirlo en una GPU de 24 GB de VRAM, manteniendo la arquitectura Qwen2 del modelo original. El repositorio contiene pesos en formato safetensors con un total de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones), lo que sitúa al modelo en la categoría de modelos densos de gran tamaño.

La información pública disponible es muy escasa: la model card se limita a indicar que se trata del "campeón Blue-20" cuantizado con AWQ en grupos de 128, que puede costar algo de precisión y que los resultados completos están en el repositorio del modelo base. No se documentan idiomas soportados, pipeline, datos de entrenamiento ni benchmarks en esta ficha.

Por su tamaño y su licencia Apache 2.0, el modelo resulta relevante para quienes necesiten desplegar un modelo de ~33B en hardware de gama alta de consumo o en una única GPU profesional de 24 GB, aceptando una posible degradación de calidad respecto al modelo original en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, según tag `qwen2`) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit AWQ, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,3 GB |
| Modelo base | cipherxsnier/ocean-blue-blue20 |
| Descargas | 214 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de la familia Qwen2, por lo que se trata de un transformer decoder-only con atención causal estándar. El repositorio es una cuantización AWQ de 4 bits con tamaño de grupo 128 del modelo cipherxsnier/ocean-blue-blue20, que a su vez no documenta en esta ficha detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

AWQ es una técnica de cuantización post-entrenamiento que protege los pesos más relevantes para la activación identificando canales salientes y escalándolos antes de cuantizar, lo que permite reducir el modelo a 4 bits con una pérdida de precisión menor que la cuantización uniforme. La model card advierte explícitamente de que "4-bit may cost a little accuracy", es decir, que puede haber una ligera pérdida de exactitud respecto al modelo base. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva propia de un transformer Qwen2.
- Razonamiento y respuesta a instrucciones (presumiblemente heredadas del modelo base, aunque no se documentan explícitamente).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Despliegue en una única GPU de 24 GB: el propósito declarado de la cuantización AWQ es permitir servir un modelo de ~33B en tarjetas como la RTX 4090 o la A10G, lo que habilita inferencia local o en servidores de gama media sin necesidad de múltiples GPUs.
- Prototipado e investigación: al ser un modelo de ~33B con licencia Apache 2.0, sirve para experimentar con técnicas de cuantización, evaluar la degradación de calidad frente al modelo base y comparar metodologías AWQ en un modelo de gran tamaño.
- Generación de texto a gran escala: el menor peso del repo (19,3 GB frente a los ~65 GB en fp16 de un modelo de 33B) reduce los costes de almacenamiento y transferencia en pipelines de generación de contenido.
- Fine-tuning ligero o adaptación: aunque no se documenta soporte de QLoRA, el formato safetensors y la cuantización 4-bit son compatibles con flujos habituales de adaptación con PEFT, siempre que se valide en el modelo base.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la pérdida de precisión de AWQ frente a otras técnicas (GPTQ, GGUF K-quants) sobre el mismo modelo base.
- Servicio de inferencia con vLLM o TGI: si el backend soporta AWQ, el modelo puede servirse con alto throughput en una sola GPU, aunque no se dispone de datos de latencia ni de rendimiento medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio del modelo base (cipherxsnier/ocean-blue-blue20) para consultar las puntuaciones completas, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-20 GB para los pesos en 4 bits, más overhead de activaciones y caché KV, por lo que encaja en GPUs de 24 GB con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX A6000 (48 GB), A10G (24 GB), L4 (24 GB), A100 (40/80 GB) e H100 (80 GB) para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB), siempre que se limite la longitud de contexto y el tamaño de lote.
- Opciones de despliegue: vLLM y TGI (si soportan AWQ), AutoAWQ para inferencia directa con Transformers, y llama.cpp/Ollama solo si se genera una conversión GGUF adicional (no incluida en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue Blue-20 AWQ | ~32,8B | no disponible | 4-bit AWQ (group 128) | Apache 2.0 | Hugging Face (cipherxsnier) |
| Ocean Blue Blue-20 (base) | ~32,8B | no disponible | fp16/bf16 (presumible) | Apache 2.0 | Hugging Face (cipherxsnier) |
| Qwen2-32B (referencia de familia) | ~32B | no disponible | múltiples | Apache 2.0 (según variante) | Hugging Face (Qwen) |
| Modelos densos ~30B cuantizados AWQ | ~30-34B | variable | 4-bit AWQ | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión: la propia model card advierte de que la cuantización a 4 bits "may cost a little accuracy" respecto al modelo base.
- Falta de documentación: no se detallan idiomas, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; se heredan presumiblemente los del modelo base y sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base y de los datos subyacentes.
- Soporte de backend: la cuantización AWQ requiere backends compatibles (AutoAWQ, vLLM con soporte AWQ); no se incluye versión GGUF para llama.cpp u Ollama.
- Contexto y concurrencia: con ~20 GB de pesos en una GPU de 24 GB, el margen para caché KV y lotes grandes es reducido; conviene limitar la longitud de contexto.
- Madurez: el repositorio tiene 0 likes y 214 descargas, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue20-awq
- Modelo base: https://huggingface.co/cipherxsnier/ocean-blue-blue20
- Repositorio del autor: https://huggingface.co/cipherxsnier
- Paper de AWQ (referencia de la técnica): https://arxiv.org/abs/2306.00978
- Repositorio AutoAWQ: https://github.com/casper-hansen/AutoAWQ
