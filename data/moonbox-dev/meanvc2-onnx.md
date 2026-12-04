# moonbox-dev/MeanVC2-ONNX

## Resumen

MeanVC2-ONNX es una compilación en formato ONNX del modelo MeanVC2, desarrollado originalmente por ASLP-lab y empaquetado por moonbox-dev para su uso en dispositivos mediante ONNX Runtime (CPU, CUDA y DirectML). Se trata de un sistema de conversión de voz zero-shot en streaming: reescribe una grabación de audio con la voz de unos pocos segundos de referencia, preservando las palabras y el ritmo del audio original, con salida a 16 kHz.

El modelo resuelve el problema de la conversión de voz (voice conversion) en tiempo real sin necesidad de entrenamiento por hablante: basta con un clip corto de referencia para transferir el timbre. Su relevancia radica en que ofrece una implementación portable (ONNX) del modelo original en PyTorch, con cuantización int8 y presets de baja latencia (chunks de 40 ms y 120 ms), lo que lo hace apto para despliegue en entornos sin GPU dedicada o con GPU de consumo.

El paquete incluye seis grafos ONNX (dos codificadores de contenido, dos DiT, un codificador de hablante y un vocoder) más un script `pipeline.py` en numpy que reproduce la conversión end-to-end oficial con 3 pasos de mean-flow por chunk. El repositorio ocupa 0,6 GB y la licencia combina Apache 2.0 y CC BY-SA 3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de contenido FastU2++ (streaming) + DiT (mean-flow, 18M parámetros) + vocoder Vocos + codificador de hablante WavLM-Large + ECAPA-TDNN |
| Parámetros totales | no disponible (DiT: 18M; codificador de hablante: no disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por chunks de 40 ms o 120 ms con 40 ms de look-ahead) |
| Tipos de cuantización | int8 weight-only (per-output-channel) para speaker, DiT y vocoder; codificadores de contenido en fp32 |
| Idiomas soportados | no disponible (el benchmark usa inglés y chino) |
| Licencia | apache-2.0-and-cc-by-sa-3.0 |
| Formato de pesos | ONNX (grafos separados por precisión y preset) |

## Arquitectura y entrenamiento

MeanVC2 es un sistema de conversión de voz zero-shot en streaming compuesto por varias etapas. El codificador de contenido FastU2++ procesa ventanas de fbank Kaldi de 80 bins en modo streaming, manteniendo cachés de atención y convolución entre pasos. El núcleo generativo es un DiT (Diffusion Transformer) de 18M parámetros que opera con mean-flow en tres pasos (t = 1, 2/3, 1/3, 0) y mantiene una memoria de timbre; trabaja sobre chunks con frames de look-ahead y cachés KV. La identidad del hablante se extrae con WavLM-Large + ECAPA-TDNN, y la síntesis final la realiza el vocoder Vocos hasta el espectro, con la STFT inversa (640 puntos, hop 160) ejecutada en numpy.

La compilación ONNX no aporta datos nuevos sobre el entrenamiento del modelo original: no se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica del paquete es la exportación a ONNX con cuantización int8 selectiva: los pesos de contenido se mantienen en fp32 porque la cuantización int8 de esos pesos degrada el CER en chino en unos 3 caracteres porcentuales (29,2 % frente al 22,9 % del original en el preset de 120 ms). El pipeline en numpy reproduce el script oficial `src/infer/infer_e2e.py` y permite resultados deterministas con semilla, aunque no idénticos a los de PyTorch con la misma semilla.

## Capacidades

- Conversión de voz zero-shot: reescribe un audio fuente con el timbre de un clip de referencia de pocos segundos.
- Streaming: procesamiento por chunks de 120 ms (con 40 ms de look-ahead, preset recomendado para calidad) o de 40 ms (menor latencia).
- Preservación de contenido: mantiene las palabras y el timing del audio original.
- Salida de audio a 16 kHz.
- Multilingüe en el benchmark (inglés y chino), aunque los idiomas soportados no se detallan.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- Inferencia determinista con semilla en el pipeline numpy.
- No incluye el runner en tiempo real oficial (`runtime/run_rt.py`), pero los grafos son las mismas funciones de paso que este invoca.
- No se documentan tool calling, agentes ni visión.

## Casos de uso

- Anonimización de voz en grabaciones: convertir un audio con datos personales a la voz de un hablante de referencia para proteger la identidad del interlocutor, manteniendo el contenido y el ritmo intactos.
- Doblaje y localización de contenido: reutilizar una voz de referencia para revestir locuciones en otro idioma o registro, con la ventaja de que no requiere entrenamiento por hablante.
- Prototipado de asistentes de voz personalizados: integrar el pipeline ONNX en aplicaciones de escritorio o móviles con ONNX Runtime para dar a un TTS o a un asistente una voz consistente a partir de un clip corto.
- Investigación en conversión de voz: usar los grafos exportados como referencia reproducible para comparar precisión int8 frente a fp32 y medir el impacto en WER, CER, similitud de hablante y DNSMOS.
- Despliegue en dispositivos sin GPU: ejecutar en CPU con el preset de 120 ms, donde el benchmark reporta valores de calidad prácticamente idénticos al modelo original.
- Pruebas de latencia en producción: emplear el preset de 40 ms para escenarios interactivos donde la latencia importa más que la calidad máxima, con RTF de 0,89 en CUDA.
- Generación de datasets de voz aumentados: crear variantes de un mismo contenido con distintas voces de referencia para entrenar o evaluar otros sistemas de audio.

## Benchmarks y rendimiento

Resultados del benchmark de moonbox-dev sobre su conjunto de conversión de voz (LibriSpeech en inglés y AISHELL-1 en chino, cada uno convertido a una voz objetivo inglesa y otra china), comparando con el modelo original en PyTorch:

| Preset | Métrica | MeanVC2-ONNX int8 | Original PyTorch |
|---|---|---|---|
| 120 ms | WER / CER | 3,2 % / 22,9 % | 3,2 % / 22,9 % (CPU) |
| 120 ms | Similitud de hablante (EN / ZH) | 0,929 / 0,914 | 0,929 / 0,906 |
| 120 ms | DNSMOS (EN / ZH) | 3,36 / 3,26 | 3,34 / 3,26 |
| 120 ms | RTF (CUDA) | 0,32 | no disponible |
| 40 ms | WER / CER | 4,2 % / 10,4 % | 4,2 % / 10,4 % |
| 40 ms | Similitud de hablante (EN / ZH) | 0,922 / 0,886 | 0,921 / 0,879 |
| 40 ms | DNSMOS (EN / ZH) | 3,03 / 3,06 | 3,10 / 3,09 |
| 40 ms | RTF (CUDA) | 0,89 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,6 GB y la carpeta int8 pesa 0,55 GB, por lo que la inferencia en int8 debería caber holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; el benchmark reporta RTF en CUDA (0,32 con 120 ms y 0,89 con 40 ms) sin indicar la GPU empleada.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido de los grafos int8, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU), onnxruntime-gpu (CUDA) y DirectML. Requiere numpy, onnxruntime u onnxruntime-gpu, soundfile y soxr.
- Latencia y throughput: RTF de 0,32 en CUDA con el preset de 120 ms y de 0,89 con el de 40 ms; no se reportan cifras para CPU.
- No se incluye el runner de tiempo real oficial con micrófono y vocoder con cross-fade.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunks | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeanVC2-ONNX (este) | DiT 18M + codificadores | chunks de 40/120 ms | ONNX | Apache 2.0 + CC BY-SA 3.0 | Hugging Face |
| MeanVC2 (original) | mismos que el ONNX | mismos presets | PyTorch | no disponible | Hugging Face (ASLP-lab) |
| Otros sistemas de voice conversion zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo original del que deriva; no se detallan alternativas de la misma categoría con parámetros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- La cuantización int8 de los pesos de contenido degrada el CER en chino (29,2 % frente a 22,9 %), por lo que esos pesos se mantienen en fp32; no debe asumirse que todo el modelo es int8.
- El pipeline incluido convierte archivos completos; no incorpora el runner en tiempo real con micrófono ni el vocoder con cross-fade del repositorio oficial.
- Los resultados con semilla son deterministas en numpy pero no coinciden con los de PyTorch con la misma semilla.
- El benchmark se limita a inglés y chino; los idiomas soportados no se documentan.
- No se detallan sesgos conocidos ni tasas de alucinación (concepto propio de modelos de lenguaje, no aplicable directamente aquí).
- La licencia combina Apache 2.0 y CC BY-SA 3.0; es necesario revisar el archivo NOTICE antes de un uso comercial, ya que CC BY-SA impone condiciones de compartir igual.
- El modelo base es de ASLP-lab y esta compilación es una cuantización; la responsabilidad sobre los datos de entrenamiento originales recae en el modelo base.
- No se especifican requisitos mínimos de hardware ni latencias en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/MeanVC2-ONNX
- Modelo base: https://huggingface.co/ASLP-lab/MeanVC2
- Licencia (NOTICE): https://huggingface.co/moonbox-dev/MeanVC2-ONNX/blob/main/NOTICE
- Referencia arXiv: arxiv:2606.09050 (citada en los tags del repositorio)
