# mlboydaisuke/LFM2.5-1.2B-Thinking-MLX-w4h8

## Resumen

LFM2.5-1.2B-Thinking-MLX-w4h8 es una cuantización en formato MLX del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por el usuario mlboydaisuke. El modelo base es un modelo de lenguaje de 1,2B de parámetros de LiquidAI, diseñado para generación de texto y conversación con modo de razonamiento explícito. Esta variante concreta no es un modelo nuevo, sino un empaquetado optimizado para ejecutarse con mlx-lm en Macs con Apple Silicon.

La relevancia de esta publicación es de tipo metodológico: forma parte del proyecto edge-llm-bench, cuyo objetivo es comparar runtimes de inferencia sobre el mismo modelo solo cuando cada runtime almacena el cuerpo, el embedding de tokens y la cabeza de salida con los mismos anchos de cuantización. Para ello, esta variante usa 4 bits en todas las capas lineales del cuerpo y 8 bits en el embedding de tokens, con el output head atado al embedding, y bfloat16 para 55 tensores pequeños como las normas.

El repositorio ocupa 0,8 GB y se distribuye con la licencia LFM Open License v1.0. Es una opción práctica para desarrolladores que quieran ejecutar el modelo 1.2B de LiquidAI en local sobre hardware Apple, o para experimentos reproducibles de comparación de runtimes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base LFM2.5 de LiquidAI) |
| Parámetros totales | No disponible (el ID indica 1,2B, dato no verificado en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Cuantización afín MLX: cuerpo en 4 bits, token embedding en 8 bits, output head atado al embedding, tensores pequeños (55, como normas) en bfloat16; group_size 32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0, license: other) |
| Formato de pesos | safetensors (formato MLX, librería mlx / mlx-lm) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base LFM2.5-1.2B-Thinking ni sus datos de entrenamiento; estos datos deben consultarse en la model card del repositorio original LiquidAI/LFM2.5-1.2B-Thinking. Lo que sí está documentado es el proceso de cuantización: se parte de los ficheros del modelo original en la revisión fa4681e33c27d2861d1eacc9d29ccb68840344a0 y se aplica la conversión de mlx-lm 0.32.2 con cuantización afín y una regla de cuantización personalizada.

La regla `quant_predicate` asigna 4 bits con group_size 32 a todas las capas lineales del cuerpo, 8 bits con group_size 32 a los módulos `embed_tokens` y `lm_head` (quedando la cabeza atada al embedding), y deja sin cuantizar los tensores que no tienen método `to_quantized`, que son 55 tensores pequeños como las normas, almacenados en bfloat16. El objetivo explícito es que los anchos de cuantización coincidan con los de `LFM2.5-1.2B-Thinking_int4.litertlm` de litert-community/LFM2.5-1.2B-Thinking y con el GGUF `LFM2.5-1.2B-Thinking-Q4_0-head-emb-Q8_0.gguf` de mlboydaisuke/edge-llm-bench-files, permitiendo así comparaciones justas entre runtimes de edge.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tags conversational).
- Modo de razonamiento explícito, indicado por el nombre "Thinking" del modelo base; la model card de esta variante no detalla el formato de las etiquetas think.
- Ejecución local en Apple Silicon mediante mlx-lm.
- Compatibilidad declarada como modelo base cuantizado de LiquidAI/LFM2.5-1.2B-Thinking.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada para esta variante.

## Casos de uso

- Comparación de runtimes de inferencia en edge: el paquete está creado expresamente para edge-llm-bench, de modo que investigadores pueden medir latencia, memoria y calidad de mlx-lm frente a LiteRT-LM y llama.cpp con anchos de cuantización idénticos (4 bits en cuerpo, 8 bits en embedding y cabeza).
- Inferencia local en Macs con Apple Silicon: con `mlx_lm.generate` se puede desplegar un modelo conversacional de 1,2B en portátiles y equipos de sobremesa Apple sin GPU dedicada, ideal para prototipos offline.
- Asistente personal de bajo coste: el tamaño reducido del repositorio (0,8 GB) permite incluirlo en aplicaciones de escritorio para generación de texto y respuestas conversacionales en local, sin conexión a servicios en la nube.
- Validación funcional de pipelines MLX: la model card confirma que, con mlx-lm 0.32.2 sobre CPU Linux x86_64, el modelo respondió correctamente a cuatro preguntas cortas, por lo que sirve como smoke test en entornos de integración continua antes de ejecutar pruebas más pesadas.
- Experimentación académica reproducible: al documentarse la revisión exacta del modelo origen y el script de cuantización, investigadores pueden replicar exactamente esta cuantización y variar los parámetros (bits, group_size) para estudiar el impacto en calidad.
- Base para prototipos de razonamiento de bajo consumo: al tratarse de una variante "Thinking", puede emplearse en demostraciones de generación de razonamiento paso a paso en dispositivos con recursos limitados, aunque el rendimiento real en tareas de razonamiento no está cuantificado en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente una comprobación funcional básica: cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 en CPU Linux x86_64.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 0,8 GB, por lo que la inferencia cabe holgadamente en memoria unificada de Macs actuales; no se proporcionan cifras de uso de memoria durante la inferencia.
- GPU recomendadas: Apple Silicon (entorno objetivo declarado, con mlx-lm 0.32.2). No hay datos sobre GPUs NVIDIA u otras.
- Compatibilidad con consumer GPU: sí, el modelo está pensado para hardware de consumo tipo Mac Apple Silicon; no hay datos sobre GPUs de escritorio NVIDIA/AMD.
- Opciones de despliegue: mlx-lm (versión probada 0.32.2) sobre macOS Apple Silicon; el autor indica que también funciona en CPU Linux x86_64 con mlx-lm 0.32.2. Para vLLM, llama.cpp, Ollama o TGI sería necesario el formato correspondiente (esta variante es exclusiva de MLX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Licencia | Notas |
|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-MLX-w4h8 (este) | MLX safetensors | 4 bits cuerpo, 8 bits embedding/cabeza, bf16 en tensores pequeños | LFM Open License v1.0 | Pensado para edge-llm-bench y mlx-lm |
| LFM2.5-1.2B-Thinking_int4.litertlm (litert-community) | LiteRT-LM | Mismos anchos (4 bits cuerpo, 8 bits embedding/cabeza) | No disponible | Runtime LiteRT; mismos anchos para comparación |
| LFM2.5-1.2B-Thinking-Q4_0-head-emb-Q8_0.gguf (edge-llm-bench-files) | GGUF | Mismos anchos (Q4_0 cuerpo, Q8_0 embedding/cabeza) | No disponible | Runtime llama.cpp; mismos anchos para comparación |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | safetensors | Pesos originales sin cuantizar | LFM Open License v1.0 | Modelo de referencia del que derivan las tres variantes |

## Limitaciones y advertencias

- No es un modelo original: es una cuantización del modelo base LFM2.5-1.2B-Thinking; los datos de entrenamiento, sesgos y rendimiento del base no se detallan en esta ficha.
- El alcance del recuento de parámetros no está verificado en la información disponible; no debe inferirse el tamaño o la VRAM a partir del ID.
- Licencia LFM Open License v1.0: permite copias y obras derivadas bajo sus condiciones, incluida la entrega de una copia de la licencia a cada receptor, y solo autoriza uso comercial a personas o entidades con ingresos anuales inferiores a 10 millones de dólares estadounidenses (secciones 1 y 5). Es imprescindible leerla antes de cualquier uso comercial.
- La model card no documenta idiomas soportados; el multilingüismo no puede asumirse.
- No hay evaluación de calidad ni de riesgo de alucinación publicada para esta cuantización; la única prueba reportada es funcional (cuatro preguntas).
- Es específico de MLX y mlx-lm 0.32.2; para otros runtimes hay que usar los paquetes equivalentes de LiteRT o GGUF.
- El repositorio tiene una adopción muy baja (73 descargas, 1 like), por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-1.2B-Thinking-MLX-w4h8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Proyecto de benchmarks: https://github.com/john-rocky/edge-llm-bench
- Ficheros comparativos GGUF: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Variante LiteRT: https://huggingface.co/litert-community/LFM2.5-1.2B-Thinking
- Licencia: https://huggingface.co/mlboydaisuke/LFM2.5-1.2B-Thinking-MLX-w4h8/blob/main/LICENSE
