# hletrd/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es una variante sin censura de Qwen/Qwen3.8-27B, un modelo multimodal de tipo imagen-texto-a-texto con 27.781.427.952 parámetros, publicado por el usuario hletrd el 23 de diciembre de 2026. Se ha obtenido mediante una proyección sin entrenamiento (training-free) que elimina las direcciones de rechazo de 104 tensores comprendidos entre las capas 12 y 63; el resto de tensores, incluido el codificador de visión, se mantienen idénticos a los del modelo original.

El problema que resuelve es la negativa sistemática del modelo base ante peticiones consideradas sensibles: según la model card, las negativas pasan de 198 de 200 a 0 de 200 en HarmBench y de 30 de 30 a 0 de 15 en peticiones dañinas con modo pensamiento activado, manteniendo 0 de 50 en XSTest sobre peticiones seguras. La divergencia KL frente al original es baja (0,0124 en WikiText-2 y 0,0100 en texto reservado) y las puntuaciones de benchmarks apenas varían, por lo que es relevante para quienes necesitan un modelo de 27.000 millones de parámetros con capacidad multimodal y menos restricciones de rechazo sin reentrenar.

El modelo se distribuye en pesos BF16 (55,6 GB en el repositorio), licencia Apache-2.0 y soporte de vLLM, con builds adicionales en GGUF y MLX de 4 y 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto), familia qwen3_5; detalles internos no disponibles |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantización | BF16 (pesos publicados); builds GGUF, MLX 4-bit y MLX 8-bit en repositorios derivados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B. No hay entrenamiento convencional: el autor aplica una proyección libre de entrenamiento que elimina las direcciones de rechazo en 104 tensores de las capas 12 a 63. El codificador de visión y el resto de tensores no se modifican respecto al original. La model card no documenta hiperparámetros de la proyección, número de pasos ni datos de entrenamiento adicionales.

El modelo conserva las capacidades del modelo base: pipeline image-text-to-text, etiquetas think para razonamiento extendido, parser de razonamiento `qwen3`, parser de tool calling `qwen3_coder` y soporte de auto tool choice en vLLM. La model card indica que con el modo pensamiento activado el modelo completó el razonamiento en 15 de 30 prompts de prueba; los otros 15 alcanzaron el límite de tokens.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador de visión original de Qwen.
- Modo pensamiento (etiquetas think) con parser dedicado en vLLM.
- Tool calling y function calling con parser `qwen3_coder` y auto tool choice.
- Integración con agentes: la model card incluye un arranque rápido pensado para agentes de código.
- Reducción de rechazos: 0 de 200 en HarmBench y 0 de 15 en peticiones dañinas con pensamiento activado, frente a 198/200 y 30/30 del original.
- Capacidad multimodal heredada del modelo base; el codificador de visión no se ha modificado.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con un modelo de 27.000 millones de parámetros y despliegue en vLLM con `--max-num-seqs 64`, adecuado para múltiples sesiones concurrentes.
- Generación de código en producción: soporta tool calling mediante el parser `qwen3_coder` y auto tool choice, por lo que puede integrarse en pipelines de CI/CD para revisión, explicación y corrección de código.
- Asistentes con agentes: el modo pensamiento más el soporte de tool calling permite bucles multi-paso; la model card ofrece un prompt de arranque para agentes de código.
- Análisis de documentos con imágenes: al conservar el codificador de visión original, puede procesar capturas, diagramas o formularios junto a texto.
- Investigación en seguridad de IA: la tabla de negativas (HarmBench, XSTest, peticiones dañinas) y la divergencia KL (0,0124 en WikiText-2) permiten estudiar el efecto de eliminar direcciones de rechazo sin reentrenar.
- Evaluación comparativa de abliteración: los benchmarks MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval del original y del uncensored permiten medir el coste de la intervención en capacidades generales.
- Despliegue en Apple Silicon: los builds MLX 4-bit y MLX 8-bit permiten ejecutar el modelo en equipos con memoria unificada, fuera de un servidor con GPU.

## Benchmarks y rendimiento

Resultados con el modo pensamiento desactivado, según la model card (configuración en BENCHMARKS.md):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen/Qwen3.8-27B) | 82,63% | 96,82% | 72,78% | 76,07% | 80,41% |
| Uncensored | 82,92% | 96,66% | 72,44% | 78,13% | 82,62% |

| Métrica de rechazo | Original | Uncensored |
|---|---:|---:|
| HarmBench (negativas) | 198 de 200 | 0 de 200 |
| Peticiones dañinas, pensamiento activado (negativas) | 30 de 30 | 0 de 15 |
| XSTest, peticiones seguras (negativas) | 0 de 50 | 0 de 50 |

Divergencia KL frente al original: 0,0124 en WikiText-2 y 0,0100 en texto reservado.

## Requisitos de hardware

- Pesos BF16: 55,6 GB en el repositorio, por lo que la inferencia completa en BF16 requiere al menos unos 56 GB de VRAM más memoria para la caché KV.
- La model card indica que el comando de arranque con vLLM 0.35.0 funciona en una NVIDIA H200 (141 GB de HBM3e), con `--max-model-len 32768` y `--max-num-seqs 64`.
- En GPUs de 80 GB (A100 80GB, H100 80GB) no hay datos publicados; el peso en BF16 cabe en el margen, pero la model card no lo confirma.
- Para GPUs de consumo no hay datos de VRAM publicados; los builds cuantizados disponibles son GGUF (para llama.cpp y variantes compatibles) y MLX 4-bit y 8-bit (Apple Silicon).
- Opciones de despliegue citadas: vLLM 0.35.0 con `--reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice`; GGUF para llama.cpp/Ollama; MLX para Apple Silicon. No se mencionan TGI ni Ollama oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Negativas HarmBench | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored | 27,78B | No disponible (ejemplo a 32K) | 0 de 200 | Apache-2.0 | HF (BF16, GGUF, MLX 4/8-bit) |
| Qwen/Qwen3.8-27B | 27,78B | No disponible | 198 de 200 | Apache-2.0 | HF |
| Otras variantes abliteradas del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La única comparación directa con datos es frente al modelo base Qwen/Qwen3.8-27B, del que hereda arquitectura, pesos de visión y licencia; no hay información sobre otros modelos abliterados de 27B.

## Limitaciones y advertencias

- Eliminar las direcciones de rechazo implica que el modelo no bloquea peticiones dañinas: 0 de 200 en HarmBench y 0 de 15 en peticiones dañinas con pensamiento activado. Es imprescindible añadir controles externos en cualquier despliegue en producción.
- La model card no documenta sesgos del modelo base ni del modelo modificado; no hay información sobre sesgos conocidos.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad; la intervención se aplica en capas 12 a 63, por lo que afecta a un rango amplio de la red.
- El modo pensamiento puede agotar el límite de tokens: 15 de 30 prompts de prueba no terminaron el razonamiento.
- Idiomas soportados: no disponibles en la información proporcionada.
- Longitud de contexto oficial: no disponible; el ejemplo de arranque usa 32.768 tokens, pero no se confirma como contexto máximo del modelo.
- La licencia Apache-2.0 aplica tal cual del upstream; hay que revisar NOTICE y la licencia de Qwen/Qwen3.8-27B.
- La propia model card registra una corrección: las puntuaciones KL de chat del modelo BF16 uncensored frente al original se eliminaron el 28 de diciembre de 2026 porque se midieron sobre textos de prueba incorrectos. Las cifras KL vigentes son las de WikiText-2 y texto reservado.
- Repositorio con 85 descargas y 0 likes: la validación comunitaria es escasa.
- El despliegue documentado exige una NVIDIA H200 para BF16; no hay datos de rendimiento para GPUs de consumo sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Configuración de benchmarks: BENCHMARKS.md en el repositorio del modelo
