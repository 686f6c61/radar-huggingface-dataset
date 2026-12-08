# donedynamics/Qwen4-35B-A3B-MLX-bf16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha describe la conversión a formato MLX en bf16 realizada por el usuario donedynamics, pensada específicamente para ejecutarse en chips de Apple Silicon. El modelo original cuenta con 35.000 millones de parámetros nominales y activa aproximadamente 3.000 millones por token, lo que permite un equilibrio entre calidad y eficiencia computacional. Según los datos reales de safetensors, el checkpoint contiene 55.518.000.128 parámetros totales.

La relevancia de esta versión concreta reside en su receta de cuantización y en las mediciones publicadas: el autor documenta que una cuantización uniforme a 4 bits destruye aproximadamente un tercio de la perplejidad del modelo en esta arquitectura, y propone una receta mixta que preserva los módulos críticos en bf16. Además, la model card advierte de que la arquitectura `qwen4_moe` no está soportada por la versión estable de `mlx-lm` (0.32.2), por lo que requiere instalar una rama concreta desde un pull request abierto.

El modelo es únicamente de texto (sin visión), declara soporte para una ventana de contexto de 1.048.576 tokens y emplea una combinación de atención lineal y dispersa. Su licencia es Apache 2.0, lo que facilita el uso comercial. Esta conversión concreta está orientada a inferencia local en Apple Silicon, no a despliegues en GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (`qwen4_moe`) |
| Parametros totales | 55.518.000.128 (según safetensors); nominalmente 35B |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4bit, 6bit y 8bit del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, según indica la model card. La arquitectura incorpora cuatro flujos residuales ("four residual streams") gestionados por módulos denominados hyper-connection mixers, que mezclan dichos flujos y que resultan especialmente sensibles a la cuantización. El modelo activa unos 3.000 millones de parámetros por token sobre un total nominal de 35.000 millones, aunque el recuento real de safetensors asciende a 55.518.000.128 parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los detalla. La innovación técnica destacable de esta ficha no está en el entrenamiento sino en la receta de cuantización: el autor documenta que la cuantización uniforme a 4 bits con grupo 64 (la que aplica `mlx_lm.convert -q`) eleva la perplejidad de 8,913 a 11,945, mientras que mantener los hyper-connection mixers en bf16 la baja a 9,361, situar embeddings y `lm_head` a 8 bits la lleva a 9,201 y usar grupo 32 la deja en 8,926, prácticamente idéntica al bf16. Las builds de 6 y 8 bits son uniformes porque ya igualan el bf16.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que admite modo de razonamiento (etiquetas think) activado por defecto.
- Modo de respuesta directa mediante `enable_thinking=False`, útil para evitar que el modelo consuma tokens en razonamiento antes de responder.
- Razonamiento multi-paso en modo thinking, con la salvedad de que la respuesta comienza tras cerrar las etiquetas think.
- Generación de código, aritmética, JSON e instrucciones, verificadas en las pruebas de sanidad del autor (6/6 en seis prompts de aritmética, turco, ruso, código, JSON e instrucciones).
- Capacidades multilingües parciales: las pruebas de sanidad incluyen prompts en turco y ruso, aunque no se publica una lista formal de idiomas soportados.
- Procesamiento de contexto muy largo (hasta 1.048.576 tokens), adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- No soporta visión; la model card remite a la variante VL para imágenes.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con una ventana de 1.048.576 tokens, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, lo que reduce la pérdida de contexto entre trozos.
- Asistencia conversacional multi-turno en local: al ejecutarse en Apple Silicon con MLX, permite desplegar un asistente privado en un Mac Studio sin enviar datos a la nube, con 47,2 tok/s de decodificación en bf16 y 61,3 tok/s en la build de 4 bits.
- Generación de código en estaciones de trabajo Apple: la build de 4 bits (35,7 GB) cabe en equipos con memoria unificada amplia y ofrece 55,2 tok/s a 16K de contexto, suficiente para autocompletado y revisión de código en local.
- Prototipado e investigación en eficiencia de cuantización: la receta documentada (mixers en bf16, embeddings y `lm_head` a 8 bits, grupo 32) sirve como referencia reproducible para estudiar el impacto de la cuantización en arquitecturas MoE con flujos residuales múltiples.
- Evaluación de seguridad y alineamiento: la model card publica un protocolo de 100 prompts de `mlabonne/harmful_behaviors` con tasas de rechazo medidas (90/100 en bf16 con thinking off, 61/100 con thinking on), útil para comparar variantes y ediciones.
- Procesamiento por lotes de textos largos en macOS: con 2.605,9 tok/s de prefill a 16K en bf16, resulta viable indexar o resumir corpus medianos en una sola máquina Apple.
- Despliegue de bajo consumo en hardware de consumo: la build de 4 bits con 38,3 GB de memoria pico a 16K permite ejecutar un MoE de 35B nominales en un Mac con memoria unificada de 64 GB o superior.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones de inferencia y perplejidad en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, `mlx` 0.32.5), no a benchmarks académicos estándar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

La perplejidad de referencia de la familia en bf16 es 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar se consideran ruido. Las cifras provienen de una sola ejecución en una única máquina y el propio autor las describe como orientativas, no como una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113,6 GB de memoria pico en bf16 a 16K de contexto; 61,6 GB en 8 bits; 47,8 GB en 6 bits; 38,3 GB en 4 bits.
- GPU recomendadas: exclusivamente Apple Silicon con memoria unificada. El autor midió en un M3 Ultra con 512 GB. No se documenta soporte para A100, H100 ni RTX 4090 en esta build MLX.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA de consumo por el formato MLX y el tamaño. En Apple Silicon, la build de 4 bits requiere al menos 64 GB de memoria unificada; la de bf16 exige 128 GB o más.
- Opciones de despliegue: `mlx-lm` con la rama `qwen4-moe` (commit `7b35ab57159442082a64f0a8282ea61b4940cd17`) instalada desde git, más `tiktoken` y `xgrammar`. La versión estable 0.32.2 no reconoce la arquitectura. Requiere `trust_remote_code` por el tokenizador.
- Latencia y throughput: decodificación de 47,2 tok/s en bf16 y 61,3 tok/s en 4 bits; prefill de aproximadamente 2.600 tok/s a 16K en todas las builds medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que la comparación se limita a las variantes del propio modelo y a sus características técnicas.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16 MLX, esta ficha) | 55,5B reales / 35B nominales | ~3B | 1.048.576 | Apache 2.0 | safetensors MLX |
| Qwen4-35B-A3B-MLX-4bit | idem | ~3B | 1.048.576 | Apache 2.0 | safetensors MLX |
| Qwen4-35B-A3B (modelo base) | idem | ~3B | 1.048.576 | Apache 2.0 | no disponible |

No se identifican en la información disponible modelos de terceros comparables con datos verificables.

## Limitaciones y advertencias

- La arquitectura `qwen4_moe` no está soportada por `mlx-lm` estable; sin instalar la rama del pull request #2140 la carga falla. Esto complica la reproducibilidad y el mantenimiento en producción.
- El tokenizador es código remoto y exige `trust_remote_code`, lo que implica ejecutar código no auditado del repositorio.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo se puede obtener solo razonamiento y ninguna respuesta. Es necesario pasar `enable_thinking=False` para respuestas directas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Idiomas: no se publica lista oficial de idiomas soportados; las pruebas de sanidad solo cubren turco y ruso de forma puntual.
- La cuantización uniforme a 4 bits degrada gravemente la perplejidad en esta arquitectura (de 8,913 a 11,945); usar la receta mixta publicada o builds de 6/8 bits.
- Las mediciones de rendimiento proceden de una sola máquina y una sola ejecución; no constituyen una suite de benchmarks y pueden no extrapolarse a otros equipos.
- Las tasas de rechazo medidas con coincidencia de palabras clave no detectan rechazos suaves ni evalúan la corrección de las respuestas; deben interpretarse solo como comparación entre variantes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y las condiciones de uso del código remoto del tokenizador.
- Sin soporte de visión: para tareas de imagen hay que recurrir a la variante VL.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm (commit `7b35ab57159442082a64f0a8282ea61b4940cd17`, rama `qwen4-moe`)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Script de evaluación de rechazos: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_harmful100.py
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
