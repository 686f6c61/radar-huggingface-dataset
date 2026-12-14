# DocXAssist/voices

## Resumen

DocXAssist voices es un repositorio de modelos de síntesis de voz (TTS) y verificación de hablante publicado por DocXAssist, el equipo detrás de la aplicación de escritorio DocXAssist (https://docxassist.com). No se trata de un modelo entrenado desde cero, sino de un paquete de pesos ya existentes adaptados y empaquetados para su uso en producción: dos modelos de voz Kokoro-82M en formato ONNX (uno para español y otro para alemán) y un modelo de embeddings de hablante WeSpeaker ResNet34-LM, también en ONNX. El objetivo es dotar a la aplicación de lectura en voz alta multilingüe y de una función de "recordar la voz del profesor" basada en similitud de embeddings.

Los modelos de voz derivan de Kokoro-82M, una arquitectura StyleTTS 2 de 82 millones de parámetros, distribuida originalmente por hexgrad. La variante española utiliza los pesos oficiales v1.0 (voces `ef_dora` y `em_alex`), mientras que la alemana es un fine-tune sobre el dataset CC0 Thorsten-Voice. Ambos se exportan a ONNX con pesos en float16 que ONNX Runtime expande a float32 al cargar, reduciendo el tamaño del repositorio a 0,4 GB sin pérdida de velocidad ni calidad según el autor.

La relevancia de esta ficha es doble: por un lado, documenta una integración práctica de TTS ligero (82M parámetros, salida a 24 kHz) apto para ejecución local en CPU; por otro, muestra un patrón de empaquetado de modelos de terceros con licencias compatibles (Apache-2.0 y CC-BY-4.0) para aplicaciones de escritorio. El repositorio no incluye datos de benchmarks propios ni documentación sobre el entrenamiento de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (Kokoro-82M) para TTS; ResNet34-LM (WeSpeaker) para embeddings de hablante |
| Parametros totales | 82M (modelos Kokoro); no disponible para el modelo de hablante |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por fonemas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | float16 en disco con Cast a float32 en carga (ONNX Runtime); no se documentan otras cuantizaciones |
| Idiomas soportados | es (español), de (alemán) |
| Licencia | Apache-2.0 (modelos de voz) y CC-BY-4.0 (modelo de hablante); licencia agregada "apache-2.0-and-cc-by-4.0" |
| Formato de pesos | ONNX (opset 17), tensores de estilo en float32 crudo (`.bin`, 510 × 1 × 256), `vocab.json` de fonemas |

## Arquitectura y entrenamiento

Los modelos de voz son Kokoro-82M, basados en StyleTTS 2, un sistema TTS que combina un codificador de estilo y un decodificador generativo para producir voz natural a partir de fonemas. La entrada son `input_ids` (IDs de fonemas en IPA delimitados por 0), un tensor `style` de 256 dimensiones extraído de la fila `n − 3` del tensor de voz correspondiente y un escalar `speed`; la salida es una forma de onda float32 a 24 kHz. La conversión de texto a fonemas se realiza con eSpeak NG en IPA con ties, mapeado según `EspeakG2P` de misaki. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El modelo alemán es un fine-tune de Kokoro-82M sobre el dataset CC0 Thorsten-Voice, con receta de kikiri-tts; DocXAssist lo exportó desde el checkpoint `model.pth` a ONNX (opset 17, `disable_complex=True`). En ambos modelos de voz, los pesos con 1024 o más valores se convierten a float16 con un nodo Cast de vuelta a float32. El modelo de hablante es un WeSpeaker ResNet34-LM entrenado en VoxCeleb, exportado a ONNX por sherpa-onnx sin modificaciones: recibe `feats` (log Mel filterbank estilo Kaldi, ventana de 25 ms, salto de 10 ms, Hamming, sin dither, muestras escaladas a rango int16, resta de media por enunciado) y devuelve embeddings de 256 dimensiones para comparación por similitud coseno.

## Capacidades

- Síntesis de voz en español y alemán a partir de texto convertido a fonemas IPA.
- Control de velocidad mediante el parámetro `speed`.
- Dos voces en español (`ef_dora`, `em_alex`) y una en alemán (`thorsten`).
- Verificación e identificación de hablante mediante embeddings de 256 dimensiones y similitud coseno.
- Función de "recordar la voz del profesor": comparación de la voz entrante con un embedding de referencia almacenado.
- Ejecución local en ONNX Runtime, sin dependencia de servicios en la nube.
- Inferencia en CPU viable por el tamaño reducido (82M parámetros) y la salida a 24 kHz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del modelo de hablante.

## Casos de uso

- Lectura en voz alta dentro de la aplicación DocXAssist: el modelo convierte texto de documentos en audio en español o alemán con las voces empaquetadas, ejecutándose en local y sin enviar contenido a terceros.
- Accesibilidad para personas con discapacidad visual: integración del TTS en un lector de documentos de escritorio que sintetiza párrafos a 24 kHz con control de velocidad ajustable por el usuario.
- Verificación de la voz del docente en grabaciones: el modelo de hablante genera embeddings de 256 dimensiones y permite comprobar por similitud coseno si un fragmento corresponde al profesor de referencia.
- Transcripción y diarización ligera en pipelines educativos: combinado con un ASR externo, el modelo de hablante ayuda a etiquetar intervenciones de distintos participantes en clases grabadas.
- Generación de material de aprendizaje audio en alemán: uso de la voz `thorsten` para producir locuciones de ejercicios o apuntes, con licencia Apache-2.0 que permite uso comercial.
- Prototipado de asistentes de voz locales: el paquete ONNX se puede cargar con ONNX Runtime en aplicaciones de escritorio o servidores modestos, sin GPU, para pruebas de concepto de TTS multilingüe.
- Control de acceso por voz en entornos de baja criticidad: el embedding de hablante sirve como factor adicional de verificación, siempre con umbrales calibrados y sin sustituir autenticación robusta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (82M parámetros, pesos float16 expandidos a float32) el modelo cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor indica que la expansión float16 a float32 mantiene la misma velocidad y calidad que el modelo float32. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 0,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DocXAssist voices (Kokoro-82M ONNX) | 82M | no aplica | es, de | Apache-2.0 + CC-BY-4.0 | ONNX |
| hexgrad/Kokoro-82M | 82M | no aplica | en (principal) y otros | Apache-2.0 | PyTorch, ONNX (comunidad) |
| Thorsten-Voice/Kokoro | 82M | no aplica | de | Apache-2.0 | PyTorch |
| WeSpeaker ResNet34-LM (sherpa-onnx) | no disponible | no aplica | en (VoxCeleb) | CC-BY-4.0 | ONNX |

La comparativa se limita a los modelos de los que derivan los pesos empaquetados; no se dispone de datos de rendimiento comparativo (MOS, EER) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un empaquetado de modelos de terceros; los créditos y las condiciones de cada componente corresponden a sus autores originales (hexgrad, Thorsten Müller, semidark, WeSpeaker, sherpa-onnx).
- La licencia es mixta: los modelos de voz son Apache-2.0, pero el modelo de hablante es CC-BY-4.0 y exige atribución; el uso comercial debe respetar ambas.
- Solo cubre español y alemán; no hay soporte documentado para otras lenguas.
- La calidad y los sesgos de las voces dependen de los datasets originales (Thorsten-Voice para alemán, Kokoro v1.0 para español); no se documentan evaluaciones de sesgo.
- El modelo de hablante está entrenado en VoxCeleb (predominantemente inglés) y puede degradarse con acentos o condiciones acústicas distintas; no debe usarse como único factor de autenticación.
- El TTS requiere un front-end de fonemización (eSpeak NG/misaki) que no se incluye en el repositorio; una integración incorrecta del G2P afecta a la pronunciación.
- No hay benchmarks publicados ni métricas de calidad (MOS, EER) en la información disponible, lo que limita la evaluación objetiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su madurez y soporte comunitario son limitados.
- La fecha de creación indicada (2026-10-04) es posterior a la de esta ficha; conviene verificar la vigencia de los enlaces y pesos antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DocXAssist/voices
- Aplicación DocXAssist: https://docxassist.com
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Kokoro-82M v1.0 ONNX (onnx-community): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Thorsten-Voice/Kokoro: https://huggingface.co/Thorsten-Voice/Kokoro
- Receta kikiri-tts: https://github.com/semidark/kikiri-tts
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Exportación ONNX de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
- misaki (G2P): https://github.com/hexgrad/misaki
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
