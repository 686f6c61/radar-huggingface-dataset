# Hooshaai/llava-qwen-0.5b-dynamic-conv-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-dynamic-conv-attention-scienceqa` es un checkpoint multimodal vision-lenguaje de 0,5B de parametros publicado por el usuario Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Se obtiene a partir de `llava-hf/llava-interleave-qwen-0.5b-hf` sustituyendo la atencion cuadratica estandar por un operador denominado `dynamic_conv_attention` (convolucion causal depthwise dinamica con filtro K-tap generado por token y por cabeza) en 18 de las 24 capas del decodificador, manteniendo 6 capas de ancla cuadraticas.

El modelo esta especializado en razonamiento visual STEM sobre ScienceQA y se distribuye como un delta quirurgico de pesos en FP16 (`attention_weights.safetensors`, 388,67 MB) que debe combinarse con el modelo base, no como un checkpoint autonomo. Su interes practico es doble: por un lado, demuestra que es posible reemplazar la atencion cuadratica por un operador convolucional dinamico en un VLM pequeno conservando casi todo el rendimiento del profesor (61,25 % frente a 63,75 % de accuracy en ScienceQA), y por otro reduce el artefacto serializado un 77,2 % respecto al FP16 completo (1,66 GB).

La relevancia actual radica en que explora alternativas subcuadraticas a la atencion en modelos vision-lenguaje con un flujo de destilacion reproducible en una unica RTX 3090 (24 GB) y con 0 MB de VRAM dedicada al profesor gracias a la cache offline de representaciones de NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion reemplazada por `DynamicConvAttention` en 18/24 capas |
| Parametros totales | 0,5B (heredados del modelo base `llava-interleave-qwen-0.5b-hf`); el delta serializado pesa 388,67 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico FP16) + `surgical_manifest.json`, `config.json`, tokenizer BPE y preprocessor config |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`: torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y `head_dim` de 64. La modificacion "quirurgica" sustituye el modulo `self_attn` en 18 de las 24 capas (patron `hybrid_3_1`) por `DynamicConvAttention`, un operador de la familia `modern` en el registro de NeuralOps. En cada capa modificada, cada token genera mediante un MLP un filtro de K taps por cabeza (`w_t = softmax(MLP(x_t))` en R^(H x K)) y aplica una convolucion causal depthwise sobre los valores V; las proyecciones Q y K se eliminan (`None`). Las 6 capas restantes (`[3, 7, 11, 15, 19, 23]`) conservan atencion cuadratica como anclas, y se entrenan tambien los `layernorm` del decodificador. Quedan congelados la torre de vision, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento se realiza por destilacion de conocimiento (KD) con la arquitectura de cache offline de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM de profesor, en 200 pasos (74 de etapa 1 y 126 de etapa 2), 120,2 s de duracion y un pico de 20.369 MB de VRAM. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en el subconjunto STEM con imagen (split de validacion). No se documentan el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) en ingles.
- Razonamiento visual sobre preguntas tipo test de ciencia y matematicas (ScienceQA, subconjunto STEM con imagen).
- Conversacion multimodal con plantilla de chat (`chat_template.json`) y tokens especiales propios.
- Comprension de imagen mediante la torre SigLIP congelada y el proyector MLP heredados del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking ni etiquetas think.
- No se documentan capacidades de audio ni de video.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Evaluacion de operadores subcuadraticos de atencion: el checkpoint sirve como referencia reproducible para comparar `DynamicConvAttention` frente a la atencion cuadratica original en un VLM de 0,5B, con metricas declaradas de accuracy (61,25 %) y perplejidad (2,20) sobre ScienceQA.
- Investigacion en destilacion con cache offline de representaciones: permite reproducir un flujo de KD que no requiere mantener el profesor en GPU, util en laboratorios con una sola GPU de 24 GB.
- Prototipado de tutoria educativa STEM en ingles: el modelo responde preguntas de ciencia con apoyo de diagramas o figuras del estilo ScienceQA, adecuado para validar interfaces de pregunta-respuesta multimodal antes de escalar a modelos mayores.
- Compresion de artefactos de despliegue: el delta de 388,67 MB frente a 1,66 GB del FP16 completo reduce el coste de almacenamiento y transferencia en pipelines internos de experimentacion.
- Banco de pruebas de "attention surgery" en produccion simulada: util para medir el impacto de sustituir 18/24 capas por un operador convolucional en latencia y memoria antes de aplicar la tecnica a modelos mayores.
- Generacion de respuestas conversacionales cortas con contexto visual en ingles: mediante la plantilla de chat incluida, para asistentes de dominio acotado con imagenes de apoyo.
- Docencia e investigacion academica sobre alternativas a la atencion cuadratica: el codigo del operador esta publicado en el repositorio NeuralOps, lo que facilita auditoria y extension.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validation) | 63,75 | 31,87 | 61,25 | +29,38 |
| Perplejidad (PPL) en ScienceQA (subconjunto STEM con imagen, validation) | 2,45 | 4,56 | 2,20 | -2,36 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5B y el delta FP16 ocupa 388,67 MB, por lo que la inferencia completa en FP16 deberia caber holgadamente en GPUs de consumo, pero no se aportan mediciones.
- GPU recomendadas: no disponible; el autor solo documenta el entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 20.369 MB de VRAM.
- Cabe en GPU de consumo: previsiblemente si (modelo de 0,5B en FP16), aunque no se documenta con cifras.
- Opciones de despliegue: libreria `neuralops` con la API `neuralops.hub.load_surgeried_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El unico dato temporal es la duracion de entrenamiento (120,2 s para 200 pasos de destilacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-dynamic-conv-attention-scienceqa` | 0,5B (delta de 388,67 MB) | no disponible | 61,25 % accuracy, PPL 2,20 (declarado) | MIT | Hugging Face, requiere modelo base |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75 % accuracy, PPL 2,45 (segun la model card) | no disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint es un delta quirurgico: no funciona de forma autonoma y requiere cargar `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar `attention_weights.safetensors` mediante el manifiesto `surgical_manifest.json` y la libreria `neuralops`.
- Los resultados de benchmarks son declarados por el autor y aparecen como no verificados (`verified: false`); deben tratarse como orientativos.
- El modelo solo soporta ingles, lo que limita su uso en entornos en castellano sin ajuste adicional.
- El ajuste se ha realizado exclusivamente sobre ScienceQA (subconjunto STEM con imagen), por lo que el rendimiento fuera de ese dominio no esta caracterizado y el riesgo de alucinacion en preguntas abiertas es desconocido.
- La eliminacion de las proyecciones Q y K en 18/24 capas implica un cambio estructural respecto al modelo base: no es un simple fine-tuning y puede degradar tareas que dependan de atencion de largo alcance.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de 0,5B y de un dataset academico de ciencias, es esperable un sesgo hacia el formato de preguntas tipo test en ingles.
- La licencia MIT se aplica al repositorio del autor; las condiciones del modelo base `llava-interleave-qwen-0.5b-hf` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- El modelo tiene 50 descargas y 0 likes en el momento de la consulta, sin comunidad de usuarios ni validacion externa.
- No se documentan cuantizaciones GGUF ni soporte en motores de inferencia estandar, lo que complica su despliegue en produccion fuera de `neuralops`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-dynamic-conv-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
