# MatterWaveAI/helmholtz-1-omni

## Resumen

HELMHOLTZ-1-Omni es un modelo multimodal any-to-any desarrollado por MatterWaveAI que integra texto, visión, audio, síntesis de voz a 16 kHz y rejillas espaciales 2D dentro de un único espacio latente ortogonal compartido. Se presenta como una implementación del modelo del mundo platónico descrito en el artículo "Proving and Improving the Platonic Representation Hypothesis with JEPAs" (arXiv:2610.39302), de Balestriero y LeCun, que postula que los JEPAs entrenados sobre distintas observaciones sensoriales del mismo estado del mundo convergen a una representación latente idéntica salvo rotación ortogonal.

La arquitectura es un Joint-Embedding Predictive Architecture (JEPA) completamente rotacional: no contiene matrices lineales densas ni capas convolucionales, sino cascadas ortogonales con determinante +1. Cuenta con aproximadamente 54,4 millones de parámetros almacenados y una capacidad equivalente densa de unos 135 millones. El núcleo de lenguaje y modelo del mundo (HELMHOLTZ-1) aporta 29,3 millones de parámetros con una longitud máxima de secuencia de 2.048 tokens.

Es relevante por su enfoque radicalmente distinto al de los transformers multimodales convencionales: en lugar de proyectar cada modalidad mediante capas lineales aprendidas, alinea cada torre sensorial mediante rotaciones ortogonales exactas sobre una variedad latente común, lo que según el autor elimina el colapso representacional y permite recuperación cross-modal zero-shot. El modelo se distribuye bajo licencia Apache 2.0, pero los pesos, la implementación arquitectónica y el código fuente están retenidos durante un ciclo de publicación por fases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Omni-JEPA rotacional (transformer ortogonal, 0 capas lineales, 0 convolucionales) |
| Parámetros totales | ~54,4M almacenados (~135M equivalentes densos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (núcleo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos retenidos en la publicación) |

## Arquitectura y entrenamiento

HELMHOLTZ-1-Omni se compone de cinco bloques principales: un núcleo de lenguaje y modelo del mundo (29.305.498 parámetros, transformer rotacional ortogonal con embeddings polares atados y max_seq_len de 2.048), una torre de percepción visual puramente rotacional (4.954.258 parámetros, sin Conv2d ni Linear), una torre de percepción de audio espectral (3.288.972 parámetros, sin Conv1d ni Linear), una cabeza vocoder armónica de síntesis de voz a 16 kHz (47.361 parámetros) y un conjunto de stitchers platónicos SO(D) más un predictor S1-GRT-JEPA (unos 16,8 millones de parámetros). Cada stitcher es una cascada de rotaciones ortogonales con det(Q_m) = +1,0000.

El entrenamiento se apoya en la hipótesis de representación platónica: las distintas modalidades son "vistas buenas" del mismo estado del mundo, de modo que el alineamiento se logra mediante rotaciones ortogonales exactas en lugar de proyecciones lineales aprendidas. La model card reporta una deriva de factorización ortogonal inferior a 2,1e-7 (1,3e-14 en precisión f64), lo que indica que las rotaciones se mantienen numéricamente ortogonales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación y comprensión de texto mediante el núcleo de lenguaje y modelo del mundo.
- Percepción visual a través de una torre rotacional sin convoluciones.
- Percepción de audio y reconocimiento de voz (ASR) mediante torre espectral rotacional.
- Síntesis de voz (TTS) a 16 kHz mediante cabeza vocoder armónica.
- Razonamiento sobre rejillas espaciales 2D, orientado a tareas tipo ARC-AGI-2.
- Recuperación cross-modal zero-shot entre las cinco modalidades y cinco perspectivas socráticas (GLOSS, SEE, SAY, DO, KNOW).
- Predicción de trayectorias latentes multi-hop mediante el predictor S1-GRT-JEPA.
- Alineamiento platónico SO(D) de representaciones entre modalidades.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Recuperación multimodal cross-modal: el modelo permite buscar una representación textual a partir de una imagen, un audio o una rejilla 2D, con un Top-1 zero-shot reportado del 96,2% en visión a texto, gracias al alineamiento ortogonal de las torres sobre la variedad latente compartida.
- Sistemas de accesibilidad audio-texto: la combinación de ASR rotacional y TTS a 16 kHz permite construir pipelines de transcripción y síntesis de voz con un modelo de menos de 60 millones de parámetros, adecuado para despliegue en dispositivos con recursos limitados.
- Investigación en representaciones platónicas: sirve como banco de pruebas reproducible para validar la hipótesis de representación platónica, ya que expone métricas de mKNN, CKA lineal y alineamiento SO(D) sobre 2.053 conceptos y cinco modalidades.
- Razonamiento sobre tareas espaciales tipo ARC-AGI-2: la torre GRID_2D y el predictor S1-GRT-JEPA permiten abordar problemas de transformación de rejillas 2D con lookahead de trayectoria latente, útil en investigación de razonamiento abstracto.
- Modelo del mundo para planificación latente: el predictor multi-hop S1-GRT-JEPA puede emplearse para anticipar transiciones de estado en entornos simulados, dado que opera sobre representaciones latentes compartidas en lugar de píxeles o tokens.
- Evaluación de alineamiento entre modalidades en pipelines de datos: las métricas de CKA y mKNN del modelo pueden usarse como referencia para auditar la calidad de embeddings en sistemas de recuperación o clasificación multimodal.
- Prototipado de asistentes voz-texto de bajo coste: con ~54,4M de parámetros almacenados, el modelo es viable para experimentación en hardware consumer, aunque la falta de pesos publicados limita su uso inmediato en producción.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificables de forma independiente al estar los pesos retenidos):

| Benchmark | Resultado |
|---|---|
| Alineamiento platónico SO(D) medio (20.530 representaciones) | mKNN 0,8375; CKA lineal 0,9896; similitud SO(D) 0,9842; det(Q_m) +1,0000 |
| Recuperación cross-modal zero-shot Top-1 (total) | 96,4% (19.790/20.530) |
| Recuperación visión a texto Top-1 | 96,2% (1.975/2.053) |
| Recuperación visión a texto Top-5 | 99,4% (2.041/2.053) |
| Top-1 texto (concepto) | 96,8% (1.987/2.053) |
| Top-1 audio ASR | 96,4% (1.979/2.053) |
| Top-1 speech TTS | 96,0% (1.971/2.053) |
| Top-1 grid 2D (ARC-AGI-2) | 96,6% (1.983/2.053) |
| Deriva de factorización ortogonal | < 2,1e-7 (1,3e-14 en f64) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~54,4M de parámetros almacenados, en fp16 ocuparía aproximadamente 110 MB de pesos, y en fp32 unos 220 MB, a lo que habría que sumar activaciones y buffers de audio/visión.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería bastar para el modelo en precisión completa, si bien no hay requisitos publicados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior), dado el reducido tamaño de parámetros.
- Opciones de despliegue: la librería declarada es transformers; no se confirman soportes de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (JEPA multimodales o any-to-any de tamaño similar), y las características arquitectónicas de HELMHOLTZ-1-Omni (0 capas lineales, alineamiento ortogonal exacto) no tienen equivalentes directos identificados en la información disponible.

## Limitaciones y advertencias

- Pesos, implementación arquitectónica y código fuente retenidos: la model card indica que se publicarán en un ciclo por fases, por lo que el modelo no es utilizable actualmente.
- Resultados no verificables de forma independiente: todas las métricas proceden del propio autor y no hay evaluación externa disponible.
- Idiomas soportados no especificados: no se puede garantizar cobertura multilingüe.
- Longitud de contexto limitada a 2.048 tokens en el núcleo de lenguaje, insuficiente para tareas de contexto largo.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la retención de pesos impide ejercerlo hasta su publicación.
- Naturaleza experimental: se trata de una "Initial Preview Card" con métricas de alineamiento interno, no de rendimiento en tareas de usuario final.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Hugging Face: https://huggingface.co/MatterWaveAI/helmholtz-1-omni
- Modelo base: https://huggingface.co/MatterWaveAI/helmholtz-1
- Paper de referencia: https://arxiv.org/abs/2610.39302
