# mccma/sherpa-onnx-qwen3-asr-1.7B-q8-2026-12-10

## Resumen

Este repositorio contiene una conversión a ONNX del modelo Qwen/Qwen3-ASR-1.7B, un sistema de reconocimiento automático del habla (ASR) desarrollado originalmente por el equipo Qwen de Alibaba. La conversión está empaquetada en el formato de ficheros que espera el reconocedor Qwen3-ASR de sherpa-onnx (a través de `OfflineRecognizer.from_qwen3_asr`), lo que permite ejecutar el modelo en CPU con onnxruntime sin depender de PyTorch. El autor del paquete es el usuario de Hugging Face mccma.

El problema que resuelve esta conversión concreta es la degradación del decodificador en la cuantización int8 dinámica habitual: en la conversión int8 estándar (la de ModelScope `zengshuishui/Qwen3-ASR-onnx`), el decodificador cuantiza las activaciones a uint8 por tensor en tiempo de ejecución, y los valores atípicos de las activaciones de un LLM provocan fallos en un pequeño porcentaje de enunciados cortos (bucles de repetición, salidas vacías, cabeceras de idioma filtradas o JSON inventado). Este repositorio recuantiza solo el decodificador con cuantización de pesos en 8 bits por bloques de 128 valores (`MatMulNBits`) y la tabla de embeddings en 4 bits, manteniendo el resto de ficheros sin cambios.

El resultado es un paquete de 2,3 GB que reduce el CER en chino de 16,27 % a 3,64 % en SpeechIO respecto al int8 habitual, elimina por completo los fallos de salida en 600 enunciados de prueba y es ligeramente más rápido (4x y 6x tiempo real en CPU con 4 hilos), acercándose al modelo fp32 oficial de PyTorch (3,51 % CER) con un decodificador de 1,94 GB frente a los 9,3 GB del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder-decoder para reconocimiento de voz), exportado a ONNX |
| Parámetros totales | 1,7 mil millones (modelo base Qwen3-ASR-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_total_len configurable, 768 en el ejemplo; max_new_tokens 256) |
| Tipos de cuantización | Decodificador: MatMulNBits 8 bits (bloque 128, simétrico, accuracy_level=4) y embeddings Gather 4 bits (bloque 128); encoder int8 dinámico; frontend convolucional sin cuantizar |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx + decoder.q8a4g4.onnx.data, tokenizer/) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-ASR-1.7B, un sistema ASR de tipo encoder-decoder construido sobre la familia Qwen3. La conversión a ONNX separa el pipeline en tres componentes: un frontend convolucional (`conv_frontend.onnx`, 48 MB) que procesa las características acústicas, un encoder cuantizado a int8 dinámico (`encoder.int8.onnx`, 314 MB) y un decodificador basado en transformer (`decoder.int8.onnx`, 894 KB de grafo, con los pesos en `decoder.q8a4g4.onnx.data`, 1,94 GB). El tokenizer se distribuye como ficheros BPE (`merges.txt`, `vocab.json`, `tokenizer_config.json`).

La innovación técnica de este repositorio no está en el entrenamiento (no se ha reentrenado nada; se parte del modelo oficial de Qwen) sino en la estrategia de cuantización del decodificador. En lugar de la cuantización dinámica por tensor de onnxruntime, se aplica `MatMulNBits` de 8 bits con bloques de 128 valores y `accuracy_level=4`, que además coincide con la ruta rápida de MLAS en CPU. La tabla de embeddings (operación Gather) se cuantiza a 4 bits por bloques. El opset se fija en 17 y las nuevas operaciones viven en el dominio `com.microsoft`. Se requiere onnxruntime >= 1.20 (por el soporte de `MatMulNBits` de 8 bits y `GatherBlockQuantized`); el autor lo ha probado con sherpa-onnx 2.0.1 (onnxruntime 1.28.2) y 2.0.4. No se documentan en la información disponible detalles sobre los datos de entrenamiento originales, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en chino e inglés.
- Detección y etiquetado de idioma en la salida (el modelo base emite cabeceras de idioma tipo `language Chinese`).
- Manejo de audio conversacional y de dominio general (los conjuntos de evaluación incluyen entrevistas conversacionales de SpeechIO y Common Voice zh-TW).
- Ejecución en CPU sin GPU gracias a la exportación ONNX y a la cuantización por bloques.
- Integración con sherpa-onnx mediante `OfflineRecognizer.from_qwen3_asr`, con parámetros configurables de longitud total y de tokens nuevos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de entrevistas y audio conversacional: el modelo mantiene un CER de 3,64 % en SpeechIO, un conjunto de entrevistas conversacionales, por lo que es adecuado para generar actas y transcripciones de reuniones en chino con calidad cercana a la del modelo fp32 oficial.
- Subtitulado y postproducción de vídeo en chino e inglés: la velocidad de 4x a 6x tiempo real en CPU con 4 hilos permite procesar lotes de audio en servidores sin GPU, abaratando el coste por hora de audio transcrito.
- Despliegue en dispositivos de borde o entornos sin GPU: al ejecutarse con onnxruntime y sherpa-onnx, puede integrarse en aplicaciones de escritorio, cajas set-top o servidores modestos donde no se dispone de CUDA.
- Atención al cliente por voz: la transcripción fiable de enunciados cortos (el paquete elimina los fallos de salida vacía o de bucle en 600 enunciados de prueba) lo hace apto para pipelines de IVR que necesitan texto limpio antes de pasarlo a un LLM de diálogo.
- Generación de datos de entrenamiento ASR: la baja tasa de errores y la ausencia de cabeceras de idioma filtradas permiten usar las transcripciones como pseudoetiquetas para ajustar modelos más pequeños.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el script `quant_decoder_nbits.py` y los hashes de cada fichero, lo que facilita reproducir la recuantización y comparar el impacto de distintas configuraciones de bits y bloques en el CER.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. CER en chino (%), con texto normalizado (tradicional a simplificado, sin puntuación, numerales en caracteres chinos). Conjuntos de 300 enunciados cada uno; velocidad medida en CPU con 4 hilos.

| Métrica | int8 habitual (ModelScope) | Este repositorio | fp32 oficial (PyTorch) |
|---|---|---|---|
| CER SpeechIO (speechio02) | 16,27 | 3,64 | 3,51 |
| CER Common Voice zh-TW (cv_zhtw) | 3,73 | 3,39 | no disponible |
| Salidas vacías / con cabecera filtrada / en bucle (600 enunciados) | 2 / 48 / 43 | 0 / 0 / 0 | no disponible |
| Velocidad (x tiempo real, speechio02 / cv_zhtw) | 3x / 5x | 4x / 6x | no disponible |
| Tamaño del decodificador | 2,04 GB | 1,94 GB | 9,3 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el paquete está pensado para CPU con onnxruntime; en GPU el consumo sería el del encoder int8 (314 MB) más el decodificador (1,94 GB) y el frontend (48 MB), en torno a 2,5-3 GB de memoria.
- GPU recomendadas: no se documentan; cualquier GPU compatible con onnxruntime (por ejemplo, A100, H100 o RTX 4090) podría ejecutar el grafo, pero el autor solo reporta mediciones en CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos (menos de 3 GB), aunque no hay cifras de rendimiento publicadas en GPU.
- Opciones de despliegue: sherpa-onnx 2.0.1 o 2.0.4 con onnxruntime >= 1.20, mediante `OfflineRecognizer.from_qwen3_asr`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM de texto, no a este pipeline ASR).
- Latencia y throughput: 4x tiempo real en SpeechIO y 6x en Common Voice zh-TW, medido en CPU con 4 hilos y `num_threads=4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER SpeechIO (zh) | Licencia | Formato |
|---|---|---|---|---|---|
| Este repositorio (Qwen3-ASR-1.7B q8) | 1,7 B | no disponible | 3,64 | Apache-2.0 | ONNX (sherpa-onnx) |
| Qwen3-ASR-1.7B int8 estándar (ModelScope `zengshuishui/Qwen3-ASR-onnx`) | 1,7 B | no disponible | 16,27 | Apache-2.0 | ONNX |
| Qwen3-ASR-1.7B fp32 oficial (PyTorch) | 1,7 B | no disponible | 3,51 | Apache-2.0 | PyTorch |

No se dispone en la información proporcionada de datos de otros modelos ASR comparables (por ejemplo, Whisper u otros) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e inglés; no hay soporte documentado para otras lenguas.
- El modelo base es un ASR: no se documentan capacidades de razonamiento, código, matemáticas ni tool calling, por lo que no debe usarse como LLM de propósito general.
- El autor advierte de que la cuantización int8 dinámica del decodificador provoca fallos en un pequeño porcentaje de enunciados cortos; este paquete los elimina en su conjunto de prueba, pero no se garantiza que no aparezcan en otros dominios o acentos.
- El decoder.int8.onnx depende de que `decoder.q8a4g4.onnx.data` permanezca junto a él con ese nombre exacto; renombrar o mover el fichero rompe la carga.
- Requiere onnxruntime >= 1.20 y sherpa-onnx 2.0.1 o 2.0.4; versiones anteriores no soportan `MatMulNBits` de 8 bits ni `GatherBlockQuantized`.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto inventado o repetitivo; el autor documenta bucles de repetición y JSON inventado en la conversión int8 estándar, riesgo que se reduce pero no se elimina por completo.
- Licencia Apache-2.0, que permite uso comercial con atribución; no se documentan restricciones adicionales.
- No hay resultados de benchmarks publicados para GPU ni para otros idiomas distintos del chino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mccma/sherpa-onnx-qwen3-asr-1.7B-q8-2026-12-10
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversión int8 de referencia en ModelScope: `zengshuishui/Qwen3-ASR-onnx` (ruta `model_1.7B/`)
- sherpa-onnx: no se proporciona URL en la información disponible
- onnxruntime: no se proporciona URL en la información disponible
