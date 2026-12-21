# Beling86/Ornith-3.55BPW

## Resumen

Ornith-3.55BPW es una cuantización de precisión mixta generada con AutoRound v3.2 sobre el modelo ornith-ai/Ornith-1.5-122B, un ajuste fino de Qwen3.5-122B-A10B con arquitectura MoE (mezcla de expertos). El checkpoint resultante ocupa 50,5 GiB y promedia 3,55 bits por peso, incluyendo pesos empaquetados, escalas, puntos cero y las partes que permanecen en BF16. El autor es Beling86 y el modelo está pensado específicamente para servirse con vLLM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño (122B de parámetros totales, 10B activos según la nomenclatura A10B del modelo base) en hardware mucho más modesto que su versión BF16, manteniendo una fidelidad razonable frente al original: el autor reporta un KL medio de 0,154 y una concordancia top-1 del 89,6% en un conjunto de evaluación held-out de 24 secuencias de 1.024 tokens. Es un modelo solo de texto: la torre de visión del modelo base ha sido eliminada.

El modelo se publicó el 26 de noviembre de 2026 y se actualizó el 20 de diciembre de 2026. Cuenta con 68 descargas y 0 likes en el Hub, lo que indica que es una publicación reciente y de nicho. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen3.5-122B-A10B, con capas GDN (atención lineal) y capas de atención completa; tipo `qwen3_5_moe_text` |
| Parametros totales | 122B (modelo base); 14.938.515.456 parámetros según metadatos del Hub (probablemente parámetros activos o parciales) |
| Parametros activos | 10B (según nomenclatura A10B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta: W3A16 (expertos enrutados, grupo 64 y grupo 128, simétrico), W8A16 (proyecciones GDN, atención completa, expertos compartidos), BF16 (routers, gates, embeddings, LM head, normas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors, formato `auto_round:auto_gptq`; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen3.5-122B-A10B, lo que implica 122B de parámetros totales con aproximadamente 10B activos por token. La arquitectura combina capas GDN (atención lineal, presumiblemente Gated DeltaNet) con capas de atención completa, y contiene 48 capas con expertos compartidos más expertos enrutados distribuidos en múltiples capas. La cuantización se aplicó con AutoRound 0.16.1 (algoritmo SignRound) sobre un corpus de calibración equilibrado de 512 secuencias de 2.048 tokens, cubriendo 5 dominios y usando la plantilla de chat del propio modelo.

El diseño de precisión mixta es el aspecto técnico más destacable: los expertos enrutados de 15 capas concretas (0, 3, 4, 13, 14, 16, 17, 18, 20, 21, 22, 30, 36, 38, 39) se cuantizan a W3A16 con grupo 64, mientras que los expertos de las 33 capas restantes usan W3A16 con grupo 128. Las proyecciones de atención y los expertos compartidos se mantienen en W8A16, y los componentes sensibles (routers, gates, embeddings, LM head y normas) permanecen en BF16. Esta distribución busca preservar la fidelidad en las capas más críticas sin disparar el tamaño del checkpoint.

El autor reporta métricas de fidelidad frente al BF16 original mediante KL teacher-forced de vocabulario completo sobre un conjunto de evaluación held-out de 24 × 1.024 tokens, disjunto del corpus de calibración. Los resultados globales son: KL medio 0,154 (±0,004), KL mediano 0,0088, concordancia top-1 del 89,6%, P99 KL de 2,74 y P99,9 de 6,90. Por dominios, chat obtiene KL medio 0,0758 y top-1 del 90,5%; code 0,161 y 94,4%; math 0,180 y 90,0%; prose 0,308 y 81,1% (el dominio con mayor degradación). La perplejidad agregada pasa de 3,30 en BF16 a 3,40 en cuantizado. Se compara con una versión previa `Ornith-3.63BPW` (51,7 GiB) que tenía KL medio 0,168 y top-1 del 89,1%, lo que muestra una mejora ligera en esta versión de 3,55 BPW.

## Capacidades

- Generación de texto conversacional, con plantilla de chat propia del modelo base.
- Razonamiento y matemáticas: el autor evalúa dominios de math y reporta KL medio de 0,180 y concordancia top-1 del 90,0%.
- Generación de código: dominio code evaluado con KL medio de 0,161 y top-1 del 94,4%, el mejor de los dominios medidos.
- Redacción de prosa: dominio prose evaluado, aunque es el que más degradación sufre (KL 0,308, top-1 81,1%).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen3.5 suele soportarlo, pero no se confirma aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades de visión: eliminadas explícitamente (torre de visión retirada, modelo solo de texto).
- Modo thinking: no disponible en la información proporcionada.
- Compatibilidad con vLLM mediante parche `vllm-patch.py` que corrige el parser INC para capas `RoutedExperts` de ancho de bits mixto (expertos de 2/3 bits en kernels Humming, capas de 4/8 bits en Marlin).

## Casos de uso

- Servicio de chat conversacional en producción con vLLM: el modelo está empaquetado específicamente para vLLM (`vllm serve Beling86/Ornith-3.55BPW --trust-remote-code --dtype bfloat16`), con un checkpoint de 50,5 GiB que cabe en una GPU de 80 GB (A100/H100) y permite servir un MoE de 122B con 10B activos por token a un coste de memoria muy inferior al BF16.
- Generación de código asistida: el dominio code es el mejor preservado tras la cuantización (top-1 94,4%, KL 0,161), por lo que es adecuado para autocompletado, revisión y generación de fragmentos de código en pipelines de desarrollo.
- Razonamiento matemático y resolución de problemas: el dominio math mantiene top-1 del 90,0% con KL 0,180, suficiente para asistencia en cálculo, demostraciones y explicaciones paso a paso.
- Procesamiento por lotes de texto en entornos con VRAM limitada: al ocupar 50,5 GiB en lugar de los ~244 GB de un BF16 de 122B, permite ejecutar inferencia offline sobre corpus grandes en una sola GPU de 80 GB.
- Evaluación comparativa de técnicas de cuantización: el autor publica métricas detalladas de fidelidad (KL por dominio, top-1, PPL) que lo convierten en un caso de estudio útil para investigadores que comparan AutoRound v3.2 frente a otras técnicas (GPTQ, AWQ) en modelos MoE.
- Despliegue en clústeres con GPUs de gama alta: al ser compatible con vLLM y usar kernels Marlin y Humming, se integra en infraestructuras de serving estándar con tensor parallelism si se requiere mayor throughput.
- Fine-tuning ligero o adaptación con LoRA: aunque no se declara soporte explícito, el formato safetensors y la librería transformers permiten cargarlo para adaptaciones posteriores, siempre que el hardware lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización frente al BF16 original:

| Metrica | Valor global | Chat | Code | Math | Prose |
|---|---:|---:|---:|---:|---:|
| Posiciones evaluadas | 24.552 | 10.230 | 5.115 | 5.115 | 4.092 |
| KL medio | 0,154 | 0,0758 | 0,161 | 0,180 | 0,308 |
| KL mediano | 0,0088 | 0,0147 | 0,00017 | 0,0053 | 0,069 |
| KL P99 | 2,74 | 1,09 | 3,80 | 3,00 | 3,07 |
| Concordancia top-1 | 89,6% | 90,5% | 94,4% | 90,0% | 81,1% |
| PPL BF16 → cuantizado | 3,30 → 3,40 | 4,64 → 4,66 | 1,53 → 1,60 | 2,53 → 2,54 | 5,16 → 5,74 |

Comparación con la versión previa `Ornith-3.63BPW` (51,7 GiB): KL medio 0,168, prose 0,349, top-1 89,1%. La versión actual (3,55 BPW, 50,5 GiB) mejora ligeramente en KL medio y en el dominio prose.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 50,5 GiB (54,2 GB en el repo). Con overhead de vLLM y KV cache para contexto largo, se recomienda una GPU de 80 GB (A100 80GB o H100 80GB) para una sola instancia.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU con tensor parallelism para mayor throughput o contexto extendido.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB (RTX A6000) en una sola tarjeta; requeriría offload a CPU o sharding multi-GPU, lo que degrada la latencia.
- Opciones de despliegue: vLLM es la vía soportada oficialmente (con `vllm-patch.py` para el parser INC de capas `RoutedExperts` mixtas). No se declara soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor indica que la comprobación en seco de la configuración estática INC de vLLM pasó, pero que el smoke test end-to-end de serving vLLM se omitió durante la exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-3.55BPW (este) | 122B totales / 10B activos | No disponible | No disponible | Hugging Face, safetensors, vLLM | Cuantización mixta AutoRound v3.2, 50,5 GiB |
| Ornith-3.63BPW (versión previa del mismo autor) | 122B totales / 10B activos | No disponible | No disponible | Hugging Face | 51,7 GiB, KL medio 0,168, top-1 89,1% |
| ornith-ai/Ornith-1.5-122B (modelo base BF16) | 122B totales / 10B activos | No disponible | No disponible | Hugging Face | Sin cuantizar, ~244 GB en BF16 |
| Qwen3.5-122B-A10B (arquitectura de referencia) | 122B totales / 10B activos | No disponible | No disponible | Hugging Face | Modelo original del que deriva el ajuste fino |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros MoE cuantizados de 100B+ como DeepSeek-V3 cuantizado o Mixtral 8x22B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste fino de Qwen3.5, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado. La cuantización introduce degradación medible (KL medio 0,154, top-1 89,6%), lo que implica que aproximadamente 1 de cada 10 predicciones top-1 difiere del BF16 original; en el dominio prose la degradación es mayor (top-1 81,1%).
- Limitaciones de contexto: la longitud de contexto no está declarada; no se puede confirmar si la cuantización afecta a la ventana máxima del modelo base.
- Limitaciones de idioma: los idiomas soportados no están declarados; no se garantiza un rendimiento multilingüe equivalente al del modelo base.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar la licencia del modelo base `ornith-ai/Ornith-1.5-122B` antes de desplegarlo en producción.
- Caveat de despliegue: el autor advierte de que el smoke test end-to-end de serving vLLM se omitió durante la exportación; solo pasó la comprobación en seco de la configuración estática INC. Es necesario validar el despliegue real antes de usarlo en producción.
- Requiere aplicar `vllm-patch.py` con el Python del entorno de vLLM para corregir el parser INC de capas `RoutedExperts` de ancho de bits mixto; sin el parche, el serving puede fallar.
- Modelo solo de texto: la torre de visión ha sido eliminada, por lo que no admite entradas de imagen.
- Publicación de nicho: 68 descargas y 0 likes; no hay validación comunitaria extensa ni reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/Ornith-3.55BPW
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Repositorio de AutoRound (referencia de la técnica de cuantización): no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
