# espetro/gato-tts-ca

## Resumen

gato-tts-ca es un modelo de síntesis de voz (text-to-speech) para catalán con acento central, desarrollado por el usuario espetro mediante fine-tuning de KittenML/kitten-tts-2-pico, un modelo base originalmente entrenado en español. Se distribuye en formato ONNX con un tamaño de repositorio de 5,1 MB y está diseñado para funcionar en CPU, lo que lo orienta a despliegue en dispositivo (on-device). El autor lo describe explícitamente como un checkpoint temprano de referencia para mejorar, no como un producto terminado.

El modelo genera audio a 24 kHz con dos voces disponibles, `female` y `male`, cada una construida como promedio de varios voluntarios. El repositorio incluye un módulo `g2p/` basado en reglas escritas a mano, sin dependencias externas, que convierte texto en fonemas; `model.onnx` consume números de fonema, no texto directamente.

Su relevancia radica en ofrecer una alternativa Apache-2.0 muy ligera para TTS en catalán, un idioma con menos recursos en el ecosistema open source, con un rendimiento medido relativamente cercano al de alternativas mucho más grandes como Piper `ca_ES-upc_ona-medium` (63 MB) en términos de tasa de error de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo TTS basado en el checkpoint KittenML/kitten-tts-2-pico; componente generador de sonido almacenado en 8 bits y resto empaquetado a menor precisión) |
| Parametros totales | No disponible (el repositorio ocupa 5,1 MB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech) |
| Tipos de cuantizacion | Componente de generación de sonido en 8 bits; resto de componentes empaquetados en precisión reducida |
| Idiomas soportados | Catalán (ca), únicamente acento central |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`); módulo `g2p/` basado en reglas |

## Arquitectura y entrenamiento

El modelo se obtiene por fine-tuning de KittenML/kitten-tts-2-pico, un modelo TTS cuyo autor original no especifica sus datos de entrenamiento, por lo que esa parte del pipeline no está documentada. El fine-tuning se realizó durante 9.000 pasos sobre 23,6 horas de Common Voice 16.1 en catalán (19.524 clips, 18 hablantes, licencia CC0), mezcladas con datos sintéticos en español procedentes del modelo base.

El pipeline de inferencia separa dos etapas: un módulo `g2p/` con reglas escritas a mano convierte texto en fonemas sin dependencias, y `model.onnx` recibe los números de fonema para producir muestras de audio a 24 kHz. El componente que genera el sonido se almacena en 8 bits y el resto se empaqueta en menor precisión. No se documenta el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de audio a 24 kHz a partir de texto en catalán con acento central.
- Dos voces seleccionables, `female` y `male`, cada una promedio de varios voluntarios.
- Ejecución en CPU mediante ONNX Runtime, sin GPU.
- Conversión text-to-phoneme incluida mediante reglas sin dependencias (`g2p/`).
- Uso vía CLI (`tts.py`) o mediante API de Python (`TTS().speak(...)`), devolviendo muestras NumPy a 24 kHz.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz en aplicaciones móviles o embebidas sin conexión: el modelo cabe en 5,1 MB y corre en CPU, lo que permite integrar TTS en catalán en apps sin servidor externo.
- Lectura de avisos y notificaciones en aplicaciones de accesibilidad: una voz TTS ligera y con licencia Apache-2.0 puede leer mensajes cortos en catalán en tiempo real en dispositivos con pocos recursos.
- Generación de locuciones para prototipos y demos internas: útil para producir audio de prueba en catalán sin depender de servicios en la nube.
- Educación y aprendizaje de idiomas: el modelo puede generar frases de práctica en catalán central con dos voces distintas para ejercicios de escucha.
- Investigación en TTS de bajos recursos: el checkpoint sirve como punto de partida documentado y con licencia permisiva para experimentar con mejoras en catalán.
- Atención telefónica o IVR ligera en entornos locales: puede sintetizar mensajes predefinidos y convertirlos en audio sin hardware especializado.

## Benchmarks y rendimiento

La model card reporta tasas de error de palabras (WER) medidas transcribiendo el audio generado con Whisper large-v3-turbo sobre 100 frases del conjunto de test de Common Voice en catalán excluidas del entrenamiento:

| Modelo / condición | WER (100 frases) |
|---|---|
| Grabaciones humanas | 17,3% |
| gato-tts-ca (`female`) | 18,2% |
| gato-tts-ca (`male`) | 20,0% |
| Piper `ca_ES-upc_ona-medium` (63 MB) | 18,6% |

En el subconjunto de 41 frases que no comparten cuatro palabras consecutivas con el entrenamiento, los errores son: 11,1% para grabaciones humanas, 10,1% para la voz `female`, 10,5% para `male` y 9,2% para Piper. Estas métricas miden inteligibilidad, no naturalidad; el autor indica que ningún oyente ha valorado todavía la calidad percibida.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime, con un tamaño de repositorio de 5,1 MB.
- No se especifican requisitos de VRAM ni se reportan datos de latencia o throughput.
- Despliegue: ONNX Runtime (con `onnxruntime` y `numpy` en Python 3.13) mediante el script `tts.py` o la clase `TTS`.
- Al ser un modelo de 5,1 MB, cabe con margen en cualquier GPU consumer, aunque no se proporcionan cifras concretas de rendimiento por hardware.

## Comparativa con modelos similares

| Modelo | Tamaño | Idioma | WER (100 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-ca | 5,1 MB (repo) | Catalán (central) | 18,2% (`female`) / 20,0% (`male`) | Apache-2.0 | Hugging Face, ONNX |
| Piper `ca_ES-upc_ona-medium` | 63 MB | Catalán | 18,6% | No disponible en la información | No disponible en la información |
| KittenML/kitten-tts-2-pico | No disponible | Español (base) | No disponible | No disponible en la información | Hugging Face, base del modelo |

## Limitaciones y advertencias

- Los dígitos se omiten: es necesario escribir los números en palabras; las abreviaturas como `Sr.` o `c/` no se expanden.
- Los nombres y palabras extranjeras se pronuncian como si fueran catalanas.
- Los artículos personales se unen al nombre siguiente (`na Gina` puede sonar como una sola palabra).
- Solo se entrenó el acento central del catalán.
- Las grabaciones de entrenamiento provienen de micrófonos de voluntarios, por lo que puede arrastrar ruido de sala.
- El autor desconoce los datos de entrenamiento del modelo base (KittenML/kitten-tts-2-pico), por lo que no puede avalar esa parte.
- La métrica reportada mide inteligibilidad mediante ASR, no naturalidad percibida; no hay evaluación humana de calidad.
- El modelo se presenta como checkpoint temprano, no como producto final.
- Licencia Apache-2.0: se recomienda revisar el archivo `NOTICE` del repositorio para conocer las fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/gato-tts-ca
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Dataset: https://huggingface.co/datasets/xaviviro/common_voice_16_1_ca_up_5
