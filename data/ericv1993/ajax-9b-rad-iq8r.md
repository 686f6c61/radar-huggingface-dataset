# EricV1993/Ajax-9B-RAD-IQ8R

## Resumen

Ajax-9B-RAD-IQ8R es una conversión experimental y cuantizada del modelo Ajax-9B, un fine-tune de Qwen3.5-9B desarrollado por pewdsiepie y orientado a investigación web y uso de herramientas dentro del agente Odysseus. La conversión la firma EricV1993 y se distribuye en formato RAD (Radiance), no en safetensors ni GGUF, con dos variantes que activan rutas de decodificación especulativa distintas: una con los pesos originales de predicción multi-token (MTP) y otra con una red borrador DFlash2 de seis capas.

El interés de esta ficha radica en que es una de las primeras publicaciones del ecosistema Radiance con cuantización IQ8R (capas lineales principales en 8 bits) y soporte de speculative decoding empaquetado en un único contenedor. El propio autor advierte de que los benchmarks del modelo base no se trasladan a estos ficheros y que la calidad de generación, visión, tool calling y aceptación del draft están sin verificar.

Tamaño: 9B parámetros en un repositorio de 24,1 GB. Contexto e idiomas no están documentados en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer（base Qwen3.5-9B) con soporte MTP y draft DFlash2 |
| Parámetros totales | 9B (según nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ8R en capas lineales principales, precisión mixta en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RAD (contenedor Radiance; no compatible con Transformers) |

## Arquitectura y entrenamiento

El modelo base es Ajax-9B (pewdsiepie), un fine-tune de Qwen3.5-9B obtenido mediante 248 pares LoRA fusionados en FP32 antes del almacenamiento en BF16, con verificación de los tensores escritos. Esa fusión es irreversible en estos ficheros: aplicar de nuevo el adaptador LoRA rompería los pesos.

Sobre esa base, EricV1993 aplica una cuantización IQ8R adaptada con recetas round-to-nearest del proyecto rkcth/radiance. El contenedor incluye dos caminos de decodificación especulativa mutuamente excluyentes: MTP (11,22 GB, con los pesos de predicción multi-token originales) y DFlash2 (12,88 GB, con una red borrador de seis capas Qwen3.5-9B y cabeza U2 aportada por SpaceB-Lab). El borrador se entrenó para Qwen3.5-9B, no para Ajax, por lo que su tasa de aceptación sobre este fine-tune puede ser inferior. No hay datos sobre tokenizador de entrenamiento, composición del dataset ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Qwen3.5-9B.
- Uso de herramientas (tool calling) y función de agente, con esquemas suministrados por la aplicación anfitriona Odysseus.
- Investigación web y razonamiento multi-paso en entornos de agente (objetivo declarado del fine-tune).
- Decodificación especulativa con dos backends: MTP o draft DFlash2.
- Soporte de visión: heredado del modelo base, pero sin verificar en esta conversión.
- Idiomas: no documentados explícitamente en la ficha.

## Casos de uso

- Agente de investigación web dentro de Odysseus: el fine-tune está entrenado para esa aplicación y el paquete incluye la plantilla de chat y los esquemas de herramientas necesarios.
- Pruebas locales de decodificación especulativa: comparar MTP frente a DFlash2 en hardware propio y medir tasa de aceptación sobre Ajax.
- Pipelines de tool calling en sandbox: el autor recomienda ejecutar las herramientas aisladas antes de conceder permisos de escritura, adecuado para prototipos de agentes.
- Evaluación de formatos Radiance frente a GGUF o safetensors en flujos experimentales de cuantización.
- Pruebas de integración en entornos con GPU de gama alta y memoria suficiente para 11–13 GB de pesos más caché de contexto.
- Referencia de cuantización IQ8R: útil para investigadores que quieran verificar recetas round-to-nearest sobre modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que las puntuaciones del modelo upstream no establecen el rendimiento de estos ficheros y que generación, visión, tool calls, calidad de salida, throughput y aceptación especulativa permanecen sin verificar.

## Requisitos de hardware

- VRAM estimada: al menos 11,22 GB (MTP) o 12,88 GB (DFlash2) para los pesos en disco, más memoria adicional para contexto, caché y buffers de runtime.
- GPU recomendadas: no especificadas por el autor; por tamaño del contenedor encaja en GPUs con 16 GB o más, como RTX 4090, A100 o H100.
- En GPU de consumo: viable en tarjetas de 16 GB o superiores, siempre que el backend Radiance lo soporte.
- Despliegue: requiere un build de Radiance con soporte Qwen3.5 W8A8 y el backend de especulación elegido; Transformers, vLLM, llama.cpp, Ollama y TGI no son compatibles con RAD según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ajax-9B-RAD-IQ8R | 9B | no disponible | RAD IQ8R | Apache-2.0 | Conversión experimental con MTP/DFlash2 |
| Ajax-9B (base) | 9B | no disponible | Safetensors BF16 | no disponible en la ficha | Fine-tune de Qwen3.5-9B |
| Qwen3.5-9B | 9B | no disponible | Safetensors | no disponible en la ficha | Modelo base original |
| DFlash2 draft (Qwen3.5-9B) | 6 capas | no disponible | no disponible | Apache-2.0 en esta ficha | Solo red borrador |

## Limitaciones y advertencias

- Conversión experimental: el autor declara explícitamente que la calidad y el rendimiento no están verificados.
- No aplicable el adaptador LoRA: los 248 pares ya están fusionados en el modelo base.
- Draft DFlash2 entrenado para Qwen3.5-9B, por lo que la aceptación sobre Ajax puede ser menor y la ganancia de velocidad puede no materializarse.
- Incompatible con Transformers y con las herramientas habituales (llama.cpp, Ollama, vLLM); requiere un build concreto de Radiance.
- El acceso web, los permisos de ejecución y el router opcional los suministra la aplicación anfitriona; el modelo por sí solo no los proporciona.
- Riesgo de alucinación inherente a un 9B; no hay mediciones de calidad en la ficha.
- Idiomas y longitud de contexto no documentados: no se puede verificar el soporte multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validación de rendimiento desaconseja uso en producción sin pruebas propias.
- El tamaño del repo (24,1 GB) duplica el tamaño de cada fichero porque el contenedor incluye las dos variantes de especulación.

## Enlaces

- Hugging Face: https://huggingface.co/EricV1993/Ajax-9B-RAD-IQ8R
- Modelo base Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- DFlash2 draft: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Proyecto Radiance: https://github.com/rkcth/radiance
- Aplicación Odysseus: https://github.com/odysseus-dev/odysseus
