# cooler8/Gemma-4-yejintuning2

## Resumen

Gemma-4-yejintuning2 es un modelo multimodal de tipo image-text-to-text de 29.901.352.796 parámetros (29,90B), derivado de los modelos base VIDraft/JGOS-31B-VID y google/gemma-4-31B-it. Lo publica el usuario cooler8 en Hugging Face bajo licencia Apache-2.0 y está orientado a razonamiento y dominio profesional-licenciatura en coreano, con soporte secundario de inglés. El modelo se ha ajustado mediante el pipeline propietario Yejin Post-Training v2, que combina fusión de capas norm-preserving, adaptación de anchura GeGLU y un proceso de SFT más DPO anclado.

La propuesta principal es mantener intactas las 60 capas del transformer original de Gemma-4 mientras se reduce ligeramente la anchura de la MLP (de 21.504 a 20.608) para bajar de los 31B a menos de 30B parámetros, preservando así la profundidad completa del modelo base. El resultado se empaqueta en FP8 dinámico mediante compressed-tensors, con un repositorio de 31,4 GB.

Se trata de un modelo de nicho, con muy poca tracción pública (22 descargas y 0 likes en el momento de la consulta) y sin benchmarks publicados en la información disponible. Es relevante para quienes necesiten un modelo coreano de razonamiento con licencia permisiva y capacidad de entrada de imagen, pero debe evaluarse con cautela por la ausencia de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Gemma-4 (60 capas, 60 bloques de atención, GeGLU) |
| Parametros totales | 29.901.352.796 (29,90B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea max_model_len=8192) |
| Tipos de cuantizacion | FP8_DYNAMIC (compressed-tensors); pesos empaquetados en W8A8 FP8 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-31B-it y de VIDraft/JGOS-31B-VID y aplica un proceso de screening y fusión multi-parent sobre las 60 capas completas de los padres, con preservación de normas. Posteriormente realiza una adaptación de anchura GeGLU de 21.504 a 20.608 mediante un procedimiento denominado Multi-Ridge Cholesky-Wanda, entrenado sobre 86.302 tokens coreanos balanceados por licenciatura, con un error MLP medio en held-out del 1,2818%. Se conservan las 60 capas y los 60 bloques de atención íntegros.

Sobre esa base se ejecuta un SFT con LoRA BF16 de dos semillas (norm-restored) sobre 15.000 prompts limpios de 13-gramas, seguido de un DPO anclado on-policy. El autor declara un 0% de solapamiento de 13-gramas en todos los benchmarks de evaluación. El empaquetado final se realiza en FP8 dinámico sin pérdida mediante compressed-tensors. No se detalla la composición completa del dataset ni el número total de tokens de entrenamiento más allá de las cifras citadas.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Entrada de imagen junto con texto (pipeline image-text-to-text).
- Razonamiento orientado a dominio profesional-licenciatura (el autor menciona "professional-licensure").
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Compatible con despliegue en vLLM y Transformers.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Preparación de exámenes de licenciatura en coreano: el modelo está entrenado sobre tokens balanceados por licenciatura, por lo que puede emplearse para responder preguntas de práctica y explicar razonamientos en ese dominio.
- Asistencia conversacional en coreano: con plantilla de chat y decodificación determinista (temperature=0.0) puede integrarse en flujos de atención al cliente de habla coreana.
- Análisis de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer y razonar sobre contenido de capturas o formularios coreanos.
- Generación de explicaciones técnicas bilingües ko/en: útil para equipos que documentan en coreano y traducen a inglés.
- Prototipado rápido en investigación: su licencia Apache-2.0 y formato FP8 comprimido facilitan experimentación sin restricciones comerciales.
- Despliegue en infraestructura con vLLM: el ejemplo oficial usa max_model_len=8192 y gpu_memory_utilization=0.90, adecuado para servicios de inferencia con contexto moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas del proceso de adaptación (error MLP medio en held-out del 1,2818% y 0% de solapamiento de 13-gramas en evaluación), que no son comparables con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 de 29,90B, el modelo ocupa aproximadamente 30 GB solo en pesos; sumando caché KV y overhead, se recomienda al menos 40-48 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB; en consumer, RTX 4090 (24 GB) no es suficiente para FP8 completo sin offloading.
- No cabe en GPUs consumer de 24 GB o menos en FP8 sin cuantización adicional u offloading a CPU.
- Opciones de despliegue: vLLM (soportado explícitamente en el ejemplo) y Transformers; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-yejintuning2 | 29,90B | No disponible | Apache-2.0 | Derivado de Gemma-4-31B-it, FP8, foco coreano |
| google/gemma-4-31B-it | 31B (aprox.) | No disponible | Apache-2.0 (según model card) | Modelo base original, sin ajuste coreano |
| VIDraft/JGOS-31B-VID | 31B (aprox.) | No disponible | No disponible | Segundo modelo base del que deriva |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Ausencia total de benchmarks públicos: no hay evidencia independiente de su calidad frente a los modelos base.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ajuste DPO no lo elimina.
- Sesgos potenciales derivados del dataset coreano de licenciatura, no documentado en detalle.
- Soporte limitado a coreano e inglés; otros idiomas pueden degradarse.
- Longitud de contexto no especificada oficialmente; el ejemplo usa 8192, pero no se confirma el máximo real.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que no está respaldado por los autores originales (Google ni VIDraft).
- Tracción pública muy baja (22 descargas, 0 likes): no hay validación de la comunidad.
- El proceso de adaptación de anchura GeGLU introduce un error medio del 1,2818% en la MLP, lo que puede afectar a tareas sensibles a la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning2
- Modelo base 1: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base 2: https://huggingface.co/google/gemma-4-31B-it
