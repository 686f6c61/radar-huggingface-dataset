# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una edición "abliterated" (con los mecanismos de rechazo suprimidos) del Qwen/Qwen4-35B-A3B original de Alibaba. La publica el usuario donedynamics, orientada específicamente a Apple Silicon mediante el framework MLX. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35B parámetros nominales y unos 3B activos por token, capaz de procesar texto e imágenes (pipeline image-text-to-text) con una ventana de contexto de 1.048.576 tokens.

El interés de esta ficha no reside en el modelo base, sino en el trabajo de medición que acompaña a la conversión: el autor publica tasas de rechazo medidas a cada precisión, además de perplejidad, velocidad de decodificación, memoria pico y una prueba de visión sintética. Esto responde a una advertencia de los editores originales de que cuantizar los expertos modificados podía debilitar la edición sin que nadie lo hubiera medido. El repositorio pesa 112 GB y requiere una versión no publicada de mlx-lm que da soporte a la arquitectura `qwen4_moe`.

Es relevante ahora porque demuestra un flujo de trabajo reproducible para llevar modelos MoE multimodales de gran tamaño a hardware de Apple, con métricas honestas y un recetario de cuantización documentado. No obstante, su naturaleza "uncensored" y su dependencia de código no fusionado lo convierten en una pieza de evaluación e investigación más que en un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4_moe` (transformer con mezcla de expertos y torre de visión) |
| Parametros totales | 55.964.571.376 (55,96B, según safetensors); nominal 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (este repo); también publicados 4-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | no disponible (la model card no los enumera; la prueba de sanidad incluye turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en MLX (bf16), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con cuatro flujos residuales ("four residual streams") combinados mediante módulos *hyper-connection mixers*. Esa es precisamente la parte que el autor identifica como crítica para la cuantización: albergando pocos parámetros, conservarlos en bf16 apenas encarece el modelo pero evita buena parte de la degradación de perplejidad. La torre de visión se mantiene íntegra, de ahí el sufijo VL y el pipeline image-text-to-text. El contexto alcanza 1.048.576 tokens.

Sobre el entrenamiento no hay datos en la información disponible: se desconoce el número de tokens, la composición del dataset y si hubo RLHF o DPO. Lo que sí se documenta es la edición: se parte de Qwen/Qwen4-35B-A3B y se le aplica una ablación de rechazos (refusal ablation) que da lugar a OpenUncensored/Qwen4-35B-A3B-Uncensored. Esta conversión MLX no reentrena pesos, solo transforma el formato y mide el efecto de la cuantización sobre la edición. La decodificación soporta modo de razonamiento (etiquetas think) activado por defecto en la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento con modo thinking opcional; se puede desactivar con `enable_thinking=False` para respuestas directas.
- Comprensión de imágenes (image-text-to-text): acepta una o varias imágenes mediante tokens `<|image_pad|>`, una por cada `--image`.
- Capacidades multilingües parcialmente verificadas: la prueba de sanidad cubre turco y ruso, aunque no se publica la lista oficial de idiomas.
- Generación de código y JSON (incluidos en la prueba de sanidad de seis prompts).
- Aritmética básica e instrucciones (también en la prueba de sanidad).
- Comportamiento "uncensored": se ha suprimido el mecanismo de rechazo, con tasas medidas en el conjunto harmful_behaviors.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Evaluación de robustez de ediciones "abliterated": usar las tasas de rechazo medidas a cada precisión para estudiar cómo la cuantización afecta a la supresión de rechazos antes de desplegar cualquier variante.
- Investigación en Apple Silicon: reproducir el recetario de cuantización (mixers en bf16, embeddings y lm_head a 8 bits, grupo 32) para comparar perplejidad y velocidad en M3 Ultra y otros chips.
- Análisis de documentos con imagen y texto: aprovechar el contexto de 1M tokens y la torre de visión para tareas de descripción y extracción sobre capturas o figuras, con la salvedad de que la prueba de visión es sintética y limitada.
- Prototipado local de asistentes conversacionales: ejecutar el modelo en un Mac Studio con 512 GB mediante mlx_lm para iterar sobre prompts sin depender de la nube.
- Generación de código y JSON en entornos de desarrollo locales: la prueba de sanidad confirma respuestas correctas en estos formatos, útil para scripts de automatización en el propio equipo.
- Estudio comparativo de precisión: usar los cuatro builds (4, 6, 8 bits y bf16) con la misma semilla para medir el compromiso entre tamaño, velocidad y calidad en una arquitectura MoE multimodal.
- Docencia y divulgación: ilustrar cómo se mide la perplejidad, la memoria pico y el throughput de forma reproducible con el harness publicado.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens con la misma semilla.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La perplejidad bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido. El autor advierte que son ejecuciones únicas en una sola máquina, no una suite de benchmarks. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Prueba de visión: imagen sintética de 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026"; este build obtiene 4/4.

## Requisitos de hardware

- VRAM/memoria unificada: 114,4 GB de pico en bf16 con contexto de 16K; 62,5 GB en 8 bits; 48,7 GB en 6 bits; 39,2 GB en 4 bits (mismas condiciones).
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se hicieron en un M3 Ultra con 512 GB. No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: el build bf16 (112 GB en disco) no cabe en ninguna GPU de consumo convencional; el 4-bit (36,6 GB) podría entrar en configuraciones con 48 GB de VRAM, aunque no se ha verificado.
- Despliegue: exclusivamente MLX (`mlx-lm`). Requiere la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, instalable con `pip install "git+https://github.com/jundot/mlx-lm@9e1accb..." tiktoken xgrammar`; el tokenizador es código remoto, por lo que hay que pasar `trust_remote_code`.
- Latencia y throughput: 46,9 tok/s de decodificación y 2603 tok/s de prefill a 16K en bf16; el 4-bit alcanza 61,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (bf16 MLX) | 55,96B totales / ~3B activos | 1.048.576 | apache-2.0 | MLX safetensors | Solo Apple Silicon; requiere PR no fusionado |
| Qwen4-35B-A3B-Uncensored (base) | no disponible | no disponible | no disponible | no disponible | Edición abliterated de la que deriva |
| Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia de Alibaba |
| Builds 4/6/8-bit del mismo autor | mismos | 1.048.576 | apache-2.0 | MLX | Menor tamaño y mayor velocidad; perplejidad comparable |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ablación de rechazos elimina barreras de seguridad; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- El autor mide tasas de rechazo sobre harmful_behaviors, pero no publica en la información disponible los valores concretos de esta ficha; conviene consultarlos en la model card completa.
- Dependencia de código no fusionado: mlx-lm publicado (0.32.2) no reconoce `qwen4_moe`; hasta que se fusione el PR #2141 hay que instalar desde un commit concreto, lo que introduce riesgo de mantenimiento.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama en la información disponible.
- El modo thinking viene activado por defecto: con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final.
- La prueba de visión es sintética y de un único caso; no valida OCR complejo ni escenas reales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas oficiales no documentados; la cobertura multilingüe solo está verificada de forma anecdótica (turco y ruso).
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una edición sin rechazos recae en el desplegador.
- Perplejidad y velocidad medidas con una sola ejecución en una sola máquina; no constituyen un benchmark reproducible a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
