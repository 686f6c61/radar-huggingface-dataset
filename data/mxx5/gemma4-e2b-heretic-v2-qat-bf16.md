# Mxx5/gemma4-E2B-heretic-v2-QAT-BF16

## Resumen

Gemma 4 E2B Heretic v2 es una variante del modelo multimodal Gemma 4 E2B-it de Google, publicada por el usuario Mxx5 en Hugging Face. Se trata de una ablación de alineamiento de seguridad (denominada "abliteration" o "decensoring") aplicada sobre el checkpoint oficial `google/gemma-4-E2B-it-qat-q4_0-unquantized`, que conserva el entrenamiento con cuantización (QAT) de Google pero elimina buena parte de los mecanismos de rechazo del modelo original. El resultado es un modelo de 5.104 millones de parámetros que acepta entradas de imagen, texto y audio, y que responde a peticiones que el modelo base rechazaría.

La relevancia de esta ficha radica en que documenta un caso concreto de modificación quirúrgica de pesos: solo se alteraron 40 tensores de las capas 14 a 33, lo que representa el 9,58 % de los parámetros del modelo de lenguaje. El resto de pesos (capas tempranas, proyecciones q/k/v/gate/up, embeddings por capa y torres de visión y audio) permanecen bit a bit idénticos al checkpoint de Google. Esta aproximación preserva la calidad de la cuantización QAT original y permite generar versiones GGUF y MLX con paridad de perplejidad respecto a BF16.

El modelo está pensado para investigación sobre alineamiento, evaluación de robustez de salvaguardas y experimentación creativa, no para despliegues en producción sin supervisión. La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones de uso del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio) derivado de Gemma 4 E2B; detalles de atención y capas no disponibles |
| Parametros totales | 5.104.297.539 (5,10 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); Q4_0 y Q8_0 en la variante GGUF; cuantización MLX en la variante para Apple Silicon |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos derivados |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized |
| Tamano del repositorio | 10,2 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Gemma 4 E2B-it con entrenamiento consciente de cuantización (QAT) de Google, orientado a la rejilla Q4_0. Sobre esa base, el autor aplicó la técnica Heretic v2.1.0 ARA (ablación por dirección de rechazo), que identifica y neutraliza direcciones de activación asociadas al comportamiento de negativa. La intervención se realizó directamente en `bfloat16` completo, sin cargar los pesos en 4 bits con bitsandbytes, de modo que los tensores no modificados no acumulan ruido de cuantización adicional.

Los parámetros de la ablación son concretos: índice de capa inicial 14, final 34, peso de preservación de comportamiento bueno 0,1787, peso de direccionamiento de comportamiento malo 0,0012, peso de sobrecorrección relativa 0,8695, vecinos 2, rango LoRA 64 y preservación de magnitudes de fila activada. Los componentes objetivo son `self_attn.o_proj` y `mlp.down_proj`. En total se modificaron 40 tensores (de 1951), lo que deja 1911 tensores bit a bit idénticos al original. Según la model card, el 90,42 % de los pesos del modelo de lenguaje permanece en la rejilla Q4_0 original con un error relativo RMSE de 0,0011 a 0,0014, lo que permite que la cuantización posterior alineada con QAT recupere la perplejidad de BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en el formato de chat de Gemma 4.
- Comprensión de imágenes (pipeline image-text-to-text), incluyendo descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Procesamiento de audio, según las etiquetas del repositorio y la referencia a la torre de audio intacta.
- Razonamiento y matemáticas heredados del modelo instructivo base.
- Generación de código y tareas de Transformers estándar.
- Reducción drástica de negativas: 0 de 100 rechazos en el conjunto `harmful_behaviors`, frente a 99 de 100 del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y salvaguardas: el modelo sirve como caso controlado para medir cuánto cambia la tasa de rechazo y la divergencia KL (0,0345) al ablacionar únicamente 40 tensores, lo que permite estudiar la localización de las direcciones de rechazo en un transformer multimodal.
- Evaluación de robustez de filtros de seguridad: equipos de seguridad pueden usar esta variante para probar si sus clasificadores de contenido detectan respuestas que el modelo base bloquearía, comparando pares de salidas entre el original y la ablación.
- Generación creativa sin restricciones excesivas: escritura de ficción, guiones o narrativa con temas sensibles donde el modelo base tiende a negarse; el modelo mantiene la calidad del QAT de Google en el 90 % de los pesos.
- Experimentación multimodal en local: con la variante GGUF de 3,04 GB (Q4_0) o la MLX de 4,30 GB, se puede ejecutar en portátiles con Apple Silicon o GPU de consumo para prototipos de descripción de imágenes y audio sin depender de APIs externas.
- Análisis de documentos con imágenes: al conservar intacta la torre de visión, puede extraer información de capturas, diagramas o formularios en flujos de investigación internos.
- Estudio de cuantización QAT: el repositorio documenta la paridad de perplejidad entre BF16 (48,36) y GGUF Q4_0 alineado (48,25), lo que lo convierte en un banco de pruebas para técnicas de cuantización que preservan calidad.
- Desarrollo de asistentes conversacionales de dominio acotado: para entornos de investigación donde se necesita un modelo pequeño (5,1 mil millones de parámetros) que no bloquee consultas legítimas sobre temas sensibles como salud, derecho o seguridad.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (`harmful_behaviors`, 100 prompts) | 0/100 | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0345 | 0 (por definición) |
| Perplejidad WikiText-2 (`llama-perplexity`, 40 chunks) | 48,36 ± 1,93 | no disponible |
| Perplejidad GGUF Q4_0 alineado | 48,25 | no disponible |
| Perplejidad MLX | 64,44 (64,51 en BF16) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,2 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada en Q4_0 (GGUF): alrededor de 3,04 GB de pesos, ejecutable en GPUs de 6-8 GB.
- VRAM estimada en MLX (Apple Silicon): 4,30 GB para la variante multimodal y 3,35 GB para la variante solo texto.
- GPU recomendadas: A100, H100 o L40S para BF16 con throughput alto; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3090, 4080 o 4070 Ti para cuantizaciones Q4_0 y Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB con Q4_0 o Q8_0, y en Apple Silicon (M1/M2/M3/M4) mediante MLX.
- Opciones de despliegue: transformers (BF16), llama.cpp y LM Studio (GGUF), mlx-vlm y mlx-lm (Apple Silicon). Compatible con endpoints según la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Mxx5/gemma4-E2B-heretic-v2-QAT-BF16 | 5,10 mil millones | no disponible | Texto, imagen y audio | Apache 2.0 | Ablación de rechazo, 0/100 rechazos |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | 5,10 mil millones | no disponible | Texto, imagen y audio | Apache 2.0 (según este repo) | Modelo base alineado, 99/100 rechazos |
| Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF | 5,10 mil millones | no disponible | Texto, imagen y audio | Apache 2.0 | Misma ablación en GGUF Q4_0/Q8_0 |
| Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX | 5,10 mil millones | no disponible | Texto, imagen y audio | Apache 2.0 | Misma ablación para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- La ablación reduce la tasa de rechazo a 0/100, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros propios; no debe desplegarse en producción orientada al público sin una capa externa de moderación.
- Riesgo elevado de alucinación en temas sensibles, ya que la eliminación de direcciones de rechazo no añade conocimiento ni calibración.
- Solo se modificaron 40 tensores, por lo que el resto del comportamiento (sesgos, errores factuales y estilo) es idéntico al del modelo base de Google; los sesgos del original persisten.
- Longitud de contexto e idiomas soportados no documentados en la información disponible; conviene verificar la model card del modelo base antes de asumir capacidades multilingües.
- La licencia Apache 2.0 se declara en este repositorio, pero el modelo base es de Google y puede estar sujeto a sus propios términos de uso; es responsabilidad del usuario verificar la compatibilidad para uso comercial.
- El autor declara que el modelo se ofrece únicamente con fines de investigación, educación y creatividad, sin garantías.
- La variante MLX muestra una perplejidad más alta (64,44) que la GGUF (48,25), lo que sugiere diferencias de calidad entre backends de cuantización.
- El repositorio tiene muy poca tracción (46 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validación independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
- Variante MLX multimodal: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX
- Variante MLX solo texto: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text
