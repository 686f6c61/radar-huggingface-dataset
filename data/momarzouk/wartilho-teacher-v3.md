# MoMarzouk/Wartilho-Teacher-V3

## Resumen

Wartilho-Teacher-V3 es un modelo de reconocimiento automático de voz (ASR) especializado en recitación coránica en árabe con evaluación de *tajweed* (reglas de recitación). Lo desarrolla el usuario de Hugging Face MoMarzouk y se construye a partir del backbone preentrenado `facebook/w2v-bert-2.0` (licencia MIT), afinado sobre el conjunto de datos propio `MoMarzouk/Wartilho-V3-Quran`, que reúne aproximadamente 1.089 horas de audio de 53 recitadores verificados de la tradición Hafs (hombres, mujeres y niños).

El modelo se presenta como la etapa 1A ("Stage 1A Phonetic Backbone — Frozen") de una familia mayor: actúa como encoder congelado de unos 600 millones de parámetros y un *hop* de 20,0 ms que alimenta al modelo posterior `MoMarzouk/Wartilho-Teacher-V4` (V4.1-WaqfV2). Su relevancia radica en que ofrece una base fonética especializada en árabe coránico con métricas de error fonético muy bajas (PER de 0,69 % en validación diversa y 0,99 % en PER de fonemas), algo poco común en modelos ASR genéricos para esta variante lingüística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec-BERT 2.0 (transformer sobre representaciones de audio) |
| Parámetros totales | ~600 M (encoder congelado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hop de 20,0 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (recitación coránica, tradición Hafs) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0`, un backbone de tipo Wav2Vec-BERT 2.0 que combina extracción de características convolucionales con un transformer sobre representaciones de audio autosupervisadas. Sobre esa base se ha realizado un ajuste supervisado para transcripción fonética de recitación coránica, con un *hop* de 20,0 ms.

El entrenamiento se hizo "100 % from-scratch" en la tarea coránica, es decir, sin reutilizar pesos afinados de otros modelos ASR, usando el dataset `MoMarzouk/Wartilho-V3-Quran` (~1.089 horas, 53 recitadores Hafs verificados: hombres, mujeres y niños). El checkpoint publicado corresponde al paso 16.000 con media móvil exponencial (EMA). No se detalla en la información disponible el uso de RLHF, DPO ni la composición exacta del dataset más allá del número de horas y recitadores.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe coránico con transcripción fonética.
- Evaluación de *tajweed* (reglas de recitación) implícita en la tarea de transcripción fonética.
- Detección de errores de pronunciación a nivel de fonema (métrica Phone PER).
- Manejo de múltiples voces: recitadores adultos masculinos, femeninos y voces infantiles.
- Actúa como encoder congelado para modelos posteriores de la familia (V4 / V4.1-WaqfV2).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Evaluación automática de recitación coránica: el modelo transcribe fonéticamente el audio del alumno y compara contra la recitación de referencia para señalar errores de pronunciación y *tajweed*, aprovechando su PER de fonemas de 0,99 %.
- Plataformas de aprendizaje de *tajweed*: integración como motor de corrección en aplicaciones educativas que dan retroalimentación en tiempo real al estudiante sobre versos recitados.
- Control de calidad de grabaciones coránicas: verificación automática de que una grabación cumple las reglas Hafs antes de publicarla en una biblioteca de audio.
- Segmentación y alineación fonética de audio coránico: uso del encoder con *hop* de 20,0 ms para alinear texto y audio en corpus de recitación.
- Investigación en ASR de árabe dialectal y clásico: base congelada para experimentos de *fine-tuning* en variantes cercanas del árabe.
- Detección de recitadores o voces: clasificación de características vocales (hombre, mujer, niño) a partir de las representaciones del encoder.
- Construcción de pipelines de evaluación de modelos V4: al servir como backbone congelado, permite reproducir la etapa 1A de la familia Wartilho-Teacher.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| `val_diverse` Studio PER | 0,69 % |
| Phone PER | 0,99 % |
| Paso de entrenamiento | 16.000 (EMA) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un ASR especializado y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2–1,5 GB en FP16 para un encoder de ~600 M de parámetros, más el *overhead* de activaciones y audio; el repositorio ocupa 2,3 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 4 GB o más de VRAM.
- Opciones de despliegue: el checkpoint está en PyTorch (`best_model.pt`), por lo que se carga con `torch`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a ASR).
- Latencia y throughput: no disponibles en la información proporcionada; el *hop* de 20,0 ms indica resolución temporal de 20 ms por fotograma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR árabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wartilho-Teacher-V3 | ~600 M | no disponible (hop 20 ms) | PER 0,69 % / Phone PER 0,99 % (val. propia) | MIT | Hugging Face |
| facebook/w2v-bert-2.0 | ~600 M | no disponible | Base multilingüe, sin especialización coránica | MIT | Hugging Face |
| Whisper large-v3 | ~1.550 M | 30 s de audio | Buen ASR multilingüe, sin evaluación de tajweed | MIT | OpenAI / Hugging Face |
| MMS (Meta) | ~300 M–1 B | variable | ASR multilingüe, árabe incluido, sin tajweed | CC-BY-NC | Hugging Face |

La comparación con Whisper y MMS es aproximada: se trata de modelos ASR generalistas, mientras que Wartilho-Teacher-V3 está especializado en recitación coránica y *tajweed*, por lo que las métricas no son directamente comparables. No se dispone de benchmarks cruzados publicados.

## Limitaciones y advertencias

- Especialización muy estrecha: solo cubre árabe coránico en la tradición Hafs; su rendimiento fuera de ese dominio no está documentado.
- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; su salida es una transcripción fonética.
- Riesgo de alucinación en transcripción: como todo ASR, puede producir fonemas incorrectos ante ruido, acentos no vistos o audio de baja calidad; las métricas de PER son sobre validación propia, no sobre dominios externos.
- Sesgos potenciales: el dataset se limita a 53 recitadores verificados; voces atípicas, dialectos árabes no coránicos o recitadores fuera de Hafs pueden degradar el rendimiento.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del backbone `facebook/w2v-bert-2.0` (también MIT) y del dataset `Wartilho-V3-Quran`, cuya licencia no se detalla en la información disponible.
- Modelo en etapa temprana: el checkpoint corresponde a la etapa 1A congelada de una familia en desarrollo (V4 / V4.1-WaqfV2); su API y su rol pueden cambiar.
- Sin cuantizaciones publicadas: no hay versiones GGUF, ONNX ni int8 documentadas, lo que limita el despliegue en entornos sin PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/MoMarzouk/Wartilho-Teacher-V3
- Backbone base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/MoMarzouk/Wartilho-V3-Quran
- Modelo posterior de la familia: https://huggingface.co/MoMarzouk/Wartilho-Teacher-V4
- Perfil del autor: https://huggingface.co/MoMarzouk
