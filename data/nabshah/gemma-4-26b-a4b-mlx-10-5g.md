# nabshah/Gemma-4-26B-A4B-MLX-10.5G

## Resumen

Gemma-4-26B-A4B-MLX-10.5G es una cuantización sub-4-bit de precisión mixta (~3,22 bpw) del modelo multimodal `google/gemma-4-26b-a4b-it`, publicada por el usuario nabshah en Hugging Face. El modelo base es una arquitectura MoE (Mixture of Experts) de 26.000 millones de parámetros totales con 4.000 millones activos, capaz de procesar entradas de imagen y texto y generar respuestas conversacionales. La cuantización reduce el peso de ~52 GiB en BF16 a exactamente 10,40 GiB, lo que supone un factor de reducción de 5,0x.

La relevancia de esta versión reside en que cabe en el límite de memoria de trabajo de Metal de un Mac con 16 GB de RAM unificada (11,84 GiB por defecto), sin necesidad de ajustes de `sysctl`, kernels personalizados ni descarga a CPU. El autor reporta 10,03 GiB de pico de memoria Metal y 45,3 tok/s de velocidad de generación en un M1 Pro de 16 GB. Incluye visión nativa y se distribuye bajo la licencia Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; multimodal (image-text-to-text) |
| Parametros totales | 26B (según nomenclatura del modelo base) |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sub-4-bit de precisión mixta (~3,22 bpw), grupo g64; formatos de pesos MLX safetensors |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26b-a4b-it` emplea una arquitectura MoE de 26B parámetros totales y 4B activos por token, lo que permite un coste computacional efectivo equivalente a un modelo denso de 4B. Es multimodal nativo, con soporte de imagen y texto, y dispone de un modo de razonamiento (thinking) controlado por la etiqueta de pensamiento del canal, activado o desactivado según la configuración.

Esta versión concretada es una cuantización calibrada ejecutada con `mlx-lm` estándar (versión 0.32.2) sobre los pesos del modelo base, con precisión mixta y grupo de cuantización g64. No hay datos sobre los datos de entrenamiento originales, número de tokens, composición del dataset ni proceso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, visión nativa incluida en los pesos).
- Razonamiento y matemáticas (modo thinking disponible, recomendado desactivado en esta cuantización).
- Generación de código y resolución de problemas de programación.
- Capacidades multilingües: no especificadas en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.

## Casos de uso

- Asistente de código en un Mac de 16 GB: el modelo genera código Python con HumanEval del 96,34% y cabe en memoria unificada de 16 GB a 45,3 tok/s, lo que permite usarlo como asistente local en IDE sin GPU dedicada.
- Análisis de documentos con imágenes: al soportar entrada imagen-texto de forma nativa, puede procesar capturas de pantalla, diagramas o documentos escaneados y responder preguntas sobre ellos desde un portátil Apple Silicon.
- Prototipado de agentes con razonamiento largo: el modo thinking permite cadenas de razonamiento extendidas para tareas de matemáticas (MATH-500 80,40%, AIME 2025 56,67%), aunque el autor recomienda usarlo con control de truncado por riesgo de bucles.
- Evaluación de calidad de cuantizaciones: al incluir logs JSON por ítem para HumanEval, MMLU-Pro, IFEval, MATH-500, GPQA Diamond y LiveCodeBench v6, sirve como referencia reproducible para comparar otras cuantizaciones sub-4-bit.
- Asistente de atención al cliente local: conversación multi-turno sin conexión a internet en equipos Apple Silicon de 16 GB, útil en entornos con requisitos de privacidad.
- Edición y resumen de contenido mixto (texto + imagen) en flujos editoriales: el modelo puede describir imágenes y generar texto asociado con baja latencia local.
- Experimentación con modelos MoE cuantizados: nivel de compresión de 3,22 bpw con pérdida moderada en HumanEval (96,34% frente a ~96,0% en BF16) y mayor en LiveCodeBench v6 (42,86% frente a 77,1%), adecuado para estudiar el impacto de la compresión por tarea.

## Benchmarks y rendimiento

Datos medidos por el autor desactivando la cuantización de bit a bit a BF16 y evaluando con vLLM por lotes (temperature=0,6, top_p=0,95; IFEval con temperature=0,0):

| Benchmark | Split / Presupuesto | MLX-10.5G (10,40 GiB) | BF16 oficial (~52 GiB) | Xylolabs 3-bit (12,27 GiB) |
|---|---|---:|---:|---:|
| HumanEval | n=164 (8K) | 96,34% (158/164) | ~96,0% | 96,95% (159/164) |
| MMLU-Pro | n=140 (8K) | 76,43% (107/140) | 82,6% | 80,00% (112/140) |
| IFEval | n=541 (4K) | 82,99% prompt | ~86% | no disponible |
| MATH-500 | n=500 (16K) | 80,40% (402/500) | no disponible | 86,0% (n=50) |
| GPQA Diamond | n=198 (16K) | 63,64% (126/198) | 82,3% | no disponible |
| AIME 2025 | n=30 (32K) | 56,67% (17/30) | ~86% | no disponible |
| LiveCodeBench v6 | n=175 (32K) | 42,86% (75/175) | 77,1% | 76,67% (n=30) |

La precisión a nivel de instrucción en IFEval es 88,61%. En MATH-500, una pasada estratificada de 50 ítems obtuvo 82,00%. En GPQA en modo Thinking sin truncado el autor reporta 81,48%.

Rendimiento en M1 Pro de 16 GB con `mlx-lm 0.32.2`: carga en frío 15,7 s, memoria Metal pico 10,03 GiB (1,81 GiB de margen bajo el límite de 11,84 GiB), generación 45,3 tok/s y procesamiento de prompt en caliente 57,6 tok/s.

## Requisitos de hardware

- VRAM/unified memory: 10,40 GiB de pesos; pico medido de memoria Metal de 10,03 GiB en M1 Pro de 16 GB.
- Equipo objetivo: Mac Apple Silicon con 16 GB de RAM unificada; cabe sin necesita 24 GB.
- GPU recomendadas: Apple M1 Pro 16 GB (verificado por el autor); cualquier Apple Silicon con al menos 16 GB de memoria unificada; no se reportan pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 45,3 tok/s en generación y 57,6 tok/s en procesamiento de prompt en caliente sobre M1 Pro de 16 GB.

## Comparativa con modelos similares

| Variante | Formato | Tamano exacto de pesos | Cabe en Mac de 16 GB (≤11,84 GiB) |
|---|---|---:|---|
| `google/gemma-4-26b-a4b-it` (BF16) | BF16 | ~52,00 GiB | No |
| `lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit` | MLX 4b/g64 | 14,54 GiB | No (requiere 24 GB) |
| `mlx-community/gemma-4-26b-a4b-it-4bit` | MLX 4b/g64 | 14,29 GiB | No (requiere 24 GB) |
| `Jundot/gemma-4-26B-A4B-it-oQ3.5e-mtp` | MLX 3.5b | 13,61 GiB | No (requiere 24 GB) |
| `unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit` | MLX 3b | 12,28 GiB | No (>11,84 GiB) |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-3bit` | MLX 3b/g64 | 12,27 GiB | No (>11,84 GiB) |
| `nabshah/Gemma-4-26B-A4B-MLX-10.5G` | MLX g64 | 10,40 GiB | Si (10,03 GiB pico Metal) |

En rendimiento, el autor indica que supera a modelos densos de 12B–14B en 4-bit que caben en Mac de 16 GB en HumanEval (96,3%), MMLU-Pro (76,4%), IFEval (83,0%) y GPQA (63,6%), con una velocidad 2,5 veces mayor (45,3 tok/s) y visión nativa. Para Macs de 18–24 GB se recomienda su variante `nabshah/Gemma-4-31B-MLX-14G`.

## Limitaciones y advertencias

- La cuantización a 3,22 bpw degrada tareas de razonamiento y código de contexto largo: LiveCodeBench v6 cae a 42,86% frente a 77,1% en BF16, GPQA Diamond a 63,64% frente a 82,3% y AIME 2025 a 56,67% frente a ~86%.
- El autor desaconseja el modo Thinking (`enable_thinking=True`): las cadenas largas de pensamiento pueden entrar en bucles; recomienda el modo no-thinking por defecto.
- La arquitectura MoE comprimida agresivamente preserva bien el conocimiento (81,48% en GPQA Thinking no truncado), pero no se garantiza consistencia entre tareas.
- Riesgo de alucinación inherente a modelos conversacionales: no se aportan tasas de error específicas en la información disponible.
- Sesgos conocidos: no se documentan en la ficha proporcionada.
- Idiomas soportados: no disponibles; no se garantiza calidad uniforme fuera del inglés.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de Google, no es una licencia abierta permisiva.
- El recuento de parámetros figura como "sin verificar" en la información del repositorio; el tamaño de pesos (11,2 GB de repo y 10,40 GiB declarados) es el dato explícito disponible.
- Modelo con 6 descargas y 0 likes: sin adopción comunitaria demostrada, por lo que no hay validación independiente más allá de los logs del autor.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/Gemma-4-26B-A4B-MLX-10.5G
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Variante 14G recomendada para 18–24 GB: https://huggingface.co/nabshah/Gemma-4-31B-MLX-14G
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Logs de resultados del autor: carpeta `results/` dentro del repositorio de Hugging Face.
