# Jackrong/Qwen4-35B-A3B-NVFP4

## Resumen
Qwen4-35B-A3B-NVFP4 es una compilación cuantizada a 4 bits (NVFP4) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Jackrong. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con 56,8 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, diseñado para procesar texto, imagen y vídeo con una ventana de contexto nativa de 1.048.576 tokens.

El problema que resuelve esta compilación es de índole práctica: el checkpoint BF16 original ocupa 113,6 GB, lo que impide su despliegue en una única GPU de 80 GB. Mediante cuantización NVFP4 (W4A4) sobre los expertos y FP8 sobre los embeddings n-gram, el tamaño se reduce a 46,9 GB (2,4 veces menor), manteniendo la misma arquitectura, tokenizador y configuración, de modo que funciona como reemplazo directo en motores de inferencia compatibles.

Es relevante ahora porque permite servir un modelo multimodal de contexto millonario en hardware más asequible, con licencia Apache-2.0 y sin necesidad de reentrenamiento ni ajuste fino. La compilación se generó con NVIDIA ModelOpt 0.48.0 y conserva las capacidades del modelo original, aunque el autor no ha vuelto a evaluar la precisión tras la cuantización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE, 40 capas, 2048 de dimensión oculta, 256 expertos (8 enrutados + 1 compartido) |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1.048.576 tokens (nativa, sin cambios) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE, group size 16, escalas FP8 por bloque), FP8 E4M3 (embeddings n-gram PLE, escala por tensor), BF16 (atención, experto compartido, embeddings de token, routers, normas, LM head) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (58 archivos, 33 shards, el mayor de 4,0 GB); quant_method: modelopt; quant_algo: MIXED_PRECISION |
| Modalidades | texto, imagen, vídeo |
| Tamano del repositorio | 46,9 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 40 capas, dimensión oculta de 2048 y 256 expertos por capa, de los cuales 8 se enrutan por token más un experto compartido siempre activo, lo que da lugar a unos 3 B de parámetros activos sobre 56,8 B totales. Incorpora embeddings n-gram (PLE) distribuidos en 128 shards y una pila multimodal que acepta texto, imagen y vídeo. La ventana de contexto nativa es de 1.048.576 tokens.

Esta compilación concreta no introduce cambios arquitectónicos ni reentrenamiento: se cuantizaron directamente los tensores publicados. Los expertos MoE (66,0 GB en BF16) pasan a 19,7 GB en NVFP4 con escalas FP8 por bloque (ratio 3,35x); los embeddings n-gram (41,0 GB) pasan a 20,5 GB en FP8 E4M3 (ratio 2,00x); y atención, experto compartido, embeddings de token, routers, normas y LM head permanecen en BF16 (6,6 GB). El resultado global es una reducción de 113,6 GB a 46,9 GB (2,4x). El proceso se realizó con NVIDIA ModelOpt 0.48.0. No se dispone de información sobre la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multi-paso con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y vídeo como entrada (pipeline image-text-to-text), además de texto.
- Razonamiento configurable mediante el parámetro `reasoning_effort` expuesto en el endpoint compatible con OpenAI.
- Compatible con tool calling y function calling a través de la API estilo OpenAI servida por vLLM.
- Soporte de agentes y razonamiento multi-paso gracias al contexto largo y a la integración con endpoints compatibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Despliegue como reemplazo directo del modelo base (mismo tokenizador, processor y configuración).

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy extensos gracias a su ventana de 1M tokens, manteniendo coherencia en diálogos largos y adjuntando capturas o documentos como imagen.
- Análisis de documentos extensos con elementos visuales: procesar manuales, contratos o informes de cientos de páginas junto con sus figuras y tablas, ya que acepta imagen y texto en el mismo contexto.
- Generación de código en producción: integrar el endpoint compatible con OpenAI en pipelines de CI/CD para revisión de código, generación de tests y asistencia en el editor, con tool calling para consultar repositorios o ejecutar comandos.
- Agentes autónomos de investigación: encadenar pasos de razonamiento con `reasoning_effort` ajustable y llamadas a herramientas, aprovechando el contexto largo para acumular resultados intermedios sin truncar.
- Análisis de vídeo y transcripción visual: resumir o extraer información de grabaciones y secuencias de imágenes, dado que el modelo acepta vídeo como modalidad de entrada.
- Asistencia en investigación académica: resumir y relacionar artículos con figuras y tablas, comparar metodologías y extraer conclusiones sobre corpus extensos en una sola pasada.
- Despliegue en infraestructura de una sola GPU: servir el modelo en una GPU de 80 GB con vLLM para prototipos y entornos de staging, reduciendo costes frente al checkpoint BF16 de 113,6 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la precisión de esta compilación no se ha vuelto a evaluar y que las cifras del modelo base no se trasladan necesariamente a la versión cuantizada.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 47 GB solo para pesos; con caché KV para contextos largos se recomienda una GPU de 80 GB o tensor parallelism entre varias tarjetas.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o H200 para despliegue en una sola tarjeta; configuraciones multi-GPU para contextos cercanos a 1M tokens.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 32 GB; requiere al menos ~48 GB de VRAM solo para pesos, por lo que no es viable en GPU consumer convencionales.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` y `--trust-remote-code`; el motor autodetecta la cuantización desde `config.json`. Otros motores no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El uso de NVFP4 requiere hardware con soporte de FP4 (arquitecturas Blackwell) para aprovechar la aceleración; en arquitecturas anteriores el rendimiento puede degradarse.

## Comparativa con modelos similares
| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8 B | ~3 B | 1.048.576 | NVFP4 + FP8 + BF16 mixto | Apache-2.0 | Hugging Face, 46,9 GB |
| Qwen4-35B-A3B (BF16) | 56,8 B | ~3 B | 1.048.576 | BF16 | Apache-2.0 | Hugging Face, 113,6 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la única comparación fiable es con el checkpoint BF16 del que deriva.

## Limitaciones y advertencias
- La precisión tras la cuantización NVFP4/FP8 no se ha vuelto a evaluar; puede haber degradación en tareas sensibles a la cuantización (matemáticas, código, razonamiento fino).
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la cuantización.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados no documentados; conviene validar el comportamiento multilingüe antes de producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python de referencia del tokenizador y processor; revisar su procedencia en entornos sensibles.
- El rendimiento óptimo de NVFP4 depende de hardware con soporte FP4; en GPUs sin esa capacidad el beneficio de velocidad puede no materializarse.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de las dependencias (vLLM, ModelOpt).
- El contexto nativo de 1M tokens consume gran cantidad de VRAM en caché KV; en la práctica habrá que limitar `--max-model-len` según el hardware.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jackrong/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA ModelOpt (herramienta de cuantización): no disponible en la información proporcionada
- vLLM (motor de inferencia recomendado): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
