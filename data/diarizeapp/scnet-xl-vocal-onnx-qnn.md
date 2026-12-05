# diarizeapp/scnet-xl-vocal-onnx-qnn

## Resumen

SCNet-XL Vocal Isolation (Qualcomm Hexagon HTP QNN EPContext) es un artefacto de inferencia precompilado para el modelo de separación de fuentes SCNet-XL, empaquetado por el autor `diarizeapp` para ejecutarse sobre el acelerador Hexagon HTP de los SoCs Qualcomm Snapdragon X Elite mediante el `QNNExecutionProvider` de ONNX Runtime. No se distribuye como pesos entrenables en formato convencional, sino como un grafo EPContext de ONNX Runtime junto con un binario de contexto QNN precompilado (129,8 MB) y un fichero de configuración de runtime (`scnet_config.json`) que define los parámetros de STFT y del bucket de longitud fija.

El modelo resuelve la tarea de aislamiento de voz (vocal isolation) dentro del ecosistema `diarize`, es decir, separar la pista vocal del resto de la mezcla en un flujo de audio-a-audio. La relevancia de esta publicación no está en una innovación algorítmica de SCNet en sí, sino en el despliegue: ofrece un binario ya compilado para el HTP de Snapdragon X Elite, lo que evita al usuario final tener que ejecutar la cadena de conversión QNN y permite inferencia acelerada en portátiles ARM con NPU Qualcomm.

El artefacto está fijado a un bucket de 128 frames (`T=128`), lo que implica una ventana de entrada de longitud constante y una latencia dependiente de la tasa de muestreo configurada en `scnet_config.json`. La información pública disponible es mínima: no se declaran parámetros totales, licencia, idiomas ni resultados de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet-XL (separación de fuentes); artefacto empaquetado como grafo EPContext de ONNX Runtime con contexto QNN precompilado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio fija de 128 frames (`T=128`) |
| Tipos de cuantizacion | no disponible (el binario QNN está precompilado para Hexagon HTP; no se declara el esquema de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (EPContext wrapper) + binario de contexto QNN (`.bin`) + JSON de configuración |
| Tamano del repo | 0,1 GB (binario QNN de 129,8 MB) |
| Acelerador objetivo | Qualcomm Hexagon HTP (Snapdragon X Elite) |
| Runtime | onnxruntime con `QNNExecutionProvider` |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

SCNet (Sparse Compression Network) es una familia de modelos de separación de fuentes musicales basada en una representación tiempo-frecuencia comprimida y dispersa, con un encoder que comprime la señal y un decoder que la reconstruye. La variante XL indica una escala mayor del modelo base, pero la model card no aporta el número de parámetros ni el detalle de las capas. El artefacto publicado no contiene los pesos en formato entrenable: contiene el grafo EPContext que ONNX Runtime usa para cargar un contexto QNN ya compilado para el HTP de Qualcomm.

El proceso de empaquetado implica compilar el grafo SCNet-XL para el backend Hexagon HTP con el bucket fijo de 128 frames, generando el binario `scnet_xl_b128f_qnn_ctx_qnn.bin`. No se documentan en la model card los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO), ni innovaciones técnicas adicionales más allá de la compilación estática para NPU. La configuración de STFT y del bucket se externaliza en `scnet_config.json`.

## Capacidades

- Separación de fuentes de audio orientada al aislamiento de la pista vocal (vocal isolation) en mezclas musicales.
- Inferencia audio-a-audio con ventana fija de 128 frames, adecuada para procesamiento por bloques.
- Ejecución acelerada en la NPU Hexagon HTP de Snapdragon X Elite mediante QNN EP.
- Integración con el ecosistema `diarize` (el tag `diarize` sugiere uso dentro de un pipeline de diarización y separación).
- Carga directa en ONNX Runtime con `QNNExecutionProvider` sin cadena de conversión adicional.
- No se declaran capacidades de tool calling, agentes, multilingüismo, visión ni audio-texto.

## Casos de uso

- Aislamiento de voz en producción musical local: cargar el EPContext en ONNX Runtime con QNN EP para separar la pista vocal de una mezcla en un portátil Snapdragon X Elite, aprovechando la NPU para reducir consumo y latencia frente a CPU.
- Preprocesado para diarización: usar la salida vocal aislada como entrada de un pipeline de diarización (de ahí el tag `diarize`), mejorando la relación señal-ruido antes de la segmentación por hablante.
- Karaoke y remezcla: generar pistas instrumentales o vocales separadas a partir de una canción para aplicaciones de entretenimiento local, con procesamiento por bloques de 128 frames.
- Limpieza de audio para transcripción: aislar la voz antes de pasarla a un ASR, reduciendo la interferencia musical en grabaciones con fondo musical.
- Edición de audio en aplicaciones de escritorio ARM: integrar el modelo en un editor que corra sobre Windows on ARM y delegue la separación en la NPU Hexagon.
- Investigación en despliegue NPU: servir como referencia reproducible de cómo empaquetar un modelo SCNet en EPContext QNN con bucket fijo para estudiar latencia y precisión en hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Hexagon HTP integrado en Qualcomm Snapdragon X Elite (NPU). El binario QNN está compilado específicamente para este backend y no es portable a otras NPU.
- VRAM/RAM: no disponible; el binario de contexto ocupa 129,8 MB y el repo completo 0,1 GB, por lo que la huella de pesos es reducida, pero el consumo de memoria en tiempo de ejecución no se declara.
- GPU: no aplica; el artefacto está pensado para la NPU Hexagon, no para CUDA ni ROCm.
- Consumer GPU: no aplica en el sentido habitual; el hardware objetivo es un SoC ARM con NPU Qualcomm, no una GPU discreta.
- Despliegue: ONNX Runtime con `QNNExecutionProvider`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| SCNet-XL Vocal Isolation (este artefacto) | Separación de fuentes SCNet-XL empaquetada para QNN | 128 frames fijos | no disponible | ONNX Runtime + QNN EP (Hexagon HTP) | Precompilado para Snapdragon X Elite |
| Demucs (htdemucs) | Separación de fuentes | variable | MIT (versión original de Meta) | PyTorch, CPU/GPU | Referencia habitual en separación musical; no precompilado para NPU |
| Open-Unmix (UMX) | Separación de fuentes | variable | MIT | PyTorch | Modelo más ligero, orientado a stems musicales |
| Spleeter | Separación de fuentes | variable | MIT | TensorFlow | Muy extendido, pero sin soporte NPU Qualcomm documentado |

La comparación se limita a la categoría funcional (separación de fuentes); los datos de parámetros y rendimiento de los alternativos no se han verificado en esta ficha y deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- La licencia no está declarada; no se puede asumir uso comercial sin consultar al autor.
- El artefacto está atado a un bucket fijo de 128 frames; entradas de otra longitud requieren recompilación o troceado externo.
- El binario QNN está compilado para Hexagon HTP de Snapdragon X Elite; no es portable a otras NPU ni a GPU/CPU sin recompilar.
- No se documentan sesgos, riesgo de alucinación (no aplica en el sentido de texto, pero sí posibles artefactos de separación) ni calidad subjetiva de la separación.
- No se declaran idiomas soportados; el modelo opera sobre señal de audio, no sobre texto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de separación (SDR, SIR, SAR) en la información disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- Para producción, conviene verificar la versión de ONNX Runtime y del QNN SDK compatibles con el binario, ya que los contextos QNN son sensibles a la versión del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/scnet-xl-vocal-onnx-qnn
- ONNX Runtime QNN Execution Provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
- Repositorio ONNX Runtime: https://github.com/microsoft/onnxruntime
- Documentación de Qualcomm AI Engine Direct (QNN): https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk
- SCNet (referencia del modelo base): no disponible en la información proporcionada
