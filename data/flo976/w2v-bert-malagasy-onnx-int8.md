# Flo976/w2v-bert-malagasy-onnx-int8

## Resumen

`Flo976/w2v-bert-malagasy-onnx-int8` es una versión cuantizada a int8 y exportada a ONNX del modelo de reconocimiento automático del habla (ASR) para malgache `Flo976/w2v-bert-malagasy`, desarrollado por el usuario Flo976 dentro del proyecto abierto "Feo, open voice AI for Malagasy". El modelo está pensado para inferencia en CPU sin dependencia de PyTorch, lo que reduce el tamaño en disco de 2,4 GB a 612 MB y el pico de memoria RAM de 3,2 GB a 1,6 GB, manteniendo una precisión prácticamente idéntica al original cuando se combina con un modelo de lenguaje KenLM.

La relevancia de esta ficha radica en que el malgache es un idioma con recursos muy limitados en herramientas de voz; esta versión int8 hace viable el despliegue en hardware modesto, incluidos portátiles y contenedores sin GPU. Los pesos corresponden a la versión 4 del modelo (diciembre de 2026), con mejoras en diez variedades regionales y en lectura. El modelo base emplea la arquitectura w2v-BERT 2.0 con cabeza CTC, y esta variante conserva el mismo grafo computacional que las versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (w2v-BERT) con cabeza CTC |
| Parametros totales | no disponible (el repo ocupa 612 MB en int8; el original fp32 ocupa 2,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas de audio de 2-8 s evaluadas; clips de más de 8 s no medidos en int8) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | malgache (mg) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es w2v-BERT 2.0, un modelo de representación del habla auto-supervisado que combina capas convolucionales con bloques transformer y una cabeza de clasificación CTC para transcripción directa. Esta variante ha sido cuantizada a int8 y exportada a ONNX mediante `onnxruntime`, manteniendo el grafo y el tamaño de las versiones anteriores. El procesador de audio asociado es `Wav2Vec2BertProcessor` de la librería `transformers`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. El proyecto incluye un modelo de lenguaje de 4 gramos (`Flo976/malagasy-kenlm-4gram-v3`) que se emplea como decodificador externo para mejorar la precisión del CTC con `pyctcdecode`. Además, la versión 4 del modelo incorpora mejoras específicas en diez variedades regionales del malgache y en tareas de lectura, según indica la model card.

## Capacidades

- Reconocimiento automático del habla en malgache con salida de texto transcripción directa mediante CTC.
- Decodificación greedy o con modelo de lenguaje KenLM externo, que reduce el WER de 12,36 % a 10,07 % en frases cortas.
- Funcionamiento en CPU (onnxruntime) sin necesidad de GPU ni PyTorch, con tiempos de latencia reducidos hasta 2,7 veces respecto al modelo fp32 original en CPUs con instrucciones VNNI.
- Manejo de clips cortos (2-8 s) validado en 1.497 frases; no se ha medido el rendimiento en clips de más de 8 s en esta versión int8.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión/audio adicional). Es un modelo de ASR puro.
- Capacidad multilingüe limitada exclusivamente al malgache.

## Casos de uso

- Transcripción de voz en dispositivos sin GPU: el modelo corre en CPU con 1,6 GB de RAM, lo que permite integrarlo en aplicaciones de escritorio o móviles que transcriban grabaciones en malgache sin conexión a servidores.
- Atención al ciudadano en canales de voz: dado que el modelo funciona en contenedores CPU (por ejemplo, el tier cpu-basic de Hugging Face Spaces), se puede desplegar como servicio de transcripción para grabaciones de atención telefónica en malgache.
- Subtitulado automático de contenido audiovisual en malgache: clips cortos de 2-8 s se transcriben con un WER del 10 % cuando se usa el modelo KenLM, adecuado para generar subtítulos en vídeos educativos o informativos.
- Procesamiento de llamadas en archivos históricos: el modelo permite transcribir grabaciones de entrevistas o archivos orales en malgache con consumo reducido de memoria (1,6 GB máximo), facilitando su ejecución en servidores de bajo coste.
- Integración en pipelines de análisis de datos: al estar exportado a ONNX, se puede incrustar en entornos sin dependencia de PyTorch (por ejemplo, aplicaciones .NET o Java con ONNX Runtime) para flujos de transcripción dentro de procesos de negocio.
- Transcripción de notas de voz para usuarios con discapacidad auditiva: al correr localmente en CPU, se puede usar en herramientas de mensajería o asistentes personales sin enviar audio a la nube.
- Investigación lingüística sobre el malgache: el modelo proporciona una línea base de ASR cuantizada y de bajo coste para registrar y estudiar variedades regionales, con métricas publicadas por el autor (por ejemplo, 48,52 % WER en habla regional con KenLM).

## Benchmarks y rendimiento

La model card proporciona resultados de WER sobre 1.497 frases cortas (2-8 s) y 200 clips de habla regional. La comparación es entre el modelo fp32 original y esta versión int8 ONNX, ambos evaluados con el mismo conjunto de datos y normalización.

| Modelo | Frases cortas, greedy | Frases cortas, KenLM | Regional, greedy | Regional, KenLM |
|---|---|---|---|---|
| fp32 (original) | 12,15 % | 10,08 % | 50,65 % | 48,47 % |
| int8 ONNX (este) | 12,36 % | 10,07 % | 51,15 % | 48,52 % |
| Diferencia | +0,21 [−0,03, +0,51] | −0,01 [−0,23, +0,21] | +0,50 [+0,15, +0,89] | +0,05 [−0,46, +0,41] |

No se han publicado resultados de benchmarks en la información disponible para tareas estándar como MMLU, HumanEval o GSM8K (no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (modelo CPU-only; 1,6 GB de pico de RAM en CPU con dos hilos).
- GPU recomendadas: no aplica; el modelo está pensado para CPU. No se proporcionan datos para ejecución en GPU.
- Si cabe en consumer GPU: no aplica (no está orientado a GPU; el modelo ocupa 612 MB en disco).
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con `Wav2Vec2BertProcessor` de `transformers` para el preprocesado. Opcionalmente `pyctcdecode` 0.5.0 con KenLM para decodificación con modelo de lenguaje.
- Latencia y throughput estimados: en un Intel Core Ultra 7 265K con 2 hilos, latencia mediana de 625 ms (2,7 veces más rápido que fp32, 1.695 ms); con 4 hilos, 487 ms (2,3 veces más rápido). En una máquina de 2 vCPU de Hugging Face Space (cpu-basic), esta versión tardó 3,0 s para una frase de 5 s, frente a 1,85 s del fp32 (más lenta). El rendimiento depende del procesador, especialmente de las instrucciones VNNI.

## Comparativa con modelos similares

| Característica | Este modelo (int8 ONNX v4) | `Flo976/w2v-bert-malagasy` (fp32) | Otros modelos ASR malgache (no disponibles) |
|---|---|---|---|
| Arquitectura | w2v-BERT 2.0 + CTC | w2v-BERT 2.0 + CTC | no disponible |
| Tamaño | 612 MB en disco | 2,4 GB en disco | no disponible |
| Contexto / duración | 2-8 s evaluados (no medido >8 s) | 2-8 s evaluados (modelo original) | no disponible |
| WER (frases cortas, KenLM) | 10,07 % | 10,08 % | no disponible |
| Licencia | CC-BY-4.0 | CC-BY-4.0 | no disponible |
| Dispositivo | CPU (ONNX) | CPU (PyTorch) | no disponible |

No se dispone de información sobre otros modelos ASR específicos para malgache en la información proporcionada; la comparativa se limita al modelo original fp32 y a las alternativas del ecosistema del proyecto (por ejemplo, el modelo de TTS o el KenLM, que no son comparables en tarea).

## Limitaciones y advertencias

- El modelo solo está entrenado para malgache; no soporta otros idiomas ni entrada multilingüe.
- El WER en habla regional es alto (48,52 % con KenLM), muy superior al de frases cortas en malgache estándar; no se recomienda para transcripción de variedades regionales sin una revisión humana posterior.
- El rendimiento de la cuantización int8 depende del hardware: en CPUs sin instrucciones VNNI (por ejemplo, máquinas virtuales básicas de Space), puede ser más lento que la versión fp32. Hay que medir en el hardware objetivo antes de migrar.
- La decodificación con `pyctcdecode` 0.5.0 tenía un bug (issue 120) que descartaba la última frase de una grabación; el script `infer_int8.py` incluye una corrección, pero otros entornos deben aplicar el parche manualmente.
- No se han medido clips de más de 8 s con esta versión int8; los resultados en audio largo no están garantizados y podrían requerir segmentación.
- No cuenta con puntuación automática de salida; el proyecto tiene un modelo separado de puntuación (`Flo976/malagasy-punctuation`) que no está incluido en este repositorio.
- La licencia CC-BY-4.0 exige atribución al autor; es permisiva para uso comercial, pero hay que cumplir los términos de atribución.
- Riesgo de alucinación: como modelo CTC, puede generar transcripciones incorrectas en audio ruidoso o con acentos no vistos, pero no produce texto inventado fuera de la señal de audio de la misma forma que los modelos generativos.

## Enlaces

- [Hugging Face: Flo976/w2v-bert-malagasy-onnx-int8](https://huggingface.co/Flo976/w2v-bert-malagasy-onnx-int8)
- [Modelo original fp32: Flo976/w2v-bert-malagasy](https://huggingface.co/Flo976/w2v-bert-malagasy)
- [Espacio de demostración de ASR malgache](https://huggingface.co/spaces/Flo976/malagasy-asr-demo)
- [Espacio de traducción Feo](https://huggingface.co/spaces/Flo976/feo)
- [Modelo de lenguaje KenLM 4-gram v3](https://huggingface.co/Flo976/malagasy-kenlm-4gram-v3)
- [Modelo de puntuación](https://huggingface.co/Flo976/malagasy-punctuation)
- [Modelo de texto a voz (TTS) malgache](https://huggingface.co/Flo976/malagasy-tts)
- [Issue 120 de pyctcdecode (corrección del decodificador)](https://github.com/kensho-technologies/pyctcdecode/issues/120)
