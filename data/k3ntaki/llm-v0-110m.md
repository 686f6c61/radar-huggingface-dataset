# k3ntaki/llm-v0-110m

## Resumen

llm-v0-110m es un transformer decoder-only denso de 110,2 millones de parámetros (tamaño equivalente a GPT-2 small) desarrollado desde cero por el usuario k3ntaki como proyecto educativo. Incluye implementaciones propias del tokenizador BPE a nivel de byte, el modelo, la atención, los optimizadores Muon y AdamW, el bucle de entrenamiento, la muestra con caché KV, el ajuste conversacional y los métodos GRPO y DPO. Su relevancia radica en mostrar el pipeline completo de entrenamiento de un LLM en hardware de consumo: todo se entrenó en una única RTX 3060 de 12 GB.

El modelo se entrenó con 3.000 millones de tokens procedentes de FineWeb-Edu, Wikipedia en inglés, Cosmopedia v2, código Python con licencias permisivas y TinyStories, seguido de SFT conversacional con smol-smoltalk y everyday-conversations, un cold start aritmético más GRPO con recompensa verificable, y DPO con retroalimentación de IA según el enfoque de Constitutional AI. Se distribuye bajo licencia Apache-2.0 con contexto de 1.024 tokens y soporte exclusivo en inglés.

No es un asistente útil: el propio autor advierte que inventa hechos, falla en aritmética y no rechaza peticiones dañinas. Su valor está en el código reproducible y en la documentación de cada hito, no en el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con pre-norm RMSNorm, QK-norm, RoPE (base 10.000), MLP SwiGLU y bias en las proyecciones |
| Parametros totales | 110,2 M (embeddings de entrada y salida atadas) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en float32; no hay versiones cuantizadas publicadas) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tres variantes: base, chat-sft y final) |
| Capas / ancho / cabezas | 12 / 768 / 12 (atención multi-cabeza) |
| Tokenizador | BPE a nivel de byte, 32.768 tokens, entrenado desde cero; los dígitos se separan uno por token |
| Precision de entrenamiento | bf16 con precision mixta; pesos en float32 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso estándar de 12 capas, ancho 768 y 12 cabezas de atención multi-cabeza, con codificación posicional RoPE (base 10.000), normalización RMSNorm en configuración pre-norma, QK-norm, MLP SwiGLU y términos de bias. Esta combinación de bias con QK-norm no la soporta exactamente ninguna clase estándar de `transformers`, por lo que el modelo se ejecuta con el código propio incluido en el repositorio (`llm/`, `inference.py`) en lugar de `AutoModel`. Los embeddings de entrada y salida están atados.

El entrenamiento consta de cuatro fases. La preentrenamiento consumió 3.000 millones de tokens en 35,9 horas con Muon + AdamW: FineWeb-Edu (1.900 millones), Wikipedia en inglés (450 millones), Cosmopedia v2 (300 millones), Python con licencias permisivas (150 millones) y TinyStories (200 millones). Después, el SFT conversacional usó smol-smoltalk y everyday-conversations, calculando la pérdida solo sobre las respuestas del asistente: 137 millones de tokens en 99 minutos. La fase aritmética aplicó un cold start SFT sobre 10.000 problemas resueltos por script, seguido de GRPO con recompensa verificable. Por último, la fase de preferencias siguió el enfoque de Constitutional AI: el modelo generó dos respuestas para cada uno de 4.960 prompts y Qwen3-4B-Instruct-2507 las juzgó contra seis principios escritos (inocuidad, ausencia de repetición, concisión, honestidad sobre ser una IA, pertinencia y veracidad), en ambos órdenes para cancelar el sesgo de posición; con esas preferencias se entrenó DPO. El juez solo se usó para etiquetar datos y no es necesario en inferencia.

## Capacidades

- Generación de texto en inglés con continuaciones fluidas y formato conversacional (`<|user|>` / `<|assistant|>` / `<|end|>`).
- Razonamiento aritmético elemental: alrededor del 53% en sumas de un dígito y prácticamente 0% en multiplicaciones de dos dígitos.
- Generación de código Python básico, procedente de los 150 millones de tokens de codeparrot-clean.
- Modo conversacional tras el SFT y el ajuste de preferencias, con capacidad parcial de admitir ser una IA (15% de invención de vida personal en el modelo final frente al 33% tras el SFT).
- Muestra con caché KV, con API de streaming incluida.
- Sin soporte de tool calling, function calling, agentes, visión, audio ni capacidades multimodales.
- Sin multilingüismo: solo inglés.
- Sin entrenamiento de seguridad efectivo: no rechaza peticiones dañinas.

## Casos de uso

- Docencia sobre entrenamiento de LLM: reproducir cada hito (tokenizador BPE escrito a mano, Muon y AdamW, bucle de entrenamiento, GRPO, DPO) sobre una RTX 3060 permite estudiar el pipeline completo con costes de cómputo muy reducidos.
- Auditoría de salud de una conversación: comparar las tres variantes (base, chat-sft y final) con métricas de repetición e invención de vida personal ilustra qué añade cada fase (repetición del 51% al 39%, invención del 33% al 15%).
- Experimentación con Constitutional AI: el proceso de 4.960 prompts etiquetados por un juez Qwen3-4B y entrenados con DPO sirve de plantilla reproducible para aplicar preferencias en modelos pequeños.
- Benchmarks de referencia en hardware mínimo: HellaSwag (30,6% acc_norm en 10.042 ítems frente al 25% aleatorio y ~29,5% de GPT-2 small) y aritmética por niveles permiten comparar con otras arquitecturas de 100 M en una sola GPU de consumo.
- Infraestructura de inferencia mínima: ejecuta en CPU con PyTorch, safetensors y regex, útil como caso base para validar pipelines de despliegue locales o embebidos.
- Análisis de limitaciones en modelos pequeños: cuantificar la brecha entre fluidez y veracidad (el texto es fluido pero las afirmaciones son inventadas) sirve como advertencia empírica en informes técnicos.
- Aplicación ilustrativa de DPO con juez externo: el código y los datos de preferencias pueden reutilizarse como ejemplo de RLHF de bajo presupuesto sin necesidad de anotación humana.

## Benchmarks y rendimiento

| Métrica | Base | Chat SFT | Final |
|---|---|---|---|
| HellaSwag acc_norm (10.042 ítems; aleatorio 25%, GPT-2 small ~29,5%) | 30,4% | 29,9% | 30,6% |
| Aritmética greedy, media de 6 niveles (1 dígito + 1 dígito … 2 dígitos × 2 dígitos) | – | 3% | 12% |
| Invención de vida personal ante preguntas personales | – | 33% | 15% |
| Repetición de una frase (prompts útiles) | – | 51% | 39% |
| Tasa de victoria juzgada por Qwen3-4B frente al modelo previo al DPO (50% = igual) | – | 52% | 63%* |

\* El modelo final se entrenó con las preferencias de este juez, por lo que la tasa de victoria mide en parte lo que le gusta al juez. El resto de filas son comprobaciones scriptadas sobre prompts reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,44 GB (110,2 M parámetros); en bf16 rondarían los 0,22 GB, aunque no hay pesos bf16 publicados. Con caché KV para 1.024 tokens el consumo adicional es mínimo, por lo que cabe de sobra en cualquier GPU y en memoria de CPU.
- GPU recomendadas: entrenamiento en una sola RTX 3060 de 12 GB; inferencia viable en CPU, en GPUs integradas y en cualquier GPU con más de 1 GB de VRAM.
- GPU de consumo: sí, en todas; no necesita más de 1 GB para los pesos.
- Opciones de despliegue: el repositorio incluye un `inference.py` propio con carga de tokenizador, carga de variantes y streaming. No es compatible con `AutoModel` de `transformers` por la combinación de bias y QK-norm, y no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo informa de que la CPU es suficiente para ejecutarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-v0-110m | 110,2 M | 1.024 tokens | HellaSwag 30,6% acc_norm; aritmética 12% | Apache-2.0 | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1.024 tokens | HellaSwag ~29,5% acc_norm | MIT (código y pesos) | Hugging Face, formato `transformers` estándar |
| SmolLM2-135M | 135 M | 2.048 tokens | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | ~4 B | No disponible en esta ficha | Actúa como juez de preferencias del modelo | Apache-2.0 | Hugging Face |

La comparativa con SmolLM2-135M y Qwen3-4B-Instruct-2507 se ofrece por proximidad de tamaño y papel en el proyecto, respectivamente; sus cifras de benchmark no se han incluido porque no figuran en la información proporcionada.

## Limitaciones y advertencias

- Alucinación sistemática: el autor advierte que inventa hechos; a este tamaño, la fluidez y la veracidad son habilidades distintas y el ajuste de preferencias solo hizo las respuestas más ordenadas, no más ciertas. No se debe confiar en ninguna afirmación del modelo.
- Aritmética débil: alrededor del 53% en sumas de un dígito y casi 0% en multiplicaciones de dos dígitos.
- Sin entrenamiento de seguridad efectivo: no rechaza peticiones dañinas (0% en las pruebas del autor). No apto para entornos de producción.
- Sesgo y toxicidad no evaluados: no hay análisis publicado de sesgos ni de toxicidad.
- Solo inglés y contexto de 1.024 tokens: no soporta otros idiomas ni conversaciones largas; el conocimiento está limitado a los datos de entrenamiento.
- Restricciones de licencia: el modelo se publica bajo Apache-2.0, pero las fuentes de preentrenamiento incluyen Wikipedia (CC BY-SA 3.0 / GFDL) y TinyStories (CDLA-Sharing 1.0), con posibles obligaciones de atribución o compartición derivadas de los datos.
- Dependencia de código propio: no funciona con `AutoModel` de `transformers` por la combinación de bias y QK-norm; requiere el código incluido en el repositorio.
- La tasa de victoria del 63% frente al modelo previo al DPO se midió con el mismo juez usado para entrenar y, por tanto, está parcialmente sesgada.
- No es un asistente conforme a las expectativas: es un proyecto educativo y el autor lo desaconseja para cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/k3ntaki/llm-v0-110m
- GitHub (código, hitos y demo de chat): https://github.com/aakhalilian/llm-v0
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Wikipedia en inglés (2023-11-01): https://huggingface.co/datasets/wikimedia/wikipedia
- SmolLM Corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
