# krexito/hydrastream-grand-trinity-r1-qwen-7b

## Resumen

HydraStream Grand Trinity OS es un conjunto de adaptadores ligeros (denominados "cartuchos" `.hstream`) y un router de cuatro clases que se montan sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, que permanece congelado al 100 %. El autor, krexito, publica el paquete bajo licencia Apache 2.0 con un tamaño total en disco de aproximadamente 1,36 MB, lo que supone una intervención mínima sobre el modelo original de 7 mil millones de parámetros.

El sistema resuelve un problema concreto: mejorar tres capacidades del modelo base (razonamiento matemático, generación de código Python y memoria de contexto largo de 128K) sin reentrenar el modelo ni provocar olvido catastrófico. Cada cartucho se activa dinámicamente mediante un router de cuatro clases (`Off`, `Vault_128K`, `Trim_Math`, `Trim_Code`) que decide, en función del prompt, qué adaptador aplicar; cuando el router selecciona `Off`, la salida es bit-exacta respecto al modelo base.

La relevancia de esta propuesta radica en su eficiencia: con apenas 1,36 MB de artefactos adicionales y un incremento de VRAM de unos 2,9 GB (de 15,3 GB a 18,21 GB en BF16 sobre A100-40GB), el autor reporta mejoras sustanciales en GSM8K (de 27,08 % a 73,96 %), MBPP (de 14,06 % a 57,81 %) y MATH-500 (de 36,67 % a 45,00 %), además de un rendimiento del 100 % en tareas de recuperación de contexto largo a 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de DeepSeek-R1-Distill-Qwen-7B) con adaptadores `.hstream` modulares y router de 4 clases |
| Parametros totales | 7B en el modelo base congelado; los cartuchos `.hstream` suman ~1,36 MB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (habilitado por el cartucho Vault) |
| Tipos de cuantizacion | 2-bit para los cartuchos `.hstream`; el modelo base se ejecuta en BF16 |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hstream` (cartuchos propietarios), `.pt` (router), safetensors para el modelo base |

## Arquitectura y entrenamiento

El modelo base es `DeepSeek-R1-Distill-Qwen-7B`, un transformer decoder-only de 7B parámetros destilado por DeepSeek a partir de su modelo R1 y afinado sobre Qwen-7B. Sobre ese modelo congelado, HydraStream monta tres cartuchos `.hstream` de 2 bits que actúan como adaptadores especializados: `hydrastream_vault_r1_7b.hstream` (308,4 KB) para memoria de contexto largo, `hydrastream_trim_math_r1_7b.hstream` (544,2 KB) para razonamiento matemático comprimido y `hydrastream_trim_code_r1_7b.hstream` (544,2 KB) para generación de código Python comprimido. El router `trinity_router_4class.pt` (aproximadamente 56 KB en FP32 o 14 KB en INT8) clasifica cada prompt en una de cuatro clases (`Off`, `Vault_128K`, `Trim_Math`, `Trim_Code`) con una precisión reportada del 100 % sobre 80 ejemplos held-out.

El autor no detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La innovación técnica principal es el intercambio en caliente (hot-swap) de cartuchos entre disco y GPU con latencias de 16,3 ms (Vault), 37,6 ms (Trim-Math) y 28,6 ms (Trim-Code), junto con un mecanismo de guarda que garantiza que, cuando el router selecciona `Off`, la diferencia máxima de logits respecto al modelo base es 0,000000 (preservación bit-exacta de prosa). El cartucho Trim-Math reduce la longitud de las etiquetas think en un factor de 2,80× y el Trim-Code en 1,74×.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento matemático mejorado mediante el cartucho Trim-Math: GSM8K pasa de 27,08 % a 73,96 % y MATH-500 zero-shot de 36,67 % a 45,00 %.
- Generación de código Python mejorada mediante el cartucho Trim-Code: MBPP con ejecución real pasa de 14,06 % a 57,81 %.
- Memoria de contexto largo de 128K tokens mediante el cartucho Vault, con 100 % en tareas de 1 salto, 100 % en 3 saltos y 100 %/0 % en tareas temporales.
- Enrutamiento automático de capacidades mediante un router de 4 clases con precisión reportada del 100 % sobre 80 ejemplos held-out.
- Preservación bit-exacta del comportamiento del modelo base cuando el router selecciona `Off` (diferencia máxima de logits de 0,000000 en WikiText-2).
- Modo de razonamiento con etiquetas think, con reducción de longitud en los cartuchos Trim-Math y Trim-Code.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos de nivel escolar y competición: el cartucho Trim-Math eleva GSM8K del 27,08 % al 73,96 % y reduce la longitud de las etiquetas think en 2,80×, lo que permite desplegar el modelo en escenarios de tutoría matemática con menor coste de generación y mayor precisión.
- Generación de código Python en pipelines de desarrollo: el cartucho Trim-Code multiplica por 4,11 el pass@1 en MBPP (de 14,06 % a 57,81 %) con ejecución real, lo que lo hace adecuado para asistentes de código integrados en entornos de CI/CD o revisión automática de parches.
- Recuperación de información en documentos largos: el cartucho Vault habilita contexto de 128K con 100 % de acierto en tareas de 1 y 3 saltos, útil para análisis de contratos, informes técnicos o bases de conocimiento extensas donde el modelo debe localizar y relacionar fragmentos distantes.
- Enrutamiento automático de consultas en producción: el router de 4 clases permite que un único modelo congelado atienda consultas de matemáticas, código, contexto largo o prosa general sin necesidad de desplegar varios modelos especializados, reduciendo el coste de infraestructura.
- Preservación de calidad en tareas de prosa general: cuando el router selecciona `Off`, la salida es bit-exacta respecto al modelo base, lo que permite usar el sistema en aplicaciones de generación de texto donde no se toleran regresiones por la incorporación de adaptadores.
- Evaluación e investigación de adaptadores modulares: el diseño de cartuchos `.hstream` de 2 bits con hot-swap en menos de 40 ms sirve como banco de pruebas para estudiar técnicas de adaptación ligera y enrutamiento dinámico sobre modelos congelados.
- Despliegue con presupuesto de VRAM ajustado: el sistema completo requiere 18,21 GB en BF16 sobre A100-40GB, frente a los 15,3 GB del modelo base, lo que lo hace viable en GPUs de 24 GB (RTX 4090) con cuantización adicional del modelo base.

## Benchmarks y rendimiento

| Benchmark | Base congelado 7B | + Grand Trinity OS (1,36 MB) |
|---|---|---|
| Router 4 clases (n=80 held-out) | — | 100,0 % (80/80) |
| Guarda de prosa Off-Route (WikiText-2) | 22,020 PPL | 0,000000 max logit diff (bit-exacto) |
| Vault a 128K (1-Hop / Temporal / 3-Hop) | — | 100,0 % / 100,0 %-0,0 % / 100,0 % |
| Trim-Math (GSM8K n=96 / n=48 routed) | 27,08 % (493,2 think) | 73,96 % (176,3 think, 2,80× más corto) / 68,75 % (n=48) |
| Trim-Math Zero-Shot OOD (MATH-500 n=60) | 36,67 % (928,6 think) | 45,00 % (+8,33 pts, 1,46× más corto) |
| Trim-Code (MBPP n=64, exec() real) | 14,06 % (571,4 think) | 57,81 % (+43,75 pts, 1,74× más corto) |
| VRAM pico (7B BF16 + 3 cartuchos) | 15,3 GB | 18,21 GB (core_h_max_diff = 0,0) |

Los datos proceden de la model card del autor y se han medido sobre una A100-40GB. No se han publicado resultados de benchmarks adicionales (como MMLU o HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,21 GB en BF16 con el modelo base y los tres cartuchos cargados simultáneamente (frente a 15,3 GB del modelo base solo), según la model card.
- GPU recomendadas: A100-40GB (entorno de medida del autor); H100 y GPUs con 24 GB o más son compatibles por presupuesto de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con el modelo base en BF16 y los cartuchos cargados; en GPUs de 16 GB sería necesario cuantizar el modelo base (por ejemplo, a 8 bits o 4 bits), extremo no documentado por el autor.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` y la librería `hydrastream_trinity` (clase `GrandTrinityOS`) sobre el modelo base cargado con `AutoModelForCausalLM`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el hot-swap de cartuchos entre disco y GPU se reporta en 16,3 ms (Vault), 37,6 ms (Trim-Math) y 28,6 ms (Trim-Code); el router tarda menos de 1 ms. No se reportan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HydraStream Grand Trinity OS (sobre DeepSeek-R1-Distill-Qwen-7B) | 7B base + 1,36 MB adaptadores | 128K (con Vault) | GSM8K 73,96 %, MBPP 57,81 %, MATH-500 45,00 % | Apache 2.0 | Hugging Face (krexito) |
| DeepSeek-R1-Distill-Qwen-7B (base) | 7B | 128K (nativo del base) | GSM8K 27,08 %, MBPP 14,06 %, MATH-500 36,67 % | Apache 2.0 | Hugging Face (deepseek-ai) |
| DeepSeek-R1-Distill-Qwen-14B | 14B | 128K | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (deepseek-ai) |
| Qwen2.5-7B-Instruct | 7B | 128K | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a los datos disponibles en la model card; no se han incluido cifras de benchmarks de los modelos alternativos porque no aparecen en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del paquete de adaptadores.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual ni de tasas de alucinación; el modelo base es un destilado de razonamiento y puede generar cadenas de pensamiento plausibles pero incorrectas.
- Limitaciones de idioma: la model card no especifica los idiomas soportados; el modelo base DeepSeek-R1-Distill-Qwen-7B está orientado principalmente a inglés y chino, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no detalla si los cartuchos `.hstream` y el router `.pt` heredan obligaciones adicionales; conviene revisar los términos del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Dependencia de una librería externa: el código de ejemplo importa `hydrastream_trinity`, que no se distribuye en el repositorio de Hugging Face (tamaño del repo: 0,0 GB); sin esa librería los cartuchos no son utilizables.
- Los resultados de benchmarks proceden únicamente de la model card del autor, con tamaños de muestra pequeños (n=48 a n=96 en GSM8K y MBPP, n=60 en MATH-500, n=80 en el router), por lo que la significación estadística es limitada.
- El router tiene una precisión reportada del 100 % sobre 80 ejemplos held-out, pero no se documenta su comportamiento fuera de distribución ni con prompts ambiguos.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0,0 GB, lo que sugiere que los artefactos pueden no estar efectivamente alojados o que la ficha está incompleta.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha actual, lo que constituye una inconsistencia en los metadatos que conviene verificar antes de usar el modelo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/krexito/hydrastream-grand-trinity-r1-qwen-7b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio referenciado en el código de ejemplo: https://huggingface.co/krexito/DeepSeek-R1-Distill-Qwen-7B-Math-Code-128K-HydraStream
