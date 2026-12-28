# espetro/gato-tts-pl

## Resumen

gato-tts-pl es un modelo de síntesis de voz (text-to-speech) para polaco desarrollado por el usuario espetro, publicado en Hugging Face bajo el identificador `espetro/gato-tts-pl`. Se trata de un ajuste fino (fine-tuning) del modelo ruso Kitten TTS 2 Pico de KittenML, orientado a la inferencia en dispositivo (on-device) y en CPU, con un peso almacenado de 5,1 MB en formato ONNX. El modelo genera audio a 24 kHz y ofrece dos voces predefinidas, `female` y `male`.

El autor lo describe explícitamente como un punto de referencia inicial para mejorar, no como un producto terminado. El proceso de entrenamiento partió del modelo ruso (en lugar del español) porque, tras 1.000 pasos idénticos, la inicialización desde el modelo español producía entre dos y tres veces más errores de palabra. El modelo fue entrenado durante 3.500 pasos sobre 22,3 horas de audio en polaco, combinando Common Voice 17.0, The MC Speech Dataset y voz sintética.

Su relevancia radica en que demuestra que es posible obtener TTS en polaco de muy bajo peso (5,1 MB) ejecutable en CPU, con una tasa de error de palabra (WER) del 4,0 % en voz masculina y del 5,0 % en femenina según evaluación automática con Whisper large-v3-turbo, acercándose a voces muchísimo más pesadas como Piper `pl_PL-gosia-medium` (63 MB, 2,9 % WER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla la arquitectura interna del modelo base Kitten TTS 2 Pico) |
| Parametros totales | no disponible (peso almacenado de 5,1 MB en 8 bits) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | almacenamiento en 8 bits con empaquetado adicional del resto de componentes |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Kitten TTS 2 Pico más allá de que es un modelo de text-to-speech. El modelo `gato-tts-pl` se entrenó mediante ajuste fino durante 3.500 pasos sobre un total de 22,3 horas de audio en polaco, compuesto por Common Voice 17.0 (21 hablantes, licencia CC0), The MC Speech Dataset (un hablante, CC0) y voz sintética generada con el modelo español Kitten TTS 2 Pico. La mayoría del audio de entrenamiento corresponde a voces masculinas.

El texto se convierte en fonemas mediante reglas escritas a mano incluidas en el directorio `g2p/`, sin dependencias externas. El modelo `model.onnx` no recibe texto directamente, sino números de fonema. Durante el entrenamiento, la parte generadora de sonido se degradó, por lo que el autor la promedió de nuevo con el modelo original en una proporción de 70 % Kitten y 30 % del modelo ajustado. La elección de las voces `female` y `male` proviene del promedio de dos voces rusas del modelo base, mientras que el ritmo y la melodía resultan del promedio de los hablantes polacos utilizados.

## Capacidades

- Síntesis de voz en polaco a 24 kHz a partir de texto, con conversión previa de texto a fonemas mediante reglas manuales.
- Dos voces diferenciadas: `female` y `male`.
- Ejecución en CPU y en dispositivo gracias al formato ONNX y al reducido tamaño del modelo (5,1 MB).
- Interfaz de uso en Python (`TTS().speak(texto, voice="male")`) que devuelve muestras numpy a 24 kHz.
- Interfaz de línea de comandos mediante `tts.py`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; el modelo solo soporta polaco.

## Casos de uso

- Asistentes de voz en dispositivo para aplicaciones polacas: el modelo puede ejecutarse en CPU con un peso de 5,1 MB, lo que permite integrar síntesis de voz en aplicaciones de escritorio o móviles sin GPU ni conexión a la nube.
- Lectura de avisos y notificaciones en sistemas embebidos: dado su reducido tamaño y que no requiere aceleración por hardware, es adecuado para dispositivos con recursos limitados que necesiten locuciones en polaco.
- Pruebas de concepto y prototipado de sistemas TTS en polaco: el autor lo presenta como punto de partida para iterar, por lo que sirve para validar pipelines de texto a fonema y de síntesis antes de adoptar una solución más pesada.
- Evaluación comparativa de modelos TTS ligeros: su WER medido frente a Piper permite usar el modelo como referencia en experimentos de compresión o ajuste fino de TTS multilingüe.
- Generación de audio para contenido educativo o accesibilidad en polaco: frases como saludos o avisos breves pueden sintetizarse en local para lectores de pantalla o materiales didácticos.
- Integración en pipelines de generación de audio por lotes en entornos con CPU exclusivamente: el script CLI permite procesar texto y exportar archivos WAV sin infraestructura adicional.
- Base para futuros ajustes finos en otras lenguas eslavas: el autor documenta que la inicialización desde el modelo ruso superó a la inicialización desde el español, lo que puede servir de guía para experimentos similares.

## Benchmarks y rendimiento

El autor publica una evaluación de tasa de error de palabra (WER) sobre 100 frases en polaco de Common Voice, leídas por hablantes cuyas grabaciones quedaron fuera del entrenamiento y transcritas con Whisper large-v3-turbo.

| 100 frases en polaco | WER |
|---|---|
| Grabaciones humanas | 7,0 % |
| Este modelo, voz `female` | 5,0 % |
| Este modelo, voz `male` | 4,0 % |
| Piper `pl_PL-gosia-medium` (63 MB), como comparación | 2,9 % |

El autor advierte de que esta métrica mide si las palabras son inteligibles, no si la voz suena natural, y que ningún oyente ha valorado aún la calidad subjetiva. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se requiere GPU, el modelo funciona en CPU según la model card.
- Cabe en consumer GPU: sí, pero no es necesario; el peso de 5,1 MB permite ejecutarlo en cualquier equipo con CPU.
- Opciones de despliegue: ONNX Runtime con Python 3.13 y numpy; el repositorio incluye el script `tts.py` para uso por línea de comandos y como módulo de Python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | WER (100 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-pl | 5,1 MB | polaco | 5,0 % (female) / 4,0 % (male) | Apache-2.0 | Hugging Face (espetro/gato-tts-pl) |
| Piper `pl_PL-gosia-medium` | 63 MB | polaco | 2,9 % | no disponible | no disponible en la informacion proporcionada |
| Kitten TTS 2 Pico (base) | no disponible | ruso | no disponible | no disponible | Hugging Face (KittenML/kitten-tts-2-pico) |

## Limitaciones y advertencias

- Los dígitos se omiten en la síntesis; es necesario escribir los números con letras.
- Los nombres y palabras extranjeras se pronuncian como si fueran polacas.
- La voz masculina suena más áspera y robótica que la femenina, aunque la inteligibilidad de las palabras es equivalente.
- La mayor parte del audio de entrenamiento corresponde a voces masculinas, lo que puede introducir sesgo de género en el modelo.
- Las grabaciones de entrenamiento provienen de micrófonos domésticos de voluntarios, por lo que puede arrastrar ruido de sala.
- La calidad subjetiva (naturalidad) no ha sido evaluada por oyentes humanos.
- El autor no conoce los datos de entrenamiento del modelo base Kitten TTS 2 Pico y no puede avalar esa parte.
- El modelo solo soporta polaco.
- El autor lo describe como un punto de referencia inicial, no como un producto terminado.
- Licencia Apache-2.0; el repositorio incluye un archivo `NOTICE` con las fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/gato-tts-pl
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Dataset Common Voice 17.0: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- Dataset The MC Speech Dataset: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Muestras de audio:
  - https://huggingface.co/espetro/gato-tts-pl/resolve/main/samples/female-1.wav
  - https://huggingface.co/espetro/gato-tts-pl/resolve/main/samples/male-1.wav
  - https://huggingface.co/espetro/gato-tts-pl/resolve/main/samples/female-2.wav
  - https://huggingface.co/espetro/gato-tts-pl/resolve/main/samples/male-2.wav
  - https://huggingface.co/espetro/gato-tts-pl/resolve/main/samples/female-3.wav
  - https://huggingface.co/espetro/gato-tts-pl/resolve/main/samples/male-3.wav
