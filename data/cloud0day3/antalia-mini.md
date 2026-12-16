# cloud0day3/antalia-mini

## Resumen

Antalia-2 Mini es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por Spero Voice Lab (spero.audio), publicado por el usuario cloud0day3 en Hugging Face. Se trata de un modelo pequeño de una sola voz con 7,62 millones de parámetros en total (3,69 M para el modelo acústico y 3,93 M para el vocoder), capaz de generar audio a 48 kHz y de ejecutarse muy por encima de la velocidad de tiempo real en una CPU convencional. Su función principal es convertir texto turco sin procesar en voz sintética masculina, aplicando un normalizador interno que transforma números, fechas, horas, importes, siglas, direcciones web y palabras en inglés o marcas en la pronunciación que un hablante turco haría.

El modelo resulta relevante porque demuestra que una arquitectura de flow matching puede producir TTS de calidad utilizable con un tamaño de pesos de unos 31 MB y sin necesidad de GPU, lo que lo hace apto para dispositivos de borde, navegadores (existe una demo con ONNX Runtime Web que se ejecuta íntegramente en el cliente) y pipelines de telefonía o ASR. La inferencia y los pesos se distribuyen bajo licencia Apache-2.0, aunque el código y los datos de entrenamiento no son públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico con flow matching y vocoder (dos componentes) |
| Parámetros totales | 7,62 M (3,69 M acústico + 3,93 M vocoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32 por defecto; variante fp16 (pesos a mitad de tamaño, convertidos a fp32 al cargar); ONNX Runtime Web en la demo |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; rueda Python (`antalia_mini-1.0.1-py3-none-any.whl`) y modelo ONNX para la demo web |

## Arquitectura y entrenamiento

Antalia-2 Mini se compone de un modelo acústico de 3,69 M de parámetros basado en flow matching y un vocoder de 3,93 M de parámetros que produce la señal de audio a 48 kHz. La inferencia utiliza un número configurable de pasos de flow matching (por defecto 8; con 4 pasos el rendimiento empeora ligeramente según el benchmark: WER 1,17 % frente a 0,97 % y CER 0,23 % frente a 0,19 % con 3 semillas) y classifier-free guidance con un valor por defecto de 2,0. El modelo opera en fp32, con una variante fp16 opcional.

Los datos de entrenamiento no son públicos y, según la model card, no contienen grabaciones de hablantes reales: la voz es sintética (la voz de Antalia-2). El paquete incorpora un normalizador de texto que convierte números, fechas, horas, importes, siglas, direcciones web y palabras en inglés o marcas a su forma hablada en turco. La versión 1.0.1 añade una ecualización de salida por defecto (filtro paso alto a 80 Hz, shelf de -4 dB a 200 Hz, -2,5 dB a 350 Hz, +3 dB a 3,2 kHz, +2 dB por encima de 8 kHz, de-esser por encima de 5,5 kHz, ganancia de +1,6 dB y limitador suave de pico) que puede desactivarse con `eq=False`.

## Capacidades

- Síntesis de voz en turco a partir de texto sin procesar, con normalización automática de números, fechas, horas, importes, siglas, URL y extranjerismos.
- Salida de audio a 48 kHz, con remuestreo opcional a 24 kHz, 16 kHz u 8 kHz para telefonía o pipelines de ASR.
- Generación determinista mediante semilla (`seed`): el mismo texto, semilla y ajustes producen el mismo audio.
- Control de velocidad (`speed`, por defecto 0,95) y de pasos de flow matching (`steps`, por defecto 8) y CFG (`cfg`, por defecto 2,0).
- Síntesis por lotes en GPU (`tts.say([...])`) y streaming por frases (`tts.stream(long_text)`), que sintetiza primero la primera frase y luego el resto en bloques.
- Ejecución en CPU por defecto, con soporte opcional de GPU CUDA y de Apple Silicon (MPS).
- Ejecución en navegador mediante ONNX Runtime Web, sin servidor y sin que el texto abandone la página.
- Interfaz de línea de comandos (`antalia-mini "texto" -o salida.wav`) y API Python (`Antalia().say(...)`).
- No dispone de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente telefónica: el modelo puede generar respuestas de voz en turco a 8 kHz para integrarse en centralitas o IVR, con latencia muy baja al ejecutarse en CPU y sin GPU dedicada.
- Lectura de notificaciones y avisos en aplicaciones móviles o de escritorio: al pesar unos 31 MB y funcionar en CPU, puede empaquetarse en apps de escritorio o en el navegador para leer recordatorios, citas y alertas con normalización correcta de fechas y horas.
- Accesibilidad para personas con discapacidad visual: conversión de texto turco a voz en lectores de pantalla o dispositivos de bajo consumo, con streaming por frases para textos largos.
- Generación de audiolibros o contenido narrado en turco: el modo streaming y el control de velocidad permiten sintetizar documentos extensos por bloques y ajustar el ritmo de lectura.
- Pipelines de ASR y evaluación: la salida a 16 kHz u 8 kHz y la reproducibilidad por semilla facilitan la generación de corpus sintéticos para probar o calibrar sistemas de reconocimiento de voz en turco.
- Pruebas de voz en entornos de desarrollo: la demo en navegador con ONNX Runtime Web permite validar pronunciación y prosodia sin enviar texto a un servidor, útil para prototipos con requisitos de privacidad.
- Sistemas embebidos y dispositivos de borde: al no requerir GPU y ejecutarse más rápido que tiempo real en CPU, es adecuado para kioscos, electrodomésticos o dispositivos IoT con recursos limitados.

## Benchmarks y rendimiento

La model card menciona métricas de WER y CER para la comparación entre 8 y 4 pasos de flow matching (3 semillas), pero no se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

| Configuración | WER | CER |
|---|---|---|
| 8 pasos (por defecto) | 0,97 % | 0,19 % |
| 4 pasos | 1,17 % | 0,23 % |

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, los pesos ocupan unos 31 MB en fp32 (aproximadamente la mitad en la variante fp16), por lo que la huella de memoria es mínima.
- GPU recomendadas: cualquier GPU CUDA es suficiente; también funciona en Apple Silicon con MPS. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; el modelo está diseñado para ejecutarse más rápido que tiempo real en un procesador convencional.
- Opciones de despliegue: paquete Python `antalia-mini` (PyTorch, NumPy, safetensors, soundfile, cmudict), línea de comandos, y ONNX Runtime Web para navegador.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput en la información disponible; la model card indica únicamente que se ejecuta "muy por encima de la velocidad de tiempo real en CPU".

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros modelos TTS en la información proporcionada. Como referencia del mismo autor, existe el predecesor Antalia-1 (cloud0day3/antalia-1), y Spero Voice Lab ofrece Spero-1, un TTS en inglés con 13 voces y licencia Apache-2.0, pero no se han encontrado métricas comparativas directas.

| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antalia-2 Mini | 7,62 M | Turco | No disponible | Apache-2.0 | Hugging Face, PyPI, demo web |
| Antalia-1 | No disponible | Turco | No disponible | No disponible | Hugging Face |
| Spero-1 | No disponible | Inglés | No disponible | Apache-2.0 | Hugging Face, Space |

## Limitaciones y advertencias

- El modelo solo soporta turco; no está entrenado para otros idiomas, aunque normaliza palabras en inglés o marcas dentro de texto turco.
- La voz es sintética y única (masculina); no hay soporte de clonación de voz ni de múltiples hablantes.
- Riesgo de errores de pronunciación en palabras fuera del dominio de entrenamiento o en extranjerismos poco frecuentes; el normalizador cubre números, fechas, horas, importes, siglas y URL, pero no se garantiza cobertura total.
- La variante fp16 produce audio "cercano pero no idéntico": pueden cambiar duraciones redondeadas y, según la model card, 5 de 50 frases de prueba tuvieron una longitud distinta.
- El código y los datos de entrenamiento no son públicos, lo que limita la reproducibilidad completa del entrenamiento.
- La dependencia `cmudict` no está incluida en el paquete y tiene sus propias licencias (GPL-3.0-or-later en PyPI y datos del diccionario CMU con licencia estilo BSD), lo que debe revisarse en despliegues comerciales.
- No se publican métricas de calidad subjetiva (MOS) ni comparativas con otros TTS; las métricas disponibles (WER/CER) son limitadas.
- No hay normalización de sonoridad por enunciado; la ecualización y el limitador por defecto están diseñados para la frecuencia de salida elegida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cloud0day3/antalia-mini
- Demo en navegador (Space): https://huggingface.co/spaces/cloud0day3/antalia-mini
- Paper: https://arxiv.org/abs/2611.13811
- Página de investigación: https://spero.audio/research/antalia-2-mini
- Reproducción de WER y CER: https://huggingface.co/datasets/PatientdeskAI/freya-tr-eval-rerun#reproduce
- Predecesor Antalia-1: https://huggingface.co/cloud0day3/antalia-1
- Rueda Python: https://huggingface.co/cloud0day3/antalia-mini/resolve/main/antalia_mini-1.0.1-py3-none-any.whl
- Sitio del autor: https://spero.audio
