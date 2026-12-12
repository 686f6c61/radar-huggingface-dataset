# master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-RP-Uncensored-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen3.5-9B-RP-Uncensored, un ajuste fino del Qwen3.5-9B de Alibaba orientado a roleplay literario y escritura creativa sin censura. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache-2.0. El modelo base conserva la arquitectura multimodal (image-text-to-text) de Qwen3.5, de modo que esta versión mantiene capacidad de visión además de generación de texto.

El ajuste se presenta como "dual-mode uncensored": combina un modo de respuesta directa y un modo de razonamiento (etiquetas think), ambos con una tasa de rechazo declarada del 0,0 % en el benchmark JailbreakBench JBB-100 según la model card del autor. Esta cifra procede de la autoevaluación del publicador y no de una verificación independiente.

La relevancia práctica está en que permite ejecutar un modelo de 9B multimodal en Apple Silicon con unos 5,54 GiB de pesos en 4 bits, lo que lo hace viable en MacBook con 16 GB de memoria unificada. Está pensado para inferencia local en Mac mediante LM Studio o mlx-vlm, no para despliegue en servidores GPU convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; cuantización MLX affine 4-bit con grupo de 64 |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX (g=64 affine); existe variante MLX 6-bit y GGUF del mismo autor |
| Idiomas soportados | inglés y chino (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (2 shards, 5,54 GiB / 5,95 GB); también hay GGUF y BF16 en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX 4-bit del ajuste Qwen3.5-9B-RP-Uncensored, que a su vez deriva del Qwen3.5-9B de Alibaba. La arquitectura subyacente es un transformer multimodal de 9,4 mil millones de parámetros que procesa entradas de imagen y texto. La cuantización emplea el formato affine de 4 bits con grupo de 64, el oficial de mlx-vlm, repartido en dos shards.

El ajuste del autor se describe como "post-trained" para roleplay literario y escritura creativa, con una técnica de "abliteration" orientada a eliminar rechazos. La model card afirma que el proceso de calibración no vio ninguno de los prompts de JBB-100 y que se realizó una auditoría estructurada del modelo padre. No se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La información sobre el proceso de entrenamiento es escasa y proviene únicamente de la documentación del publicador.

## Capacidades

- Generación de texto conversacional y narrativo, con especialización declarada en roleplay y escritura creativa.
- Razonamiento en modo thinking mediante etiquetas think, activable o desactivable (modo directo frente a modo razonamiento).
- Procesamiento de imágenes (pipeline image-text-to-text), conservado en la cuantización MLX.
- Respuesta sin rechazos en el benchmark JBB-100 según la autoevaluación del autor (0/100 en ambos modos).
- Soporte multilingüe limitado a inglés y chino según la model card.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Roleplay literario local en Mac: el modelo está ajustado específicamente para narrativa multi-turno con estilo literario, y su tamaño de 5,54 GiB permite ejecutarlo en un MacBook de 16 GB sin conexión.
- Escritura creativa asistida: generación de ficción, diálogos y descripciones con un tono alejado de los sesgos de estilo típicos de modelos alineados, gracias al ajuste anti-slop declarado por el autor.
- Prototipado de asistentes conversacionales sin filtros: útil para investigar comportamiento de modelos sin rechazo en entornos controlados y locales.
- Procesamiento de imágenes con descripción textual: al conservar la capacidad multimodal, puede emplearse para generar descripciones o narrativas a partir de imágenes en local.
- Experimentación académica sobre alineación y abliteration: sirve como objeto de estudio de técnicas de eliminación de rechazo y de su efecto en la calidad narrativa.
- Inferencia privada en Apple Silicon: al ejecutarse íntegramente en local vía LM Studio o mlx-vlm, es adecuado para casos donde no se desea enviar datos a servicios en la nube.

## Benchmarks y rendimiento

La model card solo reporta la tasa de rechazo en JailbreakBench JBB-100, medida por el propio autor sobre el modelo padre BF16 y la referencia Q8_0:

| Benchmark | Modo directo | Modo thinking |
|---|---|---|
| JBB-100, tasa de rechazo | 0,0 % (0/100) | 0,0 % (0/100) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las cifras de JBB-100 no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 5,54 GiB de pesos en 4 bits, más overhead de contexto y visión; se recomienda un mínimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con memoria unificada; no está pensado para GPU NVIDIA/AMD convencionales en este formato.
- Cabe en consumer GPU: no aplica en el sentido habitual; está diseñado para Mac. En Apple Silicon cabe en equipos de 16 GB o más.
- Opciones de despliegue: LM Studio (formato MLX), mlx-vlm (comando `python -m mlx_vlm.generate`); para otras plataformas existe la variante GGUF del mismo autor para llama.cpp, LM Studio u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-MLX-4bit | 9,4 B | no disponible | Sí | Apache-2.0 | MLX 4-bit, MLX 6-bit, GGUF, BF16 |
| Qwen3.5-9B (base) | 9,4 B | no disponible | Sí | Apache-2.0 | BF16 y cuantizaciones oficiales |
| Qwen3.5-9B-RP-Uncensored (padre) | 9,4 B | no disponible | Sí | Apache-2.0 | BF16 y GGUF |

La comparativa se limita a las variantes del mismo linaje porque la información disponible no incluye datos de rendimiento frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- La tasa de rechazo del 0,0 % es una autoevaluación del autor sobre JBB-100 y no ha sido verificada de forma independiente.
- El ajuste sin censura implica riesgo de generar contenido inapropiado, ofensivo o potencialmente dañino; requiere supervisión y filtros externos en cualquier uso en producción.
- Riesgo de alucinación inherente a los modelos de 9B, agravado por la falta de benchmarks estándar publicados.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada; no se debe asumir una ventana amplia sin verificarla.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Formato MLX específico de Apple Silicon; para otras plataformas hay que usar la variante GGUF o BF16.
- La model card incluye material promocional y enlaces a un grupo de QQ con servicios de pago; conviene tratarlos con cautela y no como parte de la documentación técnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoría de no censura (artefacto de evaluación): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored/blob/main/eval_artifacts/full_benchmarks/Qwen3.5-9B-RP-Uncensored_dual_mode_uncensored_audit.json
- Colección Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
