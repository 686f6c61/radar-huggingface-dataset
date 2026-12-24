# 0720xxz/rcv-xijinping-voice-clone

## Resumen

Repositorio de clonación de voz publicado por el usuario 0720xxz en Hugging Face, que distribuye un modelo de síntesis de habla con la voz de Xi Jinping. Incluye dos familias de pesos: GPT-SoVITS V2ProPlus (modelo GPT + modelo SoVITS) y RVC v2, además de paquetes `.gsvm` listos para cargar en la aplicación Android GSV Mobile 3.2.1. El autor declara el repositorio como material de investigación defensiva orientado a detección de deepfakes, verificación de identidad vocal, antifraude y seguridad de contenidos.

El modelo no es un LLM ni un modelo multimodal general: es un sistema de text-to-speech con clonación de timbre y conversión de voz. Los pesos ocupan 5,4 GB en el repositorio y se entrenaron sobre grabaciones públicas de discursos segmentadas con VAD y etiquetadas automáticamente con funasr paraformer-zh. La licencia declarada es MIT, aunque el autor añade un aviso de uso que no forma parte de la licencia.

Es relevante ahora por dos motivos: muestra el estado actual de las herramientas open source de clonación de voz (GPT-SoVITS y RVC, con soporte de aceleración NPU en Android) y plantea un caso límite de publicación de modelos que replican la voz de una figura pública real, con implicaciones legales y éticas tanto para quien lo usa como para quien lo aloja.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (decoder GPT autorregresivo + modelo acústico SoVITS) y RVC v2 como modelo independiente de conversión de voz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; depende de la duración de la referencia y de la segmentación en frases) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos completos `.ckpt` y `.pth`, y paquetes `.gsvm` para CPU y para NPU (QNN, `Xi_e12.qnn.gsvm` y `Dplus_e16-pipeline.qnn.gsvm`) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT (con un aviso de uso adicional no incluido en la licencia) |
| Formato de pesos | PyTorch (`.ckpt`, `.pth`), paquetes `.gsvm` para GSV Mobile, WAV de muestra y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El pipeline combina GPT-SoVITS V2ProPlus con RVC v2. GPT-SoVITS utiliza un modelo GPT para predecir tokens acústicos y un modelo SoVITS para la síntesis de forma de onda condicionada por el timbre de referencia; RVC v2 actúa como modelo de conversión de voz extremo a extremo. Los pesos entregados son `wen3-e16.ckpt` (16 epoch) para el módulo GPT y `Xi_e12_s2292.pth` (epoch 12, step 2292) para el módulo SoVITS. El modelo GPT-SoVITS trabaja con características a 32 kHz y RVC a 48 kHz. Para Android se distribuyen paquetes `.gsvm` en variante CPU y en variante QNN para aceleración NPU, que además requieren el archivo compartido `Dplus_e16-pipeline.qnn.gsvm`.

El entrenamiento se realizó sobre grabaciones públicas de discursos, segmentadas con detección de actividad vocal (VAD) y etiquetadas automáticamente con `funasr paraformer-zh`. El conjunto final (v3) contiene 1517 segmentos, frente a 1909 del conjunto de control de otro timbre. El reparto de hardware fue una RTX 4090D de 24 GB (consumo de 5–8 GB durante el entrenamiento) y una A800 de 80 GB para la fase RVC. El entorno emplea torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0 y librosa 0.10.2. No se documenta RLHF, DPO ni ninguna técnica de alineación, y no hay datos sobre el número total de horas o tokens de audio procesados. La evaluación de clonación se limitó a una métrica de similitud con resemblyzer: 0,8206 de similitud coseno en desarrollo (v1) frente a una línea base dentro del mismo locutor de 0,8962.

## Capacidades

- Síntesis de voz en chino a partir de texto (text-to-speech) con el timbre clonado.
- Clonación de voz mediante referencia: paquetes `.gsvm` cargables directamente en GSV Mobile 3.2.1 en CPU, con soporte adicional de NPU vía QNN.
- Conversión de voz (voice conversion) con RVC v2, a 48 kHz.
- Ajuste de velocidad de reproducción en el flujo GPT-SoVITS de escritorio (samples de 0,70, 0,75, 0,80 y 0,85; en modo QNN la síntesis solo admite velocidad 1,0).
- Uso como material de referencia para entrenamiento y validación de detectores de deepfake y sistemas de verificación de identidad vocal.
- No dispone de soporte de tool calling, agentes, razonamiento multimodal, visión, audio general ni capacidades de LLM; es exclusivamente un modelo acústico.

## Casos de uso

- Investigación en detección de deepfakes: usar los WAV de muestra y la salida del modelo como corpus de casos positivos al evaluar clasificadores de audio sintético, con la ventaja de contar con la declaración explícita del autor de que el material es destinado a este fin.
- Evaluación de sistemas de verificación de identidad vocal: medir tasas de falsa aceptación de un sistema antifraude ante una voz clonada de alta similitud, usando la métrica interna del autor (0,8206 de similitud coseno) como referencia de partida.
- Auditoría de contenido en plataformas: construir pruebas de robustez para los mecanismos de etiquetado de contenido sintético obligado por la normativa de deep synthesis.
- Estudio académico sobre clonación con GPT-SoVITS y RVC: comparar el comportamiento del stack V2ProPlus frente a RVC v2 en un mismo timbre, con los pesos y el reporte de entrenamiento `TRAINING_REPORT.md` como base reproducible.
- Validación de despliegue en móvil: probar el rendimiento de inferencia en Android sobre CPU y NPU con los paquetes `.gsvm` y el pipeline QNN, evaluando latencia y estabilidad de GSV Mobile 3.2.1.
- Formación y concienciación sobre fraude por suplantación de voz: demostrar la calidad actual de la tecnología para justificar controles adicionales en procesos de autenticación telefónica.
- Reproducibilidad y trazabilidad de artefactos: el repositorio incluye `SHA256SUMS.txt`, `REPRODUCIBILITY.md` y `GSV-INDEX.md`, útiles para estudios que requieran verificar integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de evaluación es la similitud coseno de resemblyzer (0,8206 en la versión v1 de desarrollo, frente a 0,8962 de la línea base con grabaciones reales del mismo locutor). Los documentos `MODEL_EVALUATION.md` y `EVALUATION_REPORT.md` se citan como marcos de evaluación, pero la model card no aporta más métricas.

## Requisitos de hardware

- Entrenamiento documentado: RTX 4090D de 24 GB (5–8 GB de VRAM ocupada en la fase GPT-SoVITS) y A800 de 80 GB en la fase RVC.
- Inferencia de escritorio con GPT-SoVITS V2ProPlus: no se publica la VRAM exacta de inferencia; el stack requiere instalación aparte del entorno de ejecución y los pesos del repositorio suman 5,4 GB en disco.
- Inferencia en Android: no requiere GPU dedicada; funciona en CPU con los paquetes `.gsvm` y puede acelerarse con NPU QNN en dispositivos compatibles, con la restricción de velocidad 1,0 en modo QNN.
- GPU de consumo: no hay datos de VRAM mínima para inferencia de escritorio; los paquetes móviles están pensados para ejecutarse en el teléfono.
- Opciones de despliegue: aplicación Android GSV Mobile 3.2.1, entorno GPT-SoVITS para escritorio y pipeline RVC v2 como modelo independiente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no tienen sentido para este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | GPT-SoVITS V2ProPlus genérico | RVC v2 genérico |
|---|---|---|---|
| Tipo | Pesos de voz clonada (GPT-SoVITS + RVC) | Framework de TTS con clonación | Framework de conversión de voz |
| Tamaño del repo | 5,4 GB | Depende de los pesos de cada voz | Depende de cada checkpoint |
| Idiomas | Chino | Multilingüe | Multilingüe |
| Licencia | MIT con aviso de uso | MIT (según el proyecto original) | MIT (según el proyecto original) |
| Disponibilidad de pesos | Pública en Hugging Face y GitHub | Pública | Pública |
| Soporte móvil | Paquetes `.gsvm` para GSV Mobile, CPU y NPU | No documentado | No documentado |
| Valoración ética | Voz de persona real identificable; riesgo de suplantación | Uso general | Uso general |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El modelo clona la voz de una persona real identificable, Xi Jinping. El propio autor prohíbe su uso para suplantación, fraude, falsificación de declaraciones o fabricación de información falsa, y advierte de que el mantenimiento del repositorio no implica representación de la persona ni de los titulares de derechos.
- La licencia MIT no restringe por sí misma el uso comercial ni la suplantación; el aviso de uso añadido por el autor no se considera parte de la licencia, lo que deja un margen legal ambiguo para usos no previstos.
- Cualquier audio generado constituye contenido de síntesis profunda y debe etiquetarse de forma visible según la normativa china de deep synthesis y, en la UE, conforme al AI Act.
- Riesgo alto de abuso en fraude telefónico, ingeniería social y desinformación; el repositorio no incluye filtros ni marcas de agua detectables documentadas.
- Sesgos y calidad: solo cubre el idioma chino y se entrenó con 1517 segmentos de discursos públicos, por lo que la generalización fuera de registros formales no está acreditada. La similitud de voz medida (0,8206) queda por debajo de la línea base real (0,8962).
- Sin datos de VRAM para inferencia de escritorio ni de latencia, lo que dificulta estimar costes de despliegue en producción.
- El modo QNN en móvil restringe la síntesis a velocidad 1,0; el ajuste de velocidad solo está documentado en el flujo GPT-SoVITS de escritorio.
- La documentación está íntegramente en chino, y las métricas de evaluación están declaradas como incompletas (el propio autor indica rango L2 a L3 de validación).
- El repositorio tiene 0 descargas y 1 like en la fecha de consulta, sin pipeline declarado ni idioma registrado en los metadatos de Hugging Face, lo que limita el respaldo comunitario del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/0720xxz/rcv-xijinping-voice-clone
- Repositorio GitHub citado en la model card (documentación, WAV de muestra y `SHA256SUMS.txt`): no se proporciona la URL en la información disponible.
- Hugging Face alternativo citado en la model card: https://huggingface.co/0720xxz/XiJinping-RVC-GPT-SoVITS-TTS
- Documentos referenciados en el repositorio: `MODEL_EVALUATION.md`, `TRAINING_REPORT.md`, `EVALUATION_REPORT.md`, `REPRODUCIBILITY.md`, `GSV-INDEX.md`, `GSV-SPEED.txt`, `LICENSE`.
- Proyectos base mencionados: GPT-SoVITS V2ProPlus, RVC v2, funasr paraformer-zh, resemblyzer, GSV Mobile 3.2.1.
