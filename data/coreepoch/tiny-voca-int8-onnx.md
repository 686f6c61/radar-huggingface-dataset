# CoreEpoch/tiny-voca-int8-onnx

## Resumen

tiny-voca-int8-onnx es una versión cuantizada a int8 y exportada a ONNX del modelo de síntesis de voz tiny-voca, desarrollado originalmente por Muhammed Nazeem (n4ze3m). Se trata de un modelo TTS (text-to-speech) en inglés que genera audio a 24 kHz con dos voces predefinidas (F2 y M2). La versión aquí descrita la publica CoreEpoch bajo el nombre interno "Kenosis", aplicando una cuantización propia que reduce el archivo `.onnx` de 21,39 MB a 5,39 MB sin reentrenamiento.

El modelo resuelve el problema de ejecutar síntesis de voz neuronal en CPU de forma eficiente, sin necesidad de GPU ni de infraestructura en la nube. Es relevante para escenarios de borde (edge computing), aplicaciones de escritorio, asistentes offline y sistemas embebidos donde el tamaño del binario y la latencia importan. El archivo único ONNX es compatible tanto con ONNX Runtime como con OpenVINO, con las mismas entradas y salidas.

La arquitectura subyacente es la del modelo original tiny-voca, un modelo TTS compacto basado en fonemas con control de velocidad, tono y rango tonal. No se dispone de información detallada sobre el número de parámetros ni la longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en fonemas (detalles no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (cuantización propietaria "Kenosis"); también existe variante `quantize_dynamic` de ORT |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (modelo derivado); el cuantizador Kenosis es propietario |
| Formato de pesos | ONNX (`.onnx`), 5.392.846 bytes |
| Frecuencia de muestreo | 24 kHz |
| Voces | F2 (índice 0), M2 (índice 1) |
| Entradas | `tokens`, `stress`, `voice`, `speed`, `pitch_shift`, `pitch_range` |
| Salidas | `audio [1, samples]`, `durations [1, N]` |
| SHA-256 | `87aca4870f754b8b7093a788225ae747ec3372cbf560171f471bff1f3b2f21f1` |

## Arquitectura y entrenamiento

El modelo base tiny-voca es un sistema TTS que convierte texto en fonemas mediante la librería `dizione` y genera audio a 24 kHz condicionado por voz, velocidad, desplazamiento de tono y rango tonal. La versión Kenosis no reentrena el modelo: aplica una cuantización int8 calibrada sobre 64 enunciados en inglés (32 frases originales en ambas voces, disjuntas del conjunto de evaluación). El resultado es un único archivo `.onnx` que se ejecuta en CPU tanto en ONNX Runtime como en OpenVINO con interfaces idénticas.

No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original usa una señal de ruido aleatoria, lo que introduce variabilidad de una palabra en los recuentos de WER entre ejecuciones.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con dos voces (F2 y M2).
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono mediante `pitch_shift` y `pitch_range`.
- Fonemización de texto de entrada mediante la librería `dizione`.
- Ejecución en CPU sin GPU, con soporte para ONNX Runtime y OpenVINO.
- Inferencia offline, sin dependencia de servicios en la nube.
- Salida de duraciones por fonema (`durations`) además del audio.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistentes de voz offline en escritorio: el modelo puede generar respuestas habladas en tiempo real en CPU (hasta 177x tiempo real con 4 hilos en ONNX Runtime), adecuado para aplicaciones de accesibilidad o lectores de pantalla sin conexión.
- Sistemas embebidos y dispositivos de borde: con 5,39 MB y ejecución en CPU, cabe en dispositivos con recursos limitados como Raspberry Pi o routers, permitiendo anuncios y notificaciones por voz.
- Generación de audiolibros y contenido narrado: las dos voces y el control de velocidad y tono permiten producir narraciones con ajustes de estilo sin infraestructura GPU.
- Pruebas automatizadas de interfaces de voz: la salida determinista de duraciones y la latencia baja facilitan la generación de fixtures de audio en pipelines de CI.
- Prototipado rápido de aplicaciones TTS: un único archivo ONNX con dependencias mínimas (onnxruntime, numpy, soundfile, dizione) permite integrar síntesis de voz en pocas líneas de código.
- Localización de contenido en inglés para demos y vídeos: generación de pistas de voz para maquetas y presentaciones sin coste de API.
- Sistemas de alertas y notificaciones en kioscos o terminales: latencia de decenas de milisegundos por frase permite respuestas habladas inmediatas.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, menor es mejor) medida con `faster-whisper` `base.en` sobre 68 clips de `eval_sentences.json`:

| Modelo | ONNX Runtime | OpenVINO | Tamaño |
|---|---:|---:|---:|
| Original | 1,00% (8/804) | 1,00% (8/804) | 21,39 MB |
| ORT `quantize_dynamic` | 0,87% (7/804) | 0,87% (7/804) | 8,12 MB |
| Kenosis (este modelo) | 1,12% (9/804) | 1,49% (12/804) | 5,39 MB |

Tiempo mediano para una frase de 5,7 segundos sobre 10 ejecuciones en CPU con AVX-VNNI (en paréntesis, múltiplos de tiempo real; mayor es más rápido):

| Runtime | Hilos | Original | Kenosis | ORT `quantize_dynamic` |
|---|---:|---:|---:|---:|
| ONNX Runtime | 1 | 109,7 ms (51,7x) | 69,8 ms (81,4x) | 127,6 ms (45,1x) |
| ONNX Runtime | 4 | 57,8 ms (98,1x) | 32,1 ms (177,0x) | 82,1 ms (70,1x) |
| OpenVINO | 1 | 127,6 ms (44,5x) | 89,4 ms (63,6x) | 160,1 ms (35,9x) |
| OpenVINO | 4 | 56,5 ms (100,5x) | 39,4 ms (144,2x) | 67,2 ms (85,6x) |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecución en CPU.
- RAM: no especificada, pero el archivo de 5,39 MB y las dependencias (onnxruntime, numpy) sugieren un consumo mínimo, inferior a 1 GB en la práctica.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier CPU consumer con AVX-VNNI para el rendimiento reportado; sin AVX-VNNI la latencia será mayor aunque funcional.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), OpenVINO (`openvino.Core().compile_model(..., "CPU")`), scripts `run_tts.py` y `eval_tts.py` incluidos en el repo.
- Latencia: 32,1 ms para una frase de 5,7 s con 4 hilos en ONNX Runtime (177x tiempo real); 69,8 ms con 1 hilo (81,4x).
- Throughput: no se reporta throughput agregado; los datos son por frase individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (ORT) | Tamaño | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| tiny-voca-int8-onnx (Kenosis) | no disponible | no disponible | 1,12% | 5,39 MB | Apache-2.0 (derivado) | Hugging Face |
| tiny-voca original | no disponible | no disponible | 1,00% | 21,39 MB | Apache-2.0 | Hugging Face |
| tiny-voca ORT `quantize_dynamic` | no disponible | no disponible | 0,87% | 8,12 MB | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Solo dos voces predefinidas (F2 y M2); no permite clonación ni voces personalizadas.
- El WER es ligeramente superior al original (1,12% frente a 1,00% en ORT; 1,49% frente a 1,00% en OpenVINO), aunque la diferencia es de una o pocas palabras sobre 804.
- El modelo original usa ruido aleatorio, por lo que los recuentos de WER pueden variar en una palabra entre ejecuciones.
- La licencia Apache-2.0 cubre el modelo derivado, scripts y documentación de Core Epoch, pero no concede derechos sobre el cuantizador Kenosis, que es propietario.
- `config.json` y `phonemizer/` se redistribuyen sin modificar desde el modelo base y conservan licencias de terceros (`LICENSE.cmudict`, `LICENSE-homograph-data`).
- No se documentan sesgos específicos, pero al ser un modelo entrenado en inglés puede presentar sesgos de pronunciación en nombres propios o términos técnicos.
- Riesgo de alucinación acústica: como todo TTS, puede generar pronunciaciones incorrectas en texto ambiguo u homógrafos.
- Para uso comercial es necesario revisar los términos del cuantizador propietario de Core Epoch, ya que Apache-2.0 no cubre esa tecnología.
- No soporta tool calling, agentes ni razonamiento; es exclusivamente un modelo de síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/tiny-voca-int8-onnx
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Página de Kenosis: https://coreepoch.dev/kenosis/
- Repositorio de dizione: https://github.com/n4ze3m/dizione
- Contacto: contact@coreepoch.dev
