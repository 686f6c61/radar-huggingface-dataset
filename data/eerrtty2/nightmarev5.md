# eerrtty2/NightmareV5

## Resumen

NightmareV5 es un modelo de lenguaje de tipo decoder-only con arquitectura Mixture of Experts (MoE) desarrollado por el usuario eerrtty2, orientado especificamente al dominio de chats en directo y comentarios (danmaku) de la plataforma china Bilibili. Con 1.571 millones de parametros totales y 665 millones activos por token, se posiciona como un modelo compacto de investigacion que prioriza la eficiencia computacional sobre la escala bruta.

La caracteristica principal de esta version es que se distribuyen unicamente los pesos preentrenados, sin ajuste fino supervisado (SFT) ni optimizacion por preferencias (DPO). Esto significa que el modelo no esta disenado para mantener conversaciones directas, sino como punto de partida para continuar el preentrenamiento o inicializar un proceso de SFT posterior. Su utilidad practica, por tanto, es la de un checkpoint base para investigadores que quieran adaptar un MoE pequeno a dominios especificos.

Respecto a su version anterior (V4), V5 amplia el vocabulario de 6.400 a 64.000 tokens (mejorando la eficiencia de codificacion un 49,5%), extiende el contexto de 256 a 2.048 tokens y completa dos epocas de entrenamiento sobre un corpus propio de aproximadamente 1.370 millones de tokens. El entrenamiento se realizo integramente en una unica GPU RTX 5080 de 16 GB en BF16, lo que lo convierte en un ejemplo notable de entrenamiento de un MoE de mas de 1.500 millones de parametros en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only MoE Causal LM (derivada de MiniMind) |
| Parametros totales | 1.571M |
| Parametros activos | 665M por token |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados solo en BF16) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 (codigo); pesos sujetos a terminos de los datos de entrenamiento |
| Formato de pesos | PyTorch state_dict (.pth, BF16) |
| Capas / hidden / heads | 16 / 1536 / 16 (KV 8, head_dim 96) |
| MoE | 8 expertos enrutados + 1 compartido, Top-2, intermediate 2048 |
| Vocabulario | 64.000 (BPE) |
| Precision | BF16 |
| RoPE theta | 1e6 |
| Tokens especiales | etiquetas im_start = 10, im_end = 17 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniMind, un transformer causal decoder-only con capas MoE intercaladas. Cada capa MoE dispone de 8 expertos enrutados mas un experto compartido, con enrutamiento Top-2, lo que activa 665M de los 1.571M de parametros por token. La atencion usa 16 cabezas de consulta y 8 de clave/valor con head_dim de 96, y emplea RoPE con theta de 1e6 para el codificado posicional. La definicion del modelo se incluye en el repositorio (`model/model_minimind_v4.py`, con la clase `MiniMindForCausalLMV4`).

El preentrenamiento se realizo sobre un corpus propio fusionado y deduplicado de 1.369,8 millones de tokens, con mezcla de wiki/enciclopedia, codigo, textos largos, preguntas y respuestas de web china y dialogos de retransmisiones en directo. Se completaron 2 epocas (2.177.434 micro-lotes, aproximadamente 2.740 millones de tokens procesados) en una unica RTX 5080 de 16 GB durante unas 210 horas. El optimizador combina Muon y AdamW, con acumulacion de gradientes de 32, lotes de 2.048 tokens con agrupacion por longitud y una tasa de aprendizaje de 3e-5 a 3e-6 con decaimiento coseno y 2.000 pasos de warmup. La perdida de entrenamiento descendio de una media de 3,346 al final de la primera epoca a 3,191 al final de la segunda (equivalente a unos 2,68 bits por caracter).

## Capacidades

- Generacion de texto autoregresiva en chino e ingles como modelo base preentrenado.
- Modelado de lenguaje general: continuacion de texto, finalizacion de fragmentos y generacion de texto libre.
- Capacidad de continuar preentrenamiento sobre dominios especificos gracias al checkpoint publicado.
- Punto de partida para SFT: puede inicializar un ajuste supervisado para tareas de dialogo.
- Manejo de contexto de hasta 2.048 tokens, adecuado para fragmentos cortos y conversaciones de chat.
- Generacion de codigo basica como parte de la mezcla de entrenamiento (sin garantias de calidad por falta de SFT).
- No soporta tool calling ni function calling de forma nativa (no hay SFT ni formato de herramientas entrenado).
- No soporta modo de razonamiento explicito ni vision ni audio.
- No esta disenado para conversacion directa: sin SFT, trata las preguntas como material de continuacion.

## Casos de uso

- Investigacion en arquitecturas MoE de pequena escala: sirve como referencia reproducible para estudiar el enrutamiento Top-2 y el equilibrio de expertos en un modelo de 1.571M de parametros entrenado en una sola GPU de consumo.
- Inicializacion de SFT para dominios de chat: partiendo de este checkpoint, un equipo puede aplicar ajuste supervisado con datos de conversacion para obtener un asistente conversacional especializado.
- Continuacion de preentrenamiento en dominio Bilibili: el modelo puede seguir entrenandose con corpus adicionales de danmaku y retransmisiones para mejorar la adaptacion al dominio, aunque el autor advierte que los datos de ese dominio son escasos (unos 8,2M de tokens tras deduplicacion).
- Experimentos de eficiencia de tokenizacion: el vocabulario de 64.000 tokens y la mejora de 1,72 caracteres por token frente a 1,15 de V4 lo hacen util para comparar estrategias de tokenizacion en corpus chinos.
- Generacion de texto en chino para tareas de completado: en pipelines de aumento de datos o generacion de borradores donde no se requiera dialogo interactivo.
- Base para estudios de alineacion y seguridad: al carecer de alineacion, permite medir el comportamiento de un modelo base sin filtros y comparar el efecto de posteriores etapas de RLHF/DPO.
- Reproduccion de entrenamiento en hardware modesto: el registro de hiperparametros (Muon+AdamW, acumulacion 32, agrupacion por longitud) sirve de guia para entrenar modelos similares en una RTX 5080.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de entrenamiento (3,191 al final de la segunda epoca, equivalente a 2,68 bits por caracter) y advierte explicitamente que no existe conjunto de validacion reservado, por lo que no puede calcularse la tasa de sobreajuste. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de comparaciones estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan 3,11 GB; en FP16 serian similares. Con cuantizacion a 8 bits se estimarian unos 1,6 GB y a 4 bits unos 0,8 GB, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede cargar los pesos en BF16 con margen para el contexto de 2.048 tokens; una RTX 3060 de 12 GB, RTX 4070 o RTX 5080 son suficientes.
- Cabe en GPU de consumo: si, el propio autor entreno el modelo en una unica RTX 5080 de 16 GB.
- Opciones de despliegue: carga directa con PyTorch y Transformers mediante el script `example_load.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al publicarse como state_dict `.pth` requeriria conversion previa para estos runners.
- Latencia y throughput: no disponibles. Con 665M de parametros activos por token, la inferencia seria relativamente ligera, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NightmareV5 | 1.571M / 665M | 2048 | Apache-2.0 (codigo) | Pesos en HF (.pth) | Solo preentrenado, sin SFT |
| MiniMind (original) | ~26M a ~108M segun variante | 512 a 2048 | Apache-2.0 | GitHub + HF | Proyecto base del que deriva; tamano menor |
| Qwen2.5-1.5B | 1.540M denso | 32.768 | Apache-2.0 | HF, multiples formatos | Modelo denso con SFT e instrucciones; contexto mucho mayor |
| DeepSeek-V2-Lite | 15.700M / 2.400M | 32.768 | Licencia propia | HF | MoE mucho mayor; no comparable en escala |

La comparacion directa es limitada: NightmareV5 es un modelo de investigacion sin benchmarks publicados y sin SFT, mientras que alternativas como Qwen2.5-1.5B ofrecen contexto muy superior y estan listas para uso conversacional. La ventaja de NightmareV5 reside en su naturaleza de checkpoint base reproducible y entrenado en hardware de consumo.

## Limitaciones y advertencias

- No puede mantener conversaciones: al no tener SFT, trata las preguntas como texto a continuar, lo que provoca repeticiones, autopreguntas y respuestas que pueden atribuirse a otros modelos.
- Sin alineacion de seguridad: no garantiza rechazar peticiones daninas; el autor desaconseja su uso directo en entornos de produccion orientados al publico.
- Sin conjunto de validacion: no se puede estimar el sobreajuste ni comparar de forma fiable con otras versiones; la perdida no es comparable con V4 por el cambio de vocabulario.
- Datos de dominio escasos: el corpus de dialogos de retransmision tras deduplicacion es de solo 8,2M de tokens, por lo que la capacidad de responder a comentarios en directo sera previsiblemente debil.
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse con web china y datos de Bilibili, es probable que herede sesgos de esas fuentes.
- Riesgo de alucinacion: elevado en tareas de respuesta factual, agravado por la falta de SFT y de evaluacion.
- Restricciones de licencia: el codigo es Apache-2.0, pero el uso de los pesos queda sujeto a los terminos de los datos de entrenamiento y recursos de terceros, sin que se detallen restricciones adicionales.
- Idiomas limitados: solo chino e ingles; no hay soporte documentado para castellano.
- Formato de pesos no estandar: el state_dict `.pth` requiere usar la definicion de modelo incluida y el tokenizador de 64k con `vocab_size=64000`, o se produciran errores de forma en los embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/eerrtty2/NightmareV5
- Repositorio del autor: https://github.com/eerrtty2-bili/NightmareV5
- Proyecto base MiniMind: https://github.com/jingyaogong/minimind
