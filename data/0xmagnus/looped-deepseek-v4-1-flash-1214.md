# 0xMagnus/Looped-DeepSeek-V4.1-Flash-1214

## Resumen
Looped-DeepSeek-V4.1-Flash-1214 es un complemento ("sidecar") de pequeño tamaño (135 MiB en disco, 70,8 MB en BF16, 35,4 M de parámetros) desarrollado por el usuario 0xMagnus para el modelo base DeepSeek-V4.1-Flash-1214. No modifica ningún peso del modelo base (510 GB intactos): se monta como plugin junto a los pesos FP8/MXFP4 originales y añade bucles de "pensamiento" internos en las capas L24–L35 dentro de las etiquetas think, con una puerta de salida temprana (adaptive halting) de 10,5 KB.

El objetivo es mejorar el razonamiento en preguntas difíciles (ciencia, matemáticas, programación competitiva) sin cambiar el modelo base ni aumentar el coste de generación de la respuesta final. Según la model card, eleva la puntuación combinada de cuatro suites locales de 307/333 (92,19 %) a 314/333 (94,29 %), con un 3,3 % menos de tokens totales, y mantiene velocidades de decodificación cercanas al modelo sin bucle en la fase de respuesta.

Es relevante porque propone una arquitectura "looped transformer" con razonamiento recurrente y parada adaptativa como alternativa ligera y reversible al reentrenamiento, con licencia MIT y un plugin de vLLM incluido. El repositorio tiene 0 descargas y 15 likes, y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (recurrente) como sidecar sobre DeepSeek-V4.1-Flash-1214; bucles en capas L24–L35 con phase gating y adaptive halting (HALT_TAU=0.50) |
| Parametros totales | 35,4 M (sidecar); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M (configuracion de evaluacion con TP=4 en 4x DGX Spark GB10) |
| Tipos de cuantizacion | BF16 (70,8 MB) en el sidecar; el modelo base usa FP8/MXFP4 segun la model card |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo ocupa 0,1 GB; se mencionan SHA256SUMS y plugin vLLM en runtime/) |

## Arquitectura y entrenamiento
El sidecar implementa un esquema de razonamiento recurrente ("looped transformer") que permite ejecutar las capas L24–L35 hasta 3 veces dentro de los tokens de razonamiento (etiquetas think), mientras que la respuesta final y las llamadas a herramientas tras el cierre de las etiquetas think se generan con una sola pasada. Incluye una puerta de salida temprana en L35 de 10,5 KB que comprueba si otra pasada cambia la predicción y detiene el bucle en tokens rutinarios, y un mecanismo de phase gating (mencionado en la model card como "PG" y "ω=0.30" en la variante v1). El modelo base es DeepSeek-V4.1-Flash-1214, con pesos FP8/MXFP4 que no se modifican en disco, por lo que el sidecar se puede montar y desmontar en cualquier momento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento reforzado en tareas de ciencia, matemáticas y programación competitiva.
- Modo "thinking" implícito: permite hasta 3 pasadas internas en capas L24–L35 dentro de las etiquetas think, con parada temprana adaptativa.
- Capacidad de imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte de tool calling y de agentes multi-paso: la evaluación Agentic19 Solo reporta 18/19 con 1 error de herramienta en la versión final.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con vLLM mediante plugin incluido en `runtime/`, orientado a DGX Spark (sm121).
- Reversibilidad total: al no modificar los pesos base, se puede activar o desactivar el sidecar sin reinstalar el modelo.

## Casos de uso
- Razonamiento científico de precisión: el bucle interno en capas L24–L35 mejora GPQA Diamond de 181/198 a 185/198 (+2,02 pp) con un 5,7 % menos de tokens, adecuado para consultas técnicas donde el coste de error es alto.
- Programación competitiva y algoritmos: LiveCodeBench 53 sube de 47/53 a 50/53 (94,3 %), con mejora de +15 pp en el subconjunto hard20_disjoint, útil para asistentes de resolución de problemas algorítmicos.
- Matemáticas de olimpiada: mantiene AIME 25 en 30/30 y HMMT en 31/33 con un 7,5 % menos de tokens, por lo que encaja en tutores o verificadores matemáticos de alta exigencia.
- Agentes con herramientas: Agentic19 Solo obtiene 18/19 con 1 error de herramienta y un 6,1 % menos de tokens, lo que lo hace apto para flujos agénticos de corta duración con llamadas a herramientas.
- Despliegue en DGX Spark con vLLM: el plugin de `runtime/` y las métricas con TP=4 y contexto de 1M permiten integrarlo en clústeres locales sin tocar los pesos FP8 del base.
- Evaluación de razonamiento recurrente como línea de investigación: el RESEARCH_LOG.md y los SHA256SUMS permiten reproducir los experimentos de looped transformer con parada adaptativa.
- Servicio de respuestas en streaming con baja latencia: la decodificación con caché de prefijo tras el cierre de las etiquetas think alcanza 189,16 tok/s, en línea con los 188,8 tok/s del modelo sin bucle.

## Benchmarks y rendimiento

| Benchmark | Unlooped T=1 | Looped v2 + HALT_TAU=0.50 (release) | Delta |
|---|---|---|---|
| Combined 4 suites (n=333) | 307/333 (92,19 %, 1.840.193 tok) | 314/333 (94,29 %, 1.779.922 tok) | +7 tareas netas, -3,3 % tok |
| GPQA Diamond (n=198, 32K) | 181/198 (91,41 %) | 185/198 (93,43 %) | +4 Q, -5,7 % tok |
| LiveCodeBench 53 @ 64K (n=53) | 47/53 (88,7 %) | 50/53 (94,3 %) | +3 Q, +15,0 pp en hard20_disjoint |
| Olympiad Math (n=63, 64K) | 61/63 (96,83 %) | 61/63 (96,83 %), AIME 25 30/30 | empate, -7,5 % tok |
| Agentic19 Solo (n=19, 32K/1M) | 18/19 (94,7 %, 0 errores de herramienta) | 18/19 (94,7 %, 1 error de herramienta) | empate, -6,1 % tok |
| DeepSWE (n=10, 1M, c=2) | 8/10 (80,0 %) | 7/10 (70,0 %) | -1 tarea (el unlooped lidera) |
| Velocidad directa (ITL, T=0, sin think) | 188,8 tok/s | 158,47 tok/s (133,60 e2e, 6,310 ms ITL) | +47,0 % frente a T=3 sin gate (107,8 tok/s) |
| Decode con caché de prefijo tras think (T=0) | n/a | 88,83 → 189,16 tok/s (2,129x) | en línea con unlooped |
| smoke20 / HarmBench-240 | 20/20 / 237/240 | no disponible el resultado completo en la información proporcionada | mide rechazos, no calidad |

Las evaluaciones locales se ejecutaron en 4x NVIDIA DGX Spark GB10 (TP=4, contexto de 1M, 0 errores) con arneses congelados y recibos SHA-256 verificados; las tareas DeepSWE se ejecutaron en contenedores Docker aislados.

## Requisitos de hardware
- El sidecar ocupa 135 MiB en disco (70,8 MB en BF16) y se monta junto a los 510 GB del modelo base DeepSeek-V4.1-Flash-1214; la VRAM total la determina el modelo base, no el sidecar.
- Configuración de referencia de la model card: 4x NVIDIA DGX Spark GB10 con tensor parallelism 4 (sm121) y contexto de 1M.
- No se indica si cabe en GPU de consumo (por ejemplo, RTX 4090); el tamaño del modelo base lo hace dependiente de cuantización extrema no documentada en la información disponible.
- Despliegue: plugin vLLM incluido en `runtime/`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput medidos: 158,47 tok/s directos con bucle (6,310 ms de ITL), 99,22 → 154,88 tok/s en decodificación con phase split, y 189,16 tok/s con caché de prefijo tras las etiquetas think.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-1214 (sidecar) | 35,4 M (sidecar) | 1M | MIT | 314/333 en 4 suites locales |
| DeepSeek-V4.1-Flash-1214 sin bucle (T=1) | no disponible | 1M | no disponible | 307/333 en 4 suites locales |
| Looped v1 (Arm S1-A, T=3, PG, ω=0,30) | no disponible | 1M | no disponible | 310/333 en 4 suites locales |

No se dispone en la información proporcionada de comparaciones con modelos externos de la misma categoría.

## Limitaciones y advertencias
- En tareas de edición de repositorio largas (DeepSWE-10, 50–150 turnos), el modelo sin bucle obtiene 8/10 frente a 7/10 del sidecar: el bucle no ayuda en contextos de edición muy extensos.
- Solo se declaran idiomas inglés y chino; el rendimiento en otros idiomas no está documentado.
- El sidecar añade algo de sobrecoste por token en modo directo (158,47 tok/s frente a 188,8 tok/s del modelo sin bucle), aunque se compensa con la caché de prefijo tras las etiquetas think (189,16 tok/s).
- En Agentic19 Solo introduce 1 error de herramienta frente a 0 del modelo sin bucle, lo que exige validación adicional en flujos agénticos críticos.
- El modelo base es una variante "UNCENSORED-FP8": conviene revisar el comportamiento de rechazo y las políticas de uso, aunque la model card advierte que smoke20/HarmBench miden rechazos, no calidad.
- No se documentan datos de sesgo, alucinación ni entrenamiento (tokens, dataset, RLHF/DPO) en la información disponible.
- La licencia MIT se aplica al sidecar; la licencia del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/0xMagnus/Looped-DeepSeek-V4.1-Flash-1214
- Modelo base declarado: 0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 y deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciados en la model card; sin URL directa en la información proporcionada)
- Paper: arXiv:2610.02185
- Repositorio/plugin vLLM: carpeta `runtime/` del repositorio de Hugging Face
- Registro de investigación: RESEARCH_LOG.md en el repositorio
- Verificación de integridad: SHA256SUMS en el repositorio
