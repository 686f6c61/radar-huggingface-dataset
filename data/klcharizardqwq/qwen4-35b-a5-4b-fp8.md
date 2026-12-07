# klcharizardqwq/Qwen4-35B-A5.4B-FP8

## Resumen

Qwen4-35B-A5.4B-FP8 es una modificación del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen en la que se reaplica el bloque central de la red tres veces, dando lugar a un transformer "loopeado" con 72 capas lógicas sobre las 40 físicas originales. Lo publica el usuario independiente klcharizardqwq en Hugging Face y su interés radica en que explora una técnica poco habitual (reutilización de bloques con puertas de cruce entre pasadas) para aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados.

El modelo conserva la arquitectura MoE de Qwen4 con expertos en FP8 y tronco en BF16, y añade un estado recurrente DeltaNet y celdas KV independientes por pasada. El resultado es un modelo de 35.486 millones de parámetros totales con unos 5.400 millones activos por token, pensado para generación de texto multimodal (image-text-to-text) aunque el entrenamiento se realizó solo con texto.

La relevancia es doble: por un lado demuestra que un ajuste de ~20,7 millones de tokens en una sola GPU RTX PRO 6000 basta para introducir un mecanismo de razonamiento latente por pasadas; por otro, expone las limitaciones prácticas de este tipo de retrofits, como la ausencia de caché KV en el wrapper y la necesidad de parchear llama.cpp para obtener resultados correctos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration con wrapper LoopedQwen4ForCausalLM; MoE con transformer loopeado (3 pasadas sobre el núcleo central) |
| Parametros totales | 35.486.144.368 (35,49 B) |
| Parametros activos | 5,4 B (3 B base x 72/40) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en expertos, BF16 en tensores del tronco; existe build GGUF en repo aparte |
| Idiomas soportados | en (inglés, según model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards, 59,3 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8 y reorganiza sus 40 capas físicas en tres etapas: un preludio de 12 capas que se ejecuta una sola vez (la capa 2 incluye una tabla de n-gramas de 20B parámetros, el "Engram", congelada en memoria del host para no reinyectar n-gramas en pasadas posteriores), un núcleo loopeado de 16 capas que se reproduce tres veces y una coda de 12 capas que proyecta el estado oculto a logits de vocabulario. La cuenta lógica es 12 + 16x3 + 12 = 72 capas, y cada pasada mantiene sus propias celdas KV y su estado recurrente DeltaNet, de modo que el runtime necesita 72 slots en lugar de 40.

Cada pasada adicional arranca de la salida del preludio más un mensaje con puerta procedente de la pasada anterior: `h_passN = prelude + tanh(gate_N) * proj(rms_norm(h_passN-1)) + step_emb_N`. La proyección y la normalización RMS actúan por stream (Qwen4 mantiene 4 streams residuales de 2048 dimensiones aplanados a 8192), mientras que `tanh(gate)` es un vector por canal compartido entre streams. Las puertas se inicializan a cero, por lo que en el paso 0 el retrofit reproduce exactamente el modelo base. El entrenamiento consistió en 5.053 pasos y unos 20,7 millones de tokens, durante 2,87 horas en una RTX PRO 6000 de 96 GB, con adaptadores LoRA y routers MoE entrenados y luego fusionados en los pesos finales. Las magnitudes de las puertas quedaron muy pequeñas (`|g1| = 0,0107`, `|g2| = 0,0056`, `|emb| = 0,0131`), señal de que las pasadas adicionales se desvían solo ligeramente del comportamiento base.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante el mecanismo de pasadas repetidas sobre el núcleo loopeado.
- Razonamiento matemático y resolución de ecuaciones (el ejemplo de la model card plantea una ecuación racional).
- Generación de código, aunque no hay benchmarks publicados que lo cuantifiquen.
- Procesamiento de imagen y vídeo a nivel de arquitectura: el ViT de Qwen4 (27 bloques, 1152 de ancho, proyección 2048) está presente y el `forward` acepta `pixel_values`, pero el camino loopeado no se ha probado con imágenes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: el diseño apunta a ello (latent-reasoning, looped-transformer), pero sin benchmarks ni validación publicada.
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Investigación sobre transformers loopeados: el modelo sirve como banco de pruebas reproducible para estudiar cómo afecta la repetición de bloques al razonamiento, ya que `num_loops=1` recupera el comportamiento base y permite comparaciones controladas.
- Experimentos de razonamiento latente: útil para grupos que investigan si la profundidad efectiva adicional mejora tareas de matemáticas o lógica sin aumentar parámetros almacenados.
- Fine-tuning académico con presupuesto reducido: al ser un retrofit entrenado en 2,87 horas en una sola GPU, es un punto de partida asequible para estudiar variantes de puertas de cruce o de número de pasadas.
- Evaluación comparativa de infraestructuras de inferencia: permite medir el coste real de mantener 72 slots KV/DeltaNet frente a 40, útil para quienes diseñan runners con caché.
- Prototipado de asistentes técnicos en inglés: con licencia Apache 2.0 y pesos FP8, se puede desplegar en entornos de investigación sin restricciones comerciales.
- Docencia y divulgación: el código del wrapper (`modeling_looped_qwen4.py`) y el `loop_config.json` documentan de forma explícita la mecánica de las pasadas, lo que lo hace didáctico para explicar arquitecturas MoE con recurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que AIME 2024, Terminal-Bench 4.1 y DeepSWE 1.1 están pendientes porque requieren un runner con caché KV que aún no existe.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 59,3 GB en FP8/BF16, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantización adicional.
- GPU recomendadas: A100 80GB, H100 80GB, RTX PRO 6000 (96 GB, la usada para entrenar). En consumer GPU solo cabría mediante cuantización GGUF agresiva (Q4 o inferior) y con el parche de llama.cpp.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el wrapper `load_looped_qwen4()`; llama.cpp solo con la rama parcheada `kl-charizard/llama.cpp@qwen4exp-3pass-loop`. vLLM, TGI y Ollama no están soportados en la información disponible.
- Latencia y throughput: no disponibles. El wrapper fija `use_cache=False`, de modo que la generación recomputa el prefijo en cada paso, lo que degrada gravemente el throughput en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A5.4B-FP8 (este) | 35,49 B | 5,4 B | no disponible | Apache 2.0 | 72 capas lógicas, sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B-FP8 (base) | ~35 B | 3 B | no disponible | Apache 2.0 | 40 capas, referencia de comparación (`num_loops=1`) |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con ~20,7 millones de tokens en 5.053 pasos; las puertas quedaron casi a cero, así que la mejora esperable es modesta y no un modelo cualitativamente distinto.
- El wrapper no implementa caché: `forward` fuerza `use_cache=False` y la generación recomputa el prefijo en cada token, con el coste de latencia que ello implica.
- llama.cpp estándar ejecuta los 40 bloques una sola vez, carga sin errores y devuelve salidas incorrectas; es obligatorio usar la rama parcheada.
- El ViT está presente pero el camino loopeado no se ha validado con imágenes; la calidad multimodal debe considerarse no medida.
- Solo se declara inglés; no hay información sobre otros idiomas.
- No hay benchmarks publicados (AIME 2024, Terminal-Bench 4.1, DeepSWE 1.1 pendientes), por lo que no se puede verificar la calidad frente al base.
- La model card corrige errores del `loop_config.json` original (coda como `29-39` y 74 capas lógicas en lugar de 16/72), lo que sugiere cierta fragilidad en la documentación del proyecto.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y el estado experimental del código desaconsejan producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build GGUF: https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8-GGUF
- Rama parcheada de llama.cpp: https://github.com/kl-charizard/llama.cpp/tree/qwen4exp-3pass-loop
- Dataset de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
