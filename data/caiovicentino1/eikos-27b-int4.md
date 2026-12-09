# caiovicentino1/Eikos-27B-INT4

## Resumen

Eikos-27B-INT4 es la versión cuantizada a 4 bits del modelo Eikos-27B, desarrollado por el usuario caiovicentino1. Se trata de un modelo especializado en la emisión de decisiones tipadas (respuestas sí/no, elección entre N opciones y puntuaciones ordinales) sobre un estado dado, devolviendo una probabilidad calibrada para cada opción en un único paso hacia delante. Su ámbito de aplicación declarado son la toma de decisiones, la calibración, las finanzas, el trading y las reglas de negocio, además de la lectura de imágenes.

La arquitectura es un transformer híbrido basado en Qwen3.8-27B (licencia Apache-2.0), con una torre de visión y capas Gated DeltaNet, según se desprende de las advertencias de la model card sobre el motor de inferencia. La cuantización se ha realizado con GPTQ W4A16 en grupos de 128 y formato compressed-tensors mediante llm-compressor, manteniendo en mayor precisión la torre de visión, los pesos MTP, los embeddings y el LM head. El resultado ocupa 19,4 GB frente a los 55,6 GB del modelo bf16.

La relevancia de esta build radica en que reduce el peso del modelo en un 65% manteniendo la calibración y la precisión dentro de un punto porcentual respecto al original, lo que la hace viable en hardware más modesto. El modelo base cuenta con 27.356.728.560 parámetros y la licencia de las contribuciones propias es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet) sobre Qwen3.8-27B, con torre de visión |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16, grupos de 128, formato compressed-tensors; activaciones en bf16; visión, MTP, embeddings y LM head en mayor precisión |
| Idiomas soportados | no disponible |
| Licencia | MIT para las contribuciones propias; modelo base Qwen3.8-27B bajo Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido que combina capas de atención con Gated DeltaNet, según la referencia explícita de la model card a esta arquitectura y a la necesidad de vLLM ≥ 0.30.0 para un batching correcto en peticiones largas. Incluye una torre de visión que se conserva en bf16 y pesos MTP (multi-token prediction). El modelo base, Qwen3.8-27B, es de licencia Apache-2.0.

La cuantización se realizó con llm-compressor en formato compressed-tensors, con calibración sobre 256 elementos de entrenamiento (nunca sobre datos de evaluación). El formato de prompt, la lectura por letras y la calibración (`calib.json`, T = 1) son idénticos a los del modelo bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Emisión de decisiones tipadas: respuestas sí/no, elección entre N opciones y puntuaciones ordinales sobre un estado dado.
- Probabilidad calibrada por opción en un único paso hacia delante, con temperatura de calibración fija (T = 1).
- Lectura de imágenes mediante torre de visión en bf16 (formato de entrada vía `images`, multipart o dentro del campo `state`).
- Capacidades de clasificación de texto (pipeline declarado: text-classification).
- Soporte de sesiones de agente y tipos de pregunta equivalentes a los de Eikos-27B.
- Integración con vLLM mediante script de servicio (`serve_vllm.sh`) y API HTTP (`serve.py`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Toma de decisiones binarias en producción: el modelo responde sí/no con probabilidad calibrada, adecuado para sistemas de aprobación o filtrado donde se requiere umbral de confianza explícito.
- Evaluación de reglas de negocio y trade finance: los resultados en reglas de trading (85,4% en vistas, 88,6% en no vistas) lo hacen apto para validar condiciones contractuales o de cumplimiento.
- Análisis financiero asistido: con resultados del 84,9% en el conjunto de finanzas (CUAD, sentimiento, FinQA-judge), puede emplearse para clasificación de documentos financieros y extracción de señales.
- Selección entre múltiples opciones en pipelines de enrutamiento: la elección entre N opciones con probabilidad calibrada permite enrutar peticiones o clasificar incidencias con control de confianza.
- Lectura de pantallas e interfaces: con ScreenSpot-v2 (69,0% sin marcas) y ScreenSpot-Pro (61,7%), puede emplearse en automatización de interfaz para localizar elementos en capturas.
- Puntuaciones ordinales en encuestas o scoring de riesgo: la salida ordinal calibrada sirve para asignar niveles (bajo/medio/alto) con incertidumbre cuantificada.
- Despliegue con requisitos de memoria ajustados: al ocupar 19,4 GB, permite servir el modelo en GPUs de menor capacidad que las necesarias para el bf16 de 55,6 GB.

## Benchmarks y rendimiento

Resultados de la validación contra bf16 sobre 7.371 elementos (7 suites no usadas en entrenamiento), con vLLM 0.30, batching y prefix cache activados:

| Suite | Eikos-27B (bf16) | Eikos-27B-INT4 |
|---|---|---|
| JevBench público — original / difícil | 100,0 / 82,0 | 100,0 / 82,9 |
| DecisionBench — medio / difícil | 89,1 / 78,2 | 88,4 / 78,5 |
| Batería general (9 tareas) | 82,6 | 82,5 |
| Finanzas (CUAD, sentimiento, FinQA-judge) | 85,4 | 84,9 |
| Reglas de trading — vistas / no vistas | 85,4 / 87,4 | 85,4 / 88,6 |
| Reglas composicionales — mismo tipo / nuevo dominio / rulebooks | 95,6 / 94,3 / 95,3 | 95,6 / 94,5 / 95,3 |
| ECE (menor es mejor) | 0,043 | 0,041 |
| Confianza ≥0,90: decide / error | 44,1% / 2,5% | 43,6% / 2,4% |
| Misma respuesta que bf16 (todas / confiadas ≥0,9) | — | 97,8% / 100,0% |

Resultados de visión (300 elementos por conjunto, zero-shot):

| Conjunto | Eikos-27B (bf16) | Eikos-27B-INT4 |
|---|---|---|
| MME (sí/no) | 89,0% | 89,7% |
| MMStar | 70,7% | 70,7% |
| SEED-Bench-2-Plus | 74,0% | 73,3% |
| ScreenSpot-v2, sin marcas | 70,7% | 69,0% |
| ScreenSpot-v2, rejilla 4×4 | 61,0% | 58,7% |
| ScreenSpot-Pro, sin marcas | 66,0% | 61,7% |
| Misma respuesta que bf16: todas / confiadas (≥0,9) | — | 94,8% / 100,0% |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 19,4 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de 24 GB o más; para el modelo bf16 de 55,6 GB se requerirían GPUs de 80 GB (A100, H100) o múltiples GPUs.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) y RTX 3090 (24 GB), aunque no se confirma en la información proporcionada.
- Despliegue: vLLM ≥ 0.30.0 (obligatorio; versiones anteriores devuelven respuestas incorrectas con batching de peticiones largas en esta arquitectura híbrida Gated DeltaNet), con script `serve_vllm.sh` y API HTTP `serve.py`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eikos-27B-INT4 | 27,36 B | no disponible | MIT (propia) / Apache-2.0 (base) | Hugging Face, 29 descargas |
| Eikos-27B (bf16) | 27,36 B | no disponible | MIT (propia) / Apache-2.0 (base) | Hugging Face |
| Qwen3.8-27B (base) | 27 B | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no constituye asesoramiento legal, fiscal ni de inversión.
- Requiere vLLM ≥ 0.30.0; versiones anteriores producen respuestas incorrectas al agrupar varias peticiones largas en esta arquitectura híbrida.
- En imágenes, el modelo bf16 solo alcanza confianza ≥0,90 en el 25% de los elementos evaluados; la cuantización reduce la precisión en ScreenSpot-Pro (61,7% frente a 66,0%).
- El 2,2% de las respuestas difieren del bf16; de las 94 respuestas distintas de 1.800, el 98% corresponden a elementos en los que el bf16 tenía confianza inferior a 0,7.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- La licencia MIT cubre las contribuciones propias; el modelo base Qwen3.8-27B está sujeto a Apache-2.0 y sus atribuciones figuran en `NOTICE`.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caiovicentino1/Eikos-27B-INT4
- Modelo base Eikos-27B: https://huggingface.co/caiovicentino1/Eikos-27B
- Imagen de presentación: https://huggingface.co/caiovicentino1/Eikos-27B/resolve/main/assets/eikos_launch.png
- Sección de imágenes del modelo base: https://huggingface.co/caiovicentino1/Eikos-27B#images-serve-v13
