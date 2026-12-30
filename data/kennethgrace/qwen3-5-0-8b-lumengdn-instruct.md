# kennethgrace/Qwen3.5-0.8B-LumenGDN-Instruct

## Resumen

Qwen3.5-0.8B-LumenGDN-Instruct es un modelo de lenguaje de 771.512.048 parámetros publicado por el usuario kennethgrace en Hugging Face. No es un Qwen oficial: se trata de un injerto experimental («model surgery») sobre Qwen3.5-0.8B-Base en el que toda la pila de atención se reconstruye como Gated DeltaNet, una arquitectura de atención lineal con actualización recurrente de estado. El resultado es un transformer de 24 capas, `d_model=1024`, con 16 estados de ancho `d_k=128` / `d_v=128`, entrenado en inglés y afinado con instrucciones por SFT sobre conversaciones en formato ChatML.

El modelo parte de un linaje en dos fases: primero se sustituyeron los bloques de atención nativa por Gated DeltaNet (18 bloques `linear_attention` del donante transplantados y 6 bloques `full_attention` plegados al mismo mecanismo, conservando el feed-forward en todos ellos), y después se «curó» el injerto con 5.510 millones de tokens de texto plano antes de aplicar 1.202 millones de tokens de SFT en ChatML, acumulando 6.712 millones de tokens a lo largo de toda la línea.

Su relevancia es metodológica más que de rendimiento: demuestra que es posible convertir un modelo preentrenado de atención cuadrática en uno totalmente de atención lineal sin colapsarlo, y publica todo el registro de entrenamiento (pérdidas de validación por step, desglose por stream de datos, presupuesto de cómputo). No obstante, sus cifras de validación son autoreportadas, el modelo declara `inference: false` y no cuenta con benchmarks públicos estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas con atención lineal Gated DeltaNet en todas las capas (18 bloques `linear_attention` transplantados y 6 bloques `full_attention` plegados); conserva feed-forward en cada capa |
| Parametros totales | 771.512.048 (fp32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa ventanas de 65.536 tokens por step; no se especifica la ventana máxima de inferencia) |
| Tipos de cuantizacion | no disponible (los pesos publicados son maestros en fp32) |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 12,4 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5-0.8B-Base, cuyo stack de atención lineal nativa fue transplantado como Gated DeltaNets y cuyas capas de atención completa restantes se plegaron al mismo mecanismo. La dimensión del modelo es `d_model=1024`, con 16 estados de ancho `d_k=128` / `d_v=128`. A diferencia del colapso observado en el linaje de SmolLM2 durante el mismo tipo de injerto, aquí se mantiene la red feed-forward: cada capa plegada conserva su propio FFN en lugar de integrarlo dentro del mixer. El base de esta ficha es `Qwen3.5-0.8B-LumenGDN-Healed` en la rama `heal-16k-77976` (5,51B tokens de curación con texto plano, 0,920× la perplejidad del donante).

El SFT se realizó sobre 18.260 steps de 65.536 tokens cada uno (1.202 millones de tokens), con AdamW, LR 1e-5 con decaimiento coseno hasta 1e-6, warmup de 200 pasos, weight decay 0,1 y grad clip 1,0. Se entrenaron todos los tensores, con la base (embeddings, norms y cabeza atada) a 0,25× del LR. Se usó autocast en bf16 sobre maestros fp32 y los pesos publicados son esos maestros fp32. Cada conversación ocupa una fila con padding a la derecha y se lee desde estado cero (sin packing, de modo que ningún estado cruza entre conversaciones). La pérdida se calcula únicamente sobre el contenido del asistente y su token de cierre, nunca sobre cabeceras, turnos de sistema ni turnos de usuario. El formato es ChatML sin «etiquetas think». El cómputo total fue de 56,8 horas en una única A100-40GB repartidas en tres sesiones.

Los datos se componen de SmolTalk `all` sin sus dos subconjuntos de matemáticas (806,6M tokens, 67,1%), OpenMathInstruct-2 `train_1M` en estilo MATH (230,3M, 19,2%, 0,5 pasadas), texto plano de `longform6b` no visto en la curación (119,5M, 9,9%), OpenMathInstruct-2 en estilo GSM8K (41,1M, 3,4%) y OASST2 en inglés con la mejor respuesta clasificada por turno (4,5M, 0,4%, 2,0 pasadas). No hay preferencias ni RLHF/DPO.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en inglés, entrenada sobre ChatML.
- Razonamiento matemático con el formato `\boxed{}` de OpenMathInstruct-2, orientado a problemas estilo MATH y GSM8K.
- Resolución de problemas de matemáticas de nivel escolar y preuniversitario (con pérdida de validación autocontenida, sin benchmarks externos publicados).
- Capacidad de seguir instrucciones multi-turno en formato ChatML (turnos de usuario, sistema y asistente).
- Menciones de tool calling o function calling: no disponible; no consta entrenamiento específico.
- Capacidades de agente y multi-step reasoning: no disponible.
- Capacidades multilingües: solo inglés, por declaración explícita del autor.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.
- Atención lineal Gated DeltaNet con actualización recurrente de estado y 16 estados paralelos, lo que habilita un coste de atención potencialmente lineal en longitud (aunque no se publica información sobre el límite práctico de contexto).

## Casos de uso

- Investigación sobre atención lineal: el modelo sirve como banco de pruebas reproducible para estudiar el injerto de Gated DeltaNet sobre un transformer preentrenado y su recuperación mediante SFT, con toda la traza de pérdidas disponible.
- Experimentación académica con infraestructura de un solo servidor: al tener 771M de parámetros y peso en fp32 de tamaño reducido, cabe en una única GPU de gama alta y permite ejecutar ablasiones comparativas contra el modelo original.
- Generación de texto en inglés en entornos con restricciones de memoria de atención: para secuencias largas, el coste lineal de la atención permite tratar entradas extensas donde un transformer cuadrático de tamaño comparable sería prohibitivo.
- Tutoría de matemáticas de nivel escolar en inglés: el SFT sobre OpenMathInstruct-2 y la pérdida de validación de 0,3255 en `omi2-gsm8k` y 0,3545 en `omi2-math` (siempre medidas sobre el propio `ref-mix`) indican dominio de ese formato, aunque no hay validación externa.
- Dataset de demostración para el estudio de «replay» y olvido catastrófico: la comparación entre la pérdida por stream al paso 0 y al paso 18.260 cuantifica el olvido en `replay` (+0,042) y `longform` (+0,074), por lo que sirve para diseñar estrategias de mezcla de datos.
- Prototipado de asistentes conversacionales cortos en inglés en entornos de I+D, gracias a que el formato ChatML es estándar y no requiere plantillas propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Lo único que publica el autor son métricas de validación propias, no comparables con benchmarks públicos. Se resumen a continuación para referencia:

| Métrica | Paso 0 (padre) | Paso 18.260 |
|---|---|---|
| Pérdida validación `ref-mix` | 1,2846 | 0,8929 |
| Perplejidad `ref-mix` | 3,61 | 2,44 |
| Pérdida `smoltalk` | 1,3626 | 0,8858 |
| Pérdida `oasst` | 1,5807 | 1,4443 |
| Pérdida `omi2-gsm8k` | 0,7581 | 0,3255 |
| Pérdida `omi2-math` | 0,6704 | 0,3545 |
| Pérdida `replay` | 2,1113 | 2,1531 |
| Pérdida `longform` | 2,0680 | 2,1415 |

Las cifras se midieron con autocast en bf16 y el kernel `fla`, sobre 256 filas reservadas por stream, con pérdida solo en tokens del asistente. Son números dentro de la mezcla de entrenamiento y no sirven para comparar con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay cuantizaciones publicadas; los pesos están en fp32 y el repositorio ocupa 12,4 GB. Una estimación razonable para los 771M de parámetros en fp32 ronda los 6 GB de pesos efectivos más memoria de activación, pero la memoria real dependerá de la implementación del kernel de Gated DeltaNet.
- GPU recomendadas: la referencia del autor es una A100-40GB, aunque esa cifra corresponde al entrenamiento de 18.260 steps (56,8 horas), no a inferencia. Para inferencia cabe en GPUs de consumo con la cuantización adecuada si se convierte el modelo, que no está publicada.
- ¿Cabe en GPU de consumo? No disponible; no hay pesos en GGUF ni cuantizaciones listas. Con una conversión manual a bf16/fp16 (unos 1,6 GB de pesos) podría caber en RTX 3060, 3090, 4090 y similares, pero no consta soporte verificado.
- Opciones de despliegue: el autor declara `inference: false`, por lo que no hay una vía de inferencia oficial validada. Los kernels de Gated DeltaNet dependen de librerías específicas (el autor cita `fla`), lo que limita el uso directo con vLLM, llama.cpp, Ollama o TGI, que no están confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-LumenGDN-Instruct | 771M | no disponible | Gated DeltaNet (lineal) | Apache-2.0 | Hugging Face (kennethgrace) |
| Qwen3.5-0.8B-LumenGDN-Healed | 771M | no disponible | Gated DeltaNet (lineal) | Apache-2.0 | Hugging Face (kennethgrace) |
| Qwen3.5-0.8B-Base | 800M | no disponible | Atención estándar | Apache-2.0 | Hugging Face (Qwen) |
| SmolLM2 (linaje con injerto similar) | ~135M–1,7B según variante | no disponible | Transformer estándar | Apache-2.0 | Hugging Face (HuggingFaceTB) |

No hay datos públicos de rendimiento para comparar directamente ninguno de los modelos, más allá de la referencia del autor a que el injerto en el linaje de SmolLM2 colapsa mientras este modelo no lo hace.

## Limitaciones y advertencias

- El autor declara explícitamente `inference: false`: la model card no documenta cómo ejecutar inferencia ni qué librerías se necesitan, y no consta que funcione sin ajustes en vLLM, llama.cpp, Ollama o TGI.
- Todos los números de pérdida se miden sobre la mezcla de entrenamiento del propio modelo, lo que sobreestima el rendimiento real. No hay benchmarks externos publicados.
- Riesgo de alucinación elevado: el SFT abarca 18.260 steps (1.202M tokens) sobre una mezcla que incluye datos sintéticos de matemáticas y SmolTalk; no hay RLHF/DPO ni verificación externa de calidad.
- El modelo es solo en inglés; cualquier entrada en otro idioma quedará degradada.
- No se especifica la longitud máxima de contexto de inferencia, pese a haber entrenado con ventanas de 65.536 tokens.
- La pérdida de validación de `ref-mix` seguía bajando al final (0,003 en los últimos 2.260 steps), lo que sugiere que el entrenamiento no estaba convergido cuando se detuvo.
- La pérdida de `replay` (+0,042) y `longform` (+0,074) indica olvido de texto plano, aunque moderado; la atención recurrente de estado fijo puede perder información en contextos largos frente a la atención completa.
- El linaje es experimental y tiene 0 descargas y 0 «likes», por lo que no existe ecosistema de terceros, issues ni soporte de comunidad.
- Licencia Apache-2.0, sin restricción de uso comercial en el repositorio, pero los datasets de origen conservan sus propias licencias (OASST2 Apache-2.0, OpenMathInstruct-2 CC-BY-4.0 de NVIDIA, SmolTalk con subconjuntos de terceros de licencia variada), por lo que conviene revisar la trazabilidad de datos antes de un uso comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN-Instruct
- Modelo padre (curado): https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN-Healed
- Modelo abuelo (injetado sin entrenar): https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN
- Modelo donante original: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
