# espetro/gato-tts-eu

## Resumen

gato-tts-eu es un checkpoint inicial de síntesis de voz (text-to-speech) en euskera con acento central, desarrollado por el usuario espetro mediante fine-tuning de Kitten TTS 2 Pico, un modelo base en español de KittenML. El modelo resuelve la generación de audio en euskera a partir de texto en un formato extremadamente ligero (el autor indica 5,1 MB) y pensado para ejecución en CPU, lo que lo hace adecuado para despliegue en dispositivo (on-device) sin GPU.

Se distribuye en formato ONNX con dos voces diferenciadas, `female` y `male`, a 24 kHz de frecuencia de muestreo. La entrada del modelo ONNX son números de fonema, no texto: el repositorio incluye un módulo `g2p/` con reglas escritas a mano y sin dependencias que convierte texto en fonemas. El autor lo describe explícitamente como una referencia para mejorar, no como un producto terminado.

Su relevancia actual es doble: por un lado, cubre un hueco de TTS euskera de muy bajo peso y licencia permisiva (Apache-2.0); por otro, documenta de forma transparente su proceso de entrenamiento y sus métricas de inteligibilidad, incluyendo las limitaciones del reconocedor empleado para evaluarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS derivado de Kitten TTS 2 Pico, exportado a ONNX (arquitectura interna detallada no disponible) |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB y el autor indica 5,1 MB; pesos almacenados en 8 bits con empaquetado adicional) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz; entrada por fonemas) |
| Tipos de cuantizacion | Pesos en 8 bits con empaquetado adicional; ONNX Runtime como runtime |
| Idiomas soportados | Euskera (eu), acentos central y navarro |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de KittenML/kitten-tts-2-pico, un TTS en español, y se ha ajustado (fine-tuning) durante 5.000 pasos sobre 13,8 horas de Common Voice 17.0 en euskera: 10.611 clips de 20 hablantes bajo licencia CC0, mezclados con voz sintética en español procedente del modelo base. El texto se convierte en fonemas mediante reglas propias incluidas en el repositorio (`g2p/`), sin dependencias externas; el modelo ONNX consume directamente esos números de fonema.

Según la model card, el entrenamiento difuminó la parte que produce el sonido, por lo que los pesos resultantes se promediaron de nuevo con los originales en proporción 70 % Kitten y 30 % propio. Las dos voces, `female` y `male`, provienen del promedio de dos voces en español del modelo base, mientras que el ritmo y la melodía son el promedio de los voluntarios en euskera: el autor indica que no imita a ninguna persona concreta. No se documenta el uso de RLHF ni DPO. El autor señala que los creadores del modelo base no publican sus datos de entrenamiento, por lo que esa parte no se puede verificar.

## Capacidades

- Síntesis de voz en euskera a 24 kHz a partir de texto, con conversión previa de texto a fonemas mediante reglas.
- Dos voces seleccionables: `female` y `male`.
- Ejecución en CPU mediante ONNX Runtime, sin GPU.
- Inferencia en muy poco espacio (repositorio de 0,0 GB y checkpoint de 5,1 MB según el autor).
- Integración programática: el módulo `tts.py` expone una clase `TTS` con un método `speak()` que devuelve muestras de audio en un array de NumPy.
- Interfaz de línea de comandos para generar un archivo WAV.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de avisos y mensajes en euskera en aplicaciones de interfaz de voz: el modelo genera audio en CPU, lo que permite funcionar en terminales de atención al público o kioscos sin GPU.
- Accesibilidad en contenido web o documental: conversión de textos en euskera a audio de 24 kHz con una huella de memoria mínima, adecuada para entornos embebidos.
- Aplicaciones móviles o de escritorio con soporte de euskera: al pesar unos pocos megabytes en ONNX, se puede empaquetar dentro de la aplicación sin depender de servicios en la nube.
- Generación de material de aprendizaje: lectura de frases cortas en euskera (saludos, expresiones cotidianas, topónimos) con dos voces para ejercicios de comprensión.
- Prototipado y referencia para investigación en TTS de lenguas minoritarias: el repositorio documenta número de pasos, horas de audio y voces fuente, y sirve como línea base reproducible para comparar mejoras.
- Integración en sistemas domésticos o asistentes personales autohospedados que necesiten responder en euskera con latencia baja, aprovechando que la inferencia se hace en CPU.
- Evaluación comparativa de inteligibilidad: los datos de WER publicados permiten usarlo como referencia cuantitativa frente a otras voces en euskera.

## Benchmarks y rendimiento

El autor publica una evaluación de tasa de error de palabras (WER) sobre 100 frases de Common Voice en euskera, mediante reconocimiento automático con Whisper large-v3-turbo. Frases de los hablantes usados en la evaluación quedaron excluidas del entrenamiento. El WER más bajo es mejor.

| Conjunto de 100 frases en euskera | WER |
|---|---|
| Grabaciones humanas | 35,2 % |
| Este modelo, voz `female` | 39,0 % |
| Este modelo, voz `male` | 41,4 % |
| Piper `eu_ES-maider-medium` (voz de 63 MB), como comparación | 32,4 % |

El autor advierte de que Whisper large-v3-turbo es débil en euskera y comete errores en aproximadamente un tercio de las palabras incluso con habla humana, a menudo por unir o separar palabras, por lo que las diferencias pequeñas deben interpretarse con cautela. Esta métrica mide inteligibilidad, no naturalidad. Ningún oyente ha valorado todavía la calidad percibida. En la primera versión, más robótica, la voz femenina obtenía un 38,4 % de palabras erróneas.

## Requisitos de hardware

- VRAM estimada: no requiere VRAM; la inferencia se ejecuta en CPU mediante ONNX Runtime.
- Peso en disco: 5,1 MB según el autor (el repositorio de Hugging Face figura con 0,0 GB redondeado).
- GPU recomendadas: no son necesarias; el modelo está diseñado para CPU.
- Cabe en cualquier dispositivo con CPU y un pequeño margen de memoria, incluidos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime con Python 3.13 (el autor muestra `uv run --python 3.13 --with onnxruntime --with numpy`), mediante el script `tts.py` o importando la clase `TTS`.
- Latencia y throughput: no disponible.
- Salida de audio: 24 kHz, muestras en NumPy.

## Comparativa con modelos similares

| Modelo | Idioma | Tamano | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-eu (espetro) | Euskera | 5,1 MB (checkpoint) | Apache-2.0 | WER 39,0 % (female) / 41,4 % (male) sobre 100 frases en euskera | Hugging Face, formato ONNX |
| Piper eu_ES-maider-medium | Euskera | 63 MB | no disponible | WER 32,4 % sobre el mismo conjunto de 100 frases | no disponible en la información proporcionada |
| KittenML/kitten-tts-2-pico | Español (modelo base) | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (usado como base) |
| Grabaciones humanas (referencia) | Euskera | no aplica | no aplica | WER 35,2 % | no aplica |

No se dispone de datos de otros modelos TTS en euskera en la información proporcionada.

## Limitaciones y advertencias

- Los dígitos se omiten en la entrada; los números deben escribirse con letras.
- Los nombres y palabras extranjeras se pronuncian como si fueran euskera.
- Solo se han entrenado los acentos central y navarro.
- Las grabaciones de entrenamiento provienen de micrófonos de voluntarios, por lo que puede arrastrarse ruido de sala.
- El modelo ONNX no acepta texto directamente: necesita la conversión a fonemas del módulo `g2p/` incluido.
- Inteligibilidad inferior a la de Piper eu_ES-maider-medium en el conjunto de evaluación publicado (39,0 % frente a 32,4 % de WER).
- No hay evaluación de naturalidad por oyentes; no se han publicado puntuaciones subjetivas.
- La procedencia de los datos de entrenamiento del modelo base (Kitten TTS 2 Pico) no está documentada por KittenML, por lo que no se puede verificar esa parte del entrenamiento.
- El autor lo presenta como un checkpoint inicial de referencia para mejorar, no como un producto terminado.
- Licencia Apache-2.0: permisiva para uso comercial, aunque debe revisarse el archivo `NOTICE` del repositorio para las fuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/espetro/gato-tts-eu
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Dataset de entrenamiento: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- Muestras de audio: https://huggingface.co/espetro/gato-tts-eu/resolve/main/samples/female-1.wav , https://huggingface.co/espetro/gato-tts-eu/resolve/main/samples/male-1.wav , https://huggingface.co/espetro/gato-tts-eu/resolve/main/samples/female-2.wav , https://huggingface.co/espetro/gato-tts-eu/resolve/main/samples/male-2.wav , https://huggingface.co/espetro/gato-tts-eu/resolve/main/samples/female-3.wav , https://huggingface.co/espetro/gato-tts-eu/resolve/main/samples/male-3.wav
- Reconocedor usado en la evaluación: Whisper large-v3-turbo (ficha y detalles no disponibles en la información proporcionada)
