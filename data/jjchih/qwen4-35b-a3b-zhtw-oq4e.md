# JJchih/Qwen4-35B-A3B-zhTW-oQ4e

## Resumen

Qwen4-35B-A3B-zhTW-oQ4e es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario JJchih. El objetivo concreto del repositorio no es mejorar el modelo base, sino empaquetar los pesos en formato MLX (para Apple Silicon) junto con una integración de control de idioma que fuerza respuestas en chino tradicional de Taiwán. La integración se realiza mediante un `chat_template.jinja` y un `generation_config.json` con 27.618 tokens suprimidos, aplicados automáticamente por oMLX 0.8.5 al cargar el modelo, sin necesidad de system prompt manual ni máscaras externas.

El modelo base es un transformer MoE multimodal con arquitectura Qwen4, contexto nativo de 1.048.576 tokens y capacidad image-text-to-text. El repositorio pesa 35,2 GB en 7 shards safetensors y contiene 3.260 tensores, de los cuales 76 son tensores MTP (multi-token prediction). La cuantización se realizó con el cuantizador `quantize_oq_streaming` de oMLX 0.8.5 en nivel oQ4e con `enhanced=true`, usando precisión mixta affine con grupo principal de 64 y mayor número de bits en capas sensibles.

Es relevante ahora porque demuestra un patrón práctico de control lingüístico en tiempo de inferencia sobre modelos abiertos: en lugar de un fine-tuning en chino tradicional, se combinan plantilla de chat, supresión de tokens y tokenizer compatible para obtener el comportamiento deseado con sobrecoste cero de entrenamiento. La contrapartida es que no hay evaluación de capacidad frente al BF16 original ni validación de la garantía de salida en caracteres tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (transformer con mezcla de expertos) |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre del repo indica 35B-A3B |
| Parametros activos | no disponible con precision (el identificador A3B sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 1.048.576 tokens nativos en el modelo base; solo probado en contexto corto |
| Tipos de cuantizacion | oQ4e (oq_level=4, enhanced=true), MLX affine de precision mixta, grupo principal 64, BF16 de almacenamiento |
| Idiomas soportados | no disponible en la model card; orientado a chino tradicional de Taiwan y con calibracion multilingue de codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35.215.477.491 bytes; no es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos y capacidades multimodales de entrada imagen-texto. La model card no detalla la composicion del dataset de preentrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. El repositorio conserva los pesos MTP del modelo original, lo que permite decodificacion multi-token prediction en motores que la soporten.

La innovacion de esta ficha esta en el proceso de cuantizacion y en el empaquetado de control linguistico. La cuantizacion se hizo con `quantize_oq_streaming` de oMLX 0.8.5 sobre 1.024 muestras del dataset `oqe_code_multilingual`, generando 785 items de calibracion. De los 31.488 expertos, 12 no fueron activados por las muestras y el informe marca `coverage_sufficient=false`; el proceso continuo tras agotar los datos. Se refinaron 722 tensores y el cuantizador reporta una reduccion del 8,71 % en el error Hessiano, metrica interna que no implica mejora de capacidad ni de benchmarks. La integracion de chino tradicional se implementa con tres piezas: una plantilla de chat que inyecta indicaciones de estilo taiwanes, una lista de 27.375 tokens de supresion derivada de la tabla Unicode del tokenizer Qwen4 mas 243 tokens reservados de compatibilidad, y un tokenizer compatible en la raiz con el tokenizer nativo completo en `tokenizer-compat/`. El vocabulario nativo tiene 248.320 entradas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen4.
- Procesamiento de imagen y texto en una sola entrada (pipeline image-text-to-text).
- Respuestas en chino tradicional de Taiwan con preferencia por lexico local, incluso ante entradas en caracteres simplificados, mediante plantilla de chat y supresion de tokens.
- Razonamiento multi-paso con modo de pensamiento controlable (`reasoning_effort=off` en las pruebas del autor).
- Capacidad de codigo multilingue, reforzada por el dataset de calibracion `oqe_code_multilingual`.
- Decodificacion especulativa mediante los 76 tensores MTP conservados.
- Soporte de tool calling y function calling: no confirmado en la model card.
- Capacidades de agente: no confirmadas en la model card.

## Casos de uso

- Atencion al cliente en Taiwan: el modelo responde en chino tradicional con vocabulario local de forma automatica al cargarse en oMLX, sin necesidad de inyectar system prompts por peticion, lo que simplifica el backend de un chatbot multi-turno.
- Normalizacion linguistica en pipelines editoriales: dado un texto en chino simplificado, el modelo puede reescribirlo en tradicional taiwanes con lexico adaptado, util para medios o documentacion que reciben contenido de fuentes mixtas.
- Prototipado local en Apple Silicon: al estar en formato MLX y pesar 35,2 GB, permite ejecutar un MoE multimodal de gran tamano en equipos con memoria unificada alta, sin GPU dedicada.
- Asistencia de codigo en entornos de habla china: la calibracion sobre codigo multilingue y el soporte nativo del modelo base lo hacen adecuado para autocompletado y explicacion de codigo con respuestas en tradicional.
- Analisis de capturas y diagramas: el pipeline image-text-to-text permite extraer informacion de imagenes tecnicas y describirla en chino tradicional, por ejemplo en soporte de producto o documentacion interna.
- Evaluacion de tecnicas de control linguistico en tiempo de inferencia: sirve como referencia reproducible de como plantilla de chat, supresion de tokens y tokenizer compatible modifican el comportamiento de salida sin reentrenar.
- Despliegue de chat de contexto corto en oMLX: las pruebas de humo del autor cubren preguntas de configuracion de red y vocabulario, un escenario realista para asistentes de soporte tecnico domestico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay evaluacion por pregunta de oQ4e frente a BF16, ni datos KL, ni pruebas de contexto largo, ni porcentaje de perdida de capacidad. Las unicas metricas publicadas son internas del cuantizador: reduccion del 8,71 % del error Hessiano y cobertura de calibracion insuficiente en 12 de 31.488 expertos.

## Requisitos de hardware

- VRAM o memoria unificada: el repo ocupa 35,2 GB en disco; la carga en MLX requiere al menos esa cantidad de memoria unificada mas overhead de contexto y cache KV.
- Hardware objetivo: Apple Silicon con memoria unificada alta (Mac Studio o MacBook Pro con 64 GB o mas); no esta pensado para GPU NVIDIA.
- GPU dedicadas: no aplica de forma nativa; el formato MLX no se ejecuta en A100, H100 ni RTX 4090 sin conversion previa.
- Compatibilidad con consumer GPU: solo mediante conversion a otro formato, no verificada por el autor; `llama.cpp` no ha sido validado.
- Motores de despliegue: oMLX 0.8.5 es el unico motor validado, con carga por ruta nativa y aplicacion automatica de plantilla y configuracion. Splash 1.7.7 se uso para pruebas puntuales de texto e imagen, sin confirmar que aplique la integracion de chino tradicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zhTW-oQ4e | 56,8B reales en safetensors | 1.048.576 nativos | MLX safetensors 4-bit | Apache-2.0 | Control de chino tradicional via plantilla y supresion de tokens; solo oMLX validado |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | 1.048.576 | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar ni control linguistico; referencia de capacidad |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | mismas del base | 1.048.576 | MLX safetensors | Apache-2.0 | No verificadas en la informacion disponible; sin integracion zh-TW documentada |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- No es un fine-tuning: el control de chino tradicional es una capa de inferencia; los pesos del modelo base no se modificaron y el comportamiento puede degradarse fuera de oMLX.
- La garantia de cero caracteres simplificados no esta verificada formalmente; la supresion por token unico no intercepta todas las combinaciones entre tokens.
- Solo se realizaron dos pruebas de humo de texto corto con `temperature=0` y `reasoning_effort=off`; no hay validacion de contexto largo, estabilidad prolongada ni pruebas de seguridad.
- No hay evaluacion de la perdida de capacidad frente a BF16, ni datos KL, ni comparacion por tarea.
- La calibracion de cuantizacion dejo 12 expertos sin activar y el informe marca cobertura insuficiente; puede afectar a dominios poco representados en `oqe_code_multilingual`.
- El formato es MLX safetensors, no GGUF; la compatibilidad con `llama.cpp` no esta validada y otros motores pueden ignorar la plantilla y la configuracion de generacion.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en esta ficha ni documentados por el autor.
- Uso comercial permitido por Apache-2.0, con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene muy poca traccion (186 descargas, 1 like) y fue creado en diciembre de 2026; no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-zhTW-oQ4e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: `849378c8db0d4537b7c6731738147378729d8920`
- Splash (motor de inferencia): https://github.com/incoai/splash
- Informe de cuantizacion incluido en el repo: `oq_imatrix_report.json`
- Plantilla de chat: `chat_template.jinja` (raiz del repo)
- Configuracion de generacion: `generation_config.json` (raiz del repo, SHA-256 de la lista de supresion `6777665e3efd5ae612c27fe0ce1b26e23dc65027648e3b3ad075ba0339301ace`)
- Tokenizer compatible: `tokenizer.json` y `tokenizer_config.json` (raiz del repo)
- Tokenizer nativo: `tokenizer-compat/` (SHA-256 del inventario `1d9c273a273e9f82440c819fa7aa2bcc65d3c5cfad5f2e837bb4f3b3fedbce94`)
