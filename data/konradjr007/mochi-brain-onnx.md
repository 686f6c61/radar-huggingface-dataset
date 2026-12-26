# konradjr007/mochi-brain-onnx

## Resumen

Mochi Brain ONNX es un ajuste fino (fine-tune) de FunctionGemma 270M de Google, adaptado por el usuario konradjr007 para encarnar a Mochi, la mascota 3D de la aplicación Sol. El modelo recibe una frase corta del usuario junto con contexto de memoria y estado emocional, invoca la funcion `play_anim` con una de 37 animaciones disponibles y devuelve una respuesta breve de dos lineas en el idioma del usuario. Se distribuye en formato ONNX cuantizado a 4 bits en un unico archivo de 176 MB pensado para ejecucion en dispositivo (on-device), con soporte para ONNX Runtime y rten (Rust puro).

Su relevancia radica en su tamano reducido (270 millones de parametros en la arquitectura base, peso 4-bit de 176 MB) y su especializacion extrema en function calling orientado a una tarea concreta: mapear lenguaje natural conversacional a llamadas de funcion estructuradas con parametros emocionales y de animacion. El modelo cubre ocho idiomas (ingles, hindi, tamil, telugu, kannada, malayo, bengali y marathi), incluyendo sus transcripciones en alfabeto latino, y esta disenado para ejecucion local sin GPU dedicada.

Al tratarse de un fine-tune de FunctionGemma 270M, hereda la arquitectura transformer decoder-only de Gemma 3 con atencion por grupo (GroupQueryAttention) y una ventana de contexto no especificada en la documentacion disponible, aunque el estado de clave/valor por capa es de dimension 256 con 18 capas segun las firmas de entrada/salida ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), con capas de atencion GroupQueryAttention y proyecciones cuantizadas MatMulNBits; derivada de FunctionGemma 270M |
| Parametros totales | 270 millones (modelo base FunctionGemma 270M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 4 bits (redondeados durante el entrenamiento); un unico archivo ONNX |
| Idiomas soportados | Ingles, hindi, tamil, telugu, kannada, malayo (malayalam), bengali, marathi (incluye formas en alfabeto latino) |
| Licencia | Gemma Terms of Use (uso sujeto a Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX (mochi.onnx, 176 MB), mochi-words.bin (4 MB), tokenizer.json / config.json (34 MB) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de 270 millones de parametros con 18 capas y dimension de estado clave/valor de 256, orientado a function calling. Sobre esta base se realizo un fine-tune completo (todas las capas) manteniendo congelada la tabla de palabras (word embeddings). El entrenamiento se llevo a cabo en una unica GPU RTX 4060 Laptop de 8 GB durante 24 minutos, con cuantizacion a 4 bits aplicada **durante** el entrenamiento mediante redondeo de pesos, de modo que el archivo resultante se comporte como el modelo entrenado y no requiera cuantizacion posterior.

Los datos de entrenamiento consisten en 97.534 filas orientadas a ensenar que animacion encaja con cada mensaje y 5.531 filas con respuestas variadas en los ocho idiomas soportados y sus transcripciones latinas. La mitad de las filas carecian de emocion medida, por lo que el modelo debe inferirla a partir de las palabras y reflejarla en la llamada a la funcion. El output de function calling sigue el formato `<start_function_call>call:play_anim{anim:<escape>cheer<escape>,arousal:0.9,emotion_score:0.95,valence:0.92}<end_function_call>` y el modelo emite dos lineas de texto breve por turno. Las operaciones ONNX usadas son `MatMulNBits` y `GroupQueryAttention`, compatibles con ONNX Runtime y con rten (implementacion en Rust puro).

## Capacidades

- Generacion de texto breve y conversacional (respuestas limitadas a dos lineas por diseno).
- Function calling estructurado: invoca `play_anim` con uno de 37 valores de animacion y parametros emocionales (arousal, emotion_score, valence).
- Inferencia de estado emocional a partir de texto cuando no se proporciona de forma explicita.
- Razonamiento multi-paso orientado a agentes: el formato de prompt incluye memoria consolidada (`[MEMORY_CONSOLIDATED]`) y estado emocional (`[EMOTION_STATE ...]`) para mantener contexto entre turnos.
- Soporte multilingue en 8 idiomas (ingles, hindi, tamil, telugu, kannada, malayalam, bengali, marathi) y sus formas en alfabeto latino.
- Ejecucion en dispositivo (on-device) en formato ONNX cuantizado 4-bit, compatible con ONNX Runtime y rten (Rust).
- Capacidad de gestionar contexto conversacional mediante el estado `past_key_values` por capa (18 capas).

## Casos de uso

- Mascota 3D conversacional en aplicacion movil (Sol): el modelo procesa la frase del usuario y selecciona la animacion adecuada con parametros emocionales, ejecutandose localmente en el dispositivo (176 MB) sin conexion a servidor ni coste de inferencia en la nube.
- Asistentes de bienestar emocional en dispositivos con recursos limitados: el modelo infiere estados emocionales (arousal, valencia, emotion_score) a partir del texto y los transfiere a una senal de animacion, lo que permite interfaces afectivas en telefonos y placas embebidas con poca memoria.
- Integracion en aplicaciones Rust nativas: el soporte de rten (Rust puro) permite embarcar el modelo en clientes de escritorio o movil sin dependencia de ONNX Runtime, usando MatMulNBits y GroupQueryAttention directamente.
- Prototipado de pipelines de function calling en el borde: su tamano de 270M parametros y ONNX 4-bit lo hace apto para validar esquemas de invocacion estructurada en entornos de desarrollo con GPU consumer (8 GB), sin necesidad de servidores de inferencia.
- Asistente multilingue para usuarios de hindi, tamil, telugu, kannada, malayalam, bengali o marathi: con respuestas breves y llamadas estructuradas, puede usarse en interface de chat en los ocho idiomas soportados y transcripciones latinas.
- Componente de interlocucion en agentes de aplicaciones interactivas (juegos, mascotas virtuales): el formato de prompt con `[MEMORY_CONSOLIDATED]` y `[EMOTION_STATE]` facilita mantener estado entre turnos, permitiendo al modelo responder de forma coherente a mensajes consecutivos sin reentrenar.
- Evaluacion de tecnicas de cuantizacion durante entrenamiento (QAT 4-bit): al haberse redondeado los pesos a 4 bits durante el fine-tune, sirve como referencia para prototipar modelos extremadamente pequenos en produccion.

## Benchmarks y rendimiento

Los unicos datos presentes en la model card son metricas internas del autor sobre conjuntos de evaluacion no vistos durante entrenamiento (160 y 200 respuestas del modelo entrenado). No se reportan benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Frases del primer conjunto | Mensajes nuevos del conjunto variado |
|---|---|---|
| Llamada en formato correcto | 100 % | 100 % |
| Misma animacion que en los datos (de 37) | 64 % | 39 % |
| Emocion medida copiada a la llamada (cuando se proporciono) | 100 % | 53 % |
| Respuestas distintas entre las salidas | 30 % | 42 % |
| Dos lineas cortas | 100 % | 100 % |

Nota: segun el autor, a menudo mas de una animacion encaja con un mensaje; en la medicion solo cuenta la que aparece en los datos de entrenamiento. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo cuantizado a 4 bits ocupa 176 MB; con estado clave/valor y overhead de runtime se estima un consumo por debajo de 1 GB, aunque no hay medicion oficial publicada.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una RTX 4060 Laptop de 8 GB, por lo que cualquier GPU consumer con 4-8 GB es suficiente para inferencia. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU reciente (RTX 3060/4060 en adelante) y en CPU mediante ONNX Runtime o rten.
- Opciones de despliegue: ONNX Runtime (operadores `MatMulNBits` y `GroupQueryAttention`), rten (Rust puro), integracion directa en aplicaciones moviles/escritorio mediante ONNX. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible.
- Latencia y throughput estimados: no disponibles; el modelo se describe como apto para ejecucion en dispositivo, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mochi-brain-onnx (este) | 270 M (4-bit ONNX, 176 MB) | No disponible | 8 idiomas (en, hi, ta, te, kn, ml, bn, mr) | Gemma Terms of Use | ONNX + rten | Fine-tune de FunctionGemma 270M para funcion `play_anim` |
| google/functiongemma-270m-it (base) | 270 M | No disponible | No disponible en la ficha del derivado | Gemma Terms of Use | Safetensors (no confirmado en la info) | Modelo base de Google para function calling; sin especializacion en mascota 3D |
| Alternativas comparables de function calling de ~270 M | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

La unica comparacion documentada en la informacion disponible es con el modelo base google/functiongemma-270m-it, del que este modelo es un fine-tune. No se proporcionan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo muy pequeno (270 M de parametros): puede equivocarse y repetirse, especialmente fuera del ingles, segun el propio autor.
- No es un asesor y no debe usarse en situaciones de emergencia.
- Rendimiento de seleccion de animacion limitado: 64 % de coincidencia exacta con los datos de entrenamiento en un conjunto y 39 % en otro; la variabilidad de respuestas es baja (30-42 % de salidas distintas).
- Longitud de contexto no especificada en la documentacion, lo que limita su uso en conversaciones largas sin gestionar el estado `past_key_values` externamente.
- Licencia Gemma Terms of Use: el uso debe respetar la Gemma Prohibited Use Policy; el modelo es una version modificada de pesos de Google (fine-tune y redondeo a 4 bits).
- Especializacion estrecha: el modelo esta disenado para invocar `play_anim` y generar dos lineas de respuesta; no es un asistente generalista.
- La documentacion advierte de que la emocion medida se copia correctamente al 100 % cuando se proporciona, pero baja al 53 % en mensajes nuevos no vistos, lo que puede afectar la coherencia emocional en produccion.
- Sin benchmarks academicos publicados; la evaluacion se limita a metricas internas del autor con tamano muestral de 160 y 200 respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konradjr007/mochi-brain-onnx
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio rten (Rust): https://github.com/robertknight/rten
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
