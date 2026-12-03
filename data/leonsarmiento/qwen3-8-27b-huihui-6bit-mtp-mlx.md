# leonsarmiento/Qwen3.8-27B-huihui-6bit-mtp-mlx

## Resumen

Qwen3.8-27B-huihui-6bit-mtp-mlx es una cuantización uniforme en 6 bits (formato MLX) del fine-tune abliterado Huihui-Qwen3.8-27B-abliterated, que a su vez deriva del modelo multimodal Qwen/Qwen3.8-27B. Lo publica el usuario leonsarmiento y está pensado para ejecutarse exclusivamente con el runtime oMLX sobre hardware Apple Silicon. Empaqueta los cabezales de predicción multi-token (MTP) del fine-tune original, lo que permite activar decodificación especulativa nativa tipo Lightning MTP sin necesidad de descargar un drafter separado.

El modelo conserva la torre de visión del original (pipeline image-text-to-text) y una ventana de contexto propia de la familia Qwen3.8, aunque la model card no explicita la cifra exacta. Su principal atractivo es ofrecer un modelo de 27.781 millones de parámetros con capacidades multimodales, razonamiento y tool calling en un paquete de 23,27 GB que cabe en equipos con memoria unificada de 32 GB o superior. La variante abliterada elimina los rechazos del modelo base mediante una técnica de abliteración aplicada solo a las capas 18-51.

Es relevante ahora porque combina tres tendencias: cuantización de precisión mixta para despliegue local, decodificación especulativa integrada en el propio checkpoint y modelos "sin censura" para investigación. No obstante, el ecosistema es muy restringido (solo oMLX), la documentación de benchmarks es inexistente y el fine-tune abliterado es, según su propia fuente, una prueba de concepto cruda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con atención lineal y cabezales MTP; cuantización MLX affine |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits uniforme, group_size=64, ~6,5 bpw; normas en bf16; bloque MTP en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 23,27 GB; requiere oMLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal con torre de visión y atención lineal en parte de sus capas, orientado a tareas image-text-to-text. Esta build concreta aplica una cuantización MLX uniforme de 6 bits (group_size 64) a todas las capas cuantizables: atención, atención lineal, MLP, embeddings, lm_head y torre de visión. Las normas se mantienen en bf16 y el bloque MTP se preserva íntegro en bf16 sin cuantizar (fc.weight y 7 capas lineales bit-idénticas al origen), con `mtp_num_hidden_layers: 1` y `mtp_use_dedicated_embeddings: false`.

El fine-tune intermedio, Huihui-Qwen3.8-27B-abliterated, se generó mediante abliteración con la herramienta remove-refusals-with-transformers, aplicada únicamente a las capas 18-51 (las 15 primeras se mantienen intactas para preservar rendimiento). La model card del fine-tune reconoce que es una implementación de prueba de concepto sin TransformerLens ni mediciones formales de tasa de rechazo. La innovación técnica destacable de esta build es el empaquetado de los cabezales MTP (formato `mtp.*` compatible con la convención oQ) que habilita decodificación especulativa Lightning MTP en oMLX: aceptación medida del 83,5 %, 87,5 % y 92,3 % en tres prompts, con 3,15-3,92 tokens por ciclo y 8,9-16,9 tok/s.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat idéntica al origen.
- Razonamiento con modo thinking y parámetro `reasoning_effort` en {low, medium, high, xhigh}, por defecto xhigh.
- Tool calling y function calling vía `tool_call_parser: qwen3_xml`.
- Parsing de razonamiento con `reasoning_parser: qwen3`.
- Capacidades multimodales image-text-to-text gracias a la torre de visión preservada (soportada por mlx-vlm).
- Decodificación especulativa Lightning MTP integrada (solo en oMLX).
- Generación de código y matemáticas (verificado en la comprobación de coherencia: 15×37=555 y salida `[3, 6, 9]`).
- Comportamiento sin rechazos (abliterado) ante peticiones que el modelo base rechazaría.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: servir con oMLX permite conversaciones multi-turno con contexto amplio y modo thinking, aprovechando la memoria unificada de Apple Silicon para mantener el modelo de 23,27 GB residente.
- Análisis de imágenes con descripción y razonamiento: la torre de visión preservada permite tareas image-text-to-text como captioning, VQA o extracción de información de capturas y documentos escaneados.
- Automatización de agentes con tool calling: el parser qwen3_xml y el soporte de function calling permiten integrar el modelo en flujos de agentes que invocan APIs externas y ejecutan razonamiento multi-paso.
- Generación de código asistida en local: útil en entornos sin conexión o con requisitos de privacidad, donde el desarrollador prefiere no enviar código a la nube.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento del modelo sin rechazos, comparando respuestas frente al Qwen3.8-27B original en experimentos controlados.
- Evaluación de decodificación especulativa: el empaquetado MTP sirve como banco de pruebas para medir tasas de aceptación y ganancias de throughput en distintos tipos de prompt.
- Prototipado de asistentes multimodales en Apple Silicon: ideal para demos y pruebas de concepto que necesitan visión, razonamiento y tool calling en un único checkpoint sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay tabla de benchmarks pp/tg y que las mediciones pendientes. Solo se documenta una comprobación de coherencia y las métricas de aceptación de MTP:

| Metrica | Valor |
|---|---|
| Coherencia (math/instruct/code) | 3/3 correctas |
| Aceptacion MTP (3 prompts) | 83,5 % / 87,5 % / 92,3 % |
| Tokens por ciclo MTP | 3,15 / 3,36 / 3,92 |
| Throughput observado | 8,9-16,9 tok/s (prompts ≤ 80 tokens) |
| Verificacion offline | 8/8 PASS |

## Requisitos de hardware

- VRAM/memoria unificada: ~23,3 GB para los pesos en 6 bits; se recomienda al menos 32 GB de memoria unificada para dejar margen a KV cache y overhead del runtime.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series Pro/Max/Ultra). No es compatible con GPU NVIDIA/AMD en este formato.
- Cabe en consumer hardware Apple: sí, en equipos con 32 GB o más (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores).
- Opciones de despliegue: exclusivamente oMLX (requerido para los cabezales MTP). LM Studio carga el modelo base pero ignora los cabezales MTP, perdiendo la aceleración. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato MLX.
- Latencia y throughput: 8,9-16,9 tok/s con MTP activo en las pruebas del autor; sin MTP se espera menor throughput. No hay tabla pp/tg publicada.
- Recomendación del autor: desactivar TurboQuant KV cache (MTP no muestra ventaja con ella activa) y desactivar MTP en tareas con mucho razonamiento (en Qwen3.6-35B MATHQA se midió -7 pp de precisión y +20 % de tiempo de pared con MTP activo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| leonsarmiento/Qwen3.8-27B-huihui-6bit-mtp-mlx | ~27,8 B | no disponible | apache-2.0 | MLX 6-bit | Solo oMLX; MTP integrado; abliterado |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27,8 B | no disponible | apache-2.0 | safetensors BF16 | Modelo base del que deriva; sin cuantizar; ~55 GB |
| Jundot/Qwen3.8-27B-oQ4e-mtp | ~27,8 B | no disponible | no disponible | MLX oQ4e | Mismo formato MTP; cuantización 4 bits (menor precisión, menor tamaño) |
| Qwen/Qwen3.8-27B | ~27,8 B | no disponible | no disponible | safetensors | Modelo original con rechazos; referencia de rendimiento |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Ecosistema restringido: solo funciona con oMLX; LM Studio y otros runtimes pierden la aceleración MTP o no cargan el formato.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni tablas pp/tg, lo que impide evaluar su calidad frente al original.
- Abliteración como prueba de concepto: la fuente del fine-tune reconoce que es una implementación cruda, sin TransformerLens ni mediciones formales de tasa de rechazo; el comportamiento sin censura puede degradar la calidad en tareas sensibles.
- Riesgo de alucinación: inherente a los modelos de 27 B; la abliteración puede aumentar la confianza en respuestas incorrectas al eliminar rechazos.
- Idiomas soportados no documentados: no se especifica cobertura multilingüe.
- Contexto no documentado: la model card no indica la longitud de contexto, lo que complica planificar cargas de trabajo con prompts largos.
- MTP contraproducente en razonamiento: el propio autor advierte de pérdida de precisión y mayor tiempo en tareas de thinking con MTP activo.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B y del fine-tune abliterado, ya que la cadena de derivación puede imponer condiciones adicionales.
- Fecha de creación futura (2026-12-01) en los metadatos: tratar con cautela la procedencia y verificar la integridad de los pesos antes de usarlos en producción.
- TurboQuant KV cache debe permanecer desactivada para aprovechar MTP.

## Enlaces

- Hugging Face: https://huggingface.co/leonsarmiento/Qwen3.8-27B-huihui-6bit-mtp-mlx
- Modelo base del fine-tune: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de referencia MTP: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4e-mtp
- Herramienta de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
