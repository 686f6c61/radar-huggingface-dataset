# mccma/sherpa-onnx-qwen3-asr-0.6B-q8-2026-12-11

## Resumen

Este repositorio contiene una conversión del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B de Alibaba Qwen, empaquetado en el formato de ficheros que espera el reconocedor Qwen3-ASR de la librería sherpa-onnx (`OfflineRecognizer.from_qwen3_asr`). El autor, mccma, no entrena ningún modelo nuevo: redistribuye los pesos originales en ONNX y vuelve a cuantizar únicamente el decodificador con un esquema de solo pesos de 8 bits, manteniendo el resto de componentes idénticos al paquete int8 común.

El problema que aborda es de precisión en la cuantización. Los paquetes int8 habituales (procedentes de `csukuangfj2/sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25` y de ModelScope `zengshuishui/Qwen3-ASR-onnx`) cuantizan el decodificador con `quantize_dynamic` de onnxruntime, que convierte las activaciones a uint8 por tensor. En el 0.6B esto no provoca fallos catastróficos, pero degrada la precisión: el CER en mandarín con acento de Taiwán pasa del 5,36 % en fp32 al 6,99 % en int8. La reponderación de mccma recupera prácticamente la precisión fp32 (5,32 %) manteniendo el tamaño reducido.

El resultado es un paquete de 0,9 GB con licencia Apache-2.0, pensado para despliegue en CPU mediante sherpa-onnx, con soporte de chino y inglés y una velocidad de entre 7 y 10 veces tiempo real en CPU con 4 hilos. Es relevante para quienes necesitan ASR ligero, offline y de bajo coste computacional sin renunciar a la precisión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder-decoder para reconocimiento del habla), exportada a ONNX |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decodificador: MatMulNBits 8 bits (bloque 128, simétrico, accuracy_level=4) y tabla de embeddings (Gather) 4 bits (bloque 128); encoder en int8; frontend convolucional sin cuantizar |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx + decoder.q8a4g4.onnx.data) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-ASR-0.6B, un sistema de reconocimiento automático del habla de la familia Qwen3 con arquitectura encoder-decoder. La conversión a ONNX separa el pipeline en tres componentes: un frontend convolucional (`conv_frontend.onnx`, 44 MB) que procesa el audio de entrada, un encoder cuantizado a int8 (`encoder.int8.onnx`, 182 MB) y un decodificador (`decoder.int8.onnx` más su fichero de datos `decoder.q8a4g4.onnx.data`, 697 MB). El tokenizer se distribuye en formato BPE (merges.txt, vocab.json, tokenizer_config.json).

La innovación técnica de este repositorio está en la recuantización del decodificador. En lugar de `quantize_dynamic`, que cuantiza activaciones a uint8 por tensor, se aplica `MatMulNBits` de 8 bits con bloque de 128 y simetría para los pesos de las MatMul, y 4 bits con bloque 128 para la tabla de embeddings (operación Gather). El opset por defecto se fija en 17. El grafo se nombra `decoder.int8.onnx` para que los cargadores existentes lo encuentren, aunque sus pesos reales estén en `decoder.q8a4g4.onnx.data`, que debe permanecer junto a él con ese nombre exacto. Requiere onnxruntime >= 1.20 y se ha probado con sherpa-onnx 2.0.1 (onnxruntime 1.28.2). No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en chino e inglés.
- Transcripción de audio con acentos regionales, incluido mandarín de Taiwán, con CER cercano al del modelo fp32.
- Procesamiento por lotes offline mediante `OfflineRecognizer` de sherpa-onnx.
- Inferencia en CPU sin necesidad de GPU, con velocidad de 7 a 10 veces tiempo real con 4 hilos.
- Integración en pipelines de sherpa-onnx para aplicaciones de voz en producción.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio conversacional (evaluado en SpeechIO con CER del 3,96 %) y puede ejecutarse en servidores sin GPU, lo que abarata el procesamiento por lotes de grabaciones largas.
- Subtitulado de vídeo en chino e inglés: la velocidad de 7-10x tiempo real en CPU permite generar subtítulos en tiempo casi real en un portátil o servidor modesto.
- Asistentes de voz embebidos: al ser un paquete ONNX de 0,9 GB con inferencia CPU, cabe en dispositivos de borde o en contenedores ligeros sin acelerador dedicado.
- Dictado y accesibilidad: integración en aplicaciones de escritorio o web mediante sherpa-onnx para convertir voz en texto en local, sin enviar audio a la nube.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones en mandarín e inglés para extracción de métricas y búsqueda de texto completo.
- Investigación en ASR: base reproducible para comparar esquemas de cuantización (int8 dinámico frente a solo pesos de 8 bits) sobre el mismo modelo.
- Sistemas de transcripción multilingüe zh/en en entornos con restricciones de red, al funcionar completamente offline.

## Benchmarks y rendimiento

Resultados de CER (%) en chino sobre dos conjuntos de 300 enunciados, y velocidad en CPU con 4 hilos:

| Metrica | int8 común | Este repo | fp32 |
|---|---|---|---|
| cv_zhtw (CER %) | 6,99 | 5,32 | 5,36 |
| speechio02 (CER %) | 3,98 | 3,96 | 3,84 |
| Velocidad (x tiempo real, cv_zhtw / speechio02) | 10x / 7x | 10x / 7x | 5x / 3x |
| Tamano del decodificador | 756 MB | 697 MB | 3,0 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el paquete completo ocupa 0,9 GB en disco y el decodificador 697 MB.
- GPU: no se documenta soporte GPU en esta conversión; está orientada a CPU mediante sherpa-onnx.
- Cabe en cualquier equipo de consumo: la inferencia se ha medido en CPU con 4 hilos, sin requisitos de GPU.
- Despliegue: sherpa-onnx (versión probada 2.0.1) con onnxruntime >= 1.20; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: 10x tiempo real en cv_zhtw y 7x en speechio02 con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER cv_zhtw | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (Qwen3-ASR-0.6B q8) | 0,6B | no disponible | 5,32 | Apache-2.0 | ONNX |
| Qwen3-ASR-0.6B int8 común | 0,6B | no disponible | 6,99 | Apache-2.0 | ONNX |
| Qwen3-ASR-0.6B fp32 | 0,6B | no disponible | 5,36 | Apache-2.0 | ONNX |
| mccma/sherpa-onnx-qwen3-asr-1.7B-q8 | 1,7B | no disponible | no disponible | Apache-2.0 | ONNX |

La comparación con el paquete int8 común y con fp32 procede de las tablas del propio autor. El repositorio hermano de 1,7B se menciona como referencia, pero no se aportan sus métricas en esta información.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no se documentan otros idiomas.
- Es una redistribución cuantizada, no un modelo entrenado: la precisión depende del modelo base y del esquema de cuantización.
- El decodificador usa 4 bits para la tabla de embeddings, lo que puede introducir degradaciones en vocabulario poco frecuente no medidas en los conjuntos de prueba.
- El fichero `decoder.q8a4g4.onnx.data` debe mantenerse junto a `decoder.int8.onnx` con el nombre exacto; renombrarlo rompe la carga.
- Requiere onnxruntime >= 1.20; versiones anteriores pueden no cargar el grafo.
- No se han publicado evaluaciones en inglés ni en dominios distintos de los dos conjuntos de prueba (Common Voice zh-TW y SpeechIO).
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o acentos no representados, sin datos publicados al respecto.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-0.6B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mccma/sherpa-onnx-qwen3-asr-0.6B-q8-2026-12-11
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio hermano 1.7B con la documentación completa: https://huggingface.co/mccma/sherpa-onnx-qwen3-asr-1.7B-q8-2026-12-10
- Paquete int8 de referencia: https://huggingface.co/csukuangfj2/sherpa-onnx-qwen3-asr-0.6B-int8-2026-03-25
