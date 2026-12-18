# adlinga/styletts2-76m-arabic

## Resumen

StyleTTS2-76M Arabic es un modelo de sintesis de voz (text-to-speech) en arabe desarrollado por el usuario adlinga y publicado en Hugging Face. Con 75.899.986 parametros, es un modelo compacto orientado a inferencia ligera, disenado para funcionar tanto en CPU como en CUDA. Su arquitectura se basa en StyleTTS2 con un diseno de inferencia inspirado en Kokoro-82M: en lugar de ejecutar el modelo de difusion y los codificadores de referencia en tiempo de inferencia, utiliza vectores de estilo precalculados.

El modelo ofrece siete voces fijas predefinidas, salida mono a 24 kHz, diacritizacion automatica del arabe, control de velocidad basado en duraciones e interpolacion entre estilos de voz. Esta pensado para proyectos personales, experimentos con voz sintetica en arabe y generacion de material de entrenamiento sintetico. La licencia es Apache 2.0.

Su relevancia actual radica en que cubre un nicho poco atendido: TTS en arabe de codigo abierto con un modelo lo suficientemente pequeno (76M parametros, repositorio de 0,4 GB) para ejecutarse en hardware modesto, incluyendo CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (con vectores de estilo precalculados en inferencia, inspirado en Kokoro) |
| Parametros totales | 75.899.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens PL-BERT (entrada de texto); limite de 4.000 caracteres por peticion |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema TTS basado en redes neuronales con un codificador de texto PL-BERT y un decodificador acustico. La innovacion principal en inferencia es que sustituye el modelo de difusion y los codificadores de referencia por vectores de estilo precalculados, lo que reduce considerablemente el coste computacional. El modelo usa eSpeak NG (via el paquete `espeakng-loader`) para la conversion de texto a fonemas, y un diacritizador CATT (TigreGotico/catt-diacritizer) para completar las marcas vocalicas del arabe.

El entrenamiento no partio de cero: el modelo acustico se inicializo a partir de un checkpoint StyleTTS2 en serbio del mismo autor, transfiriendo las filas de fonemas coincidentes por identidad IPA exacta, y se reemplazo el codificador de idioma serbio por PL-BERT en arabe. Tras una adaptacion a un solo hablante en arabe, se realizaron diez epocas de entrenamiento condicionado por referencia sobre siete voces. Se exporto la ultima epoca, no un checkpoint seleccionado por calidad perceptual.

Los datos de origen son el Arabic Speech Corpus de Nawar Halabi (Universidad de Southampton), con aproximadamente 3,907 horas de habla original segmentada. Seis referencias de voz ficticias se disenaron en ingles con Qwen3-TTS VoiceDesign y se transfirieron al arabe mediante Seed-VC. El corpus combinado tiene 19.656 segmentos y 27,322 horas, aunque no se trata de 27 horas de habla humana independiente. La particion train/validation/test es de 17.514 / 889 / 1.253 segmentos, agrupados por grabacion original.

## Capacidades

- Sintesis de voz en arabe con salida mono a 24 kHz.
- Siete voces fijas predefinidas: `asc_original`, `trader`, `sheikh`, `receptionist`, `dictor`, `singer` y `boy`.
- Diacritizacion automatica del arabe (opcional, se puede desactivar con `--no-diacritize`).
- Entrada explicita de unidades foneticas (fonemas IPA) para experimentos de pronunciacion.
- Control de velocidad basado en duraciones predichas, en rango [0.5, 2.0].
- Interpolacion entre estilos de voz mediante pesos normalizados (experimental).
- Control de semilla (`seed`, por defecto 42) para el ruido de excitacion del decodificador.
- Ejecucion en CPU y CUDA.
- No dispone de interfaz en lenguaje natural, control arbitrario de emociones ni clonacion de voz zero-shot.

## Casos de uso

- Generacion de audiolibros y narracion en arabe: el modelo ofrece una voz de narrador masculino (`asc_original`) y una presentadora femenina (`dictor`), adecuadas para lectura de textos largos divididos en fragmentos de hasta 4.000 caracteres.
- Material de entrenamiento sintetico para ASR: el modelo esta orientado explicitamente a generar datos sinteticos, aunque el autor advierte que no se ha medido la mejora de ASR con sus salidas.
- Sistemas de atencion al cliente en arabe: la voz `receptionist` (masculina, calida y cortes) permite generar avisos y respuestas pregrabadas para menus telefonicos o asistentes basicos.
- Prototipado de aplicaciones de accesibilidad: al ejecutarse en CPU con un modelo de 76M parametros, puede integrarse en lectores de pantalla o herramientas de lectura de texto en dispositivos sin GPU.
- Experimentos de investigacion fonetica en arabe: la entrada explicita de unidades foneticas permite probar pronunciaciones concretas y estudiar el comportamiento del modelo ante variaciones.
- Generacion de voces para videojuegos o contenido creativo: las voces `boy`, `singer` y `trader` permiten crear personajes con timbres diferenciados, aunque el autor advierte que son objetivos de generacion, no etiquetas validadas de edad o dialecto.
- Pruebas de interpolacion de estilos: la mezcla de pesos entre voces (por ejemplo, 0,7 `receptionist` + 0,3 `sheikh`) permite explorar variaciones de timbre de forma experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75,9M parametros y repo de 0,4 GB, la huella en memoria es reducida (del orden de cientos de MB en FP32, menos en cuantizacion, aunque no se documentan cifras exactas).
- GPU recomendadas: no se especifican modelos concretos; el autor indica soporte para CUDA con una build de PyTorch adecuada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con CUDA, dado el tamano del modelo; tambien funciona en CPU.
- Opciones de despliegue: script local `arabic_tts.py` (CLI y API Python `ArabicTTS`), con pesos en safetensors y ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor recomienda `torch.set_num_threads(4)` en CPU y verifica con Python 3.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| StyleTTS2-76M Arabic (este) | 75,9M | 256 tokens PL-BERT, 4.000 caracteres | Arabe | Apache 2.0 | 7 voces fijas, inferencia en CPU/CUDA |
| Kokoro-82M | 82M | no disponible | Multiidioma | Apache 2.0 | Inspiracion del diseno de inferencia; no comparte pesos ni API |
| StyleTTS2 (original) | no disponible | no disponible | Multiidioma | no disponible | Arquitectura base; requiere difusion y codificadores de referencia en inferencia |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La diacritizacion automatica puede elegir una lectura incorrecta; se recomienda revisar la entrada vocalizada o usar `--no-diacritize`.
- La entrada debe contener letras arabes y puntuacion; se rechazan texto en latin, entrada mixta arabe-ingles y cadenas de digitos. Los numeros y abreviaturas deben normalizarse manualmente.
- La entrada larga se divide por palabras para respetar el contexto de 256 tokens de PL-BERT; limite de 4.000 caracteres por peticion.
- Las descripciones de las voces son objetivos de generacion, no etiquetas validadas de edad, dialecto o identidad. La voz `boy` es un timbre infantil sintetico aplicado a habla adulta, no entrenada con grabaciones de ninos. La voz `singer` habla, no canta. La voz `trader` no establece soporte de dialecto iraqui/bagdadí.
- La interpolacion de voces es experimental; la naturalidad y la identidad percibida pueden cambiar de forma no lineal.
- No hay interfaz en lenguaje natural, control arbitrario de emociones ni clonacion de voz zero-shot.
- El inventario de unidades foneticas proviene de eSpeak y no ha sido revisado exhaustivamente por un fonetista del arabe.
- El modelo se exporto en la ultima epoca, no en un checkpoint seleccionado por calidad perceptual.
- Los datos de entrenamiento incluyen voces ficticias transferidas con Seed-VC, por lo que el corpus no son 27 horas de habla humana independiente.
- No se ha medido la mejora de ASR con las salidas sinteticas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adlinga/styletts2-76m-arabic
- Kokoro-82M (inspiracion del diseno): https://huggingface.co/hexgrad/Kokoro-82M
- Diacritizador CATT: https://huggingface.co/TigreGotico/catt-diacritizer
- Qwen3-TTS VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Seed-VC: https://github.com/Plachtaa/seed-vc
- Arabic Speech Corpus: https://en.arabicspeechcorpus.com/
