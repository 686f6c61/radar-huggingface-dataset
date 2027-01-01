# 314rock/tinyaccent-prk

## Resumen

TinyAccentor v5 en formato PRK v1 es una conversión cuantizada del modelo base `314rock/TinyAccentor`, un sistema de etiquetado de tokens especializado en la detección de la sílaba tónica de palabras en ucraniano. El desarrollo corre a cargo del usuario 314rock y el objetivo es claro: ejecutar la acentuación automática en entornos con recursos muy ajustados, como CPU nativa o WebAssembly, sin depender de GPU ni de conexión a red.

La arquitectura está formada por 8,53 millones de parámetros neuronales y una cadena de etapas que incluye una CharCNN (etapa 2) y un transformer de contexto (etapa 3), complementada con léxicos embebidos de copia cero. El modelo está cuantizado en post-entrenamiento con esquemas W4A8/W8A7, y los pesos se distribuyen en distintos niveles de calidad y tamaño que van de los 6,19 MiB (Compact) a los 10,12 MiB (Quality).

Su relevancia actual reside en que ofrece un pipeline offline, ligero y portable para una tarea lingüística concreta (acentuación de palabras ucranianas) que suele requerir modelos mucho más grandes. El formato PRK v1 está diseñado para P-Run, un runtime escrito en Rust con soporte WASM, y la licencia Apache 2.0 permite uso comercial y redistribución sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CharCNN + transformer de contexto (etapa 2 + etapa 3), con léxicos embebidos de copia cero |
| Parametros totales | 8,53 M neuronales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 y W8A7 (cuantización post-entrenamiento en formato PRK v1) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | PRK v1 (.prk), contenedor de P-Run; arquitectura `ARCH_TINYACCENT_V1 = 3` |

## Arquitectura y entrenamiento

El modelo se estructura en dos etapas principales: una CharCNN (etapa 2) que procesa secuencias de caracteres y un transformer de contexto (etapa 3) que refina la predicción de la sílaba tónica a nivel de palabra y discurso. A esto se añaden léxicos embebidos de tipo `FCD1`/`FCH1`/`SVOC` con acceso de copia cero, lo que reduce la memoria pico en comparación con el formato `.tacc` independiente. El paquete cuantizado incluye kernels enteros AVX2 para W4A8 y W8A7, que aceleran tanto la CharCNN como el transformer de contexto.

No se han publicado datos detallados sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicó RLHF o DPO. La tarjeta del modelo indica únicamente que la conversión a PRK v1 no implicó reentrenamiento ni ajuste fino: los pesos provienen directamente de `314rock/TinyAccentor` v5. La cuantización es de tipo post-entrenamiento y se ofrecen variantes Compact (6,19 MiB), Balanced (8,13 MiB) y Quality (10,12 MiB).

## Capacidades

- Etiquetado de tokens para acentuación de palabras en ucraniano, incluyendo homógrafos heterónimos.
- Manejo de palabras fuera de vocabulario (OOV) con una tasa de acierto declarada del 97,95 %.
- Procesamiento de contexto discursivo (evaluación de pares estrictos de discurso).
- Inferencia totalmente offline, sin red, en CPU nativa y en WebAssembly.
- Ejecución en Rust y en Node.js 22 con `relaxed-simd` (modo Float).
- Resolución de dobletes acentuales (evaluación PR#3 Doublet-Aware).
- No incluye generación de texto abierto, visión, audio ni tool calling; es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo marca la sílaba tónica de cada palabra para alimentar el componente prosódico de un sistema TTS. Su bajo consumo (12-17 MiB de RAM pico) permite integrarlo en dispositivos embebidos y en navegadores.
- Diccionarios y correctores ortográficos offline: útil para aplicaciones de escritorio o extensiones de navegador que necesitan señalar acentos en textos ucranianos sin conexión, con un tamaño total inferior a 10 MiB.
- Aplicaciones web mediante WASM: el paquete de 225,1 KiB de WASM y la memoria lineal de 8,56-12,44 MiB permiten ejecutar la acentuación en el cliente (Node.js 22, navegador) con latencias de 12-13 ms p50.
- Procesamiento de corpus lingüísticos en servidores sin GPU: mediante los kernels AVX2 y el modo multihilo (hasta 4 hilos), el modelo procesa textos con un throughput de aproximadamente 4,37 ms por lote en 4 hilos.
- Sistemas de lectura asistida y accesibilidad: en aplicaciones que resaltan la sílaba tónica para personas con dislexia o para aprendizaje de idiomas, donde la inferencia local y rápida es un requisito.
- Pipeline de anotación automática de datos: como preetiquetador de palabras acentuadas en proyectos de creación de corpus, aprovechando la alta precisión OOV (97,95 %) y el bajo coste computacional.
- Verificación de homógrafos en correctores: la evaluación UNLP 2025 (Macro-F1 de 80,22 % en heterónimos) indica que puede asistir en la desambiguación de palabras con acento variable según el contexto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Conjunto / Metrica | Valor |
|---|---|
| UK-StressBench v1.0.2 — Composite Score (P-Run Compact) | 91,61 % (accuracy) |
| UK-StressBench v1.0.2 — Discourse Strict Pair | 60,00 % (accuracy) |
| UK-StressBench v1.0.2 — OOV Accuracy | 97,95 % (accuracy) |
| UNLP 2025 Ukrainian Word Stress — Official Macro-F1 (Heteronyms) | 80,22 % (F1) |
| UNLP 2025 Ukrainian Word Stress — PR#3 Macro-F1 (Doublet-Aware) | 86,70 % (F1) |

La model card incluye además comparativas frente al formato `.tacc` independiente (v0.6.1) en distintos conjuntos (Head mF1, Long mF1, Mykyta Word). En todos los casos, las variantes P-Run mantienen o superan ligeramente las métricas del formato original, mientras reducen el tamaño (6,19-10,12 MiB frente a 9,59 MiB) y la RAM pico (12,39-16,70 MiB frente a 26,32 MiB).

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- RAM pico estimada: 12,39 MiB (Compact), 14,41 MiB (Balanced) y 16,32-16,70 MiB (Quality) según la variante.
- GPU: no requerida ni recomendada; el runtime está optimizado para CPU x86 con AVX2.
- Compatibilidad con GPU de consumo: no aplica; no hay backend GPU documentado.
- Despliegue: runtime P-Run (Rust) en CPU nativa y WebAssembly (Node.js 22 con `relaxed-simd`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 6,011 ms de media (p50 5,036 ms) en 1 hilo y 4,366 ms (p50 3,615 ms) en 4 hilos para la variante Compact; 12,5-13,2 ms p50 en WASM (Node.js 22).
- Tiempo de carga en frío: 2,0-3,2 ms.
- Tamaño del binario WASM: 225,1 KiB; memoria lineal total de 8,56-12,44 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyAccentor v5 PRK (este modelo) | 8,53 M neuronales | no disponible | Apache 2.0 | PRK v1 (.prk) | 6,19-10,12 MiB, CPU/WASM, UKSB 91,61 % |
| TinyAccentor v0.6.1 (standalone `.tacc`) | 8,53 M neuronales (mismo origen) | no disponible | Apache 2.0 (según modelo base) | `.tacc` | 9,59 MiB, 26,32 MiB RAM pico, UKSB 91,55 % |
| Otros modelos de acentuación ucraniana (tipo transformer grande) | no disponible | no disponible | variable | safetensors / ONNX | No hay datos públicos en la información disponible |

La información disponible no permite establecer una comparativa detallada con alternativas externas (por ejemplo, modelos de Hugging Face para acentuación ucraniana). La única comparación directa es frente al formato `.tacc` del mismo modelo base, donde PRK v1 reduce la RAM pico entre un 38 % y un 53 % y mejora la latencia (hasta 2,48× en 4 hilos).

## Limitaciones y advertencias

- El modelo está restringido al ucraniano (uk); no cubre otros idiomas ni variantes dialectales de forma declarada.
- La métrica Discourse Strict Pair (60,00 %) y el Macro-F1 de heterónimos en UNLP 2025 (80,22 %) indican que la desambiguación de acentos en función del contexto discursivo sigue siendo un punto débil.
- Todos los resultados de benchmarks están marcados como no verificados (`verified: false`).
- Los pesos PRK v1 requieren una versión de P-Run que incluya soporte para `tinyaccent-v1`, `lilstressor-v1` y `lilnormalizer-v11`, que según la model card aún no está disponible en el momento de la publicación.
- El modelo no realiza generación de texto libre ni razonamiento generativo; usarlo fuera de la tarea de etiquetado de acentos producirá resultados inválidos.
- No se documentan sesgos demográficos ni lingüísticos específicos; al tratarse de un modelo pequeño y especializado, el riesgo de alucinación se limita a etiquetas de acento incorrectas en palabras ambiguas o poco frecuentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y la compatibilidad con el runtime P-Run (cuyas condiciones no se detallan en la información disponible).
- El número de descargas y likes es 0, por lo que la comunidad de usuarios todavía no ha validado el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/314rock/tinyaccent-prk
- Modelo base: https://huggingface.co/314rock/TinyAccentor
- Repositorio P-Run: https://github.com/314rock/P-Run
- LilStressor v22 PRK: https://huggingface.co/314rock/lilstressor-uk-prk
- LilNormalizer v11 PRK: https://huggingface.co/314rock/lilnormalizer-uk-prk
- Dataset UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Conjunto UNLP 2025 Ukrainian Word Stress: no disponible
