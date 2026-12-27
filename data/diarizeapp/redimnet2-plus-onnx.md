# diarizeapp/redimnet2-plus-onnx

## Resumen

`diarizeapp/redimnet2-plus-onnx` es la conversión a ONNX del modelo de embeddings de locutor ReDimNet2+ (variante B6-LMFT) de Lab260, mantenida dentro del ecosistema `diarize`. No es un modelo generativo: es un extractor de representaciones que transforma un espectrograma mel de 72 bandas en un vector de 192 dimensiones normalizado en L2, apto para verificación de locutor, agrupamiento (clustering) y diarización de audio.

Su relevancia práctica está en el empaquetado: el repositorio distribuye artefactos ONNX cuantizados (FP16 e INT8) con metadatos de enrutamiento automático, eliminando los pesos FP32 originales. Con 26,4 MiB en FP16 y 44,3 MiB en INT8, el modelo cabe en cualquier CPU y en GPUs de gama muy modesta, lo que facilita despliegues de diarización en local sin dependencias de PyTorch. La entrada es un tensor `feats` de forma `[batch, 1, 72, frames]` en float32 y la salida un `embedding` de forma `[batch, 192]`.

La licencia Apache 2.0 y la ausencia de dependencias pesadas lo convierten en una pieza reutilizable para pipelines de procesamiento de audio (reuniones, transcripciones, control de acceso por voz), siempre que se acepte que el modelo solo produce embeddings y no realiza segmentación ni asignación de hablantes por sí mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (red neuronal para embeddings de locutor); variante B6-LMFT |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; el artefacto FP16 pesa 26,4 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada de audio por tramas: espectrograma TF-Mel de 72 bandas a 16 kHz, `[batch, 1, 72, frames]` |
| Tipos de cuantizacion | FP16 y INT8 (ONNX Runtime); pesos FP32 originales eliminados |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime) |
| Dimensionalidad del embedding | 192, normalizado L2 |
| Libreria | onnxruntime |
| Tamano del repositorio | 0,1 GB |
| Modelo base | lab260/redimnet2-plus |

## Arquitectura y entrenamiento

ReDimNet2+ es una red especializada en extracción de embeddings de locutor, no un transformer generativo. La variante B6-LMFT corresponde en el modelo base a `model_name=b6`, `train_type=lm`, entrenada sobre el dataset `lab260/redimnet2-plus`. La entrada documentada es un espectrograma TF-Mel de 72 bandas sin STFT ni funciones de error (Erf-free), calculado a 16 kHz, lo que reduce la huella computacional del preprocesado y facilita la portabilidad.

La información disponible no detalla el número exacto de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en modelos de embeddings de voz). Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura ReDimNet2. El repositorio `diarizeapp/redimnet2-plus-onnx` aporta un manifiesto de cuantización (`quant_manifest.json`, esquema v1) que registra precisión, Execution Providers objetivo, tamaño, similitud coseno frente a FP32 y SNR por artefacto.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (speaker verification): comparación de embeddings mediante similitud coseno.
- Diarización de hablantes, como componente de embedding dentro de un pipeline externo de segmentación y clustering.
- Agrupamiento (clustering) de segmentos de audio por identidad de voz.
- Inferencia por lotes (`batch`) sobre múltiples tramas simultáneamente.
- Ejecución portátil mediante ONNX Runtime en CPU, CUDA, DirectML y TensorRT según el artefacto.
- No incluye generación de texto, tool calling, capacidades de agente, visión ni audio-a-texto.

## Casos de uso

- Diarización de reuniones: se segmenta el audio en tramas de 72 bandas mel y se extrae un embedding de 192 dimensiones por segmento; un algoritmo de clustering posterior agrupa los segmentos por hablante, permitiendo etiquetar transcripciones de reuniones largas sin GPU dedicada.
- Verificación biométrica por voz en dispositivos: el artefacto INT8 de 44,3 MiB se ejecuta en CPU mediante `CPUExecutionProvider`, lo que permite autenticación de locutor en aplicaciones de escritorio o servidores sin acelerador.
- Control de acceso y antifraude telefónico: comparación coseno entre el embedding de la llamada entrante y la plantilla del usuario para detectar suplantación en contact centers.
- Separación de interlocutores en grabaciones de soporte: el modelo aporta los embeddings que un sistema posterior usa para atribuir cada intervención a un agente o a un cliente, útil en auditoría de calidad.
- Análisis forense y archivado de audio: agrupamiento de horas de grabación por voz para localizar intervenciones de una persona concreta en archivos históricos.
- Preprocesado de datasets de voz: generación masiva de embeddings para entrenar clasificadores de locutor o sistemas de recomendación basados en similitud de habla.
- Integración en aplicaciones de escritorio con DirectML: el artefacto FP16 se ejecuta en `DmlExecutionProvider` (SM ≥ 7,5 para CUDA), lo que permite diarización en cliente sobre GPUs integradas de Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (tipo EER, DER, MMLU o similares) en la informacion disponible. El autor sí documenta métricas de fidelidad de la cuantización frente a los pesos FP32 originales:

| Artefacto | Rol | Precision | Execution Providers objetivo | Min SM / SoC | Tamano | Coseno vs FP32 | SNR (dB) |
|---|---|---|---|---|---|---|---|
| `redimnet2_plus_fbank.fp16.onnx` | Monolitico | FP16 | CUDA, DirectML, TensorRT | SM ≥ 7,5 | 26,4 MiB | 0,999992 | 48,68 |
| `redimnet2_plus_fbank.int8.onnx` | Monolitico | INT8 | CPU, CUDA | Cualquiera | 44,3 MiB | 0,999242 | 28,25 |

Nótese que el artefacto INT8 ocupa más que el FP16 (44,3 MiB frente a 26,4 MiB), algo contraintuitivo que la información disponible no explica; conviene verificarlo antes de asumir que INT8 reduce el espacio en disco.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los artefactos (26,4 MiB en FP16, 44,3 MiB en INT8) sugiere huella muy reducida, apta para memoria compartida en GPU y totalmente residente en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA con compute capability SM ≥ 7,5 para el artefacto FP16 (por ejemplo, RTX 20xx o superior); DirectML en GPUs integradas o discretas de Windows; TensorRT como Execution Provider adicional.
- Cabe en GPU de consumo: sí, con amplio margen; también cabe en CPU sin requisitos especiales.
- Opciones de despliegue: ONNX Runtime con los Execution Providers CPU, CUDA, DirectML y TensorRT. Existe un artefacto complementario para NPU en `diarizeapp/redimnet2-plus-onnx-qnn`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. No se publican mediciones de tiempo por trama ni de audio procesado por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| diarizeapp/redimnet2-plus-onnx | Embeddings de locutor (ReDimNet2+ B6) | 192 dims | ONNX (FP16, INT8) | Apache 2.0 | Cuantizado, sin FP32; ejecución en ONNX Runtime |
| lab260/redimnet2-plus | Embeddings de locutor (ReDimNet2+ B6) | No disponible en la informacion | No disponible | No disponible | Modelo base del que deriva esta conversion |
| diarizeapp/redimnet2-plus-onnx-qnn | Embeddings de locutor (ReDimNet2+ B6) | 192 dims (según model card del companion) | ONNX para NPU | No disponible en la informacion | Variante complementaria orientada a NPU |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, variantes de ECAPA-TDNN o WavLM) en la información proporcionada, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- El modelo solo produce embeddings: no segmenta audio, no detecta cambios de turno y no asigna identidades; la calidad de la diarización dependerá del pipeline de preprocesado (espectrograma mel de 72 bandas) y del algoritmo de clustering empleado.
- La entrada debe respetar el formato exacto documentado: `feats` `[batch, 1, 72, frames]` en float32 a 16 kHz. Cualquier discrepancia en el cálculo del espectrograma mel degrada los resultados.
- Los pesos FP32 originales han sido eliminados del repositorio; la fidelidad de las aproximaciones cuantizadas se mide solo a través de coseno y SNR, con un SNR de 28,25 dB en INT8 frente a 48,68 dB en FP16, lo que anticipa una mayor pérdida de precisión en INT8.
- El artefacto INT8 es de mayor tamaño que el FP16; debe validarse su idoneidad antes de elegir cuantización por criterio de espacio.
- No se documentan sesgos demográficos ni de idioma, ni resultados en condiciones de ruido, reverberación o canales telefónicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe el riesgo de colisiones de embeddings entre hablantes distintos cuando las condiciones acústicas cambian o los segmentos son muy cortos.
- No hay datos de benchmarks publicados que permitan estimar EER o DER antes de integrarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de cuantización y el modelo base deben verificarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/redimnet2-plus-onnx
- Modelo base: https://huggingface.co/lab260/redimnet2-plus
- Variante NPU (QNN): https://huggingface.co/diarizeapp/redimnet2-plus-onnx-qnn
