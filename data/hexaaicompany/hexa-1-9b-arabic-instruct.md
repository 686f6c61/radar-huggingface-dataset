# HexaAiCompany/Hexa-1-9B-Arabic-Instruct

## Resumen

Hexa-1-9B-Arabic-Instruct es un ajuste fino experimental mediante LoRA de Qwen/Qwen3.5-9B orientado a instrucciones en arabe. Lo desarrolla HexaAiCompany y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo es solo de texto y cubre el idioma arabe como unica lengua declarada, con el objetivo de mejorar la calidad de respuestas directas frente al modelo base en tareas conversacionales.

La propuesta es relevante porque demuestra un caso de ajuste fino ligero (LoRA con rango 16, una epoca) sobre un modelo base de ultima generacion, con un coste de entrenamiento reducido y con resultados medidos en ArabicMMLU (69,8 % frente al 66,8 % del base) y en perdida sobre ejemplos retenidos (0,958 frente a 1,329). El modelo esta pensado para usarse con el modo de razonamiento desactivado (enable_thinking=False), ya que se entreno sin trazas de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia qwen3_5_text (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible de forma verificada; el identificador del modelo indica 9B y el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante LoRA con rango 16, una epoca, tamano de lote 8 y tasa de aprendizaje 5e-05. El adaptador se fusiona en los pesos finales, de modo que se distribuye como un modelo estandar de transformers en formato safetensors. El tipo de arquitectura declarado en las etiquetas es qwen3_5_text, un transformer de solo texto de la familia Qwen 3.5.

Los datos de entrenamiento combinan dos fuentes: AdaMLLab/smolkalam-arabic-conversational-sft, un conjunto traducido automaticamente que a su vez agrega subconjuntos como smoltalk_smollm3_smol_magpie_ultra_no_think, tulu_3_sft_personas_instruction_following_no_think, OpenThoughts3_NoThink_180K, smoltalk_smollm3_systemchats_30k_no_think, smoltalk_smollm3_smol_summarize_no_think, smoltalk_smollm3_smol_rewrite_no_think y smoltalk_smollm3_everyday_conversations_no_think; y CohereLabs/aya_dataset, con ejemplos en arabe escritos o editados por personas bajo licencia Apache 2.0. Tambien se incluyen ejemplos breves para ensenar al modelo su nombre. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en arabe con formato de respuesta directa.
- Instrucciones conversacionales y de un solo turno en arabe.
- Tareas de transformacion de texto: resumen, reescritura y conversacion cotidiana (los subconjuntos de smoltalk incluyen summarize y rewrite).
- Aritmetica basica y resolucion de problemas numericos sencillos, con respuestas mas concisas que el modelo base.
- Seguimiento de instrucciones con restricciones de formato (por ejemplo, listas de puntos con limite de palabras).
- Aprendizaje de identidad propia: el modelo se identifica como Hexa-1-9B-Arabic-Instruct y no como Qwen.
- Capacidad de razonamiento en modo directo: no se debe activar el modo de pensamiento, porque el ajuste se realizo sin trazas de razonamiento.
- No se declaran capacidades de vision, audio, tool calling especifico ni comportamiento de agentes en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en arabe: el modelo responde de forma directa y concisa a preguntas frecuentes, lo que encaja con su entrenamiento sin trazas de pensamiento y con una latencia menor que un modelo con razonamiento extendido.
- Normalizacion de textos en arabe: reescritura y resumen de documentos o mensajes largos usando los datos de reescritura y resumen de smoltalk incluidos en el entrenamiento.
- Clasificacion y extraccion ligera en pipelines de texto: procesar mensajes de usuario en arabe y devolver respuestas estructuradas o breves para su consumo posterior.
- Atencion al cliente de bajo coste: dado el tamano moderado del modelo (indicado como 9B en el identificador) y la licencia Apache 2.0, puede desplegarse en infraestructura propia para gestionar consultas simples en arabe.
- Investigacion sobre ajuste fino eficiente: sirve como referencia reproducible de un ajuste LoRA r=16 sobre Qwen3.5-9B con datos traducidos y validacion en ArabicMMLU.
- Generacion de borradores de mensajes: redactar correos o mensajes cortos en arabe (el modelo produce salidas breves en la comparativa de la model card), utiles como punto de partida para revision humana.
- Traduccion asistida o entorno de pruebas para estudiantes de arabe: el modelo puede ayudar con tareas de analisis basico, pero con advertencia de errores gramaticales en tareas complejas de i'rab.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-9B | Hexa-1-9B-Arabic-Instruct |
|---|---|---|
| ArabicMMLU (500 preguntas aleatorias, sin modo thinking) | 66,8 % | 69,8 % |
| Perdida en 320 ejemplos retenidos | 1,329 | 0,958 |

Notas de la model card: ArabicMMLU es un examen independiente que no se uso en entrenamiento; ambos modelos se evaluaron sin activar el modo de pensamiento. Con 500 preguntas, una diferencia de unos 4 puntos o menos puede deberse al azar. Los ejemplos retenidos provienen de las mismas fuentes que los datos de entrenamiento, por lo que una perdida menor es esperable.

La model card incluye ademas una comparativa cualitativa de respuestas sin editar (decodificacion greedy, hasta 300 tokens) en cinco preguntas (identidad, capital de Irak, i'rab de una frase, redaccion de una nota de disculpa y resumen en tres puntos), donde Hexa-1-9B-Arabic-Instruct produce respuestas mas cortas y directas que el modelo base, con menor detalle en explicaciones y en algunos casos con formulaciones gramaticales incorrectas.

## Requisitos de hardware

- No se ha facilitado el recuento verificado de parametros ni el tamano de los pesos; el repositorio ocupa 17,9 GB, dato que no debe usarse para inferir VRAM segun la propia model card. VRAM estimada: no disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un modelo de transformers en safetensors, es compatible con cargadores de la libreria transformers y con endpoints compatibles (la etiqueta endpoints_compatible esta presente). No se documenta su soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento arabico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-9B-Arabic-Instruct | Indicado como 9B (no verificado) | No disponible | ArabicMMLU 69,8 % | Apache 2.0 | Hugging Face, transformers safetensors |
| Qwen/Qwen3.5-9B (modelo base) | Indicado como 9B | El consejo del modelo base en la propia model card cita hasta 256K, sin verificar | ArabicMMLU 66,8 % | Segun el modelo base, no detallada aqui | Hugging Face |
| Otros modelos arabes comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Puede afirmar hechos incorrectos; no es un modelo de conocimiento factual verificado.
- Gran parte de los datos de entrenamiento son traducciones automaticas, lo que puede introducir artefactos de traduccion en el arabe.
- El arabe iraqui no es un foco de los datos de entrenamiento.
- No ha sido evaluado en seguridad; no debe usarse para decisiones medicas, legales o financieras.
- SmolKalam combina varios conjuntos de datos de origen con sus propias licencias; conviene revisar esas licencias si se distribuye derivado.
- Debe usarse con enable_thinking=False, ya que se entreno con respuestas directas y no con trazas de razonamiento.
- El modelo es experimental y cuenta con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La comparativa cualitativa de la model card muestra errores de i'rab en al menos una respuesta (formulacion del analisis de "قرأ الطالب الكتاب"), por lo que no conviene confiar en el modelo para analisis gramatical estricto.
- La ventana de contexto y los tipos de cuantizacion soportados no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HexaAiCompany/Hexa-1-9B-Arabic-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento (conversacional, traducido): https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset de entrenamiento (aya): https://huggingface.co/datasets/CohereLabs/aya_dataset
