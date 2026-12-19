# agbalu/Juba-27M

## Resumen

Juba-27M es un modelo de traduccion secuencia-a-secuencia de 26,9 millones de parametros desarrollado por el autor agbalu, especializado en kabyle (taqbaylit, codigo `kab`), una lengua bereber de bajo recursos. Su tarea concreta es la conversion de escritura neo-tifinagh (`ⵜⴰⵇⴱⴰⵢⵍⵉⵜ`) a latin kabyle estandar (`Taqbaylit`), incluyendo la restauracion contextual de la vocal neutra schwa (`e`), que el tifinagh estandar omite.

El modelo emplea una arquitectura character-level Conv-Transformer con un stem convolucional 1D seguido de un encoder-decoder Transformer con RoPE. Se entreno desde cero sobre el dataset `agbalu/KabTifinagh` (497.944 pares de frases) y reporta un 94,22% de exact match a nivel de frase y un 0,33% de CER en decodificacion autoregresiva libre.

Su relevancia radica en que ataca un cuello de botella real para el procesamiento del lenguaje natural en bereber: la normalizacion ortografica y la vocalizacion de texto no vocalizado, tareas previas necesarias para cualquier pipeline posterior de traduccion, analisis morfologico o sintesis de voz en kabyle. Al ser un modelo pequeno (27M), puede ejecutarse en CPU o en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Character-level Conv-Transformer (`JubaForSeq2SeqLM`) |
| Parametros totales | 26.901.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con `max_length=256`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kab (kabyle / taqbaylit) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; uso comercial requiere acuerdo de pago) |
| Formato de pesos | safetensors (con `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un seq2seq character-level con un stem convolucional 1D depthwise-separable (kernels 3 y 5) antes de la atencion, seguido de un encoder y un decoder de 6 capas cada uno, dimension oculta 384, feed-forward de 1.152 con activacion SwiGLU, 6 cabezas de atencion (dimension de cabeza 64) y Rotary Position Embeddings (RoPE) en la self-attention. El vocabulario consta de 128 slots de caracteres (96 activos) con embeddings de entrada y salida compartidos. El stem convolucional aporta el sesgo inductivo local necesario para predecir vocales a partir de grupos consonanticos.

El entrenamiento se realizo desde cero sobre `agbalu/KabTifinagh` (398.355 pares de train, 49.794 de dev, 49.795 de test), con objetivo de entropia cruzada a nivel de caracter y label smoothing de 0,05. Se uso AdamW (lr pico 5e-4, beta=(0,9; 0,95), weight decay 0,1), micro-batch 64 con acumulacion de gradiente 2 (batch efectivo 128), cosine annealing hasta 1e-5 durante 15.500 pasos (aproximadamente 5 epocas), clipping de gradiente a norma 1,0 y semilla 42. Los objetivos en latin se normalizaron con el normalizador de referencia v1.3.0 para asegurar consistencia ortografica en vocales y consonantes espirantizadas.

## Capacidades

- Conversion de escritura neo-tifinagh a latin kabyle con restauracion contextual de schwa.
- Restauracion de vocales neutras omitidas en texto bereber no vocalizado.
- Modelado de contexto fonotactico local mediante el stem convolucional, necesario para decidir donde aparece la `e`.
- Generacion autoregresiva character-level con decodificacion greedy o beam search (`num_beams` configurable).
- Procesamiento de cadenas de cliticos con guiones (aunque con mayor tasa de error).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio.
- Capacidad multilingue limitada exclusivamente al kabyle; no traduce a otras lenguas.

## Casos de uso

- Normalizacion de corpus historicos y digitalizados: convertir textos en neo-tifinagh procedentes de archivos, libros o inscripciones digitalizadas a latin kabyle estandar antes de alimentar pipelines de NLP (POS tagging, NER, analisis morfologico).
- Construccion de datasets paralelos: generar pares tifinagh-latin vocalizados para entrenar modelos mayores de traduccion o modelos de lenguaje en kabyle, aprovechando el 94,22% de exact match a nivel de frase.
- Sistemas de sintesis de voz (TTS) en kabyle: la restauracion de schwas es imprescindible para obtener una pronunciacion correcta, ya que el tifinagh estandar omite la vocal neutra.
- Busqueda y recuperacion de informacion en bereber: normalizar consultas y documentos a una ortografia comun para mejorar el recall en motores de busqueda especializados.
- Educacion y aprendizaje de la lengua: herramientas que muestren la correspondencia entre tifinagh y latin con vocalizacion automatica para estudiantes de taqbaylit.
- Digitalizacion de patrimonio cultural: procesar inscripciones y manuscritos en tifinagh para catalogos y archivos comunitarios, con revision humana de los casos con cliticos complejos.
- Preprocesamiento en pipelines de traduccion kabyle-frances/arabe: normalizar la entrada antes de pasarla a un modelo de traduccion de mayor tamano, reduciendo el ruido ortografico.

## Benchmarks y rendimiento

Evaluado sobre el split de test de `agbalu/KabTifinagh` (5.000 frases, decodificacion autoregresiva libre sin teacher forcing):

| Sistema | Sentence Exact Match | Character Error Rate (CER) | Schwa Placement F1 |
|---|---|---|---|
| Juba-27M | 94,22% | 0,33% | 93,51% |
| Deterministic Character Lookup | 1,16% | 13,55% | 1,61% |

La metrica de colocacion de schwa mide la posicion de las `e` restauradas respecto al esqueleto consonantico, no solo el recuento. El 5,78% restante de errores a nivel de frase se concentra en cadenas de cliticos con guiones complejos (por ejemplo, `yefka-yas-d-t.`), donde el modelo debe predecir simultaneamente schwas y guiones de frontera a partir del contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (26,9M de parametros, aproximadamente 108 MB de pesos), y menos aun en fp16 o int8.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` y `trust_remote_code=True` (requerido por el codigo custom `JubaForSeq2SeqLM`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la decodificacion character-level, se espera baja latencia en GPU y aceptable en CPU, pero no hay cifras publicadas.
- Nota de implementacion: procesar las secuencias individualmente o con padding uniforme; la self-attention atiende sobre tokens de padding durante la inferencia, en consistencia con la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juba-27M | 26,9M | no disponible | Tifinagh a latin kabyle con restauracion de schwa | agbalu-community-model-1.0 (no comercial gratuita) | Hugging Face |
| Deterministic Character Lookup | no aplica (reglas) | no aplica | Conversion por tabla de caracteres | no disponible | referencia interna del autor |
| Belaid-31M | no disponible en esta ficha | no disponible | Restauracion de mayusculas (complementario, mismo autor) | no disponible | Hugging Face (agbalu/Belaid-31M) |

No se dispone de datos de otros modelos comparables de transliteracion tifinagh-latin en la informacion proporcionada. La linea base determinista por lookup de caracteres obtiene un 1,16% de exact match y un 13,55% de CER, muy por debajo de Juba-27M, lo que evidencia que la restauracion de schwa requiere modelado contextual y no puede resolverse con reglas fijas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo entrenado sobre un unico dataset comunitario, puede reflejar la variedad ortografica de esa fuente.
- Riesgo de alucinacion: bajo en el sentido de generacion libre de contenido, ya que la tarea es de transliteracion; sin embargo, el 5,78% de frases con error se concentra en cliticos con guiones, donde el modelo puede insertar o omitir guiones y schwas de forma incorrecta.
- Limitaciones de contexto o idioma: el modelo solo cubre kabyle en neo-tifinagh moderno; queda fuera de alcance la traduccion a lenguas no bereberes, el libico-bereber historico y el tifinagh no kabyle (por ejemplo, tuareg).
- Restricciones de licencia: la licencia agbalu-community-model-1.0 es gratuita para desarrollo personal no comercial, educacion, investigacion y uso comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago. Los ejemplos de uso no conceden permisos comerciales. Se aplican tambien los terminos upstream.
- Caveats para produccion: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del repositorio; el vocabulario es solo en minusculas, por lo que la capitalizacion inicial y de nombres propios debe restaurarse con un modelo complementario como Belaid-31M; la atencion sobre tokens de padding durante la inferencia obliga a disenar el batching con cuidado.
- No se documentan tipos de cuantizacion soportados ni formato GGUF, por lo que el despliegue en entornos sin `transformers` no esta cubierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Juba-27M
- Licencia del modelo: https://huggingface.co/agbalu/Juba-27M/blob/main/LICENSE-MODEL
- Modelo complementario de capitalizacion (Belaid-31M): https://huggingface.co/agbalu/Belaid-31M
- Contacto para acuerdo comercial: abderahmane.ainouche.ai@gmail.com
- Dataset `agbalu/KabTifinagh`: no se proporciona URL directa en la informacion disponible; se referencia por su identificador en el Hub.
