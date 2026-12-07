# davitlive5/Lapillus-v4

## Resumen

Lapillus-v4 es un modelo de reconocimiento automático del habla (ASR) especializado en armenio, desarrollado por Davit Ghazaryan bajo el identificador `davitlive5`. Se trata de un modelo FastConformer híbrido RNN-T + CTC de 115 millones de parámetros, afinado a partir de Lapillus-v1 y orientado específicamente a audio de telefonía y centros de llamadas. El modelo genera texto con puntuación y mayúsculas, y se distribuye junto con complementos de decodificación: un modelo de lenguaje KenLM de 8-gramas a nivel de token y un modelo de lenguaje neuronal Transformer de 86 millones de parámetros para el rescoring de la lista n-best.

La relevancia del modelo radica en su especialización: frente a los sistemas ASR genéricos, incorpora una simulación de canal telefónico (ruido, reverberación, banda 300–3400 Hz, códec G.711 y pérdida de paquetes) en su evaluación, lo que lo hace adecuado para transcripción de llamadas reales. La model card declara mejoras medias de −0,54 puntos de WER frente al modelo interno anterior en diez conjuntos de prueba.

El repositorio ocupa 3,2 GB e incluye tanto los pesos acústicos como los artefactos de decodificación. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución, y el modelo deriva de `stt_hy_fastconformer_hybrid_large_pc` de NVIDIA, también bajo CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido RNN-T + CTC (NeMo) |
| Parametros totales | 115 millones (modelo acústico) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se recomienda segmentar audio > 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy), únicamente armenio oriental |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (NeMo); complementos `.nemo` (KenLM) y `.pt` (Transformer LM) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con cabezas de decodificación híbridas RNN-T y CTC, implementada en NeMo. El modelo acústico tiene 115 millones de parámetros y se ha afinado mediante fine-tuning a partir de Lapillus-v1, que a su vez deriva del modelo `stt_hy_fastconformer_hybrid_large_pc` de NVIDIA. El entrenamiento se realizó sobre datos privados, al igual que el entrenamiento de los modelos de lenguaje auxiliares.

El pipeline de decodificación combina búsqueda por haces (beam 8) con un modelo KenLM de 8-gramas a nivel de token (peso alpha 0,3), puntuación CTC y rescoring con un Transformer LM de 86 millones de parámetros. Para el rescoring n-best se suman la puntuación del haz, la puntuación CTC (peso 0,8), la puntuación del LM neuronal (peso 1,2) y una bonificación por longitud (peso 4). El modelo produce puntuación y mayúsculas de forma nativa. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Reconocimiento automático del habla en armenio oriental con salida de texto puntuado y con mayúsculas.
- Transcripción robusta en condiciones de telefonía: ruido, ruido de fondo tipo babble, reverberación, banda limitada 300–3400 Hz, muestreo a 8 kHz, códec G.711 y pérdida de paquetes.
- Decodificación con modelo de lenguaje: búsqueda por haces con KenLM de 8-gramas y rescoring con LM neuronal para máxima precisión.
- Procesamiento de audio de entrada a 16 kHz mono (el audio telefónico de 8 kHz debe remuestrearse a 16 kHz).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión ni de audio más allá de la transcripción de voz.
- No se declaran capacidades multilingües más allá del armenio.

## Casos de uso

- Transcripción de llamadas en centros de llamadas: el modelo está afinado específicamente para audio telefónico simulado (G.711, 8 kHz, ruido y reverberación), por lo que puede transcribir conversaciones de atención al cliente con un WER declarado de 7,50 en el conjunto "call-centre phone".
- Generación de actas y resúmenes de reuniones en armenio: la salida con puntuación y mayúsculas facilita el post-procesado y la integración con sistemas de resumen posteriores.
- Subtitulado y transcripción de contenido audiovisual en armenio oriental: adecuado para material con habla clara, aunque la model card advierte de caídas de precisión en diálogos de películas y solapamientos.
- Sistemas de voz a texto para atención al cliente automatizada: la transcripción en tiempo real de llamadas permite alimentar motores de análisis de sentimiento o de cumplimiento normativo.
- Archivado y búsqueda de grabaciones telefónicas: la transcripción masiva de archivos históricos de llamadas permite indexar y buscar por contenido.
- Evaluación de calidad de agentes: la transcripción precisa de llamadas permite auditar guiones, detectar incumplimientos y medir tiempos de habla.
- Integración en pipelines de datos: al ser un modelo NeMo, puede desplegarse con el toolkit de NVIDIA y combinarse con los LM auxiliares para maximizar la precisión en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER normalizado, menor es mejor, evaluación propia con beam 8 + LM 8-gramas + puntuación CTC + rescoring LM neuronal). Los datos del model-index corresponden a Lapillus-v3; la model card de v4 no aporta una tabla propia de resultados en la información disponible.

| Conjunto de prueba | Modelo interno anterior | Lapillus-v3 |
|---|---|---|
| ArmBench Common Voice test | 3,76 | 3,78 |
| ArmBench FLEURS test | 4,94 | 4,40 |
| Phone Common Voice (G.711) | 8,66 | 8,23 |
| Phone FLEURS (G.711) | 7,10 | 6,93 |
| Call-centre clean | 6,31 | 5,63 |
| Call-centre phone | 8,10 | 7,50 |

El autor indica que, en diez conjuntos de prueba, la mejora media frente al modelo interno anterior es de −0,54 puntos de WER (intervalo del 95 %: −0,66 a −0,43). Lapillus-v2 obtuvo 4,48 y 5,73 en los dos conjuntos ArmBench con su propio decodificador. No se han publicado resultados de benchmarks de Lapillus-v4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 115 millones de parámetros, el modelo acústico en precisión completa ocupa del orden de 0,5 GB, y los LM auxiliares añaden aproximadamente 0,35 GB (86 M de parámetros) más el KenLM de 8-gramas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el modelo acústico; para el pipeline completo con LM neuronal se recomienda al menos 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: NeMo Toolkit (`nemo_toolkit[asr]`), con decodificación RNN-T/CTC y los complementos KenLM y Transformer LM descritos en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR NeMo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (ArmBench CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lapillus-v4 | 115 M (acústico) | no disponible | no disponible (v3: 3,78) | CC-BY-4.0 | Hugging Face |
| Lapillus-v3 | 115 M (acústico) | no disponible | 3,78 | CC-BY-4.0 | Hugging Face |
| Lapillus-v2 | no disponible | no disponible | 4,48 | no disponible | Hugging Face |
| NVIDIA `stt_hy_fastconformer_hybrid_large_pc` | no disponible | no disponible | no disponible | CC-BY-4.0 | NGC / Hugging Face |

No se dispone de datos de benchmarks de Lapillus-v4 ni de otros modelos ASR armenios comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo armenio oriental: se esperan más errores en armenio occidental.
- La precisión cae en diálogos de películas, habla con solapamiento intenso, nombres poco frecuentes y terminología especializada.
- Los números se escriben como palabras, no como dígitos, lo que puede requerir post-procesado para aplicaciones que esperen cifras.
- El audio debe segmentarse en fragmentos de menos de aproximadamente 30 segundos antes de transcribir.
- El audio telefónico de 8 kHz debe remuestrearse a 16 kHz antes de la inferencia.
- Riesgo de alucinación inherente a los modelos ASR en segmentos con ruido extremo o silencio; no se documentan sesgos específicos más allá de la limitación dialectal.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero obliga a mantener la atribución a Davit Ghazaryan, a Lapillus-v1 y a NVIDIA.
- El entrenamiento se realizó sobre datos privados, por lo que no es posible auditar la composición del dataset ni replicar el entrenamiento.
- No se documentan resultados de benchmarks para la versión v4 en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davitlive5/Lapillus-v4
- Modelo base Lapillus-v1: https://huggingface.co/davitlive5/Lapillus-v1
- Modelo predecesor Lapillus-v3: https://huggingface.co/davitlive5/Lapillus-v3
- Modelo original de NVIDIA: `stt_hy_fastconformer_hybrid_large_pc` (CC-BY-4.0)
- NeMo Toolkit: https://github.com/NVIDIA/NeMo
