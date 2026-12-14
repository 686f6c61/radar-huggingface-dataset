# AdrienBrault/ThinkingCap-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 es un checkpoint cuantizado de forma mixta y sin datos de calibración sobre bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de BottleCap AI sobre Qwen/Qwen4-35B-A3B orientado a eficiencia en tokens. Lo publica AdrienBrault y emplea la misma receta que su cuantización previa de Qwen4: expertos enrutados en FP8 E4M3 en las capas 15 a 24 y cuantización Four-Over-Six NVFP4 W4A16 en las otras 30 capas, con los tensores densos, de atención, atención lineal (GDN), torre de visión y cabeza MTP conservados en BF16.

El modelo es un MoE con 35B parámetros totales y 3B activos por token, con arquitectura qwen4_moe y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La innovación principal es la receta de cuantización mixta Four-Over-Six NVFP4 (paper arXiv:2512.02010) combinada con una banda de expertos FP8, que busca un punto intermedio en la frontera de Pareto entre tamaño en VRAM y divergencia KL respecto al BF16 original.

Es relevante porque reduce el peso en GPU a 29,9 GB dejando la tabla N-gram PLE de 20,5 GB en RAM de host, lo que permite servir el modelo en dos RTX 5090 de 32 GB con un pool de KV de 2,86M tokens, superando en calidad al NVFP4 de BottleCap y acercándose al FP8 a costa de menos VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con atención lineal GDN, torre de visión y cabeza MTP) |
| Parámetros totales | 35B (recuento sin verificar según Hugging Face) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (el pool KV de 2,86M tokens es un dato de despliegue, no la ventana nativa) |
| Tipos de cuantización | NVFP4 W4A16 (4/6, grupo 16) en expertos enrutados de capas 0-14 y 25-39; FP8 E4M3 por canal en expertos de capas 15-24; BF16 en densos, atención, GDN, visión y MTP; FP8 E4M3 por tensor en tabla N-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros con 3B activos, con atención estándar combinada con atención lineal (GDN), una torre de visión para entrada de imagen y una cabeza MTP (multi-token prediction). ThinkingCap, el fine-tune de BottleCap AI, se orienta a eficiencia en tokens y mantiene sin cambios el router, la torre de visión y la cabeza MTP respecto a Qwen4; los tensores BF16 que difieren del Qwen4 original son únicamente atención, atención lineal y expertos compartidos.

Esta versión es una cuantización data-free de precisión mixta: no se usó calibración. Los expertos enrutados de las capas 15 a 24 se guardan en FP8 E4M3 con escala por canal, y los de las otras 30 capas en Four-Over-Six NVFP4 W4A16 con grupo 16. Los tensores cuantizados de expertos y la tabla N-gram FP8 son idénticos byte a byte a los de la cuantización de Qwen4 del mismo autor. El repositorio incluye una carpeta `recipe/` bajo licencia MIT que reproduce el checkpoint byte a byte. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), según las categorías de evaluación chat y chat-think.
- Entrada multimodal image-text-to-text: procesa imágenes mediante la torre de visión.
- Tool calling y function calling, con y sin modo de pensamiento (categorías de evaluación específicas de tool calling).
- Razonamiento multi-paso orientado a agentes, apoyado en la cabeza MTP y el modo de pensamiento.
- Eficiencia en tokens gracias al fine-tune ThinkingCap.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagen y texto, por lo que puede responder preguntas sobre capturas, diagramas o documentos escaneados en conversaciones multi-turno, con el modo de pensamiento activable para consultas complejas.
- Agente con tool calling en producción: las categorías de evaluación de tool calling (con y sin pensamiento) muestran que el modelo mantiene un comportamiento cercano al BF16, lo que lo hace apto para pipelines de agentes que invocan APIs y funciones externas.
- Despliegue en hardware de consumo de gama alta: con 29,9 GB de VRAM más 20,5 GB en RAM de host, cabe en dos RTX 5090 de 32 GB con tensor parallelism 2, lo que permite servir el modelo en una estación de trabajo sin GPUs de centro de datos.
- Servicio con contexto largo: el pool KV de 2,86M tokens en esa configuración permite gestionar sesiones con historiales extensos o documentos largos, útil en atención al cliente automatizada o análisis de expedientes.
- Razonamiento multi-paso con verificación: el modo de pensamiento y la cabeza MTP permiten cadenas de razonamiento más largas para tareas de análisis, planificación o resolución de problemas matemáticos.
- Evaluación y experimentación en investigación: la receta reproducible en `recipe/` y los corpus de evaluación incluidos en `eval/` permiten replicar la cuantización y medir la divergencia KL frente al BF16, útil para estudiar el impacto de la cuantización mixta en MoE.
- Fine-tuning ligero o destilación sobre una base cuantizada: al ser Apache 2.0 y estar en formato compressed-tensors compatible con vLLM, sirve como base para experimentos de adaptación con requisitos de VRAM moderados.

## Benchmarks y rendimiento

Los datos publicados miden divergencia KL media hacia delante frente al BF16 de ThinkingCap (nats, menor es mejor), con acuerdo top-1 entre paréntesis.

| Checkpoint | Expertos | VRAM | Pool KV | KL congelado | KL muestreado |
|---|---|--:|--:|--:|--:|
| Este checkpoint | W4A16 (4/6) + 10× FP8 | 29,9 GB | 2,86M | 0,0200 (94,9%) | 0,0416 (94,7%) |
| bottlecapai NVFP4 | W4A16 | 25,2 GB | 3,29M | 0,0223 (94,5%) | 0,0551 (94,0%) |
| bottlecapai FP8 | FP8 W8A16 (bloques 128×128) | 39,7 GB | 1,51M | 0,0128 (95,9%) | 0,0309 (95,7%) |
| Qwen4 cuantizado, misma receta | W4A16 (4/6) + 10× FP8 | 29,9 GB | 2,86M | 0,0196 (95,0%) | 0,0445 (94,4%) |

Desglose por categoría en el corpus muestreado (23.482 posiciones):

| Categoría | Posiciones | Este checkpoint | bottlecapai NVFP4 | bottlecapai FP8 |
|---|--:|--:|--:|--:|
| Todas | 23.482 | 0,0416 (94,68%) | 0,0551 (94,00%) | 0,0309 (95,69%) |
| chat | 3.166 | 0,0839 (90,52%) | 0,1104 (89,20%) | 0,0673 (92,39%) |
| chat-think | 4.021 | 0,0971 | no disponible en el extracto | no disponible en el extracto |

Frente al NVFP4 de BottleCap, este checkpoint mejora un 10% en KL congelado y un 24% en muestreado, con la mitad de cambios confiados (0,17% frente a 0,34% de posiciones donde el BF16 tiene al menos 90% de confianza). Frente al FP8 de BottleCap queda un 35% peor en KL muestreado, pero ahorra 9,8 GB de VRAM y duplica aproximadamente el pool KV. El fine-tune de ThinkingCap se sitúa a 0,0117 / 0,0227 del BF16 de Qwen4, de modo que por token el error de cuantización es mayor que el del fine-tune.

## Requisitos de hardware

- VRAM estimada: 29,9 GB para los tensores cargados en GPU; 20,5 GB adicionales de la tabla N-gram PLE en RAM de host (total 50,4 GB).
- GPU recomendadas: 2× RTX 5090 de 32 GB con TP2 es la configuración validada; también cabe en A100 80 GB, H100 o configuraciones multi-GPU con suficiente VRAM agregada.
- En GPU de consumo: sí, en dos RTX 5090; una sola GPU de 32 GB no basta para los 29,9 GB más el margen de ejecución.
- Opciones de despliegue: vLLM con pila parcheada (caché KV NVFP4, Humming MoE, drafter DFlash2); el formato compressed-tensors es específico de vLLM para esta receta.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que el NVFP4 de BottleCap decodifica más rápido por su mayor pool KV, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL muestreado vs BF16) | VRAM | Licencia |
|---|---|--:|--:|--:|---|
| Este checkpoint | 35B totales / 3B activos | no disponible | 0,0416 | 29,9 GB | Apache 2.0 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | 0,0551 | 25,2 GB | Apache 2.0 (según modelo base) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | 35B / 3B | no disponible | 0,0309 | 39,7 GB | Apache 2.0 (según modelo base) |
| AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 | 35B / 3B | no disponible | 0,0445 | 29,9 GB | Apache 2.0 |

## Limitaciones y advertencias

- Es una cuantización: introduce divergencia respecto al BF16 (KL 0,0200 congelado y 0,0416 muestreado), con cambios de token en posiciones de alta confianza del BF16 (0,17%).
- Algunos efectos del fine-tune no sobreviven a la cuantización; la model card cita el caso de un token donde ThinkingCap predecía "hail" y ambas cuantizaciones mantienen el token del modelo base.
- El recuento de parámetros de Hugging Face está sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.
- Requiere una pila de vLLM parcheada (caché KV NVFP4, Humming MoE, DFlash2); no es un checkpoint plug-and-play en todos los motores de inferencia.
- La tabla N-gram PLE de 20,5 GB debe residir en RAM de host, lo que impone un requisito de memoria del sistema además de la VRAM.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Idiomas soportados y limitaciones de contexto nativo: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base ThinkingCap y de Qwen4.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/AdrienBrault/ThinkingCap-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de BottleCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Cuantización FP8 de BottleCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Cuantización equivalente de Qwen4: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Paper Four-Over-Six NVFP4: https://arxiv.org/abs/2512.02010
