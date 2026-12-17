# gbetche/fon-fastconformer-ctc-onnx-v2

## Resumen

El modelo `fon-fastconformer-ctc-onnx-v2` es un sistema de reconocimiento automático del habla (ASR) para el idioma fɔngbè (fon), hablado en Benín. Lo desarrolla Gbétché Tech mediante fine-tuning del modelo inglés `nvidia/stt_en_fastconformer_ctc_large` sobre el corpus *J'aime Ma Langue* (aproximadamente 106 horas de audio etiquetado). Se distribuye como un único fichero ONNX cuantizado a INT8 de 131,3 MB, pensado para inferencia en CPU con `sherpa-onnx`.

La relevancia de este modelo radica en que cubre un idioma de bajos recursos con muy pocos sistemas ASR disponibles, y lo hace con un formato de despliegue ligero (ONNX INT8) que permite ejecutarlo en hardware modesto sin GPU. La versión v2 mejora a la v1 en WER (de 22,14 % a 21,31 %) y CER (de 10,77 % a 9,87 %) manteniendo el mismo tamaño de artefacto.

El modelo emplea una arquitectura FastConformer CTC (`EncDecCTCModelBPE`) con un vocabulario BPE de 256 tokens más el token de blanco, que incluye los tonos del fɔngbè. Espera audio mono a 16 kHz y no dispone de decodificador de lenguaje externo en la configuración documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer CTC (`EncDecCTCModelBPE`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR offline; procesa el audio completo por segmento) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | fon (fɔngbè) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) |
| Vocabulario | BPE de 256 tokens + token de blanco, con tonos |
| Frecuencia de audio | 16 kHz, mono |
| Tamano del artefacto | 131,3 MB |
| Framework de entrenamiento | NVIDIA NeMo |
| Motor de inferencia | sherpa-onnx |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer CTC de NVIDIA (`EncDecCTCModelBPE`), un codificador convolucional-aumentado con atención que produce predicciones CTC directamente, sin decodificador autorregresivo. Se parte del checkpoint inglés `nvidia/stt_en_fastconformer_ctc_large` y se realiza fine-tuning sobre el corpus `JaimeMaLangue/JML-Hackathon-fon-asr-data` (partición `Train_reliable`, aproximadamente 106 horas) durante hasta 25 épocas con planificación de tasa de aprendizaje `CosineAnnealing`.

El mejor checkpoint se obtuvo en la época 23, con un `val_wer` en FP32 del 19,35 % (frente al 19,47 % de la v1 en la época 17). El vocabulario BPE específico del fɔngbè incluye los tonos del idioma, lo que es crítico para la transcripción correcta. Tras el entrenamiento, el modelo se exporta a ONNX y se cuantiza a INT8, incrustando las metadatos necesarias para `sherpa-onnx`. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla offline para fɔngbè (fon) con audio mono a 16 kHz.
- Transcripción con preservación de tonos gracias al vocabulario BPE específico del idioma.
- Inferencia en CPU mediante `sherpa-onnx` con decodificación greedy.
- Ejecución ligera: el artefacto INT8 ocupa 131,3 MB y no requiere GPU.
- Procesamiento por segmentos de audio completos (modelo offline, no streaming documentado).
- No se documentan capacidades de traducción, diálogo, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de audio en fɔngbè para archivado y documentación lingüística: el modelo convierte grabaciones de campo en texto con tonos preservados, útil para proyectos de preservación de lenguas de Benín.
- Subtitulado de contenido audiovisual en fɔngbè: al ser offline y ligero, puede procesar vídeos completos por segmentos en servidores sin GPU.
- Atención ciudadana o servicios públicos en Benín: integración en plataformas de voz para transcribir consultas en fɔngbè antes de derivarlas a un operador humano.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible (WER 21,31 %, CER 9,87 % en INT8 CPU) para comparar técnicas de fine-tuning y cuantización en idiomas africanos.
- Aplicaciones educativas de lectoescritura: transcripción de ejercicios orales de alumnos para evaluación automática de pronunciación y tono.
- Despliegue en dispositivos de borde: el formato ONNX INT8 y `sherpa-onnx` permiten ejecutar el modelo en mini-PC o dispositivos con CPU ARM sin conexión a internet.
- Generación de corpus etiquetados: transcripción masiva de grabaciones para ampliar datasets de fɔngbè con revisión humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Condiciones |
|---|---|---|
| WER | 21,31 % | INT8, CPU |
| CER | 9,87 % | INT8, CPU |
| val_wer (FP32) | 19,35 % | Época 23, checkpoint de validación |

Comparación con la versión anterior del mismo autor:

| Metrica | v1 | v2 |
|---|---|---|
| WER (INT8 CPU) | 22,14 % | 21,31 % |
| CER (INT8 CPU) | 10,77 % | 9,87 % |
| Mejor checkpoint | Época 17 (val_wer FP32 19,47 %) | Época 23 (val_wer FP32 19,35 %) |
| Tamano | 131,3 MB | 131,3 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (inferencia en CPU con ONNX INT8; el artefacto pesa 131,3 MB).
- GPU recomendadas: no requiere GPU; funciona en CPU. No se documentan requisitos de GPU.
- Cabe en cualquier CPU consumer, incluidos dispositivos de borde con ARM.
- Opciones de despliegue: `sherpa-onnx` (documentado en la model card), con `num_threads` configurable (ejemplo con 4 hilos) y `provider="cpu"`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos ASR comparables para fɔngbè en la documentación proporcionada. La única comparación documentada es con la versión anterior del mismo autor (`fon-fastconformer-ctc-onnx`, v1), cuyos resultados se incluyen en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo está entrenado únicamente para fɔngbè; no debe esperarse buen rendimiento en otros idiomas.
- Los resultados de WER y CER son declarados por el autor y figuran como no verificados (`verified: false`).
- El fine-tuning parte de un modelo inglés, por lo que el rendimiento en fɔngbè está condicionado por la transferencia desde un idioma sin relación tipológica directa.
- La decodificación documentada es greedy search sin modelo de lenguaje externo; un LM específico podría mejorar el WER, pero no está incluido.
- Requiere audio mono a 16 kHz; audio con otra frecuencia o con múltiples canales debe preprocesarse.
- Licencia CC-BY-4.0: el uso comercial está permitido con atribución al autor y al modelo base de NVIDIA. El framework NeMo y `sherpa-onnx` son Apache 2.0.
- El corpus de entrenamiento (aproximadamente 106 horas) es limitado, lo que puede provocar sesgos hacia las condiciones acústicas y dominios presentes en el dataset.
- Riesgo de alucinación en segmentos con ruido, silencios largos o vocabulario fuera del dominio de entrenamiento; se recomienda validación humana en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gbetche/fon-fastconformer-ctc-onnx-v2
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-Hackathon-fon-asr-data
- Versión anterior (v1): https://huggingface.co/gbetche/fon-fastconformer-ctc-onnx
- Motor de inferencia sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Framework NVIDIA NeMo: https://github.com/NVIDIA/NeMo
