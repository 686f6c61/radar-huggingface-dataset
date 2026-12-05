# davitlive5/Lapillus-v2

## Resumen

Lapillus-v2 es un modelo de reconocimiento automático del habla (ASR) especializado en armenio oriental, desarrollado por Davit Ghazaryan (usuario davitlive5 en Hugging Face). Se trata de un ajuste fino de Lapillus-v1 orientado específicamente a audio de telefonía y call-center, manteniendo la precisión del modelo base en habla limpia. El modelo emplea una arquitectura FastConformer híbrida RNN-T + CTC con 115 millones de parámetros y es capaz de generar texto con puntuación y mayúsculas.

La relevancia de este modelo radica en su enfoque en un dominio históricamente desatendido: el armenio en contextos telefónicos, donde las condiciones acústicas degradadas (ruido de fondo, reverberación, códecs de compresión, pérdida de paquetes) complican enormemente la transcripción. El autor aplica un pipeline de aumentación de datos que simula estas condiciones de forma agresiva durante el entrenamiento, lo que se traduce en mejoras relativas de entre el 18 % y el 21 % en WER sobre audio telefónico simulado respecto a Lapillus-v1.

El repositorio incluye además un modelo de lenguaje KenLM de 6-gramas específico para armenio que, combinado con decodificación beam search, mejora adicionalmente la precisión en habla limpia. El modelo se distribuye bajo licencia CC-BY-4.0 y está pensado para su uso con la librería NeMo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida RNN-T + CTC |
| Parametros totales | 115 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta ~30 s recomendados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy), únicamente armenio oriental |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo); incluye LM KenLM 6-gramas en lm/hy_tok6_lm.nemo |

## Arquitectura y entrenamiento

Lapillus-v2 es un modelo FastConformer híbrido que combina un encoder Conformer con dos cabezas de decodificación: RNN-T y CTC. Parte de los pesos de Lapillus-v1 y se ajusta finamente sobre aproximadamente 87 horas de habla en armenio oriental procedente de fuentes públicas (OpenSLR SLR160, conjunto de entrenamiento de FLEURS, audiolibros en armenio y VoxPopuli). Durante el ajuste se aplica aumentación en tiempo real que simula condiciones de call-center: variación de velocidad entre 0,9 y 1,1, respuestas de impulso de sala, ruido y música de MUSAN, babble de 3 a 6 hablantes, filtrado band-pass telefónico, remuestreo a 8 kHz, códecs G.711 (μ-law y A-law), pérdida de paquetes y clipping.

El entrenamiento usa una función de pérdida combinada de 0,7 RNN-T + 0,3 CTC, optimizador AdamW con tasa de aprendizaje 3e-5 y schedule coseno, EMA de 0,999, 12 000 pasos en bf16, seleccionando el mejor checkpoint EMA en el paso 10 000. Posteriormente, los pesos ajustados se promedian al 50/50 con Lapillus-v1 para preservar la precisión en habla limpia. El modelo de lenguaje asociado es un KenLM a nivel de token de 6-gramas entrenado sobre 8 millones de frases en armenio de FineWeb-2 más las transcripciones de entrenamiento. Se aplicó un filtrado riguroso para eliminar cualquier frase de entrenamiento o del LM que coincidiera con frases de test de ArmBench o compartiera secuencias de 7 palabras con ellas, y no se usaron clips de test de Common Voice 26.

## Capacidades

- Transcripción de voz a texto en armenio oriental con puntuación y mayúsculas automáticas.
- Reconocimiento robusto en audio telefónico: entrenado con simulación de ruido, reverberación, códecs G.711, pérdida de paquetes y filtrado band-pass telefónico.
- Decodificación dual: greedy (RNN-T o CTC) o beam search con modelo de lenguaje de 6-gramas para máxima precisión.
- Manejo de audio de 16 kHz mono; el audio telefónico de 8 kHz debe remuestrearse a 16 kHz antes de la transcripción.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No dispone de capacidades de visión, audio generativo ni modos de pensamiento.
- Soporte multilingüe limitado a armenio oriental; no se declara soporte para armenio occidental ni otros idiomas.

## Casos de uso

- Transcripción de llamadas en centros de atención al cliente: el modelo se entrenó específicamente con aumentación que simula condiciones telefónicas (ruido de fondo, códecs G.711, pérdida de paquetes), lo que permite transcribir grabaciones reales de call-center con una tasa de error notablemente inferior a la de un ASR genérico. Se integraría en un pipeline que recibe el audio de la llamada, lo remuestrea a 16 kHz y lo pasa al modelo para generar la transcripción.
- Generación de actas y resúmenes de reuniones en armenio: gracias a la puntuación y mayúsculas automáticas, las transcripciones son directamente legibles y pueden alimentar un modelo de lenguaje posterior para resumir o extraer acciones.
- Subtitulado automático de contenido audiovisual en armenio: el modelo puede transcribir entrevistas, podcasts o vídeos corporativos; para contenido con música o efectos (películas) la precisión disminuye, por lo que es más adecuado para habla relativamente limpia.
- Análisis de calidad y cumplimiento en grabaciones telefónicas: transcripción masiva de llamadas para auditoría, detección de palabras clave o análisis de sentimiento, aprovechando la robustez del modelo en audio de 8 kHz con ruido.
- Accesibilidad y dictado por voz en armenio: integración en aplicaciones de dictado o asistentes de voz para usuarios armenios, con la ventaja de que el modelo es ligero (115 M de parámetros) y puede ejecutarse en hardware modesto.
- Digitalización de archivos de audio históricos o entrevistas: transcripción de grabaciones de campo o archivos etnográficos en armenio oriental, siempre que la calidad acústica no sea excesivamente degradada.
- Investigación lingüística y creación de corpus: generación de transcripciones a gran escala para estudios del armenio hablado, con la posibilidad de usar el LM de 6-gramas para mejorar la coherencia léxica.

## Benchmarks y rendimiento

Resultados oficiales de ArmBench-ASR (evaluación independiente por Metric AI lab; porcentajes, menor es mejor). Los valores normalizados aplican normalización de texto (mayúsculas, puntuación, números).

| Dataset | WER | WER (norm) | CER | CER (norm) |
|---|---|---|---|---|
| Common Voice 26 | 7,02 | 4,34 | 1,42 | 0,99 |
| FLEURS | 12,83 | 5,43 | 2,97 | 1,82 |
| Infocom (mayo 2026) | 19,01 | 5,45 | 4,05 | 1,81 |
| Poems | 30,36 | 9,20 | 7,98 | 3,46 |
| Movies | 58,18 | 33,96 | 27,85 | 20,21 |
| Combinado | 18,21 | 8,31 | 4,95 | 2,94 |

Evaluación propia del autor (WER normalizado, menor es mejor). Los conjuntos "Phone" son los tests oficiales pasados por una simulación fija de call-center (ruido, reverberación, banda 300–3400 Hz, 8 kHz, G.711 μ-law/A-law, pérdida de paquetes).

| Conjunto de test | Lapillus-v1 (greedy) | Lapillus-v2 (beam 4 + LM) | Mejora relativa |
|---|---|---|---|
| ArmBench Common Voice 26 test (6892 utts) | 5,19 | 4,48 | −14 % |
| ArmBench FLEURS test (932 utts) | 6,70 | 5,73 | −14 % |
| Phone Common Voice 26 test (2000 utts) | 15,21 | 12,50 | −18 % |
| Phone FLEURS test (932 utts) | 12,42 | 9,86 | −21 % |

Con el mismo decodificador beam + LM, Lapillus-v1 obtiene 4,51 / 5,91 / 13,13 / 10,59, de modo que los nuevos pesos mejoran en los cuatro conjuntos y el decodificador aporta la mayor parte de la ganancia en habla limpia.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 115 M de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 0,5 GB de VRAM; en bf16, alrededor de 0,25 GB. El modelo de lenguaje KenLM de 6-gramas añade un consumo de memoria adicional no especificado.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente. El autor reporta unos 0,13 s por utterance de 7 s en una RTX 5070 con beam search + LM, similar a la decodificación greedy.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, RTX 5070 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: NeMo Toolkit (nemo_toolkit[asr]) es la vía oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: el autor indica ~0,13 s para un utterance de 7 s en RTX 5070 con beam 4 + LM, lo que equivale a un factor de tiempo real de aproximadamente 0,019 (unas 54 veces más rápido que tiempo real). No se proporcionan datos de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (CV26 norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lapillus-v2 | 115 M | ~30 s por segmento | 4,34 | CC-BY-4.0 | Hugging Face (davitlive5/Lapillus-v2) |
| Lapillus-v1 | 115 M | ~30 s por segmento | 5,19 (greedy) / 4,51 (beam+LM) | CC-BY-4.0 | Hugging Face (davitlive5/Lapillus-v1) |
| NVIDIA stt_hy_fastconformer_hybrid_large_pc | no disponible | no disponible | no disponible | CC-BY-4.0 | NGC / Hugging Face (NVIDIA) |

No se dispone de datos de benchmarks de otros modelos ASR específicos para armenio en la información proporcionada, por lo que la comparativa se limita a los modelos citados por el autor.

## Limitaciones y advertencias

- Solo armenio oriental: se esperan más errores en armenio occidental.
- Evaluado sobre audio telefónico simulado; las grabaciones reales de call-center pueden presentar condiciones distintas y degradar la precisión.
- La precisión cae notablemente en diálogo de películas (WER normalizado del 33,96 %), habla superpuesta intensa, nombres raros y terminología especializada.
- Los números se escriben como palabras (por ejemplo, "քսանհինգ" en lugar de "25"), lo que infla el WER bruto y requiere normalización para muchas aplicaciones.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible en segmentos con ruido extremo o silencio; se recomienda validación en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con datos públicos de armenio oriental puede tener un rendimiento desigual entre variedades dialectales y registros.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y conservar la licencia. El modelo deriva de Lapillus-v1 y de NVIDIA stt_hy_fastconformer_hybrid_large_pc, ambos CC-BY-4.0.
- Segmentar audio de más de ~30 segundos antes de transcribir; el modelo no maneja contextos largos de audio de forma nativa.
- El audio debe ser mono a 16 kHz; el audio telefónico de 8 kHz debe remuestrearse, lo que puede introducir artefactos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davitlive5/Lapillus-v2
- Modelo base Lapillus-v1: https://huggingface.co/davitlive5/Lapillus-v1
- Modelo original de NVIDIA stt_hy_fastconformer_hybrid_large_pc: no se proporciona URL directa en la información disponible; disponible en NGC y Hugging Face de NVIDIA.
- NeMo Toolkit: https://github.com/NVIDIA/NeMo
- OpenSLR SLR160: https://www.openslr.org/160/
- FLEURS: https://huggingface.co/datasets/google/fleurs
- VoxPopuli: https://github.com/facebookresearch/voxpopuli
- MUSAN: https://www.openslr.org/17/
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- ArmBench-ASR: no se proporciona URL directa en la información disponible.
