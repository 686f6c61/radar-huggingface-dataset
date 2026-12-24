# kaylazima/xlsr-english-01-c22-wide-kd-gptq-int4-onnx

## Resumen

`xlsr-english-01-c22-wide-kd-gptq-int4-onnx` es una version cuantizada a INT4 en formato ONNX del modelo `KoelLabs/xlsr-english-01`, un sistema de reconocimiento fonetico (phoneme recognition) basado en la arquitectura XLS-R de wav2vec2 con cabeza CTC. Lo publica el usuario `kaylazima` como artefacto derivado del modelo base tras un proceso de fine-tuning y recuperacion denominado Track B Phase 3 (`c22-wide` KD), y su objetivo es reducir el peso del modelo a unos 176 MB para facilitar la inferencia en CPU mediante ONNX Runtime.

El modelo fuente cuenta con 315.519.695 parametros en una arquitectura XLS-R de 24 capas sin podar. La version publicada aplica cuantizacion weight-only: QInt8 dinamico en las capas convolucionales y MatMulNBits simetrico de 4 bits con bloque de 64 en las capas lineales. El resultado es un artefacto de aproximadamente 0,2 GB en el repositorio, orientado a despliegues ligeros donde no hay GPU disponible.

Su relevancia radica en que demuestra un flujo completo de compresion (exportacion ONNX, cuantizacion INT4 y evaluacion) sobre un modelo de reconocimiento fonetico, con metricas publicadas de PER (phoneme error rate) y latencias medidas en CPU. La licencia AGPL-3.0 impone obligaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R (wav2vec2) de 24 capas con cabeza CTC |
| Parametros totales | 315.519.695 (modelo fuente sin podar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | INT4 weight-only (MatMulNBits simetrico, block_size=64, accuracy_level=4) + QInt8 dinamico en convoluciones |
| Idiomas soportados | Ingles (segun el nombre del modelo); no se detalla lista oficial |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 17), archivo `xlsr_english_01_track_b_int4.onnx` de 176,29 MB |

## Arquitectura y entrenamiento

El modelo base es un XLS-R de 24 capas (familia wav2vec2 de Meta) adaptado al reconocimiento de fonemas mediante una cabeza CTC. La version publicada es un artefacto ONNX exportado con opset 17 y dimensiones dinamicas de `batch_size`, `sequence_length` y `output_length`, lo que permite procesar audios de duracion variable sin reexportar el grafo.

La cuantizacion combina dos tecnicas: cuantizacion dinamica QInt8 en los nodos `Conv` y cuantizacion simetrica de 4 bits tipo `MatMulNBits` (block_size=64, accuracy_level=4) en los nodos `MatMul`/lineales. Segun la model card, el artefacto deriva de un proceso de fine-tuning y recuperacion denominado Track B Phase 3 (`c22-wide` KD, knowledge distillation) sobre el modelo `KoelLabs/xlsr-english-01`. El dataset citado es `KoelLabs/SpeechOcean`. No se detallan en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a un modelo CTC de reconocimiento fonetico).

## Capacidades

- Reconocimiento de fonemas en audio en ingles mediante decodificacion CTC.
- Procesamiento de audio a 16 kHz en formato float32 (array numpy 1D).
- Exportacion ONNX con dimensiones dinamicas de batch y longitud de secuencia.
- Inferencia en CPU mediante ONNX Runtime (proveedor `CPUExecutionProvider`).
- Ejecucion con hilos configurables (`intra_op_num_threads`, `inter_op_num_threads`) para ajustar latencia.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente de reconocimiento fonetico.

## Casos de uso

- Transcripcion fonetica para investigacion en linguistica computacional: el modelo emite secuencias de fonemas a partir de audio de 16 kHz, util para analisis de pronunciacion y estudios acusticos.
- Evaluacion de sistemas de sintesis de voz (TTS): comparar los fonemas generados por un TTS con la salida del modelo permite medir fidelidad fonetica de forma automatica.
- Deteccion de errores de pronunciacion en herramientas de aprendizaje de idiomas: al obtener la secuencia de fonemas esperada y la reconocida, se pueden senalar desviaciones concretas.
- Procesamiento por lotes en servidores sin GPU: con 176 MB y ONNX Runtime en CPU, el modelo cabe en entornos modestos y permite procesar audios en cola con latencias del orden de 0,8-1 s por clip de 4 s.
- Pipelines de datos para entrenamiento de modelos de voz: generar transcripciones foneticas pseudo-etiquetadas sobre grandes volumenes de audio en CPU.
- Prototipado en dispositivos de borde: el tamano reducido y el formato ONNX facilitan integracion en entornos con recursos limitados, siempre que la licencia AGPL-3.0 sea compatible con el despliegue.
- Analisis de calidad de grabaciones: comparar la salida fonetica de un audio limpio frente a uno con ruido para estimar degradacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 muestras de test de `KoelLabs/SpeechOcean`:

| Track | PER | Delta vs baseline | Muestras | Tamano (MB) | Latencia media (ms) |
|---|---:|---:|---:|---:|---:|
| Baseline (FP32) | 0,91 | 0,0 % | 100 | — | 38,82 (GPU) |
| Track A (INT4 sin podar) | 0,96 | +5,0 % | 100 | 176,29 | 663,48 (CPU) |
| Track B Phase 4 (INT4) | 0,89 | -2,0 % | 100 | 176,29 | 854,96 (CPU) |

Latencia en CPU con audio de 4 s, runtime de 12 CPU y ONNX Runtime:

| Configuracion de sesion | Latencia media | Latencia minima | vs default |
|---|---:|---:|---:|
| CPU default | 979,9 ms | 972,1 ms | — |
| ORT_ENABLE_ALL, intra=1, inter=1 | 3169,0 ms | 3112,9 ms | 3,23x mas lento |
| ORT_ENABLE_ALL, intra=2, inter=1 | 1634,1 ms | 1619,1 ms | 1,67x mas lento |
| ORT_ENABLE_ALL, intra=4, inter=1 | 875,4 ms | 873,1 ms | 10,7 % mas rapido |
| ORT_ENABLE_ALL, intra=8, inter=1 | 793,5 ms | 764,6 ms | 19,0 % mas rapido |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion documentada, que usa `CPUExecutionProvider`; el artefacto pesa 176,29 MB y en GPU el baseline FP32 reporta 38,82 ms de latencia media.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU. Cualquier GPU con soporte ONNX Runtime podria ejecutarlo, pero no hay datos de rendimiento GPU para la version INT4.
- Cabe en cualquier equipo con al menos ~0,5-1 GB de RAM libre para cargar el grafo y los tensores intermedios.
- Opciones de despliegue: ONNX Runtime (script `inference.py` incluido); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio CTC).
- Latencia y throughput estimados: ~793,5 ms de latencia media por clip de 4 s con `ORT_ENABLE_ALL` e `intra_op_num_threads=8`; ~979,9 ms con configuracion por defecto; ~663-855 ms segun track en el benchmark de 100 muestras.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kaylazima/xlsr-english-01-c22-wide-kd-gptq-int4-onnx` | 315.519.695 (fuente) | ONNX INT4 (176,29 MB) | Reconocimiento fonetico (CTC) | AGPL-3.0 | Hugging Face |
| `KoelLabs/xlsr-english-01` (base) | 315.519.695 | No disponible en la informacion | Reconocimiento fonetico (CTC) | No disponible | Hugging Face (requiere HF_TOKEN segun la model card) |
| Otros modelos XLS-R de wav2vec2 | No disponible | No disponible | Reconocimiento de voz / fonemas | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks frente a modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso, modificacion o distribucion, incluido el uso en red como servicio, obliga a liberar el codigo fuente derivado bajo la misma licencia. Es una restriccion relevante para productos comerciales cerrados.
- El modelo es de reconocimiento fonetico en ingles; no se documenta soporte multilingue ni lista oficial de idiomas.
- El PER del baseline es 0,91 y el de la version INT4 es 0,89 sobre 100 muestras; el tamano de evaluacion es muy pequeno y no permite conclusiones robustas sobre generalizacion.
- La model card indica que el procesador `KoelLabs/xlsr-english-01` requiere `HF_TOKEN`, lo que implica que el modelo base puede no ser de acceso completamente abierto.
- La cuantizacion INT4 introduce degradacion potencial en precision; aunque el benchmark reporta una mejora del -2,0 % en PER, la varianza con 100 muestras es alta.
- El modelo no genera texto ni tiene capacidades de razonamiento, agentes o tool calling; no debe usarse fuera de su tarea de reconocimiento fonetico.
- No se documentan sesgos, datos de entrenamiento ni composicion del dataset `KoelLabs/SpeechOcean`, por lo que no se puede evaluar su comportamiento en dominios acusticos distintos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/kaylazima/xlsr-english-01-c22-wide-kd-gptq-int4-onnx
- Modelo base: https://huggingface.co/KoelLabs/xlsr-english-01
- Dataset citado: `KoelLabs/SpeechOcean` (referenciado en la model card; no se proporciona URL directa)
- Archivos incluidos en el repo: `xlsr_english_01_track_b_int4.onnx`, `quantize_onnx.py`, `inference.py`, `results_log.json`, `LICENSE`
