# CoreEpoch/tiny-voca-kenosis

## Resumen

tiny-voca Kenosis es una versión cuantizada a int8 del modelo de síntesis de voz tiny-voca, desarrollado por Core Epoch LLC sobre el trabajo original de Muhammed Nazeem (n4ze3m). Se trata de un modelo TTS en inglés de dos voces (`F2` y `M2`) que genera audio a 24 kHz y que ha sido optimizado para ejecutarse en CPU mediante un único fichero ONNX de 5,39 MB. El problema que resuelve es el despliegue de TTS de baja latencia en entornos sin GPU, como dispositivos edge, portátiles o servidores sin acelerador.

El modelo mantiene una precisión prácticamente idéntica al original (WER de 1,12% frente a 1,00% en ONNX Runtime) reduciendo el tamaño del fichero un 75% respecto a los 21,39 MB del modelo base, y además mejora la velocidad de inferencia en CPU de forma notable: 69,8 ms frente a 109,7 ms con un hilo en ONNX Runtime para una frase de 5,7 segundos.

La relevancia actual radica en que demuestra que la cuantización agresiva (int8) con calibración sobre 64 enunciados puede superar en velocidad al modelo original sin sacrificar calidad perceptible, algo poco habitual en modelos TTS cuantizados, que suelen degradar la prosodia o la inteligibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS (detalles no disponibles; modelo base tiny-voca) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fonemizada, no tokens de texto libre) |
| Tipos de cuantizacion | int8 (calibrada, sin reentrenamiento) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (modelo derivado); el cuantizador Kenosis es propietario |
| Formato de pesos | ONNX (fichero único `tiny_voca_kenosis.onnx`, 5.392.846 bytes) |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada del TTS tiny-voca de n4ze3m, que genera audio a 24 kHz a partir de fonemas con marcas de estrés. La entrada no es texto directo sino una secuencia de fonemas (`tokens`, `stress`) producida por el fonemizador `dizione`, junto con parámetros de control de voz (`voice`: 0 = F2, 1 = M2), velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).

La cuantización se realizó con el cuantizador propietario Kenosis de Core Epoch LLC, calibrado sobre 64 enunciados en inglés (32 frases originales en ambas voces, disjuntas del conjunto de evaluación) y sin reentrenamiento. El resultado es un único fichero ONNX compatible tanto con ONNX Runtime como con OpenVINO, con entradas y salidas idénticas al modelo original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición de su dataset.

## Capacidades

- Síntesis de voz en inglés a 24 kHz a partir de texto fonemizado.
- Dos voces predefinidas: `F2` (femenina) y `M2` (masculina).
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono mediante `pitch_shift` y `pitch_range`.
- Salida de audio como array `[1, samples]` y duraciones por fonema `[1, N]`.
- Ejecución en CPU con ONNX Runtime y OpenVINO.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un LLM).
- No soporta otros idiomas distintos del inglés.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones en aplicaciones de escritorio: el modelo cabe en 5,39 MB y se ejecuta en CPU con latencia de decenas de milisegundos, por lo que puede sintetizar avisos del sistema sin bloquear la interfaz ni requerir GPU.
- Asistentes de voz offline en dispositivos edge: al funcionar con ONNX Runtime en CPU y no necesitar red, es adecuado para altavoces inteligentes, wearables o sistemas embebidos con recursos limitados.
- Accesibilidad en aplicaciones web o de escritorio: permite leer en voz alta contenido textual para usuarios con discapacidad visual sin depender de servicios TTS en la nube, con dos voces seleccionables.
- Generación de audiolibros o podcasts de bajo coste: la velocidad de 177x tiempo real con 4 hilos en ONNX Runtime permite procesar lotes de texto largos en servidores sin GPU.
- Pruebas automatizadas de pipelines de audio: el script `eval_tts.py` y el conjunto de 68 clips facilitan la validación de regresiones en sistemas que integren TTS.
- Prototipado rápido de interfaces conversacionales: la API simple (fonemas, voz, velocidad, tono) permite integrar TTS en demos y MVPs sin infraestructura dedicada.
- Sistemas de navegación o domótica con avisos hablados: la baja latencia (32,1 ms para 5,7 s de audio con 4 hilos) permite respuestas casi instantáneas en entornos de tiempo real.

## Benchmarks y rendimiento

Precisión (WER, menor es mejor, medido con `faster-whisper base.en` sobre 68 clips):

| Modelo | ONNX Runtime | OpenVINO | Tamano |
|---|---:|---:|---:|
| Original | 1,00% (8/804) | 1,00% (8/804) | 21,39 MB |
| ORT `quantize_dynamic` | 0,87% (7/804) | 0,87% (7/804) | 8,12 MB |
| Kenosis | 1,12% (9/804) | 1,49% (12/804) | 5,39 MB |

Velocidad (mediana para una frase de 5,7 s, 10 ejecuciones, CPU con AVX-VNNI; entre paréntesis, múltiplo de tiempo real):

| Runtime | Hilos | Original | Kenosis | ORT `quantize_dynamic` |
|---|---:|---:|---:|---:|
| ONNX Runtime | 1 | 109,7 ms (51,7x) | 69,8 ms (81,4x) | 127,6 ms (45,1x) |
| ONNX Runtime | 4 | 57,8 ms (98,1x) | 32,1 ms (177,0x) | 82,1 ms (70,1x) |
| OpenVINO | 1 | 127,6 ms (44,5x) | 89,4 ms (63,6x) | 160,1 ms (35,9x) |
| OpenVINO | 4 | 56,5 ms (100,5x) | 39,4 ms (144,2x) | 67,2 ms (85,6x) |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU.
- RAM estimada: mínima, dado el tamaño de 5,39 MB del fichero ONNX más el fonemizador y el runtime.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier CPU moderna, incluidos portátiles y dispositivos edge.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`) y OpenVINO (`compile_model(..., "CPU")`).
- Latencia: 69,8 ms con 1 hilo y 32,1 ms con 4 hilos en ONNX Runtime para 5,7 s de audio; 89,4 ms y 39,4 ms respectivamente en OpenVINO.
- Throughput: hasta 177x tiempo real con 4 hilos en ONNX Runtime.
- Nota: los benchmarks se midieron en una CPU con AVX-VNNI; el rendimiento puede variar en otras microarquitecturas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (ORT) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-voca Kenosis | no disponible | no disponible | 1,12% | 5,39 MB | Apache-2.0 (derivado); cuantizador propietario | Hugging Face |
| tiny-voca original | no disponible | no disponible | 1,00% | 21,39 MB | Apache-2.0 | Hugging Face |
| tiny-voca ORT `quantize_dynamic` | no disponible | no disponible | 0,87% | 8,12 MB | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Solo dispone de dos voces (`F2` y `M2`); no se documenta clonación de voz ni voces adicionales.
- El WER es ligeramente superior al original (1,12% frente a 1,00% en ONNX Runtime; 1,49% frente a 1,00% en OpenVINO), por lo que hay una pequeña pérdida de precisión.
- La cuantización se calibró sobre solo 64 enunciados, lo que puede no representar toda la variabilidad del habla; el rendimiento en dominios no cubiertos puede degradarse.
- El modelo base usa una señal de ruido aleatoria, por lo que los conteos de WER pueden variar en una palabra entre ejecuciones.
- La licencia Apache-2.0 cubre el modelo derivado, los scripts y la documentación, pero no otorga derechos sobre Kenosis, el cuantizador propietario de Core Epoch LLC.
- El fonemizador `phonemizer/` se redistribuye sin modificar y conserva sus propias licencias de terceros (`LICENSE.cmudict`, `LICENSE-homograph-data`), que deben respetarse.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en inglés puede presentar sesgos de pronunciación en nombres propios o términos extranjeros.
- No es un LLM: no soporta razonamiento, tool calling ni generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/tiny-voca-kenosis
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Página de Kenosis y benchmarks: https://coreepoch.dev/kenosis/
- Repositorio del fonemizador dizione: https://github.com/n4ze3m/dizione
- Contacto: contact@coreepoch.dev
