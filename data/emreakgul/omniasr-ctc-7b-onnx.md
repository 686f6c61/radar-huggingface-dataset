# EmreAkgul/omniASR-CTC-7B-ONNX

## Resumen

omniASR-CTC-7B-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_7B` de Meta, publicado por el usuario EmreAkgul. El modelo original forma parte de la familia Omnilingual ASR de Meta y está diseñado para reconocimiento automático del habla (ASR) multilingüe con una cabeza de salida CTC. Esta versión no introduce reentrenamiento ni modificación intencionada de pesos: es una conversión del checkpoint oficial de fairseq2 a ONNX mediante `torch.onnx.export` con opset 18.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 7B parámetros en entornos de inferencia basados en ONNX Runtime, sin depender del stack de fairseq2. El repositorio incluye un grafo dinámico (`model.onnx`), el tokenizador SentencePiece original y un manifiesto `config.json` con hashes SHA-256 para verificar cada activo en tiempo de carga.

El modelo está pensado para su uso con la librería `fast-omniasr`, que gestiona la descarga, verificación y resampleo de audio a 16 kHz. El tamaño del repositorio es de 52,3 GB e incluye variantes de precisión fp32, fp16 y bf16. La licencia es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de salida CTC (basada en fairseq2) |
| Parametros totales | 7B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, bf16 (variantes incluidas en el repo) |
| Idiomas soportados | multilingüe (cobertura no detallada en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, grafo dinámico con archivos externos de tensores) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `omniASR_CTC_7B` de Meta, un transformer con cabeza CTC para ASR multilingüe. La conversión a ONNX se realizó con `torch.onnx.export`, opset 18 y `dynamo=False`, sin reentrenamiento ni modificación intencionada de pesos. El grafo es dinámico: la entrada `audio` es float32 con forma `[1, samples]` y la salida `logits` es float32 con forma `[1, frames, 10288]`, lo que refleja un vocabulario de tokenizador de 10.288 entradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tokenizador es el `omniASR_tokenizer.model` original de SentencePiece, incluido sin modificar. La innovación técnica destacable de esta distribución es la exportación ONNX con verificación de integridad mediante hashes SHA-256 y el soporte de precisión seleccionable (fp32, fp16, bf16) con convoluciones, normalización, softmax y entradas/salidas en float32.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe con salida CTC.
- Transcripción de audio mono con resampleo automático a 16 kHz y normalización por parte de `fast-omniasr`.
- Soporte de precisión seleccionable: fp32 (referencia), fp16 y bf16 (Ampere o superior para bf16 en CUDA).
- Verificación de integridad de activos en tiempo de carga mediante manifiesto SHA-256.
- Ejecución en CPU y CUDA mediante ONNX Runtime.
- No soporta el camino de inferencia LLM/seq2seq de OmniASR (solo CTC).
- No se detallan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo puede convertir audio mono en texto con resampleo automático a 16 kHz, adecuado para integrarse en pipelines de actas automáticas.
- Subtitulado de contenido audiovisual: la salida CTC con vocabulario de 10.288 tokens permite generar transcripciones alineadas a nivel de frame para subtítulos.
- Atención al cliente basada en voz: transcripción de llamadas en múltiples idiomas para su posterior análisis o enrutamiento, gracias a la naturaleza multilingüe del modelo upstream.
- Archivado y búsqueda de audio: conversión de grandes volúmenes de grabaciones a texto indexable, con despliegue en CPU mediante ONNX Runtime fp32.
- Investigación en ASR multilingüe: evaluación de un modelo de 7B parámetros en formato ONNX sin depender de fairseq2, facilitando la reproducibilidad.
- Despliegue en entornos con GPU consumer: la variante fp16 reduce la memoria residente a 13,4 GiB, lo que permite ejecución en GPUs con 16 GB o más.
- Integración en aplicaciones edge o servidores sin CUDA: la ruta fp32 en CPU permite inferencia sin GPU, aunque con mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta paridad de transcripciones entre precisiones sobre tres clips (inglés, turco y kurdo central): fp16 y bf16 producen 3/3 transcripciones idénticas respecto a fp32.

| Precisión | Dispositivos | Memoria GPU residente (CUDA) | Transcripciones vs fp32 |
|---|---|---:|---:|
| fp32 (por defecto) | CPU, CUDA | 26,4 GiB | referencia |
| fp16 | CPU, CUDA | 13,4 GiB | 3/3 idénticas |
| bf16 | CUDA (Ampere o superior) | 13,5 GiB | 3/3 idénticas |

## Requisitos de hardware

- VRAM estimada: 26,4 GiB en fp32; 13,4 GiB en fp16; 13,5 GiB en bf16 (memoria residente en CUDA).
- GPU recomendadas: A100 o H100 para fp32; RTX 4090 (24 GB) o GPUs con 16 GB o más para fp16/bf16.
- Cabe en GPU consumer: sí, en fp16/bf16 con GPUs de 16 GB o más (por ejemplo, RTX 4080/4090, RTX 3090). En fp32 requiere GPUs de 32 GB o más.
- Opciones de despliegue: ONNX Runtime mediante `fast-omniasr` (backend `onnx`); TensorRT es experimental y FP16 puede alterar resultados.
- Latencia y throughput: no disponibles. En CPU, fp16 ahorra memoria pero no es más rápido; ONNX Runtime no tiene kernels bf16 para CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Se puede señalar que la alternativa directa es el checkpoint original `omniASR_CTC_7B` de Meta en formato fairseq2, del cual esta exportación hereda capacidades y limitaciones, con la diferencia de formato (ONNX frente a fairseq2) y la posibilidad de ejecución con ONNX Runtime. No se dispone de comparación con Whisper u otros modelos ASR en la información disponible.

## Limitaciones y advertencias

- Es una conversión de formato: no cambia capacidades, cobertura de idiomas, precisión ni limitaciones del modelo upstream.
- Solo soporta el camino CTC; no soporta la inferencia LLM/seq2seq de OmniASR.
- La entrada debe ser audio mono; `fast-omniasr` resamplea a 16 kHz y normaliza.
- ONNX FP32 es la ruta verificada; TensorRT es experimental y FP16 puede cambiar resultados de reconocimiento.
- La paridad de precisión se midió solo en tres clips (inglés, turco y kurdo central); la mitad de precisión puede alterar palabras individuales cuando fp32 está cerca de un empate.
- En CPU, fp16 ahorra memoria pero no acelera la inferencia; no hay kernels bf16 para CPU en ONNX Runtime.
- El repositorio es una distribución independiente no afiliada ni respaldada por Meta.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de contexto/idioma más allá de lo indicado por el modelo upstream.
- Licencia Apache-2.0: permite uso comercial, pero se debe consultar el repositorio upstream para las consideraciones de uso responsable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-7B-ONNX
- Repositorio upstream de Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Librería fast-omniasr: https://github.com/Emre-Akgul/fast-omniasr
