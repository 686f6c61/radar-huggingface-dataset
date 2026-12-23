# hahayhe/test-time-co-evolution-9B

## Resumen

Checkpoint de ajuste fino supervisado (SFT) de pesos completos derivado de Qwen/Qwen3.5-9B, publicado por el usuario hahayhe bajo el nombre test-time-co-evolution-9B. Se trata de la iteracion 1500 de un entrenamiento planificado de 3 epocas y 1638 pasos (aproximadamente 2,75 epocas completadas), por lo que no es el modelo final del run. El checkpoint se distribuye en formato Safetensors estandar de Hugging Face, sin necesidad de fusionar adaptadores, y conserva la torre de vision y el proyector multimodal originales del modelo base, aunque el SFT se realizo unicamente con datos de texto.

El modelo esta etiquetado como image-text-to-text y mantiene la arquitectura Qwen3.5 con soporte de razonamiento (thinking) y uso de herramientas (tool-use). Su relevancia radica en que documenta un experimento de co-evolucion en tiempo de test sobre un modelo de 9.410 millones de parametros, con un corte de contexto de entrenamiento de 32.768 tokens y una licencia permisiva Apache-2.0. El repositorio ocupa 18,8 GB e incluye pesos completos, configuracion, tokenizador, plantilla de chat y procesador de imagen/video.

Al ser un checkpoint intermedio con 11 descargas y sin evaluaciones exhaustivas publicadas, debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal con atencion lineal opcional; clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (corte de SFT); configuracion de contexto original retenida, sin validar mas alla del corte |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el ejemplo de la model card usa chino; no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`), mas configuracion, tokenizador y procesador |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del base Qwen/Qwen3.5-9B, implementada en Transformers como `Qwen3_5ForConditionalGeneration`. Incluye una torre de vision y un proyector multimodal, ambos congelados durante el ajuste fino, y admite kernels de atencion lineal opcionales (flash-linear-attention 0.4.2 y causal-conv1d 1.6.2.post1 en el entorno probado) para mejorar el rendimiento. El stack de referencia es PyTorch 2.8.0+cu128, Transformers 5.8.0, Accelerate 1.11.0, BF16 y SDPA sobre una NVIDIA A800.

El entrenamiento consistio en SFT de pesos completos sobre 69.820 muestras de trayectorias por paso, con solo la respuesta final del asistente supervisada (incluyendo texto de razonamiento y respuesta) y los mensajes historicos como contexto. Hiperparametros: corte de 32.768 tokens, batch efectivo de 128, tasa de aprendizaje 1e-5, schedule coseno con 10 % de warmup. El checkpoint corresponde al paso 1500 de 1638. La carga directa del paso 1500 no reporto parametros faltantes, inesperados ni con forma incorrecta; las pruebas de humo (aritmetica 17 * 23 = 391 y generacion de funcion Python) produjeron logits finitos y tokens de fin normales, pero no constituyen evaluaciones de capacidad. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento activable (`enable_thinking=True`), con etiquetas think en la salida.
- Uso de herramientas (tool-use / function calling), segun las etiquetas del repositorio.
- Razonamiento y matematicas basicas verificadas en pruebas de humo (por ejemplo, 17 * 23 = 391).
- Generacion de codigo, verificada con la generacion de una funcion Python.
- Capacidad multimodal image-text-to-text heredada del base (torre de vision y proyector incluidos), aunque no evaluada tras el SFT.
- Capacidades multilingues: no disponible (sin lista declarada de idiomas).

## Casos de uso

- Asistente conversacional con razonamiento explicito: el modelo puede gestionar dialogos multi-turno activando el modo thinking y separando el razonamiento de la respuesta final mediante las etiquetas think, util para tareas que requieren justificar pasos intermedios.
- Agentes con uso de herramientas: al soportar tool-use, puede integrarse en flujos donde el modelo decide llamar a funciones externas (APIs, calculadoras, busquedas) y encadenar varios pasos antes de responder.
- Generacion de codigo asistida: la capacidad verificada de generar funciones Python permite usarlo en entornos de autocompletado o generacion de scripts, siempre que se valide el codigo producido.
- Prototipado de investigacion sobre co-evolucion en tiempo de test: al ser un checkpoint intermedio documentado (paso 1500 de 1638), es adecuado para estudiar la evolucion de capacidades durante el SFT y comparar con el modelo base.
- Evaluacion de tecnicas de razonamiento: el modo thinking y el corte de 32.768 tokens permiten probar prompts largos con cadenas de razonamiento extensas en entornos de investigacion.
- Clasificacion y extraccion de informacion en texto largo: con 32.768 tokens de contexto, puede procesar documentos extensos para resumir o extraer datos, aunque sin garantias de calidad por la ausencia de benchmarks.
- Experimentos multimodales exploratorios: la torre de vision se conserva, por lo que puede probarse en tareas image-text-to-text, si bien la calidad tras el SFT de solo texto no ha sido evaluada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas pruebas reportadas son de humo: carga directa del paso 1500 sin parametros faltantes o inesperados, generacion aritmetica correcta (17 * 23 = 391) y generacion de una funcion Python con logits finitos y tokens de fin normales. La model card indica explicitamente que estas pruebas no son evaluaciones exhaustivas de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,3 GiB de memoria GPU asignada por PyTorch en inferencia con prompt corto, en BF16 y SDPA. Contextos mas largos, batches mayores y otros motores requieren mas memoria.
- GPU recomendadas: NVIDIA A800 (entorno probado); por el consumo de memoria, se necesita al menos una GPU con 24 GB o mas para prompts cortos en BF16 (por ejemplo, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 4090) para prompts cortos; en GPUs de 16 GB o menos no cabe en BF16 sin cuantizacion, y no se publican cuantizaciones.
- Opciones de despliegue: Transformers (probado), vLLM con soporte de Qwen3.5 (`vllm serve hahayhe/test-time-co-evolution-9B --dtype bfloat16 --max-model-len 32768`), y kernels opcionales flash-linear-attention y causal-conv1d para mejorar throughput. El rendimiento en vLLM no ha sido medido para esta release.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| test-time-co-evolution-9B (este) | 9,41 mil millones | 32.768 tokens (corte SFT) | Solo pruebas de humo | Apache-2.0 | Hugging Face, 11 descargas |
| Qwen/Qwen3.5-9B (base) | 9 mil millones (aproximado, segun nombre) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base oficial) |
| Alternativas de ~9B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. El checkpoint comparte arquitectura, tamano y licencia con su base, diferenciandose por el SFT de 69.820 muestras y el corte de entrenamiento de 32.768 tokens.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1500 de 1638 (aproximadamente 2,75 de 3 epocas); no es el modelo final del run.
- Sin benchmarks: no hay evaluaciones de capacidad publicadas; las pruebas de humo no permiten inferir calidad en produccion.
- Contexto no validado: la configuracion original de contexto se retiene, pero no se han validado longitudes superiores al corte de SFT de 32.768 tokens.
- Multimodalidad no evaluada: el SFT uso solo datos de texto; la calidad de imagen y video tras el ajuste no ha sido evaluada, pese a incluir la torre de vision.
- Idiomas no declarados: no hay lista de idiomas soportados; el ejemplo de la model card esta en chino.
- Riesgo de alucinacion y sesgos: no disponible; no se documentan analisis de sesgo ni tasas de alucinacion.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los avisos de LICENSE y NOTICE, y las condiciones del modelo base Qwen3.5-9B.
- Artefacto de investigacion: 11 descargas y 0 likes; sin soporte ni mantenimiento declarado.
- Datos de entrenamiento excluidos: no se publican datos, trayectorias crudas, credenciales, shards de optimizador ni estado RNG, lo que limita la reproducibilidad.
- Memoria: 21,3 GiB en prompt corto en BF16; no hay cuantizaciones publicadas para reducir requisitos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hahayhe/test-time-co-evolution-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/hahayhe/test-time-co-evolution-9B/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hahayhe/test-time-co-evolution-9B/blob/main/NOTICE
- Resumen de entrenamiento: https://huggingface.co/hahayhe/test-time-co-evolution-9B/blob/main/training_summary.json
- Otros enlaces (papers, blogs, demos): no disponible.
