# nabshah/Gemma-4-31B-MLX-14G

## Resumen

Gemma-4-31B-MLX-14G es una cuantización mixta sub-4 bits del modelo multimodal google/gemma-4-31b-it, publicada por el usuario nabshah en Hugging Face. El repositorio ocupa 15,3 GB y los pesos exactos suman 14,17 GiB, lo que equivale a unos 3,62 bits por peso (bpw) de media, frente a los aproximadamente 62 GiB del checkpoint original en BF16. La cuantización se ha calibrado para funcionar directamente con mlx-lm estándar, sin kernels personalizados ni forks, y conserva los pesos de visión nativos.

El objetivo es habilitar la inferencia de un modelo de 31.000 millones de parámetros en Macs con Apple Silicon de 18 GB (por ejemplo, un M3 Pro) y dejar unos 3 GiB de margen adicional para la caché KV en equipos de 24 GB. Frente a las cuantizaciones MLX de 4 bits y NVFP4 habituales (17,15 GiB), reduce el peso en 3,0 GiB; frente a la variante GGUF UD-Q3_K_XL con visión de Unsloth (unos 15,2 GiB), la reduce en unos 1,3 GiB.

El modelo base es multimodal de tipo image-text-to-text y conversacional, con soporte de modo de razonamiento (thinking) mediante etiquetas think. La licencia es la Gemma Terms of Use, heredada del modelo base. El repositorio tiene un uso muy reducido (3 descargas, 0 likes) y fue creado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base pertenece a la familia Gemma 4, multimodal (image-text-to-text) y conversacional |
| Parametros totales | 31.000 millones (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; las evaluaciones del autor usan presupuestos de hasta 30K-32K tokens |
| Tipos de cuantizacion | MLX mixta sub-4 bits, 3,62 bpw de media (etiquetada como 3-bit / 3bit), grupo g64 |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | MLX safetensors (librería mlx), 14,17 GiB de pesos; repositorio de 15,3 GB |

## Arquitectura y entrenamiento

No se dispone de la arquitectura detallada del modelo base en la información proporcionada: se trata de un modelo multimodal de Google de la familia Gemma 4, con pipeline image-text-to-text y capacidad conversacional, que incluye un modo de razonamiento opcional (etiquetas think) desactivado por defecto en su plantilla de chat (enable_thinking=False). Tampoco se documentan en la ficha los volúmenes de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación de este repositorio es la cuantización: un esquema mixto de precisión sub-4 bits calibrado para mlx-lm estándar con grupos de 64 pesos, que comprime los pesos a 3,62 bpw conservando los pesos de visión. El autor indica que la evaluación se realizó descomprimiendo de forma idéntica en bits los pesos MLX publicados a BF16 y ejecutando evaluaciones por lotes con vLLM, lo que permite comparar directamente contra el BF16 oficial y contra NVFP4.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo de razonamiento opcional (etiquetas think) que mejora los resultados en STEM de nivel posgrado y matemáticas de competición.
- Comprensión de imágenes (image-text-to-text) con los pesos de visión nativos incluidos en la cuantización.
- Generación de código: el autor reporta 96,34 % en HumanEval y 75,43 % en LiveCodeBench v6 completo.
- Matemáticas: 91,80 % en MATH-500 y 70,00 % en AIME 2025 en modo thinking.
- Seguimiento de instrucciones: 84,47 % a nivel de prompt y 89,33 % a nivel de instrucción en IFEval.
- Conversación multiturno con plantilla de chat propia del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes: no documentado en la información disponible.

## Casos de uso

- Asistente local en un Mac de 18 GB: el modelo cabe en un M3 Pro de 18 GB gracias a sus 14,17 GiB de pesos, permitiendo un asistente conversacional multimodal sin conexión a la nube.
- Revisión de código en el portátil: con 96,34 % en HumanEval, puede usarse para explicar, revisar y generar código directamente en el entorno local de desarrollo, sin enviar código propietario a servicios externos.
- Análisis de imágenes con texto: la conservación de los pesos de visión permite describir capturas de pantalla, diagramas o documentos escaneados e integrar el resultado en flujos de trabajo locales.
- Resolución de problemas matemáticos y técnicos: en modo thinking, el modelo obtiene 91,80 % en MATH-500, útil para asistencia en cálculo, álgebra y problemas de física o ingeniería.
- Razonamiento científico de nivel avanzado: con 80,30 % en GPQA Diamond completo en modo reasoning, resulta adecuado para preguntas técnicas de posgrado en un entorno de investigación local.
- Generación de código competitivo y problemas algorítmicos: con 75,43 % en LiveCodeBench v6 y 90,00 % en la submuestra estratificada, sirve para practicar y resolver problemas de programación.
- Prototipado de aplicaciones multimodales: al ejecutarse en mlx-lm estándar, se puede integrar rápidamente en scripts de Python en macOS para experimentar con entrada de imagen y texto.
- Servidor local de bajo coste en un Mac de 24 GB: el margen de 3 GiB extra frente a las cuantizaciones de 4 bits permite mantener contextos de conversación más largos con la caché KV.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados descomprimiendo los pesos MLX a BF16 y ejecutando con vLLM (temperature=0.6, top_p=0.95; IFEval a temperature=0.0):

| Benchmark | Modo / presupuesto | Gemma-4-31B-MLX-14G (14,17 GiB) | BF16 oficial (~62 GiB) | NVIDIA NVFP4 (17,15 GiB) |
|---|---|---:|---:|---:|
| HumanEval | Completo, n=164 (8K) | 96,34 % (158/164) | ~96,5 % | — |
| MMLU-Pro | 14 categorías, n=140 (8K) | 85,71 % (120/140) | 85,25 % | 84,94 % |
| GPQA Diamond | Completo, n=198, thinking (32K) | 80,30 % (159/198) | 84,30 % | 85,35 % |
| LiveCodeBench v6 | Completo, n=175 (30K) | 75,43 % (132/175) | 80,0 % | 82,27 % |
| LiveCodeBench v6 | Estratificado, n=30 (16K) | 90,00 % (27/30) | — | — |
| IFEval | Completo, n=541 (4K) | 84,47 % prompt / 89,33 % instrucción | ~88 % | — |
| MATH-500 | Completo, n=500 (16K) | 91,80 % (459/500) | — | — |
| AIME 2025 | Completo, n=30, thinking (32K) | 70,00 % (21/30) | 87,92 % | 87,60 % |

Notas del autor: en GPQA Diamond, el resultado sobre las 188 preguntas no truncadas es 82,98 %; en AIME 2025, 6 problemas alcanzaron el límite de 30,7K tokens, y sobre los 24 restantes el resultado es 87,50 %. Activar el modo thinking (enable_thinking=True) sube GPQA Diamond de 67,68 % a 80,30 % (+12,6 puntos) y AIME 2025 de 66,67 % a 70,00 %. En LiveCodeBench v6 el rendimiento es 100 % en problemas fáciles y 84,6 % en medios. El autor reconoce que en problemas muy difíciles de AIME las variantes de 4 bits y NVFP4 tienen 3-5 puntos de ventaja.

## Requisitos de hardware

- VRAM/unificada para inferencia: 14,17 GiB de pesos publicados, más caché KV y sobrecarga del runtime; el autor la orienta a Macs de 18 GB (M3 Pro) y de 24 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 18 GB o más (M3 Pro de 18 GB, Macs de 24 GB); no se mencionan GPU NVIDIA, aunque la evaluación del autor se ejecutó con vLLM tras descomprimir a BF16, lo que requiere hardware de NVIDIA de alta gama.
- Cabe en GPU de consumo: sí, en Macs de Apple Silicon de 18 GB y 24 GB; no se dispone de datos para GPU de consumo NVIDIA porque el formato MLX es específico de Apple Silicon.
- Opciones de despliegue: mlx-lm estándar (comando mlx_lm.generate), sin kernels personalizados ni forks; el modelo base cuenta con variantes para llama.cpp (GGUF de Unsloth) y otros formatos, pero este repositorio es exclusivamente MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Comparativa de tamaño: 3,0 GiB menos que las cuantizaciones MLX de 4 bits y NVFP4 (17,15 GiB) y 1,3 GiB menos que la GGUF UD-Q3_K_XL con visión de Unsloth (unos 15,2 GiB); 4,4 veces menor que BF16 (~62 GiB).

## Comparativa con modelos similares

| Modelo | Formato | Tamaño de pesos | Mac objetivo | Licencia | Notas de rendimiento |
|---|---|---:|---|---|---|
| nabshah/Gemma-4-31B-MLX-14G | MLX g64 mixto 3,62 bpw | 14,17 GiB | 18 GB M3 Pro y 24 GB | Gemma Terms of Use | Ficha completa de benchmarks en la model card |
| lmstudio-community / mlx-community Gemma-4-31B 4-bit | MLX 4b/g64 | 17,15 GiB | 24 GB (caché KV justa) / 32 GB | Gemma Terms of Use | Sin datos en la información disponible |
| mlx-community/gemma-4-31b-it-nvfp4 | MLX nvfp4, 4b/g16 | 17,15 GiB | 24 GB (caché KV justa) / 32 GB | Gemma Terms of Use | Evaluado por el autor: 85,35 % GPQA Diamond, 82,27 % LiveCodeBench v6, 87,60 % AIME 2025 |
| mlx-community/gemma-4-31b-it-mxfp4 | MLX mxfp4, 4b/g32 | 16,25 GiB | 24 GB | Gemma Terms of Use | Sin datos en la información disponible |
| unsloth/gemma-4-31B-it-GGUF (UD-Q3_K_XL + mmproj) | GGUF (llama.cpp) | ~15,20 GiB | 24 GB | Gemma Terms of Use | Sirve para llama.cpp en lugar de MLX |
| google/gemma-4-31b-it (BF16) | BF16 | ~62,00 GiB | 96-128 GB | Gemma Terms of Use | Referencia BF16 de todos los benchmarks anteriores |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta de forma específica; como modelo generativo de 31B cuantizado, conviene validar las salidas en aplicaciones críticas.
- Cuantización agresiva: al usar 3,62 bpw, el autor reconoce pérdidas frente al BF16 oficial en problemas muy difíciles, concretamente 3-5 puntos en AIME 2025 y 4,7 puntos en LiveCodeBench v6 completo; también hay ligera pérdida en GPQA Diamond (80,30 % frente a 84,30 % en BF16).
- Truncaciones: varias evaluaciones alcanzaron el límite de tokens (6 de 30 en AIME 2025 y 1 en HumanEval), lo que indica que el presupuesto de contexto es un factor limitante en problemas complejos.
- Contexto limitado en inferencia local: el tamaño de la caché KV es el cuello de botella en Macs de 18-24 GB; los presupuestos de 30K-32K tokens usados en benchmarks pueden no ser alcanzables en el hardware objetivo.
- Modo thinking desactivado por defecto: la plantilla de chat del modelo base establece enable_thinking=False, por lo que hay que activarlo explícitamente para obtener el rendimiento máximo en STEM.
- Licencia: Gemma Terms of Use, heredada del modelo base; es necesario revisar sus condiciones antes de un uso comercial.
- Disponibilidad: repositorio creado el 24 de diciembre de 2026 con 3 descargas y 0 likes; no cuenta con validación de la comunidad.
- Formato exclusivo para Apple Silicon: los pesos MLX no se pueden ejecutar directamente en GPU NVIDIA sin reconversión.
- El recuento de parámetros del nombre (31B) no está verificado y no debe usarse para inferir tamaños de pesos o de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/Gemma-4-31B-MLX-14G
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Variante GGUF del modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Logs de evaluación: carpeta results/ del repositorio en Hugging Face
- Documentación de mlx-lm: no disponible en la información proporcionada
