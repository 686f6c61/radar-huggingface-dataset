# Lucasgitguy-co/Rumble-2.3-OpenVINO

## Resumen

Rumble-2.3-OpenVINO es una conversión a formato OpenVINO IR del modelo de reconocimiento automático de voz Rumble-2.3, desarrollado por Lucasgitguy-co. Se trata de un modelo basado en la arquitectura Qwen3-ASR, orientado a transcripción de audio con soporte especializado para galés (cy) y suajili (sw), aunque también mantiene capacidades para otros idiomas como neerlandés, alemán, japonés e inglés. El modelo está diseñado para ejecutarse en CPUs, GPUs y NPUs de Intel mediante OpenVINO, lo que facilita su despliegue en hardware sin GPU dedicada.

La relevancia de esta versión radica en su empaquetado optimizado: ofrece pesos en FP16 e INT8 (comprimidos con NNCF), junto con un script de inferencia (`ov_transcribe.py`) que reproduce el pipeline del procesador de Transformers. El modelo base Rumble-2.3 se presenta como la mejor opción medida para galés según la model card, mientras que para suajili se recomienda usar versiones anteriores (Rumble-2.1 o Rumble-2.2) según el tipo de habla. El repositorio ocupa 1,5 GB e incluye los grafos `conv_frontend`, `encoder` y `decoder` en formato `.xml`/`.bin`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder-decoder para reconocimiento de voz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 posiciones de KV cache en el decoder (audio de hasta ~25 segundos) |
| Tipos de cuantizacion | FP16, INT8 (NNCF, asimétrica) |
| Idiomas soportados | Galés (cy), suajili (sw); evaluación adicional en neerlandés, alemán, japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, un sistema encoder-decoder para reconocimiento automático de voz. La conversión a OpenVINO se realizó con `ov.convert_model` a partir de los grafos ONNX del modelo Rumble-2.3-ONNX, guardando los pesos en FP16. La carpeta `int8/` aplica compresión de pesos con NNCF en modo INT8 asimétrico para el encoder y el decoder. El script `ov_transcribe.py` construye el mismo prompt que el procesador de Transformers, ejecuta los tres grafos (`conv_frontend`, `encoder`, `decoder`) y escribe el KV cache del decoder in-place.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los datasets referenciados en los tags son `google/fleurs` y `fixie-ai/common_voice_17_0`. El modelo base es Rumble-2.3, que a su vez deriva de Reson8/Rumble-2-Flash. La model card indica que el modelo base fue entrenado o ajustado con foco en galés y suajili, y que para otros idiomas el modelo original Rumble-2-Flash es igual o ligeramente mejor.

## Capacidades

- Reconocimiento automático de voz (ASR) con detección automática de idioma si no se especifica `--language`.
- Transcripción de audio de hasta aproximadamente 25 segundos por uttancia (limitado por el KV cache fijo de 512 posiciones del decoder).
- Soporte específico para galés y suajili, con evaluación adicional en neerlandés, alemán, japonés e inglés.
- Ejecución en CPUs, GPUs y NPUs de Intel mediante OpenVINO, y en cualquier CPU soportada por OpenVINO.
- Dos variantes de precisión: FP16 (carpeta raíz) e INT8 (carpeta `int8/`).
- Script de inferencia incluido (`ov_transcribe.py`) que reproduce el pipeline de Transformers.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de audio en galés para aplicaciones de accesibilidad: el modelo es la mejor opción medida para galés según la model card, con una tasa de error del 35,08 % en FLEURS con INT8, lo que lo hace adecuado para prototipos y aplicaciones donde no existan alternativas específicas para este idioma.
- Procesamiento de voz en dispositivos Intel sin GPU dedicada: al ejecutarse sobre OpenVINO en CPUs y NPUs, permite desplegar ASR en portátiles, mini-PCs o sistemas embebidos con hardware Intel.
- Transcripción de audio en suajili para lectura de voz: la model card recomienda Rumble-2.1 para habla leída y Rumble-2.2 para Common Voice, pero Rumble-2.3-OpenVINO puede usarse en escenarios donde se requiera el formato OpenVINO y no haya requisitos estrictos de precisión.
- Integración en pipelines de transcripción por lotes: el script `ov_transcribe.py` permite procesar archivos WAV de forma programática, facilitando la automatización de transcripciones en entornos de servidor con CPU Intel.
- Evaluación comparativa de runtimes: al ofrecer FP16 e INT8 con el mismo script, permite medir el impacto de la cuantización en precisión y latencia sobre un mismo conjunto de clips (como los 20 clips de FLEURS por idioma usados en la model card).
- Detección automática de idioma en grabaciones multilingües: al omitir `--language`, el modelo detecta el idioma, lo que resulta útil en entornos donde no se conoce a priori el idioma del audio.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación sin restricciones copyleft, adecuada para productos propietarios.

## Benchmarks y rendimiento

La model card proporciona tasas de error (WER en %, CER para japonés) sobre 20 clips de test de FLEURS por idioma (semilla 2101), decodificación greedy y idioma especificado. La propia model card advierte que 20 clips es una muestra pequeña y que diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y archivos | Galés | Suajili | Neerlandés | Alemán | Japonés (CER) | Inglés |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 35,69 | 31,41 | 4,23 | 4,10 | 6,90 | 3,13 |
| OpenVINO FP16 (ov_transcribe.py) | 35,69 | 31,65 | 4,63 | 4,71 | 6,79 | 3,13 |
| OpenVINO INT8 weights (ov_transcribe.py) | 35,08 | 33,09 | 4,23 | 3,69 | 6,23 | 3,34 |

FP16 e INT8 se mantienen dentro de aproximadamente 2 puntos del modelo en Transformers en estos clips. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,5 GB, lo que da una orientación del espacio en disco necesario para pesos FP16 e INT8.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para CPUs, GPUs y NPUs de Intel mediante OpenVINO, y para cualquier CPU soportada por OpenVINO.
- Cabe en consumer GPU: no disponible; la model card solo indica que se probó el dispositivo CPU ("Only the CPU device was tested here").
- Opciones de despliegue: OpenVINO (probado con OpenVINO 2026.5), mediante el script `ov_transcribe.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisitos de software: `pip install openvino transformers torch librosa`, y descarga del repositorio con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (galés FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.3-OpenVINO | no disponible | 512 posiciones KV cache (~25 s audio) | 35,08 % WER (INT8) | Apache 2.0 | Hugging Face, formato OpenVINO IR |
| Rumble-2.3 (base) | no disponible | no disponible | 35,69 % WER (Transformers) | Apache 2.0 | Hugging Face, safetensors |
| Rumble-2.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado para suajili en habla leída) |
| Rumble-2.2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado para suajili en Common Voice) |
| Rumble-2-Flash | no disponible | no disponible | no disponible | Apache 2.0 (según model card) | Hugging Face (modelo base original) |

La model card indica que Rumble-2.3 es la mejor opción medida para galés, mientras que para suajili se recomienda Rumble-2.1 (habla leída) o Rumble-2.2 (Common Voice), y para otros idiomas Rumble-2-Flash es igual o ligeramente mejor. No se dispone de datos de parámetros ni de contexto para los modelos comparados.

## Limitaciones y advertencias

- La model card marca explícitamente "Gate: FAILED", lo que indica que el modelo no supera algún criterio de calidad interno del autor.
- Para suajili, el modelo no es la mejor opción: se recomienda Rumble-2.1 o Rumble-2.2 según el tipo de habla.
- Para idiomas distintos del galés, Rumble-2-Flash es igual o ligeramente mejor.
- La tasa de error en galés es alta (35,08 % WER con INT8), lo que limita su uso en producción para ese idioma.
- El decoder tiene un KV cache fijo de 512 posiciones, por lo que solo admite audio de hasta aproximadamente 25 segundos; audios más largos requerirán segmentación previa.
- Solo se probó el dispositivo CPU; el funcionamiento en GPU y NPU no está verificado en esta versión.
- Los benchmarks se basan en 20 clips por idioma, una muestra pequeña; diferencias de uno o dos puntos son mayoritariamente ruido.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son riesgos inherentes a modelos ASR en idiomas de bajos recursos.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- El modelo está empaquetado en formato OpenVINO IR, lo que limita su uso a runtimes compatibles con OpenVINO; para otros runtimes debe usarse el modelo base en safetensors u ONNX.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Lucasgitguy-co/Rumble-2.3-OpenVINO
- Modelo base Rumble-2.3: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Conversión ONNX: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX
- Modelo base original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/rumble
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset fixie-ai/common_voice_17_0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
