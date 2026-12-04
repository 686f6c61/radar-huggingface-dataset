# moonbox-dev/canary-qwen-2.5b-TensorRT

## Resumen

Canary-Qwen 2.5B TensorRT es una compilación a motores TensorRT del modelo de reconocimiento automático del habla (ASR) `nvidia/canary-qwen-2.5b`, publicada por moonbox-dev para GPUs NVIDIA RTX. El modelo original combina un codificador FastConformer (procedente de Canary-1B-flash) con el modelo de lenguaje Qwen3-1.7B ajustado mediante LoRA, y produce transcripciones en inglés con puntuación y mayúsculas. Esta versión no reentrena ni modifica los pesos: exporta cada grafo de la pipeline ONNX original a motores TensorRT en precisión fp16, con decodificación greedy y caché de clave/valor en GPU.

La relevancia de esta ficha está en el empaquetado: los motores se construyen con compatibilidad de hardware (Ampere y posteriores, es decir, RTX serie 30, 40 y 50) y compatibilidad de versión (cualquier TensorRT 10.x desde 10.13 mediante su runtime ligero), de modo que no hace falta recompilar por GPU. El repositorio ocupa 6,4 GB e incluye el motor del codificador de audio, el motor de embeddings, siete motores de decodificador, el tokenizador, los filtros mel y scripts de ejecución en numpy sin dependencia de PyTorch.

El modelo resuelve la transcripción de audio de 16 kHz en mono a texto en inglés, y su interés práctico es el rendimiento: según la model card, el motor fp16 alcanza un WER del 1,68 % frente al 1,66 % de la compilación ONNX fp16, con 391 de 400 transcripciones idénticas, y un RTF de 0,065 frente a 0,103 del ONNX, es decir, aproximadamente un 37 % más rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer (de Canary-1B-flash) + decodificador Qwen3-1.7B con LoRA; pipeline exportada a motores TensorRT |
| Parametros totales | 2,5 B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (única precisión publicada en el repositorio) |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Motores TensorRT (`.engine`), tokenizador JSON, filtros mel y ventana en `.npy`; scripts Python auxiliares |

## Arquitectura y entrenamiento

La arquitectura subyacente es híbrida en dos etapas. Un codificador FastConformer, heredado de Canary-1B-flash, procesa características mel de audio de 16 kHz en mono y genera representaciones acústicas. Esas representaciones alimentan a Qwen3-1.7B, adaptado con un LoRA, que actúa como decodificador generativo y produce texto con puntuación y mayúsculas. La decodificación es greedy y mantiene la caché de clave/valor en la GPU.

Esta publicación concreta no entrena el modelo: parte de la pipeline ONNX del modelo original y sustituye cada grafo por un motor TensorRT. Los motores se construyen con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13, runtime ligero), lo que sacrifica algo de velocidad frente a un motor compilado para una GPU concreta pero evita recompilaciones. La ejecución usa numpy, TensorRT y Polygraphy, sin PyTorch. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las etapas de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz en mono.
- Salida con puntuación y mayúsculas, sin postprocesado adicional.
- Decodificación greedy con caché de clave/valor en GPU.
- Ejecución sin PyTorch: solo numpy, TensorRT y Polygraphy.
- Compatibilidad de hardware con GPUs Ampere y posteriores (RTX serie 30, 40 y 50).
- Compatibilidad de versión con cualquier TensorRT 10.x desde 10.13.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto al ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio de 16 kHz en texto inglés con puntuación y mayúsculas, adecuado para actas automáticas en entornos de oficina.
- Subtitulado y generación de transcripciones para vídeo: su RTF de 0,065 sobre motores fp16 permite procesar audio más rápido que tiempo real en GPUs RTX, lo que facilita lotes de contenido pregrabado.
- Asistentes de voz en local: al no requerir PyTorch y ejecutarse con el runtime ligero de TensorRT, se integra en aplicaciones de escritorio con GPU RTX sin arrastrar el stack completo de entrenamiento.
- Búsqueda y análisis de archivos de audio: la transcripción previa permite indexar grabaciones en inglés y aplicar búsqueda textual sobre el resultado.
- Accesibilidad: generación de transcripciones en vivo o diferidas para personas con discapacidad auditiva en contextos de habla inglesa.
- Evaluación de calidad de audio y pipelines de datos: el WER del 1,68 % y la comparación directa con la compilación ONNX permiten usar el modelo como referencia de transcripción en la construcción de datasets.

## Benchmarks y rendimiento

Datos publicados en la model card para la compilación fp16, comparados con la compilación ONNX fp16 del mismo modelo:

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER | 1,68 % | 1,66 % |
| Transcripciones idénticas | 391 de 400 | Referencia |
| RTF (real-time factor) | 0,065 | 0,103 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,4 GB en total; el codificador de audio pesa 1,82 GB y los siete motores de decodificador suman aproximadamente 3,9 GB, más el motor de embeddings de 666,7 MB. La VRAM en ejecución no se detalla en la información disponible.
- GPUs recomendadas: NVIDIA RTX serie 30, 40 y 50 (Ampere y posteriores), que son el objetivo declarado de los motores.
- Cabe en GPU de consumo: sí, en las RTX compatibles indicadas por el autor.
- Opciones de despliegue: TensorRT 10.13 o superior con runtime ligero (`tensorrt-cu12`, `tensorrt-lean-cu12`), Polygraphy y numpy; scripts `pipeline_trt.py` y `trt_runner.py` incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,065 en la compilación fp16, según la model card. No se proporcionan cifras absolutas de latencia ni de throughput en transcripciones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canary-Qwen 2.5B TensorRT (esta ficha) | 2,5 B | No disponible | WER 1,68 %, RTF 0,065 (fp16) | CC-BY-4.0 | Hugging Face, motores TensorRT |
| nvidia/canary-qwen-2.5b (ONNX) | 2,5 B | No disponible | WER 1,66 %, RTF 0,103 (fp16) | CC-BY-4.0 | Hugging Face |
| Otras alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con la compilación ONNX del mismo modelo base; no se dispone de datos de otros sistemas ASR comparables.

## Limitaciones y advertencias

- Solo reconoce inglés; no se documenta soporte multilingüe.
- Entrada limitada a audio de 16 kHz en mono; otras frecuencias o canales requieren remuestreo previo.
- Los motores están compilados para Ampere y posteriores; GPUs anteriores no son compatibles.
- Requiere TensorRT 10.13 o superior; versiones anteriores no funcionan con el runtime ligero.
- La compatibilidad de hardware y versión implica una ligera pérdida de velocidad frente a un motor compilado para una GPU concreta.
- El WER del 1,68 % puede degradarse en audio con ruido, acentos no ingleses o dominio muy específico; no se documentan evaluaciones por dominio.
- Riesgo de alucinación inherente al decodificador generativo Qwen3-1.7B, especialmente en segmentos de audio ambiguos o silencios.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos del modelo base `nvidia/canary-qwen-2.5b`.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/canary-qwen-2.5b-TensorRT
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
- Referencias arXiv citadas en las etiquetas: arxiv:1706.03762, arxiv:2503.05931, arxiv:2505.13404, arxiv:2310.09424, arxiv:2104.02821
