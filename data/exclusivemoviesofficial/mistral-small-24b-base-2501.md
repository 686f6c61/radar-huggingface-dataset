# ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501

## Resumen

Mistral-Small-24B-Base-2501 es un modelo de lenguaje base de 24B parámetros desarrollado por Mistral AI, publicado en enero de 2025 como la piedra angular de la familia "Small 3". Se trata de un transformer denso (no MoE) con 23.572.403.200 parámetros de pesos según los metadatos del Hub, una ventana de contexto de 32.000 tokens y un tokenizador Tekken con vocabulario de 131.000 tokens. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones.

El modelo está pensado como base para fine-tuning y como alternativa de tamaño medio (por debajo de los 70B) con capacidades comparables a modelos más grandes en razonamiento, multilingüismo y generación de código. Soporta decenas de idiomas, entre ellos inglés, francés, alemán, español, italiano, portugués, chino, japonés, coreano, ruso, neerlandés y polaco.

Es relevante ahora porque Mistral AI lo libera como base abierta y recomienda su versión Instruct (Mistral-Small-24B-Instruct-2501) para uso conversacional, mientras que esta variante base está orientada a desarrolladores que necesitan adaptar el modelo a dominios específicos. La ficha que nos ocupa corresponde a un repositorio espejo de ExclusiveMoviesOfficial, que copia byte a byte los pesos originales de Mistral AI sin modificarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE); detalles internos de capas y atención no disponibles en la información proporcionada |
| Parámetros totales | 23.572.403.200 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos se distribuyen en safetensors; cuantizaciones GGUF/AWQ/GPTQ no confirmadas por el autor) |
| Idiomas soportados | Inglés, francés, alemán, español, italiano, portugués, chino, japonés, ruso, coreano (la model card menciona además neerlandés y polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizador | Tekken, vocabulario de 131.000 tokens |
| Tamaño del repositorio | 94,3 GB |
| Librería declarada | vllm |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de describirla como un transformer denso de 24B parámetros con 32.000 tokens de contexto y tokenizador Tekken de 131.000 entradas. No se especifican el número de capas, la dimensión del modelo, el tipo de atención (MHA/GQA/MQA), ni si emplea técnicas como attention lineal o decodificación especulativa.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La model card indica únicamente que se trata de un modelo base, sin fine-tuning instruct, y que Mistral AI publica por separado la versión Instruct (Mistral-Small-24B-Instruct-2501) para uso conversacional. La model card también señala que Mistral AI planea lanzar modelos comerciales con capacidades especializadas (mayor contexto, modalidades adicionales, conocimiento de dominio) fuera de lo que contribuye a la comunidad.

## Capacidades

- Generación de texto en decenas de idiomas, con especial énfasis en inglés, francés, alemán, español, italiano, portugués, chino, japonés, coreano y ruso.
- Razonamiento conversacional y de múltiples pasos, según la model card ("state-of-the-art conversational and reasoning capabilities").
- Generación de código: la model card reporta resultados en MBPP (pass@1 de 69,64), lo que indica capacidad de síntesis de código en Python.
- Razonamiento matemático: resultados en GSM8K (80,73 con 5-shot, maj@1) y MATH (45,98 con 4-shot, MaJ).
- Capacidad multilingüe evaluada con MMLU por idioma (francés 78,03; alemán 77,69; español 78,86; ruso 75,64; chino 70,35; coreano 56,42; japonés 74,46).
- Al ser un modelo base, no incluye de serie un modo de chat ni plantilla de instrucciones; el soporte de tool calling, function calling y comportamiento de agente no está confirmado en la información disponible para esta variante base (sí suele estar en la versión Instruct).
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Fine-tuning para dominios verticales: al ser un modelo base con licencia Apache 2.0 y 24B parámetros, es adecuado como punto de partida para SFT/DPO en sectores como legal, sanitario o financiero, donde se necesita adaptar el modelo a vocabulario y estilos propios sin partir de un modelo cerrado.
- Generación de código en pipelines internos: con un rendimiento de 69,64 en MBPP pass@1, puede integrarse como componente de autocompletado o generación de tests en herramientas de desarrollo, siempre que se añada una capa de instrucciones o fine-tuning.
- Razonamiento matemático asistido: los resultados en GSM8K (80,73) y MATH (45,98) lo hacen viable para tutores o asistentes de resolución de problemas de nivel escolar y preuniversitario, con verificación humana en producción.
- Procesamiento multilingüe en atención al cliente: su cobertura de diez idiomas con MMLU por encima de 70 en la mayoría (excepto coreano, 56,42) permite construir sistemas de clasificación, resumen y respuesta en varios idiomas europeos y asiáticos.
- Extracción y estructuración de información: como base para tareas de NER, resumen y generación de JSON mediante fine-tuning, aprovechando la ventana de 32.000 tokens para documentos largos.
- Evaluación comparativa de técnicas de alineación: investigadores que necesitan un modelo base de tamaño medio con licencia permisiva para estudiar RLHF, DPO o métodos de instrucción sin depender de modelos cerrados.
- Destilación y modelos derivados: al ser un base de 24B con licencia Apache 2.0, es candidato para destilación hacia modelos más pequeños o para servir como profesor en pipelines de generación de datos sintéticos.

## Benchmarks y rendimiento

Resultados publicados en la model card para Mistral-Small-24B-Base:

| Benchmark | Métrica | Mistral-Small-24B-Base |
|---|---|---|
| MMLU | 5-shot | 80,73 |
| MMLU Pro | 5-shot, CoT | 54,37 |
| GPQA Main | 5-shot, CoT | 34,37 |
| TriviaQA | 5-shot | 80,32 (la tabla también reporta 76,6 en una segunda fila) |
| ARC-c | 0-shot | 91,29 |
| MBPP | pass@1 | 69,64 |
| GSM8K | 5-shot, maj@1 | 80,73 |
| MATH | 4-shot, MaJ | 45,98 |
| AGIEval | - | 65,80 |

MMLU por idioma:

| Benchmark | Mistral-Small-24B-Base |
|---|---|
| French MMLU | 78,03 |
| German MMLU | 77,69 |
| Spanish MMLU | 78,86 |
| Russian MMLU | 75,64 |
| Chinese MMLU | 70,35 |
| Korean MMLU | 56,42 |
| Japanese MMLU | 74,46 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 47 GB solo para pesos, más overhead de activaciones y KV cache para 32.000 tokens; en la práctica se recomienda al menos 80 GB para contexto completo.
- Cuantización a 8 bits: alrededor de 24 GB de pesos, viable en GPUs de 40-48 GB (A100 40GB, A6000, L40S) con margen para KV cache.
- Cuantización a 4 bits: alrededor de 12-14 GB de pesos, lo que permite ejecución en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto reducido.
- GPU recomendadas: H100 80GB o A100 80GB para bf16 con contexto completo; A100 40GB o L40S para fp8/8-bit; RTX 4090 para cuantizaciones 4-bit.
- Opciones de despliegue: la librería declarada en el Hub es vllm, por lo que vLLM es la vía natural de servicio en producción. También son compatibles llama.cpp, Ollama, TGI y transformers, aunque la información proporcionada no confirma cuantizaciones GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 94,3 GB, lo que sugiere pesos en múltiples precisisiones (probablemente bf16 y fp8) además de archivos auxiliares.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos para construir una comparativa rigurosa. Como referencia estructural, el propio autor menciona que Mistral-Small-24B-Base-2501 se posiciona en la categoría de modelos "small" por debajo de 70B, y que existe una versión Instruct de la misma familia (Mistral-Small-24B-Instruct-2501) orientada a uso conversacional. Cualquier comparación con otros modelos de 20-30B parámetros (por ejemplo, familias Qwen, Llama o Gemma) requeriría datos que no están en la información disponible.

## Limitaciones y advertencias

- Es un modelo base, no Instruct: no sigue instrucciones de forma fiable sin fine-tuning o sin usar la versión Instruct de la familia. No debe desplegarse directamente como asistente conversacional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado en la información disponible evaluaciones de fidelidad (TruthfulQA, etc.) para esta variante.
- Sesgos conocidos: no se documentan en la información proporcionada; la model card enlaza papers de evaluación de sesgo (BBQ, Winogender, WinoBias, ToxiGen) pero no incluye resultados.
- Limitaciones de idioma: el coreano obtiene un MMLU de 56,42, notablemente inferior al resto de idiomas evaluados (por encima de 70 en la mayoría). El rendimiento en idiomas no listados no está garantizado.
- Ventana de contexto de 32.000 tokens: adecuada para documentos medios, pero insuficiente para casos que requieran 128k o más sin técnicas de recuperación externa.
- Licencia Apache 2.0: permite uso comercial y modificación; no obstante, el repositorio concreto que nos ocupa es una copia no oficial de ExclusiveMoviesOfficial, por lo que la procedencia de los pesos debe verificarse contra el repositorio original de Mistral AI antes de usarlos en producción.
- Repositorio espejo: la model card indica que los pesos son copias byte a byte del repositorio oficial de Mistral AI (revisión b0a2e4ed093c26997495ae625528f81ea04b749f), con 20 archivos idénticos. Cualquier cambio posterior en el repositorio oficial no se reflejará automáticamente en esta copia.
- No se confirma en la información disponible el soporte de tool calling, function calling ni comportamiento de agente para esta variante base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501
- Repositorio original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Versión Instruct: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Blog de Mistral AI sobre Mistral Small 3: https://mistral.ai/news/mistral-small-3/
- Política de privacidad de Mistral AI: https://mistral.ai/terms/
- Papers citados en la model card (evaluaciones): MMLU https://arxiv.org/abs/2009.03300, HellaSwag https://arxiv.org/abs/1905.07830, PIQA https://arxiv.org/abs/1911.11641, SocialIQA https://arxiv.org/abs/1904.09728, BoolQ https://arxiv.org/abs/1905.10044, WinoGrande https://arxiv.org/abs/1907.10641, CommonsenseQA https://arxiv.org/abs/1811.00937, OpenBookQA https://arxiv.org/abs/1809.02789, ARC https://arxiv.org/abs/1911.01547, TriviaQA https://arxiv.org/abs/1705.03551, HumanEval https://arxiv.org/abs/2107.03374, MBPP https://arxiv.org/abs/2108.07732, GSM8K https://arxiv.org/abs/2110.14168, RealToxicityPrompts https://arxiv.org/abs/2009.11462, BOLD https://arxiv.org/abs/2101.11718, CrowS-Pairs https://aclanthology.org/2020.emnlp-main.154/, BBQ https://arxiv.org/abs/2110.08193v2, Winogender https://arxiv.org/abs/1804.09301, TruthfulQA https://arxiv.org/abs/2109.07958, WinoBias https://arxiv.org/abs/1804.06876, MATH https://arxiv.org/abs/2103.03874, AGIEval https://arxiv.org/abs/2304.06364, BIG-bench https://arxiv.org/abs/2206.04615, ToxiGen https://arxiv.org/abs/2203.09509, MMLU Pro https://arxiv.org/abs/2406.01574, GPQA https://arxiv.org/abs/2311.12022
- Natural Questions (dataset): https://github.com/google-research-datasets/natural-questions
