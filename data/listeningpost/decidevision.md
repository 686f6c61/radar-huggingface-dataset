# listeningpost/decidevision

## Resumen

decidevision es un sistema multimodal de decisión desarrollado por Listening Post, publicado bajo licencia Apache-2.0 y construido sobre tres modelos base: Qwen/Qwen3.5-27B, inclusionAI/SingVL_S1_27B y plantwaterer/peshigigunu. No es un modelo único entrenado desde cero, sino un motor de inferencia que combina dos especialistas de aproximadamente 27.800 millones de parámetros cada uno (55,6 B en total, co-residentes en una sola GPU) junto con el motor OCR PP-OCRv5 Mobile de PaddlePaddle. Su propósito es resolver tareas de decisión sobre entradas imagen-texto: clasificación, verificación, extracción de información y moderación.

El sistema se distribuye como un repositorio autocontenido de 110,3 GB que incluye todos los pesos (expert1_singvl/, expert2_peshi/ y ocr_models/), de modo que la reproducción no requiere descargas en tiempo de ejecución desde el Hub. La inferencia se articula mediante un mecanismo de gating por confianza: el Experto 1 (SingVL S1 27B refinado) responde primero y, si su probabilidad superior es inferior a 0,85 (lo que ocurre en el 33,5 % de las peticiones), se invoca al Experto 2 (peshigigunu + OCR) y se fusionan ambas salidas en espacio log-odds con peso 0,5.

La relevancia actual del modelo reside en su enfoque de despliegue: consigue ejecutar dos especialistas de 27 B en FP8 más un motor OCR en una única GPU de 96 GB con un pico de VRAM de 59,17 GB y una latencia mediana de 345,8 ms. El autor reporta una puntuación de 85,90 en su índice propietario Public Decision Index Vision 0.3 sobre 12.210 peticiones completadas sin errores.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención Gated DeltaNet (kernels flash-linear-attention); dos especialistas co-residentes más OCR PP-OCRv5 Mobile |
| Parametros totales | 55,6 B (2 × 27,8 B) más PP-OCRv5 Mobile |
| Parametros activos | No es MoE; ambos especialistas son densos y se activan por gating de confianza |
| Longitud de contexto | No disponible (rejilla de imagen nativa de 1.806.336 píxeles, IMAGE_MAX_TOKEN_NUM=2304) |
| Tipos de cuantizacion | FP8 nativo (float8_e4m3fn) en proyecciones lineales del modelo de lenguaje; BF16/FP32 en codificadores visuales, mergers, embeddings y readouts |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

decidevision es un sistema compuesto. El Experto 1 parte de SingVL S1 27B y se afina sobre model.visual, visual.merger y language_model con un corpus de 74.598 filas de contenido humano y STEM/documentos/moderación, decontaminado mediante SHA-256 y dHash perceptual de 64 bits (distancia <= 6). El entrenamiento emplea entropía cruzada sobre el slice de candidatos, calibración de Brier y anclaje de elección suave sobre todo el vocabulario, a la rejilla nativa de 1.806.336 píxeles. El Experto 2 combina peshigigunu con PP-OCRv5 Mobile y se invoca solo cuando la confianza del primero es insuficiente.

La innovación técnica principal es la co-residencia en una sola GPU: las proyecciones lineales del modelo de lenguaje se ejecutan en float8_e4m3fn mediante torch._scaled_mm con kernels de Gated DeltaNet de flash-linear-attention, mientras que los componentes sensibles a precisión (codificadores visuales, mergers, embeddings y readouts de decisión) permanecen en BF16/FP32. La fusión de expertos se realiza en espacio log-odds con peso fijo de 0,5. No se detalla en la información disponible el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decisión multimodal imagen-texto: clasificación, verificación y elección entre candidatos sobre pares imagen-texto.
- Comprensión visual general: evaluación en CV-Bench, BLINK, RealWorldQA y CharXiv.
- Extracción de información de documentos: KIE sobre CORD y FUNSD, con precisión del 97,44 %.
- Comprensión de infografías: InfographicVQA con 99,59 % de precisión bruta.
- Interacción web y agentes: Mind2Web con 95,68 % de precisión bruta.
- OCR integrado mediante PP-OCRv5 Mobile para texto en imagen.
- Moderación de contenido: Hateful Memes con 85,00 % de precisión bruta.
- Razonamiento visual complejo: MMMU-Pro vision y R-Bench-M.
- Emparejamiento imagen-texto: Winoground con 96,12 % de precisión bruta.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Moderación de contenido visual en plataformas: el modelo evalúa memes e imágenes con texto (Hateful Memes, 85 % de precisión bruta) y puede integrarse en pipelines de revisión previa a publicación, con el OCR resolviendo el texto incrustado.
- Extracción de datos de facturas y formularios: el pipeline KIE (CORD+FUNSD, 97,44 %) permite digitalizar documentos estructurados combinando el especialista visual con PP-OCRv5 para los campos textuales.
- Automatización de tareas web: con un 95,68 % en Mind2Web, el sistema puede decidir la siguiente acción sobre capturas de interfaz en agentes de navegación.
- Verificación de afirmaciones sobre imágenes: la tarea de elección imagen-texto (Winoground, 96,12 %) lo hace adecuado para comprobar si una descripción corresponde a una imagen.
- Análisis de infografías y gráficos: InfographicVQA al 99,59 % permite extraer valores y tendencias de gráficos en informes y prensa.
- Evaluación de calidad documental en STEM: el refinamiento del Experto 1 sobre corpus científico permite clasificar y validar figuras, tablas y diagramas técnicos.
- Enrutamiento con doble experto en producción: el gating por confianza (33,5 % de derivaciones al Experto 2) reduce el coste computacional al no invocar siempre ambos especialistas, manteniendo latencias por debajo de 1 s.

## Benchmarks y rendimiento

Resultados reportados por el autor en Public Decision Index Vision 0.3 (12.210 peticiones, 0 errores):

| Benchmark | Peticiones | Precision bruta | Skill corregido por azar |
|---|---:|---:|---:|
| CV-Bench | 2.038 | 91,66 % | 86,24 |
| BLINK | 961 | 90,43 % | 85,18 |
| RealWorldQA | 589 | 89,64 % | 83,08 |
| CharXiv | 532 | 89,85 % | 86,47 |
| InfographicVQA | 244 | 99,59 % | 99,45 |
| Mind2Web | 973 | 95,68 % | 94,24 |
| Winoground | 800 | 96,12 % | 92,25 |
| KIE (CORD+FUNSD) | 2.465 | 97,44 % | 95,79 |
| Moderation (Hateful Memes) | 1.213 | 85,00 % | 69,99 |
| R-Bench-M | 665 | 66,47 % | 59,75 |
| MMMU-Pro vision | 1.730 | 64,97 % | 59,82 |
| **Public Vision Index 0.3** | **12.210** | — | **85,90** |

Latencia en RTX PRO 6000 Blackwell (96 GB), batch size 1, 200 peticiones estratificadas: mediana 345,8 ms, media 428,9 ms, p80 561,2 ms, pico de VRAM 59,17 GB. No se ofrecen comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 59,17 GB en pico con FP8 y co-residencia de ambos expertos más OCR.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB (única configuración validada por el autor).
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) por el tamaño combinado de los dos especialistas.
- Despliegue mediante el kit decision-index incluido en el repositorio (install_deps.sh y el motor lp_apex_vision_engine); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana 345,8 ms, media 428,9 ms, p80 561,2 ms con batch size 1. No se reporta throughput agregado.
- Repositorio de 110,3 GB; la descarga completa es necesaria para la reproducción autocontenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decidevision | 55,6 B (2 × 27,8 B) + OCR | No disponible | Decisión multimodal con doble experto y gating | Apache-2.0 | Hugging Face (listeningpost/decidevision) |
| Qwen/Qwen3.5-27B | 27 B | No disponible | Modelo base multimodal de un solo especialista | Apache-2.0 | Hugging Face |
| inclusionAI/SingVL_S1_27B | 27 B | No disponible | Modelo base visual de un solo especialista | Apache-2.0 | Hugging Face |
| plantwaterer/peshigigunu | No disponible | No disponible | Especialista secundario del sistema | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos base en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El índice Public Decision Index Vision 0.3 es propietario del autor; no es un benchmark estándar de la comunidad y no permite comparación directa con otras publicaciones.
- El rendimiento en moderación (skill corregido por azar de 69,99) y en MMMU-Pro vision (59,82) es notablemente inferior al resto de tareas, lo que limita su uso en razonamiento visual complejo y moderación sensible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.
- El sistema está validado únicamente en una RTX PRO 6000 Blackwell de 96 GB; el comportamiento en otras GPU o configuraciones multi-GPU no está documentado.
- No se especifican los idiomas soportados ni la longitud de contexto textual, lo que impide garantizar cobertura multilingüe o conversaciones largas.
- Riesgo de alucinación inherente a los modelos base; el gating por confianza mitiga pero no elimina los errores en el 66,5 % de peticiones que resuelve el Experto 1 sin segunda opinión.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo NOTICE con la atribución a Qwen, inclusionAI, plantwaterer y PaddlePaddle.
- El peso de fusión (w = 0,5) y el umbral de confianza (0,85) son fijos; no se documenta su sensibilidad ni procedimiento de recalibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/decidevision
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base SingVL S1 27B: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Modelo base peshigigunu: https://huggingface.co/plantwaterer/peshigigunu
- OCR PP-OCRv5 Mobile: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
