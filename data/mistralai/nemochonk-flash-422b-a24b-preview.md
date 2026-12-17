# mistralai/NemoChonk-Flash-422B-A24B-Preview

## Resumen

Mistral 5 Flash Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, presentado como parte de la familia NemoChonk y entrenado conjuntamente con NVIDIA a través de la Nemotron Coalition. El modelo combina 422,1 mil millones de parámetros totales con 24,1 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos frontera open-weight con un coste de inferencia sensiblemente inferior al de alternativas de tamaño similar.

Su propuesta de valor se centra en tres ejes: un rendimiento competitivo en tareas agénticas y de programación (uso de herramientas multi-paso, tareas de horizonte largo), una ventana de contexto de 1 millón de tokens y la capacidad de procesar entradas de texto e imagen con salida de texto. Además, incorpora niveles de esfuerzo de razonamiento configurables por petición (low, high y max), lo que permite ajustar latencia frente a precisión según el caso de uso.

La relevancia actual del modelo radica en que ofrece cifras de benchmark cercanas a las de modelos frontier de mayor tamaño total (DeepSeek V4.1 Flash, GLM-5.3, Amazon Ergo) manteniendo un número de parámetros activos bajo (24,1B), lo que facilita el despliegue en infraestructuras de 8xH100, 4xH200 o 2xB200/B300. Se distribuye bajo la Mistral 5 Ecosystem Open-Weight License y soporta más de 40 idiomas, incluidos el castellano, el catalán y el euskera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos de capas y atención no disponibles |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible (la model card indica que la precisión de servicio no está documentada) |
| Idiomas soportados | 43 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | no disponible (tamaño del repositorio: 258,3 GB) |
| Tokenizador | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 8xH100, 4xH200, 2xB200 o 2xB300 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 422,1B parámetros totales y 24,1B parámetros activos, lo que reduce el coste computacional por token frente a modelos densos de tamaño comparable. La model card no detalla el número de capas, el número de expertos, el mecanismo de enrutamiento ni el tipo de atención empleado. El tokenizador es propietario (n4-v6, ~262k tokens de vocabulario), y el modelo acepta entradas multimodales de texto e imagen con salida exclusivamente textual.

El entrenamiento se realizó de forma conjunta con NVIDIA en el marco de la Nemotron Coalition. No se han publicado en la información disponible el número de tokens de preentrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card sí menciona un mecanismo de esfuerzo de razonamiento configurable (low, high, max) que permite modular la profundidad de la cadena de razonamiento por petición, así como muestreo recomendado con `temperature=1.0`, `top_p=1.0` y `min_p=0.005`.

## Capacidades

- Generación de texto y razonamiento en modo multi-paso, con tres niveles de esfuerzo (low, high, max) seleccionables por petición.
- Programación y tareas de ingeniería de software: la model card destaca un rendimiento especialmente fuerte en cargas de trabajo de código y agentes.
- Uso de herramientas y function calling en flujos multi-paso y tareas de horizonte largo.
- Capacidad agéntica: ejecución de tareas complejas descompuestas en pasos con llamadas a herramientas.
- Procesamiento multimodal de entrada: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Multilingüismo amplio: 43 idiomas, incluidos español, catalán y euskera.
- No se documentan capacidades de audio, vídeo ni generación de imagen.

## Casos de uso

- Copilotos de programación en producción: el modelo puede integrarse en IDE y pipelines de CI/CD para revisar código, proponer parches y resolver incidencias de repositorio, aprovechando sus resultados en Terminal-Bench 4.1 (44,4 en el índice general, 47,0 en el Coding Agent Index) y su soporte de tool calling.
- Agentes autónomos de larga duración: con 1M tokens de contexto y esfuerzo de razonamiento en modo max, puede mantener sesiones agénticas extensas con historial de herramientas y documentos sin truncar el contexto.
- Análisis de documentos extensos y PDF: la puntuación de 27 en GDP.pdf (la más alta de la comparativa) indica utilidad para extracción y razonamiento sobre documentos largos y densos.
- Automatización de tareas de terminal y DevOps: su rendimiento en Terminal-Bench 4.1 (44,4) lo hace adecuado para agentes que operan entornos de línea de comandos, diagnóstico de fallos y ejecución de scripts.
- Seguridad defensiva y revisión de código: el Cyber Index de 65,0 (con 82,4 en CyberGym-E2E-AA y 45,2 en DeepsecBench-AA) lo posiciona para triaje de hallazgos de escáneres, localización y parcheo de vulnerabilidades (CWE-Bench-AA 67,5).
- Atención al cliente multilingüe: con 43 idiomas y contexto de 1M tokens, puede gestionar conversaciones multi-turno con historial largo y documentación de producto adjunta.
- Asistentes sobre documentación técnica con imágenes: la entrada multimodal permite procesar capturas, diagramas o documentación escaneada junto con texto.
- Investigación científica asistida: los resultados en Terminal-Bench-Science (22,9) y CritPt v2 Hard (53,5, el mejor de la comparativa) sugieren utilidad en tareas de razonamiento científico y físico, siempre con revisión humana.

## Benchmarks y rendimiento

Resultados de Artificial Analysis Intelligence Index v5.0.2 (modo Max):

| Benchmark | Mistral 5 Flash Preview (422,1B total / 24,1B activos) | DeepSeek V4.1 Flash 1214 (552B / 8B prefill, 16B decode) | GLM-5.3 (744B / 40B activos) | Amazon Ergo (1,1T / 55B activos) |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27,0 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

Artificial Analysis Coding Agent Index v2.1 (media equiponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, cada uno en su harness):

| Benchmark | Mistral 5 Flash Preview (Max, Mistral Vibe) | DeepSeek V4.1 Flash 1214 (Max, DeepSeek Harness) | GLM-5.3 (Max, OpenCode) |
|---|---|---|---|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | 21,3 |

Artificial Analysis Cyber Index v1 (preliminar; media equiponderada de CWE-Bench-AA, DeepsecBench-AA F2 y CyberGym-E2E-AA):

| Benchmark | Mistral 5 Flash Preview | DeepSeek V4.1 Flash 1017 (Max) | GLM-5.3 (Max) |
|---|---|---|---|
| Cyber Index total | 65,0 | 56,8 | 36,4 |
| CWE-Bench-AA | 67,5 | 69,2 | 55,8 |
| DeepsecBench-AA (F2) | 45,2 | 24,9 | 24,3 |
| CyberGym-E2E-AA | 82,4 | 76,3 | 29,0 |

Nota: las puntuaciones de los competidores proceden de los leaderboards de Artificial Analysis, cada uno en su harness por defecto. Amazon Ergo no tiene puntuación en el Coding Agent Index, y DeepSeek V4.1 Flash 1214 y Amazon Ergo no tienen puntuación en el Cyber Index.

## Requisitos de hardware

- Hardware de referencia indicado por el autor: 8xH100, 4xH200, 2xB200 o 2xB300. El repositorio ocupa 258,3 GB, lo que da una orientación sobre el espacio de pesos en el formato publicado.
- VRAM estimada para inferencia: no disponible de forma explícita. Con 422,1B parámetros totales, el despliegue en precisión de servicio requiere infraestructura multi-GPU de gama alta como la indicada por el autor; no se documentan cuantizaciones oficiales.
- GPU de consumo (RTX 4090, etc.): no disponible; por el tamaño del modelo y los requisitos declarados, no es viable en una única GPU de consumo con las opciones documentadas.
- Opciones de despliegue: la ruta recomendada es el fork de vLLM mantenido por Mistral (Mistral5-NemoChonk). No se documentan soportes de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card sí indica que el nivel de esfuerzo low está orientado a respuestas rápidas y max a razonamiento complejo, pero sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index | Coding Agent Index | Cyber Index | Licencia |
|---|---|---|---|---|---|---|
| Mistral 5 Flash Preview | 422,1B / 24,1B | 1M tokens | 40,4 | 43,1 | 65,0 | Mistral 5 Ecosystem Open-Weight License |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 | 49,0 | 56,8 (checkpoint 1017) | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | 40,1 | 36,4 | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | sin puntuación | sin puntuación | no disponible |

Frente a DeepSeek V4.1 Flash, el modelo de Mistral queda ligeramente por debajo en el índice global (40,4 frente a 40,6) y en el Coding Agent Index (43,1 frente a 49,0), pero lo supera en Cyber Index (65,0 frente a 56,8), GDP.pdf (27,0 frente a 22,8), CritPt v2 Hard (53,5 frente a 42,0) y en la métrica de no alucinación de AA-Omniscience (54,9 frente a 35,8). Frente a GLM-5.3 y Amazon Ergo, Mistral 5 Flash Preview obtiene mejores resultados en el índice global y en el Cyber Index, con un número total de parámetros menor que ambos.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la puntuación de no alucinación en AA-Omniscience v1.1 es 54,9, inferior a la de GLM-5.3 (61,1) y Amazon Ergo (77,4), aunque superior a la de DeepSeek V4.1 Flash (35,8).
- El Cyber Index está marcado como preliminar en la documentación del autor.
- La precisión de servicio no está documentada internamente; la model card indica que debe confirmarse con los equipos de Science o Infra.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Es una licencia "other" con términos propios; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que deben revisarse en el archivo LICENSE.md del repositorio.
- Los detalles de arquitectura (número de expertos, capas, mecanismo de atención), datos de entrenamiento y proceso de alineación no están publicados en la información disponible.
- El modelo es de tipo preview, lo que implica que puede cambiar antes de una versión estable.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia distintos del fork de vLLM de Mistral.
- La entrada multimodal se limita a texto e imagen; no hay soporte documentado de audio o vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM mantenido por Mistral: https://github.com/mistral/Mistral5-NemoChonk-
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
