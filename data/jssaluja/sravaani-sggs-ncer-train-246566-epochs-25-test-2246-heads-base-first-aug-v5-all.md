# jssaluja/sravaani-sggs-ncer-train-246566-epochs-25-test-2246-heads-base-first-aug-v5-all

## Resumen

SraVaani-1.0 (finetune CTC de jssaluja) es un modelo de reconocimiento automático del habla (ASR) en panyabí centrado en discurso religioso sij (Paath y Kirtan). El autor, jssaluja, parte del codificador FastConformer preentrenado ARTPARK-IISc/SraVaani-1.0 y lo adapta mediante un ajuste fino con cabeza CTC y un vocabulario SentencePiece BPE de 512 piezas específico para Gurbani, entrenado sobre un corpus privado de audio de Gurbani en panyabí.

El modelo final es la media de los checkpoints de las épocas 21 a 25 y se decodifica con CTC voraz (greedy). Sobre un conjunto de evaluación de 2246 clips alcanza un WER global de 0,1266 y un CER de 0,0408, con un CER de 0,0285 para letras base y un CER de 0,0263 para primeras letras mediante cabezas auxiliares. En los 92 clips de música sin voz, solo 2 producen texto (2,17 %).

Es relevante porque cubre un dominio muy específico (recitación y canto religioso sij) con un vocabulario adaptado y métricas desglosadas por tipo de contenido (Paath frente a Kirtan), algo poco habitual en modelos ASR multilingües genéricos. El repositorio ocupa 371,2 GB, lo que refleja los múltiples checkpoints y cabezas almacenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) con cabeza CTC |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | panyabí (pan) |
| Licencia | no disponible |
| Formato de pesos | NeMo (library_name: nemo); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo utiliza el codificador FastConformer de ARTPARK-IISc/SraVaani-1.0 como columna vertebral, al que se añade una cabeza CTC y un vocabulario SentencePiece BPE de 512 piezas orientado a Gurbani. La decodificación es CTC voraz. El ajuste fino se realizó durante 25 épocas sobre audio privado de Gurbani en panyabí, y el modelo publicado promedia los pesos de las épocas 21, 22, 23, 24 y 25 para reducir la varianza entre checkpoints.

Además de la cabeza CTC principal, el entrenamiento incluye cabezas auxiliares para letras base y primeras letras, cuyos CER se reportan por separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO; al tratarse de un modelo ASR con objetivo CTC, no se aplican técnicas de alineamiento por preferencias.

## Capacidades

- Reconocimiento automático del habla en panyabí sobre discurso religioso sij (Paath y Kirtan).
- Transcripción con decodificación CTC voraz.
- Vocabulario especializado de 512 piezas BPE adaptado a Gurbani.
- Cabezas auxiliares para letras base y primeras letras, con métricas CER específicas.
- Detección implícita de ausencia de voz: en 90 de 92 clips de música sin voz no genera texto.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción de recitaciones de Paath: el modelo está ajustado específicamente a este dominio y obtiene un WER de 0,1164 y un CER de 0,0347 en el subconjunto Paath de 1569 clips, lo que lo hace adecuado para digitalizar grabaciones litúrgicas.
- Indexación y búsqueda de Kirtan: con un WER de 0,1876 y CER de 0,0776 en los 677 clips de Kirtan, permite generar transcripciones para buscar fragmentos cantados en archivos de audio.
- Archivado de audio religioso sij: el modelo puede procesar lotes de grabaciones para producir texto alineado con el audio y facilitar la catalogación.
- Subtitulado de vídeos de Gurbani: la decodificación CTC voraz y la baja tasa de falsos positivos en música (2,17 %) permiten generar subtítulos con menos alucinaciones en pasajes musicales.
- Investigación lingüística y filológica: las cabezas auxiliares de letras base y primeras letras, con CER de 0,0266 y 0,0263, permiten estudiar la precisión ortográfica en textos de Gurbani.
- Filtrado de contenido musical en pipelines de ASR: al escribir texto en solo 2 de 92 clips musicales, el modelo sirve para descartar segmentos sin voz en flujos de transcripción.
- Evaluación comparativa de modelos ASR en panyabí: las métricas por época y por subconjunto (Paath, Kirtan, Música) permiten analizar la convergencia del ajuste fino.

## Benchmarks y rendimiento

El model-index oficial no declara resultados, pero la model card incluye métricas de evaluación propias. Los errores se expresan como fracciones (menor es mejor).

| Split | Clips | WER | CER | NCER | CCER | Clips de música con texto |
|---|---:|---:|---:|---:|---:|---:|
| Global | 2246 | 0,1266 | 0,0408 | 0,0285 | 0,0468 | - |
| Paath | 1569 | 0,1164 | 0,0347 | 0,0203 | 0,0400 | - |
| Kirtan | 677 | 0,1876 | 0,0776 | 0,0770 | 0,0864 | - |
| Música | 92 | - | - | - | - | 2 (2,17 %) |

| Split | CER letras base | Mismo, desde salida principal | CER primeras letras | Mismo, desde salida principal |
|---|---:|---:|---:|---:|
| Global | 0,0266 | 0,0285 | 0,0263 | 0,0262 |
| Paath | 0,0184 | 0,0203 | 0,0190 | 0,0187 |
| Kirtan | 0,0747 | 0,0770 | 0,0700 | 0,0711 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño exacto de parámetros no se indica; el repo ocupa 371,2 GB por los múltiples checkpoints).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: NeMo (library_name: nemo) y TensorBoard; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el tamaño del repositorio (371,2 GB) implica necesidades de almacenamiento considerables, aunque el checkpoint de inferencia concreto puede ser mucho menor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/sravaani-sggs-ncer-train-246566-epochs-25-test-2246-heads-base-first-aug-v5-all | FastConformer + CTC | pan | no disponible | no disponible | Hugging Face (0 descargas) |
| ARTPARK-IISc/SraVaani-1.0 | FastConformer | pan | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en panyabí | no disponible | pan | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó con un corpus privado de discurso religioso sij (Gurbani), por lo que el modelo puede degradarse fuera de ese dominio.
- Riesgo de alucinación: aunque bajo en música (2 de 92 clips), el modelo puede generar texto en segmentos sin voz o de baja calidad.
- Diferencia por subconjunto: el WER en Kirtan (0,1876) es notablemente mayor que en Paath (0,1164), lo que refleja la dificultad del canto.
- Limitaciones de idioma: solo panyabí (tag pan); no se documenta cobertura de otros idiomas ni de variedades dialectales.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Caveats para producción: el modelo no tiene descargas ni likes (0/0), no hay benchmarks externos declarados en el model-index y el repositorio es muy grande (371,2 GB).
- Longitud de contexto y requisitos de hardware no documentados, lo que dificulta la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-246566-epochs-25-test-2246-heads-base-first-aug-v5-all
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
