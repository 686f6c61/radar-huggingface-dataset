# jadro-dev/Nejtron-25M-Base

## Resumen
Nejtron-25M-Base es un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una coleccion de cuentos infantiles sencillos en ingles. Se trata de un modelo base (no instruido) cuya unica funcion es continuar texto: dado el inicio de una historia, genera el resto hasta emitir el token de fin `<|endoftext|>`.

El modelo emplea una arquitectura Llama (`LlamaForCausalLM`) con 6 capas, tamano oculto de 512, 8 cabezas de atencion y ventana de contexto de 512 tokens. Su relevancia radica en ser un ejemplo reproducible y de bajo coste (entrenado en 2,9 horas sobre una unica AMD Radeon RX 6800 con ROCm) de como la calidad de los datos de entrenamiento pesa mas que el tamano del modelo en tareas acotadas: segun el autor, escribe cuentos sencillos mejor que GPT-2 pese a tener una fraccion de sus parametros.

Al estar entrenado unicamente con cuentos infantiles, su conocimiento del mundo real es minimo y sus resultados en benchmarks estandar son cercanos al azar. Es util como base de investigacion, para experimentos de tokenizacion propia o como punto de partida para fine-tuning en dominios muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`): 6 capas, 512 de dimension oculta, 8 cabezas de atencion, 1536 de dimension feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada y salida atados |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 en el repo principal; versiones GGUF (incluida Q4_K_M) en el repo `Jadro-ML/Nejtron-1-25M-Base-GGUF` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (fp32, 99 MB) y GGUF |

## Arquitectura y entrenamiento
El modelo sigue el diseno estandar de Llama para modelos pequenos: 6 bloques transformer con atencion multi-cabeza (8 cabezas), normalizacion RMSNorm, codificacion posicional rotatoria (RoPE), activacion SwiGLU en la capa feed-forward de 1536 unidades y pesos de embedding compartidos entre entrada y salida. El tokenizador es propio, un SentencePiece BPE de 8.192 tokens entrenado especificamente sobre TinyStories, lo que reduce el vocabulario frente a tokenizadores generalistas.

El entrenamiento uso el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 500 millones de tokens vistos (aproximadamente una pasada sobre los datos, unos 20 tokens por parametro) en 61.035 pasos con batch de 16 x 512 tokens. Se optimizo con AdamW (weight decay 0,1), tasa de aprendizaje 5e-4 con 600 pasos de calentamiento y decaimiento coseno hasta 5e-5, recorte de gradiente de 1,0 y precision mixta fp16. El entrenamiento completo se realizo en una AMD Radeon RX 6800 (ROCm) en 2,9 horas. La perdida de validacion final fue de 1,192 (perplejidad 3,3) sobre el split de validacion de TinyStoriesV2-GPT4. No se menciona uso de RLHF ni DPO.

## Capacidades
- Generacion de texto: continuacion de historias infantiles sencillas en ingles a partir de un prefijo.
- Cierre autonomo de la historia mediante el token `<|endoftext|>`.
- Vocabulario y sintaxis propios de cuentos simples: animales, objetos cotidianos, emociones basicas y frases cortas.
- No es un modelo de chat ni sigue instrucciones: no responde preguntas ni ejecuta ordenes.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Sin capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingue: no, solo ingles.

## Casos de uso
- Investigacion sobre eficiencia de datos: el modelo permite reproducir en horas y con una GPU de consumo un experimento completo de preentrenamiento, util para estudiar el efecto del tamano frente a la calidad del corpus (TinyStories).
- Generacion de cuentos infantiles de relleno: dado un inicio como "Once upon a time", produce historias cortas y gramaticalmente correctas para prototipos de aplicaciones de lectura infantil o demos educativas.
- Banco de pruebas de tokenizadores: al incluir un SentencePiece BPE propio de 8.192 tokens, sirve para comparar estrategias de tokenizacion en modelos pequenos.
- Fine-tuning en dominios restringidos: su licencia Apache 2.0 y su tamano permiten reentrenarlo o ajustarlo con presupuestos minimos para tareas de continuacion de texto muy acotadas (por ejemplo, descripciones de producto o micro-relatos).
- Experimentos de cuantizacion y despliegue en CPU: con Q4_K_M alcanza unos 2.900 tokens por segundo en un procesador de escritorio, lo que lo hace adecuado para medir latencias y throughput en entornos sin GPU.
- Educacion y divulgacion: por su simplicidad (6 capas, 24,6 M de parametros) y su codigo de carga en `transformers`, es un candidato practico para ensenar como funciona un LLM a nivel interno.
- Generacion de datos sinteticos de texto simple: puede usarse para ampliar corpus de cuentos o frases sencillas en ingles en pipelines de aumento de datos.

## Benchmarks y rendimiento
La model card no publica cifras numericas de benchmarks, solo graficas. Segun el autor:
- Escribe cuentos sencillos con calidad similar a otros modelos entrenados en historias y mejor que GPT-2, segun una evaluacion ciega por calidad narrativa.
- En benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) obtiene puntuaciones cercanas al azar en la mayoria.
- En chat (30 preguntas por modelo Instruct, evaluadas a ciegas) queda por detras de SmolLM2-135M y TinyLlama-1.1B, con un margen de 12 a 16 puntos.
- Rendimiento de inferencia: con Q4_K_M, aproximadamente 2.900 tokens por segundo en un i5-12600K (CPU de escritorio).

No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en fp32 (pesos de 99 MB mas overhead de activaciones y contexto de 512 tokens); practicamente despreciable en cuantizacion GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el propio autor lo entreno en una AMD Radeon RX 6800 (ROCm), pero para inferencia basta una GPU integrada o una RTX 3060 o superior.
- Cabe en cualquier GPU de consumo, incluidas las mas antiguas y las integradas, y tambien en CPU.
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama y servidores compatibles con GGUF; la model card indica compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: unos 2.900 tokens por segundo con Q4_K_M en un i5-12600K; en GPU la latencia sera inferior al milisegundo por token, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Nejtron-25M-Base | 24,6 M | 512 | TinyStories (500 M tokens) | Apache 2.0 | Mejor que GPT-2 en cuentos; cerca del azar en benchmarks generales |
| GPT-2 (small) | 124 M | 1024 | WebText (datos generales) | MIT | Peor calidad de cuento segun el autor; mejor en conocimiento general |
| SmolLM2-135M | 135 M | 2048 (segun su model card) | Datos web filtrados | Apache 2.0 | Mejor en chat y tareas generales; mas grande y costoso |
| TinyLlama-1.1B | 1.100 M | 2048 | Datos web y code | Apache 2.0 | Muy superior en chat y conocimiento general; ~45 veces mas parametros |

La comparativa se basa en las graficas y afirmaciones de la model card; no se dispone de cifras numericas exactas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- Conocimiento del mundo muy limitado: solo maneja el universo de cuentos infantiles simples (animales, objetos cotidianos, emociones basicas). Cualquier prompt sobre hechos, matematicas, codigo u otros idiomas se convierte en un cuento infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones: es un modelo base, no un asistente.
- Riesgo de alucinacion alto fuera de su dominio: al no tener conocimiento factual, inventara contenido narrativo aunque el prompt pida datos reales.
- Solo ingles; no soporta otros idiomas.
- Contexto muy corto (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Sesgos: al entrenarse con cuentos infantiles sinteticos (TinyStoriesV2-GPT4), puede heredar estereotipos simplificados de genero o roles presentes en ese corpus; no se documentan analisis de sesgo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones relevantes, pero el modelo no es apto para produccion en tareas generales por su escaso conocimiento.
- Caveat de uso: el tokenizador espera prompts sin el token `<s>` inicial, ya que el modelo nunca lo vio durante el entrenamiento; incluirlo degrada la generacion.
- El nombre del repositorio en Hugging Face (`jadro-dev/Nejtron-25M-Base`) difiere del usado en la model card (`Jadro-ML/Nejtron-1-25M-Base`), lo que puede causar confusion al cargar los pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jadro-dev/Nejtron-25M-Base
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Pagina del proyecto Nejtron 1: https://jadroml.com/nejtron
- Demo en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper Llama (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
