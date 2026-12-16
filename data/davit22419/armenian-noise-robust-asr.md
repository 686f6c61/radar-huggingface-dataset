# Davit22419/armenian-noise-robust-asr

## Resumen

El repositorio `Davit22419/armenian-noise-robust-asr` contiene un checkpoint de FRCRN (Fast Residual Convolutional Recurrent Network) afinado para actuar como etapa de mejora de voz (denoising) previa a un sistema de reconocimiento automático del habla (ASR) en armenio. No es un modelo ASR autónomo, sino un componente acoplado a un backbone congelado NVIDIA FastConformer Hybrid, que se mantiene sin cambios.

El objetivo es reducir el impacto del ruido ambiental en la transcripción de armenio, un idioma de bajos recursos donde los modelos ASR disponibles degradan notablemente en condiciones acústicas adversas. El autor es Davit Kirakosyan, en el marco de un proyecto final de Armenian Code Academy.

El entrenamiento se realizó sobre aproximadamente 60 horas de voz en armenio con aumento de datos mediante 15 tipos de ruido, optimizando una pérdida CTC. El checkpoint publicado corresponde al paso 270. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (denoiser) acoplado a NVIDIA FastConformer Hybrid (ASR backbone congelado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; el checkpoint se carga junto con FastConformer) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Por un lado, FRCRN es una red convolucional-recurrente diseñada para mejora de voz, que estima una máscara compleja (CIRM) sobre el espectrograma a 16 kHz para suprimir ruido. Por otro, el backbone ASR es NVIDIA FastConformer Hybrid, un modelo de reconocimiento con atención y convolución, que se mantiene congelado durante el ajuste.

El entrenamiento se centró en el módulo de mejora: se optimizó la pérdida CTC del pipeline completo sobre aproximadamente 60 horas de voz en armenio, con aumento de datos mediante 15 tipos de ruido distintos. El checkpoint publicado corresponde al paso 270. No se han documentado en la información disponible detalles sobre el dataset de validación, el esquema de tasas de aprendizaje ni si hubo etapas adicionales de fine-tuning del backbone.

## Capacidades

- Mejora de voz (speech enhancement) para audio en armenio antes de la transcripción.
- Integración con el backbone NVIDIA FastConformer Hybrid para ASR en armenio.
- Robustez frente a ruido ambiental gracias al entrenamiento con 15 tipos de ruido.
- Procesamiento de audio a 16 kHz (frecuencia de muestreo del modelo FRCRN base).
- No incluye capacidades de visión, tool calling, agentes ni razonamiento multi-paso.
- No es un modelo de generación de texto ni un ASR autónomo: requiere el backbone FastConformer para producir transcripciones.

## Casos de uso

- Transcripción de audio en armenio en entornos ruidosos: el checkpoint actúa como etapa previa de denoising que alimenta al FastConformer, mejorando la precisión en grabaciones con ruido de fondo como tráfico, oficina o espacios públicos.
- Atención al cliente telefónica en armenio: permite procesar llamadas con calidad de línea degradada antes de la transcripción, reduciendo errores en la extracción de información.
- Subtitulado y archivado de contenido audiovisual en armenio: el pipeline de mejora más ASR se puede aplicar a grabaciones de programas, entrevistas o vídeos con música y ruido ambiental.
- Sistemas de dictado y notas de voz en armenio: mejora la transcripción de audio capturado con micrófonos de consumo en condiciones no controladas.
- Investigación en ASR de bajos recursos: sirve como punto de partida para experimentar con mejora de voz acoplada a ASR en armenio y otros idiomas con escasez de datos.
- Evaluación de robustez de ASR: permite medir la degradación de un sistema FastConformer en armenio con y sin la etapa de denoising, útil para analizar el impacto del ruido en el reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. El repositorio ocupa 0,1 GB, pero el pipeline completo incluye el backbone FastConformer Hybrid, cuyos requisitos de memoria no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el autor enlaza el código de entrenamiento en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Davit22419/armenian-noise-robust-asr | Denoiser FRCRN + FastConformer congelado | Armenio (hy) | Apache 2.0 | Hugging Face |
| nvidia/stt_hy_fastconformer_hybrid_large_pc | ASR FastConformer Hybrid | Armenio (hy) | no disponible en la información | Hugging Face |
| iic/speech_frcrn_ans_cirm_16k | Denoiser FRCRN base | Multilingüe (genérico) | no disponible en la información | ModelScope |

La comparativa se limita a los modelos base enlazados por el autor. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo ASR autónomo: requiere el backbone NVIDIA FastConformer Hybrid para producir transcripciones.
- Solo cubre armenio (hy); no se ha validado en otros idiomas.
- El entrenamiento se realizó con aproximadamente 60 horas de audio, un volumen reducido que puede limitar la generalización a dominios y acentos no representados.
- El checkpoint corresponde al paso 270; no se documenta si es el mejor checkpoint o un punto intermedio.
- No se han publicado métricas de evaluación (WER, PESQ, SI-SDR u otras), por lo que no es posible verificar la mejora real frente al modelo base.
- Riesgo de sesgo hacia los 15 tipos de ruido usados en el aumento de datos; el rendimiento con ruidos no vistos no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el pipeline completo depende de las licencias de los modelos base (FRCRN y FastConformer), que no se detallan en la información disponible.
- No se documentan requisitos de hardware ni opciones de despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Davit22419/armenian-noise-robust-asr
- Código fuente: https://github.com/kirakosyan04/armenian-noise-robust-asr
- Modelo base FRCRN: https://modelscope.cn/models/iic/speech_frcrn_ans_cirm_16k
- Modelo base FastConformer: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
