# espetro/gato-tts-eu

## Resumen
gato-tts-eu es un modelo de síntesis de voz (text-to-speech) en euskera, desarrollado por el usuario espetro, que constituye un ajuste fino del modelo KittenML/kitten-tts-2-pico (originalmente entrenado en castellano). Con un tamaño declarado de 5,1 MB y formato ONNX, está diseñado para inferencia en CPU (on-device) y no como un producto final, sino como un checkpoint de referencia sobre el que seguir iterando. Incluye dos voces (`female` y `male`) y genera audio a 24 kHz.

El modelo no procesa texto directamente: requiere convertir el texto a fonemas mediante un módulo de reglas (g2p) incluido, que transforma el texto en números de fonema que alimentan al archivo `model.onnx`. El entrenamiento se realizó sobre el conjunto Common Voice 17.0 en euskera (acento central y navarro), y su eficacia se ha medido indirectamente con un reconocedor de voz (Whisper large-v3-turbo), obteniendo tasas de error de palabras del 38,4% (femenino) y 40,8% (masculino), frente al 35,2% de las grabaciones humanas de referencia. Su relevancia actual reside en su tamaño extremadamente reducido (5,1 MB) y su licencia permisiva (Apache-2.0), que lo hacen apto para despliegue en dispositivos limitados y como punto de partida para entrenar voces en euskera.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en Kitten TTS 2 Pico; pesos almacenados en ONNX con cuantización de parte generadora de audio en 8 bits y resto empaquetado) |
| Parametros totales | No disponible (tamaño total del modelo: 5,1 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto a voz, sin ventana de contexto) |
| Tipos de cuantizacion | Cuantización a 8 bits de la parte generadora de sonido; empaquetado reducido del resto; formato ONNX |
| Idiomas soportados | Euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de KittenML/kitten-tts-2-pico, un modelo TTS orientado a on-device. La inferencia se realiza por ONNX Runtime: el texto se convierte en fonemas mediante reglas escritas a mano (módulo `g2p/`), y esos números de fonema se introducen en `model.onnx`. El modelo contiene dos voces (`female` y `male`), cada una obtenida como promedio de varias personas voluntarias. La salida es audio a 24 kHz.

El ajuste fino se realizó durante 5.000 pasos sobre 13,8 horas de Common Voice 17.0 en euskera (10.611 clips, 20 hablantes, licencia CC0), mezclado con español sintético procedente del modelo base. La parte generadora de sonido se almacena en 8 bits y el resto se empaqueta de forma más compacta. El autor advierte de que los autores del modelo base no indican sobre qué datos fue entrenado, por lo que no se puede avalar esa parte del proceso.

## Capacidades
- Síntesis de voz en euskera (acento central y navarro) mediante texto a fonemas y modelo ONNX.
- Dos voces: `female` y `male`.
- Generación de audio a 24 kHz.
- Inferencia en CPU (on-device), sin dependencias GPU.
- Conversión texto-fonemas mediante reglas escritas a mano sin dependencias externas (`g2p/`).
- No se documentan capacidades de generación de texto, razonamiento, visión, tool calling, agentes o multilingüismo fuera del euskera.
- No dispone de modo de razonamiento ni etiquetas de tipo think.

## Casos de uso
- Asistentes de voz para dispositivos con recursos limitados (Raspberry Pi, microcontroladores): el modelo pesa 5,1 MB y corre en CPU, por lo que puede integrarse en dispositivos sin GPU para leer avisos o confirmaciones en euskera.
- Accesibilidad: lectura de textos en euskera en pantalla para personas con discapacidad visual, aprovechando el bajo consumo y la posibilidad de síntesis local sin conectividad.
- Prototipado de productos de voz en euskera: como checkpoint de referencia para evaluar la viabilidad de TTS en euskera antes de escalar a modelos mayores o entrenar voces propias.
- Generación de avisos y locuciones en aplicaciones web o móviles: el formato ONNX y el tamaño permiten empaquetarlo en el propio cliente y generar audio localmente sin subir texto a servidores.
- Contenido educativo y audiovisual: producción de locuciones en euskera para materiales didácticos que requieran voces sintéticas con licencia permisiva.
- Investigación y entrenamiento de nuevas voces: base para seguir ajustando el modelo con más datos en euskera (el autor lo describe explícitamente como un punto de partida a mejorar, no como producto final).

## Benchmarks y rendimiento
El autor proporciona una métrica de tasa de error de palabras (WER) medida sobre 100 frases de Common Voice en euskera, transcritas por Whisper large-v3-turbo:

| 100 frases en euskera | WER |
|---|---|
| Grabaciones humanas (referencia) | 35,2% |
| Este modelo, voz `female` | 38,4% |
| Este modelo, voz `male` | 40,8% |
| Piper `eu_ES-maider-medium` (63 MB, comparación) | 32,4% |

El autor advierte de que el reconocedor (Whisper large-v3-turbo) es débil en euskera y comete errores incluso en habla humana, por lo que pequeñas diferencias tienen poca significación. Esta métrica evalúa inteligibilidad, no naturalidad de la voz; no hay valoraciones de oyentes. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo TTS.

## Requisitos de hardware
- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU (on-device), con un tamaño de 5,1 MB.
- VRAM estimada: no aplicable; no requiere GPU.
- GPU recomendadas: no aplicable; el modelo no está pensado para GPU.
- Cabida en GPU de consumo: no relevante, al ser un modelo de ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (Python 3.13, `onnxruntime` y `numpy`; comando de ejemplo con `uv` y script `tts.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamaño | Idioma | WER (Common Voice, 100 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-eu (este modelo) | 5,1 MB | Euskera | 38,4% (female) / 40,8% (male) | Apache-2.0 | ONNX, Hugging Face |
| Piper `eu_ES-maider-medium` | 63 MB | Euskera | 32,4% (referencia del autor) | No disponible en la información | No disponible en la información |
| KittenML/kitten-tts-2-pico (modelo base) | No disponible | Español | No disponible | No disponible | ONNX (base no cuantizada) |

La comparación directa solo está disponible con Piper `eu_ES-maider-medium`, que obtiene mejor WER (32,4% frente a 38,4% del modelo femenino) a costa de un tamaño 12 veces mayor (63 MB). El modelo base está en español y no se dispone de métricas comparables en euskera.

## Limitaciones y advertencias
- Los dígitos se omiten: deben escribirse los números con palabras.
- Los nombres y palabras extranjeras se pronuncian como si fueran euskera.
- Solo se entrenaron acentos central y navarro.
- Las grabaciones de entrenamiento proceden de micrófonos de voluntarios, por lo que puede arrastrar algo de ruido de sala.
- El WER medido por Whisper large-v3-turbo es una medida indirecta con un reconocedor débil en euskera; la inteligibilidad real puede diferir y no hay evaluación de naturalidad por oyentes.
- El autor lo describe como un checkpoint temprano para mejorar, no como un producto final.
- No se puede avalar el entrenamiento del modelo base, cuyos datos no son públicos.
- Licencia Apache-2.0 permisiva para uso comercial, pero debe revisarse el archivo `NOTICE` para las fuentes.

## Enlaces
- Hugging Face: https://huggingface.co/espetro/gato-tts-eu
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-pico
- Dataset: https://huggingface.co/datasets/fsicoli/common_voice_17_0
