# istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx

## Resumen

`istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx` es la exportación a ONNX del modelo NVIDIA FastConformer-Hybrid Large para reconocimiento automático del habla (ASR) en ruso, publicada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo transcribe audio en ruso con puntuación y mayúsculas, y ofrece dos variantes de decodificador: CTC y RNN-T.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de calidad de producción en entornos sin GPU NVIDIA o con infraestructura heterogénea: al estar en formato ONNX, se puede desplegar con ONNX Runtime en CPU, CUDA, TensorRT, WebGPU, MLX y otros proveedores. La versión de diciembre de 2026 incorpora mejoras de precisión, cuantización INT8 y soporte mixto FP16.

El modelo base es `nvidia/stt_ru_fastconformer_hybrid_large_pc`, un FastConformer híbrido de NVIDIA entrenado específicamente para ruso. El repositorio ocupa 2,9 GB e incluye los pesos exportados en varias precisiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (Conformer con atención de longitud lineal) con cabezas CTC y RNN-T |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | Segmentos de hasta 399 segundos por audio |
| Tipos de cuantización | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Librería | onnx-asr |
| Tamaño del repositorio | 2,9 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante de Conformer que sustituye la atención completa por atención de longitud lineal para reducir el coste computacional en secuencias largas. Al ser un modelo híbrido, dispone de dos cabezas de decodificación: CTC (Connectionist Temporal Classification), que permite decodificación no autorregresiva y más rápida, y RNN-T (Recurrent Neural Network Transducer), que modela explícitamente las dependencias entre tokens de salida.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card indica únicamente que el modelo transcribe ruso con puntuación y mayúsculas, lo que sugiere un entrenamiento con datos anotados que incluyen esas características. La exportación a ONNX se realizó siguiendo la guía de conversión de NeMo, seleccionando explícitamente la cabeza CTC para exportarla en lugar de la cabeza RNN-T por defecto.

## Capacidades

- Reconocimiento automático del habla en ruso con puntuación y mayúsculas.
- Dos modos de decodificación: CTC (más rápido, no autorregresivo) y RNN-T (modelado explícito de dependencias).
- Procesamiento de grabaciones largas mediante segmentación de hasta 399 segundos por segmento.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir segmentos de habla con marcas de tiempo de inicio y fin en segundos.
- Ejecución en múltiples proveedores de ONNX Runtime: CPU, CUDA, TensorRT, WebGPU, MLX y otros.
- Cuantización INT8 para reducir tamaño y acelerar inferencia en CPU.
- Soporte de FP16 mixto para inferencia en CUDA, manteniendo entradas y salidas en sus tipos originales.
- No se ha documentado soporte de tool calling, agentes, visión, audio de entrada (es un modelo de audio a texto) ni modos de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar grabaciones largas segmentadas en bloques de hasta 399 segundos, con VAD opcional para detectar turnos de habla y generar transcripciones con marcas de tiempo.
- Subtitulado automático de vídeo en ruso: la salida con puntuación y mayúsculas facilita la generación de subtítulos legibles sin postprocesado intensivo.
- Atención al cliente y análisis de llamadas: integrado en un pipeline de ASR sobre grabaciones de call center, permite transcribir conversaciones para su posterior análisis de calidad o búsqueda.
- Procesamiento en servidores sin GPU: la cuantización INT8 y la ejecución en CPU mediante ONNX Runtime permiten desplegar transcripción en infraestructura convencional, reduciendo costes frente a soluciones que requieren GPU.
- Despliegue en navegador o dispositivos edge: el soporte de WebGPU y MLX abre la puerta a transcripción local en clientes web o dispositivos Apple sin depender de servicios en la nube.
- Pipelines de accesibilidad: generar transcripciones en tiempo real o diferido de contenido audiovisual en ruso para personas con discapacidad auditiva.
- Archivado y búsqueda de contenido hablado: transcribir grandes volúmenes de audio en ruso para indexación y búsqueda textual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB, por lo que la huella en memoria depende de la variante de precisión (FP32, FP16 mixto o INT8).
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta CUDA y TensorRT mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo ONNX, puede ejecutarse en CPU sin GPU, y en GPU consumer a través de CUDA si el proveedor está disponible.
- Opciones de despliegue: ONNX Runtime con proveedores CPU, CUDA, TensorRT, WebGPU, MLX; librería `onnx-asr`; integración con Silero VAD para segmentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx | no disponible | Segmentos de hasta 399 s | CC-BY-4.0 | ONNX | Hugging Face |
| nvidia/stt_ru_fastconformer_hybrid_large_pc | no disponible | no disponible | no disponible | NeMo (modelo base) | Hugging Face |
| Otras alternativas ASR en ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas. El modelo base de NVIDIA es la referencia directa, pero no se han proporcionado sus especificaciones detalladas en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para ruso; no se ha documentado soporte multilingüe.
- No se han publicado benchmarks que permitan evaluar su precisión frente a alternativas.
- La longitud máxima de segmento es de 399 segundos; grabaciones más largas requieren segmentación previa y, preferiblemente, VAD para evitar cortes en mitad de palabras.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo teórico.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base de NVIDIA, cuya licencia no se detalla en la información proporcionada.
- Al ser un modelo de ASR, no ofrece capacidades de razonamiento, generación de texto libre ni tool calling.
- Riesgo de alucinación en transcripciones de audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento; no se han documentado sesgos específicos.
- La cuantización INT8 puede degradar ligeramente la precisión respecto a FP32; se recomienda validar en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx
- Modelo base: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión desde NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior: https://huggingface.co/istupakov/stt_ru_fastconformer_hybrid_large_pc_onnx/tree/onnx-asr-v0.13
