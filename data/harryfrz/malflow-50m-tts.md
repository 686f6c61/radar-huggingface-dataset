# harryfrz/malflow-50m-tts

## Resumen
MalFlow 50M es un modelo de texto a voz (TTS) para malabar, desarrollado por el usuario de Hugging Face harryfrz. Con 49,7 millones de parametros, esta disenado para ser lo bastante pequeno como para ejecutarse en un navegador web mediante ONNX Runtime Web y WebGPU, con una descarga inicial de 125 MB.

El modelo resuelve la sintesis de voz en malabar con 16 voces predefinidas, distintos tonos expresivos y capacidad para leer palabras en ingles y texto "Manglish" (malabar escrito con alfabeto latino) mezclado en frases en malabar. Su arquitectura combina un codificador de texto, un decodificador transformer de 10 capas entrenado con flow matching condicional y un vocoder Vocos a 24 kHz.

Es relevante porque demuestra que un modelo TTS de calidad razonable para un idioma de bajos recursos como el malabar puede caber en un navegador, lo que abre la puerta a aplicaciones web sin servidor y a despliegues en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto + decodificador transformer de 10 capas con flow matching condicional + vocoder Vocos |
| Parametros totales | 49,7 M (36,1 M codificador y decodificador + 13,5 M vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32, float16 (WebGPU) e int8 (decodificador y vocoder) |
| Idiomas soportados | Malabar (ml), con palabras en ingles y Manglish mezclados |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (CPU, CUDA y WebGPU) y PyTorch (.pt) |

## Arquitectura y entrenamiento
El modelo se compone de tres modulos. El codificador de texto (`malflow_encoder.onnx`) procesa los caracteres junto con un clip de referencia de la voz y predice la duracion de cada caracter, asi como el tono y la energia. El decodificador (`malflow_decoder_step.onnx`) es un transformer de 10 capas que transforma ruido en un espectrograma mel mediante flow matching condicional y se invoca una vez por cada evaluacion del solver. El vocoder (`vocos_24k_spec.onnx`) convierte el espectrograma mel en audio a 24 kHz; parte de `charactr/vocos-mel-24khz` (licencia MIT) y se ha ajustado con voz en malabar.

El codificador y el decodificador (36,1 M de parametros) se entrenaron desde cero. Los datos de entrenamiento incluyen IndicVoices-R, IndicTTS Malayalam, OpenSLR63, Malayalam TTS Pro Voice, Rasa y NonverbalTTS, entre otros. El ajuste recomendado es un solver de punto medio con 20 pasos, escala de guia 1,7 y temperatura de ruido 0,7; la demo web usa 8 pasos. No se dispone de informacion sobre el numero total de tokens ni sobre el uso de RLHF o DPO.

## Capacidades
- Sintesis de voz en malabar a 24 kHz con 16 voces predefinidas (6 femeninas de Kerala, 6 masculinas de Kerala, 2 de Rasa, 2 de IndicTTS y una extra en `refs/`).
- Tonos expresivos para las voces de Rasa: neutral, conversacion, feliz, triste, enfadado, sorpresa, miedo, asco, noticias, libro, comando y lectura.
- Lectura de palabras en ingles y texto Manglish mezclado en frases en malabar.
- Etiquetas de sonidos no verbales dentro del texto: `<laugh>`, `<giggle>`, `<chuckle>`, `<breath>`, `<gasp>`, `<whisper>`, `<cough>` y `<pause>`.
- Ejecucion en navegador mediante ONNX Runtime Web y WebGPU.
- Normalizacion de texto previa (numeros, fechas y letras latinas se escriben en alfabeto malabar) mediante JavaScript en la demo.

## Casos de uso
- Lectura de contenido web en malabar: el modelo puede integrarse en una extension o pagina web para leer articulos en voz alta directamente en el navegador del usuario, sin enviar datos a un servidor, gracias a su tamano de 50 M y su ejecucion con WebGPU.
- Asistentes de voz en aplicaciones moviles y web: con 16 voces y tonos expresivos, puede dar respuestas habladas en malabar a un chatbot o asistente, seleccionando la voz y el tono segun el contexto.
- Accesibilidad para personas con discapacidad visual: puede convertir texto en malabar (noticias, libros, mensajes) en audio en tiempo real en el navegador, con la ventaja de no requerir conexion a un servidor TTS.
- Aprendizaje de idiomas: al leer frases en malabar con palabras en ingles mezcladas (Manglish), sirve para practicar la pronunciacion y la entonacion de frases reales.
- Generacion de audio para videos y contenido divulgativo: las voces de Rasa con tono de noticias o de libro permiten narrar guiones en malabar con un estilo adecuado.
- Prototipado rapido de aplicaciones TTS: gracias a los archivos ONNX con versiones int8 y float16, se puede desplegar en CPU, CUDA o navegador sin infraestructura pesada, lo que facilita pruebas y demos.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre 47 frases del split de test de Rasa en malabar, con 16 pasos de punto medio:

| Metrica | MalFlow | Grabaciones humanas |
|---|---|---|
| UTMOS, `kerala_female_1` (mayor es mejor) | 3,24 | 3,65 |
| UTMOS, voces Rasa (mayor es mejor) | 2,95 | 3,65 |
| Character error rate (menor es mejor) | 30,36 % | no medido |
| Word error rate (menor es mejor) | 102,05 % | no medido |

El UTMOS es una estimacion automatica de naturalidad, no una prueba de escucha. Los errores se obtuvieron transcribiendo la salida con `thennal/whisper-medium-ml`; el reconocedor no se ejecuto sobre las grabaciones humanas, por lo que sus propios errores estan incluidos. El WER puede superar el 100 % porque las palabras extra cuentan como errores y, en malabar, escribir un compuesto como una o dos palabras tambien cuenta.

Rendimiento: en Chrome sobre Apple M2 con 8 pasos, 16 segundos de voz tardaron aproximadamente 8,6 segundos en generarse. En CUDA con 16 pasos, el factor de tiempo real fue de 0,115.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 49,7 M de parametros, por lo que en float32 ocupa unos 200 MB y en int8 menos de 100 MB, mas el vocoder.
- GPU recomendadas: no especificadas por el autor; funciona en CUDA con factor de tiempo real de 0,115 a 16 pasos.
- Cabe en GPU de consumo: si, al ser un modelo de 50 M; la demo funciona en un Apple M2 con WebGPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA y WebGPU), navegador mediante ONNX Runtime Web; tambien hay pesos PyTorch (.pt).
- Latencia y throughput: en navegador (Chrome, Apple M2, 8 pasos), 16 s de voz en ~8,6 s; en CUDA con 16 pasos, RTF 0,115.

## Comparativa con modelos similares
No se dispone de datos de comparacion con otros modelos TTS en malabar en la informacion proporcionada. Como referencia, el vocoder base es `charactr/vocos-mel-24khz` (MIT) y el reconocedor usado para evaluar es `thennal/whisper-medium-ml`, pero no son modelos TTS comparables en la misma categoria.

## Limitaciones y advertencias
- El WER de 102,05 % y el CER de 30,36 % indican una inteligibilidad limitada en la evaluacion automatica; parte del error puede deberse al propio reconocedor, pero no se ha separado.
- Las etiquetas de sonidos no verbales tienen pocos ejemplos de entrenamiento (desde 40 para `<whisper>` hasta 582 para `<breath>`), por lo que no siempre se generan con claridad.
- El texto debe normalizarse antes de entrar al codificador: numeros, fechas y letras latinas se escriben en alfabeto malabar; la demo lo hace con JavaScript.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir igual; hay que revisar las implicaciones para uso comercial y obras derivadas.
- El UTMOS es una estimacion automatica, no una prueba de escucha humana; la naturalidad real puede diferir.
- Solo se soporta malabar (con mezcla de ingles y Manglish); no hay soporte para otros idiomas.
- No se han publicado datos sobre sesgos, alucinaciones o comportamiento en dominios fuera de los datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/harryfrz/malflow-50m-tts
- Demo web: https://malflow.pages.dev
- Normalizacion de texto de la demo: https://malflow.pages.dev/text.js
- Bucle de inferencia de la demo: https://malflow.pages.dev/tts.js
- Vocoder base: https://huggingface.co/charactr/vocos-mel-24khz
- Reconocedor usado en evaluacion: https://huggingface.co/thennal/whisper-medium-ml
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset IndicTTS Malayalam: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Malayalam
- Dataset OpenSLR63: https://huggingface.co/datasets/vrclc/openslr63
- Dataset Malayalam TTS Pro Voice: https://huggingface.co/datasets/sachin6624/malayalam-tts-pro-voice
- Dataset NonverbalTTS: https://huggingface.co/datasets/deepvk/NonverbalTTS
