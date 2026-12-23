# jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real50

## Resumen

SraVaani SGGS Kirtan KL Stems es un modelo de reconocimiento automático de voz (ASR) especializado en *kirtan* y *paath* del Sri Guru Granth Sahib (SGGS), desarrollado por el usuario jssaluja. Se trata de un *fine-tuning* del modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, entrenado mediante destilación de conocimiento (*knowledge distillation*) usando una copia congelada del propio modelo base como profesor. El objetivo es hacer el modelo robusto frente a grabaciones reales de kirtan con música e instrumentos, sin necesidad de ejecutar un separador de fuentes (como BS-RoFormer) en tiempo de inferencia.

La arquitectura subyacente es FastConformer con cabeza CTC, con 433.489.503 parámetros entrenables, orientada a una única lengua: panyabí (código `pa`). El modelo se entrenó durante 8 épocas con un esquema de aumento de datos que incluye reverberación de sala, variación de tono, desplazamiento de volumen y mezclas reales con instrumentos, logrando mejoras notables en la versión con reverberación de sala simulada respecto al modelo profesor, manteniendo un rendimiento excelente en paath limpio (WER del 1,09 % en validación).

El modelo es relevante porque aborda un problema específico y difícil: transcribir canto religioso con acompañamiento instrumental y acústica de gurdwara, donde los modelos ASR convencionales fallan gravemente. Su enfoque de destilación con aumento de datos realistas permite desplegar un único modelo sin pipeline de separación de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza CTC (destilación de conocimiento) |
| Parametros totales | 433.489.503 (parámetros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `final/model.pt`; exportación a ONNX y Core ML) |
| Idiomas soportados | panyabí (`pa`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`), compatible con `final/gurbani_512.model`, exportable a ONNX y Core ML |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer con cabeza CTC, una arquitectura de transformer convolucional optimizada para ASR. Se parte del modelo base `jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first` y se realiza un *fine-tuning* con destilación de conocimiento: una copia congelada del modelo base actúa como profesor, que escucha voces separadas con BS-RoFormer más 0,25 de instrumentos en seco, mientras que el estudiante escucha la grabación real en el 50 % de los clips de kirtan (aprendiendo la separación implícitamente) y una versión con reverberación de sala más fuerte en el resto. La pérdida combina KL con el profesor, L1 en el encoder y pérdida CTC (`kl=0.5`, `ctc=1`, `enc=1`, con cabezas auxiliares `base_head` y `first_head` a 0,3).

El entrenamiento utilizó 2.637 *stems* de kirtan core y 40.609 de Sukhpal no-raag, con un 50/50 por lote. Los datos aumentados incluyen reverberación de sala (media y grande), desplazamiento de tono de +2 semitonos, filtrado de banda telefónica, variación de volumen de ±6 dB y ganancia de instrumentos uniforme entre 1,1 y 1,4 (las voces nunca más de 5 dB por debajo de los instrumentos). Se aplicó *replay* con un 25 % de paath hablado limpio (3.000 clips) y un 2,5 % de música (311 clips). El optimizador fue AdamW con `lr=1e-05`, warmup y cosine, 8 épocas, 500 pasos por época y `batch_size=8`. Se descartaron clips cuando el NCER del profesor superaba el 10 % en su versión limpia o el 80 % en la versión del estudiante.

## Capacidades

- Reconocimiento automático de voz en panyabí para textos del Sri Guru Granth Sahib (paath y kirtan).
- Transcripción de canto religioso con acompañamiento instrumental (kirtan), sin requerir separador de fuentes en inferencia.
- Robustez frente a reverberación de sala de gurdwara (simulada en entrenamiento, con mejora sustancial respecto al profesor en la versión *fixed hall*).
- Supresión de texto en clips exclusivamente musicales: 0 de 81 clips de música held-out generaron texto.
- Salida con métricas NCER y CCER (eliminación de matras y espacios), lo que indica un postprocesado orientado a la evaluación de texto gurmukhi.
- Exportación a ONNX y Core ML para despliegue en dispositivos.
- Compatibilidad con `final/gurbani_512.model` y `export_sravaani_onnx.py`.

## Casos de uso

- Transcripción de kirtan en directo: el modelo procesa grabaciones de gurdwara con instrumentos y reverberación sin necesidad de un separador de fuentes previo, gracias al entrenamiento con mezclas reales y aumento de sala.
- Digitalización de archivos de paath: con un WER del 1,09 % en validación de paath limpio, es adecuado para transcribir grabaciones de recitación con alta fidelidad.
- Subtitulado automático de vídeos de kirtan: la robustez frente a música e instrumentos permite generar subtítulos en panyabí de actuaciones grabadas en salas con acústica real.
- Búsqueda y indexación de contenido religioso: la transcripción de archivos de audio permite indexar y buscar pasajes del SGGS dentro de grandes colecciones de kirtan y paath.
- Aplicaciones móviles de devoción: la exportación a Core ML y ONNX facilita el despliegue en dispositivos con recursos limitados para transcripción en tiempo real o diferido.
- Evaluación y control de calidad de grabaciones: las métricas NCER/CCER y la supresión de texto en clips musicales permiten filtrar automáticamente grabaciones que contienen solo música.
- Investigación en ASR de bajos recursos: el esquema de destilación con aumento de datos realistas y *replay* de paath es replicable para otras lenguas y dominios religiosos.

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial (2246 clips; el profesor es el modelo base, el estudiante es la época 7):

| Split | Clips | WER | CER | NCER | CCER | Music clips with text |
|:--|--:|--:|--:|--:|--:|--:|
| Overall | 2246 | 0.1383 | 0.0457 | 0.0323 | 0.0524 | - |
| Paath | 1569 | 0.1280 | 0.0389 | 0.0233 | 0.0449 | - |
| Kirtan | 677 | 0.2000 | 0.0867 | 0.0850 | 0.0965 | - |
| Music | 81 | - | - | - | - | 0 (0.00%) |

Comparativa profesor (modelo base) frente a estudiante (época 7) en test:

| Set | Clips | Teacher WER / CER / nCER | Student WER / CER / nCER |
|---|---:|---|---|
| Kirtan (official) | 677 | 18.43% / 7.77% / 7.72% | 20.00% / 8.67% / 8.50% |
| Kirtan (official), fixed hall version | 677 | 48.58% / 25.55% / 27.98% | 44.51% / 23.18% / 25.09% |
| Paath (official) | 1569 | 12.15% / 3.59% / 1.98% | 12.80% / 3.89% / 2.33% |
| Paath (official), fixed hall version | 1569 | 53.11% / 25.30% / 27.01% | 39.49% / 16.74% / 17.17% |
| Held-out music (non-empty outputs) | 81 | 0 | 0 |

Mejor época (menor NCER medio de dev, real + hall, paath mantenido): época 7.

- Kirtan dev (400 clips, vídeos core-kirtan nunca entrenados): WER 3,29 %, nCER 0,75 %.
- Mismos clips, versión *fixed hall* (ganancia 1,3, reverberación): WER 24,10 %, nCER 10,56 %.
- Paath val (200 clips): WER 1,09 %, nCER 0,12 % (v5: 0,05 %); versión *fixed hall* nCER 1,35 % (v5: 3,31 %).

Histórico de épocas (resumen):

| Epoch | Train loss | Helped clips | Dropped clips | Dev kirtan nCER | Dev hall nCER | Paath val WER | Paath val nCER | Paath hall nCER | Paath kept | Music |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.0310 | 22.9% | 5.0% | 0.55% | 12.74% | 1.01% | 0.14% | 1.91% | yes | 0/81 |
| 2 | 0.8371 | 21.3% | 5.2% | 0.86% | 12.70% | 1.01% | 0.12% | 1.68% | yes | 0/81 |
| 3 | 0.7232 | 23.5% | 5.2% | 0.70% | 11.75% | 0.85% | 0.07% | 1.77% | yes | 0/81 |
| 4 | 0.6789 | 23.6% | 4.7% | 0.69% | 11.85% | 1.01% | 0.09% | 1.63% | yes | 0/81 |
| 5 | 0.6136 | 22.5% | 5.1% | 0.74% | 11.85% | 1.01% | 0.07% | 1.51% | yes | 0/81 |
| 6 | 0.5921 | 23.0% | 5.5% | 0.79% | 11.04% | 1.16% | 0.19% | 1.44% | no | 0/81 |
| 7 | 0.5556 | 23.0% | 4.6% | 0.75% | 10.56% | 1.09% | 0.12% | 1.35% | yes | 0/81 |
| 8 | 0.5478 | 21.2% | 5.0% | 0.76% | 10.46% | 1.09% | 0.17% | 1.28% | no | 0/81 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 433 millones de parámetros, en FP32 ocuparía aproximadamente 1,7 GB de pesos, y en FP16 alrededor de 0,9 GB, más activaciones y buffers de audio.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo cabe en GPUs de consumo (RTX 3060/4090) y en aceleradores como A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (433 M de parámetros).
- Opciones de despliegue: el repositorio menciona compatibilidad con `final/gurbani_512.model` y scripts `export_sravaani_onnx.py` para exportación a ONNX y Core ML. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base del que deriva (`jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`) actúa como referencia directa y se incluye en la tabla de benchmarks anterior. No se han identificado en la información disponible alternativas de la misma categoría (ASR en panyabí para kirtan/paath) con datos comparables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- El modelo está especializado exclusivamente en panyabí (`pa`) y en el dominio del SGGS (paath y kirtan); no se ha evaluado en otros idiomas ni en habla general.
- En kirtan oficial (sin reverberación simulada) el estudiante es ligeramente peor que el profesor (WER 20,00 % frente a 18,43 %); la mejora se concentra en la versión con reverberación de sala.
- En paath oficial el estudiante también es ligeramente peor que el profesor (WER 12,80 % frente a 12,15 %; nCER 2,33 % frente a 1,98 %).
- El rendimiento en condiciones de reverberación de sala sigue siendo limitado (WER 44,51 % en kirtan y 39,49 % en paath en la versión *fixed hall*), aunque mejor que el profesor.
- La evaluación de la versión *fixed hall* se realizó con reverberación simulada, no grabada en una sala real; el rendimiento en salas reales puede diferir.
- El modelo se entrenó con clips de colecciones específicas (Fremont, Sidak, AKJ) que se dejaron tal cual se grabaron; el sesgo hacia esas fuentes puede afectar a la generalización.
- Riesgo de alucinación en clips musicales: aunque en el conjunto held-out de música no generó texto (0/81), no hay garantía fuera de ese conjunto.
- El repositorio ocupa 7,0 GB, lo que incluye checkpoints y artefactos de entrenamiento; el peso de inferencia es menor.
- No se han publicado datos de latencia, throughput ni requisitos de hardware detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-43246-epochs-8-dev-400-heads-base-first-fused-real50
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Plan de entrenamiento mencionado: `KIRTAN_ROBUST_SRAVAANI_PLAN.md` en `jsaluja/gurbani-asr-tools` (repositorio no enlazado en la información proporcionada)
- Script de exportación mencionado: `export_sravaani_onnx.py` (no enlazado en la información proporcionada)
- Script de aumento de datos mencionado: `kirtan_augment.py` (no enlazado en la información proporcionada)
