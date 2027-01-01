# CoreEpoch/tiny-voca-int8-onnx

## Resumen
CoreEpoch/tiny-voca-int8-onnx es una versión cuantizada a int8 y optimizada para CPU del modelo de síntesis de voz n4ze3m/tiny-voca (Muhammed Nazeem, Apache-2.0). Se distribuye como un único fichero ONNX de 5,39 MB (5.392.846 bytes) compatible con ONNX Runtime y OpenVINO, pensado para ejecución en CPU, incluidos dispositivos edge sin GPU. Genera audio a 24 kHz para dos voces en inglés (`F2` y `M2`), a partir de texto fonemizado con `dizione`.

El problema que resuelve es el de la síntesis de voz local y de baja latencia con requisitos mínimos de memoria: el modelo original ocupa 21,39 MB y esta versión lo reduce casi a una cuarta parte manteniendo un WER cercano al original (1,12% frente a 1,00% en 68 clips de evaluación). Es relevante para despliegues en producción de TTS offline, asistentes embebidos y aplicaciones que necesitan voces sintéticas sin conexión a servicios en la nube, con licencia Apache-2.0 para el derivado (aunque la herramienta de cuantización Kenosis es propietaria).

No es un modelo de lenguaje sino un modelo de texto a voz: su "contexto" es la secuencia de fonemas de entrada, y trabaja exclusivamente con inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (modelo base n4ze3m/tiny-voca, dos voces) |
| Parametros totales | no disponible (tamaño del fichero ONNX int8: 5.392.846 B / 5,39 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la secuencia de fonemas de entrada) |
| Tipos de cuantizacion | int8 (calibrado sobre 64 utterances en inglés, 32 frases originales por cada voz, sin reentrenamiento) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (derivado; la herramienta de cuantizacion Kenosis es propietaria) |
| Formato de pesos | ONNX (`tiny_voca_kenosis.onnx`), con `config.json` y `phonemizer/` en el repo |

## Arquitectura y entrenamiento
El modelo es un derivado cuantizado de n4ze3m/tiny-voca, un sistema de texto a voz para inglés con dos voces (`F2` y `M2`), que funciona a 24 kHz. La entrada es texto fonemizado mediante `dizione`, que produce los tensores `tokens` y `stress`, junto con controles de inferencia (`voice`, `speed`, `pitch_shift`, `pitch_range`); la salida son el audio y una secuencia de `durations`. No se han publicado en la información disponible detalles sobre arquitectura interna de red, número de capas o composición del dataset de entrenamiento original.

El proceso de producción es cuantización int8 (Kenosis) sobre el modelo ONNX original, calibrada con 64 utterances en inglés (32 frases originales por cada una de las dos voces, disjuntas del conjunto de evaluación). No hubo reentrenamiento. La cuantización busca preservar la precisión (WER 1,12% en ONNX Runtime frente a 1,00% del original) y reducir el tamaño y la latencia en CPU. El fichero ONNX resultante tiene SHA-256 `87aca4870f754b8b7093a788225ae747ec3372cbf560171f471bff1f3b2f21f1`. `config.json` y `phonemizer/` se redistribuyen sin modificar del modelo base, con sus licencias de terceros (`LICENSE.cmudict`, `LICENSE.homograph-data`).

## Capacidades
- Síntesis de voz en inglés a 24 kHz con dos voces seleccionables (`voice` 0 = F2, 1 = M2).
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Entrada fonemizada con `dizione` (tokens y marcas de acento `stress`) y salida de audio más duraciones por fonema (`durations`).
- Ejecución en CPU con ONNX Runtime o OpenVINO sin cambios en el modelo.
- Inferencia offline y en dispositivos edge por el tamaño reducido (5,39 MB).
- No soporta tool calling, generación de código, razonamiento, visión ni capacidades de agente: es exclusivamente un modelo TTS.
- No tiene capacidades multilingües: solo inglés.

## Casos de uso
- Asistentes de voz embebidos: integración en dispositivos sin GPU (Raspberry Pi, mini-PC) usando ONNX Runtime con `CPUExecutionProvider`; cabe en unos pocos MB y permite retroalimentación por voz sin conexión.
- Lectura de notificaciones en aplicaciones de escritorio o móviles: el modelo sintetiza frases cortas en decenas de milisegundos y no requiere servicios externos, por lo que funciona sin conexión.
- Audiolibros y lectura de contenidos generados: con controles de `speed`, `pitch_shift` y `pitch_range`, se pueden ajustar la cadencia y el tono según la voz seleccionada.
- Generación de avisos para automatización industrial o domótica: mensajes dinámicos por altavoz en sistemas de control que ya disponen de CPU y no permiten instalar GPU.
- Pruebas de accesibilidad y prototipado de interfaces: al ser un único `.onnx` con scripts `run_tts.py` (CLI sin `dizione`) y `eval_tts.py` (comprobación de 68 clips), se puede validar el pipeline de audio en servidores de CI con CPU estándar.
- Evaluación de modelos TTS en pipelines de datos: el repo incluye `eval_sentences.json` y un método de cálculo de WER con `faster-whisper` `base.en`, útil para medir regresiones antes de desplegar cambios.
- Aplicaciones en tiempo real de baja latencia: en un Intel Core i5-13420H, 4 hilos, procesa una frase de 5,7 s en 32,1 ms (177x tiempo real) con ONNX Runtime, lo que permite servir varias peticiones simultáneas por núcleo.

## Benchmarks y rendimiento

Precisión (WER, menor es mejor) con `faster-whisper` `base.en` sobre 68 clips de `eval_sentences.json`:

| Modelo | ONNX Runtime | OpenVINO | Tamaño |
|---|---:|---:|---:|
| Original | 1,00% (8/804) | 1,00% (8/804) | 21,39 MB |
| **Kenosis** | **1,12% (9/804)** | **1,49% (12/804)** | **5,39 MB** |
| ORT `quantize_dynamic` | 0,87% (7/804) | 0,87% (7/804) | 8,12 MB |

Velocidad (mediana en ms y múltiplos de tiempo real) para una frase de 5,7 s, 10 ejecuciones alternas en un Intel Core i5-13420H (AVX-VNNI):

| Runtime | Modelo | 1 hilo | 4 hilos |
|---|---|---:|---:|
| ONNX Runtime | Original | 109,7 ms (51,7x) | 57,8 ms (98,1x) |
| ONNX Runtime | **Kenosis** | **69,8 ms (81,4x)** | **32,1 ms (177,0x)** |
| ONNX Runtime | ORT `quantize_dynamic` | 127,6 ms (45,1x) | 82,1 ms (70,1x) |
| OpenVINO | Original | 127,6 ms (44,5x) | 56,5 ms (100,5x) |
| OpenVINO | **Kenosis** | **89,4 ms (63,6x)** | **39,4 ms (144,2x)** |
| OpenVINO | ORT `quantize_dynamic` | 160,1 ms (35,9x) | 67,2 ms (85,6x) |

Nota: el modelo base usa una señal de ruido aleatoria, por lo que los recuentos de palabras en los WER pueden variar en una palabra entre ejecuciones.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo está diseñado para CPU y no requiere GPU.
- Memoria en CPU: el fichero pesa 5,39 MB; el consumo total de RAM no está publicado, aunque el tamaño reducido indica que cabe en cualquier dispositivo actual.
- GPU recomendadas: no aplica; el uso previsto es CPU con ONNX Runtime o OpenVINO.
- Cabe en GPU consumer: no es el propósito del modelo, pero al ser ONNX podría ejecutarse en GPU si el runtime lo permite; no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`, OpenVINO (`openvino.Core().compile_model(..., "CPU")`), y los scripts `run_tts.py` y `eval_tts.py` incluidos en el repo.
- Latencia y throughput: 32,1 ms para 5,7 s de audio con 4 hilos (177x tiempo real) en Intel Core i5-13420H con ONNX Runtime; 39,4 ms (144,2x) con OpenVINO. No hay datos de throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Tamaño | Voces / idioma | WER (ONNX Runtime) | Latencia 4 hilos (frase 5,7 s) | Licencia |
|---|---:|---|---:|---:|---|
| **tiny-voca-int8-onnx (Kenosis)** | 5,39 MB | 2 voces, inglés | 1,12% | 32,1 ms (177x) | Apache-2.0 (derivado) |
| tiny-voca original | 21,39 MB | 2 voces, inglés | 1,00% | 57,8 ms (98,1x) | Apache-2.0 |
| ORT `quantize_dynamic` | 8,12 MB | 2 voces, inglés | 0,87% | 82,1 ms (70,1x) | no disponible |

Otros modelos TTS comparables no se mencionan en la información disponible.

## Limitaciones y advertencias
- Solo inglés: no soporta otros idiomas; los tags y la model card indican `language: en`.
- Sesgos conocidos: no se documentan; el modelo base está entrenado con datos no especificados y las voces son solo dos (`F2`, `M2`).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la calidad de voz puede degradarse fuera de las condiciones de calibración; no se han publicado pruebas de robustez con texto fuera de dominio.
- Variabilidad: el modelo base usa ruido aleatorio, por lo que los resultados de WER pueden variar en una palabra entre ejecuciones.
- La cuantización se calibró con 64 utterances en inglés; el comportamiento con acentos, dominios especializados o textos muy largos no está evaluado en la información disponible.
- Restricciones de licencia: el derivado, scripts, evaluación y documentación son Apache-2.0, pero Kenosis, el cuantizador de Core Epoch LLC, es propietario y la licencia no concede derechos sobre él. `phonemizer/` conserva licencias de terceros (`LICENSE.cmudict`, `LICENSE.homograph-data`), que deben respetarse al redistribuir.
- El README de la model card usa el identificador `CoreEpoch/tiny-voca-kenosis` en el ejemplo de código, mientras que el ID del repositorio es `CoreEpoch/tiny-voca-int8-onnx`: puede haber discrepancia en el nombre del snapshot.
- En producción conviene aplicar recorte de picos (`peak > 0.99`), tal como indica el ejemplo de la model card.

## Enlaces
- Hugging Face: https://huggingface.co/CoreEpoch/tiny-voca-int8-onnx
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Página de Kenosis: https://coreepoch.dev/kenosis/
- Organización CoreEpoch: https://huggingface.co/CoreEpoch
- Runtime benchmarks: https://github.com/CoreEpoch/kenosis-runtime-benchmarks
- Repositorio de `dizione`: https://github.com/n4ze3m/dizione
