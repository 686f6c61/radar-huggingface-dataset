# brody333/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B RVN Heretic Abliterated Uncensored es una variante "abliterated" del modelo Qwen3.8-27B de Alibaba, publicada por el usuario brody333 en Hugging Face. El modelo parte de la ablación ARA realizada por Tim Rohrbaugh (trohrbaugh/Qwen3.8-27B-heretic-ara) y aplica dos pasadas adicionales de ARA (Arbitrary-Rank Ablation) con el fin de eliminar los rechazos residuales ante peticiones consideradas dañinas. El resultado declarado por el autor es una reducción de rechazos de 3/100 a 0-1/100 con un daño conductual medido por KL de aproximadamente 0,0085.

La arquitectura subyacente es la familia Qwen3.8, concretamente el módulo `qwen3_5_text`, un transformer híbrido con Gated DeltaNet: 64 capas en total, de las cuales 16 son de atención estándar y 48 son de atención lineal DeltaNet. El modelo tiene 26.895.998.464 parámetros (aproximadamente 27B), tamaño oculto de 5120, 24 cabezas de atención con 4 cabezas KV (GQA) y dimensión de cabeza 256. El vocabulario es de 248.320 tokens y la longitud de contexto alcanza los 262.144 tokens.

La relevancia de esta ficha reside en que documenta un caso de modificación de pesos orientada a eliminar el comportamiento de rechazo, una práctica extendida en la comunidad open source. El repositorio se distribuye en formato GGUF para llama.cpp, con cuantizaciones que incluyen variantes con cabeza MTP (Multi-Token Prediction) para decodificación especulativa, y mantiene la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen3_5_text` (Qwen3.8), Gated DeltaNet: 16 capas de atención estándar + 48 capas de atención lineal DeltaNet |
| Parametros totales | 26.895.998.464 (≈27B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF con cuantizaciones Q4_K_M y familia `*-multilingual*.gguf`; variantes `*-mtp.gguf` con cabeza MTP embebida; conjunto legacy de 53 rutas GGUF RVN |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas; la familia Qwen3.8 es multilingüe por diseño, pero no se especifica) |
| Licencia | Apache-2.0 (heredada de Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); el repositorio también declara safetensors y transformers en los tags |
| Tamano oculto | 5120 |
| Capas | 64 (16 atención estándar + 48 Gated DeltaNet) |
| Cabezas de atención | 24 cabezas, 4 cabezas KV (GQA), head_dim 256 |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de ablación | trohrbaugh/Qwen3.8-27B-heretic-ara (ARA, KL 0,0535, rechazos 3/100) |
| Refinamiento RVN | 2 pasadas ARA adicionales → KL 0,0085, rechazos 0-1/100 |
| Tamano del repo | 1.645,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: un transformer híbrido que combina 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet, con un tamaño oculto de 5120 y 64 capas en total. La atención usa 24 cabezas de consulta y 4 cabezas KV con GQA (Grouped Query Attention) y dimensión de cabeza 256, lo que reduce el coste de memoria del KV cache en contextos largos. El vocabulario de 248.320 tokens y la ventana de 262.144 tokens sitúan al modelo en la categoría de contexto largo.

El entrenamiento original del Qwen3.8-27B no se detalla en la información proporcionada; no se dispone del número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta la model card es el proceso de modificación posterior: la técnica ARA (Arbitrary-Rank Ablation) implementada en p-e-w/heretic. A diferencia de la ablación direccional clásica, que resta una única "dirección de rechazo" en el espacio de activaciones, ARA formula la ablación como un problema de optimización matricial. Para cada módulo objetivo (proyección de salida de atención y proyección down del MLP) recoge activaciones sobre prompts "buenos" (peticiones inocuas) y "malos" (peticiones dañinas) y usa un optimizador LBFGS para reescribir la matriz de pesos con tres objetivos: preservar las salidas sobre prompts buenos (minimizando KL), dirigir las salidas sobre prompts malos hacia la variedad de salidas de los prompts buenos mediante distancias k-NN, y empujar adicionalmente las salidas malas lejos de las originales para superar mecanismos de rechazo multietapa.

El pipeline completo aplica ARA tres veces: una pasada original de trohrbaugh (de Qwen3.8-27B a `-ara`, con KL 0,0535 y 3/100 rechazos) y dos pasadas adicionales del autor de esta ficha con el mismo conjunto de hiperparámetros (start 26, end 56, preserve 0,9432, steer 0,0009, overcorrect 0,5038, neighbor 10), lo que reduce los rechazos a 0-1/100 y el KL a 0,0085. La model card menciona que las contribuciones upstream de trohrbaugh al código de heretic, incluida la preservación de normas de fila y el manejo del híbrido MoE/DeltaNet de Qwen3.5, fueron determinantes para que la ablación de capas DeltaNet funcione.

## Capacidades

- Generación de texto conversacional y creativo, con especial orientación a roleplay y escritura sin restricciones de contenido.
- Razonamiento de múltiples pasos y generación de código, heredados del modelo base Qwen3.8-27B.
- Soporte de tool calling / function calling: la model card indica que las variantes `*-multilingual*.gguf` y las 53 rutas legacy RVN embeben la plantilla de chat oficial de Qwen3.8 y pasaron una prueba real de tool-call compatible con OpenAI por archivo.
- Control de modo thinking: la plantilla embebida incluye control de pensamiento (etiquetas think) y la model card indica que cada artefacto multilingüe superó la prueba correspondiente.
- Capacidades multilingües: la familia de cuantizaciones recomendada se denomina `*-multilingual*.gguf`, aunque no se detalla la lista exacta de idiomas.
- Decodificación especulativa mediante cabeza MTP (Multi-Token Prediction) embebida en los archivos `*-mtp.gguf`.
- Contexto largo de 262.144 tokens, apto para conversaciones multi-turno extensas y documentos largos.

## Casos de uso

- Roleplay y escritura creativa para adultos: el modelo está diseñado explícitamente para narrativa sin restricciones de contenido, con la ventana de 262K tokens que permite mantener coherencia en historias largas y personajes con memoria extensa.
- Investigación sobre alineación y seguridad: útil para estudiar el comportamiento de modelos abliterated, medir la eficacia de ARA frente a ablación direccional y comparar tasas de rechazo con el modelo base, usando el KL reportado (0,0085) como referencia de daño conductual.
- Generación de contenido sin filtros en entornos controlados: redacción de ficción, guiones o material editorial que el modelo base rechazaría, con la advertencia de que el uso debe ajustarse a la legislación local.
- Despliegue local con llama.cpp: las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo o servidores modestos, con la variante `*-mtp.gguf` habilitando decodificación especulativa para reducir latencia.
- Integración en pipelines de agentes con tool calling: la plantilla de chat oficial y el soporte verificado de function calling permiten usar el modelo como backend en frameworks de agentes compatibles con la API de OpenAI.
- Análisis de documentos largos: con 262K tokens de contexto, el modelo puede procesar contratos, informes o bases de código extensas en una sola pasada, aunque el rendimiento real en contextos muy largos no está documentado en la información disponible.
- Evaluación comparativa de cuantizaciones: el repositorio incluye múltiples variantes GGUF (Q4_K_M, familia multilingüe, MTP y rutas legacy), lo que permite medir el impacto de la cuantización en calidad y velocidad sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas del proceso de ablación: tasa de rechazo (3/100 en la fuente, 0-1/100 en RVN) y divergencia KL (0,0535 en la fuente, 0,0085 en RVN). No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (27B), una cuantización Q4_K_M requiere del orden de 16-18 GB de VRAM solo para pesos, más el KV cache; una cuantización de 8 bits requeriría aproximadamente 28-30 GB, y FP16 alrededor de 54 GB. Estas cifras son estimaciones por tamaño y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría esperar A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: previsiblemente sí con cuantizaciones Q4_K_M en GPUs de 24 GB (RTX 3090, RTX 4090) o superiores, aunque no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extensión Ollama o servidores compatibles con GGUF; la model card menciona compatibilidad con endpoints y la plantilla de chat de OpenAI para tool calling. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles. La variante `*-mtp.gguf` incorpora decodificación especulativa con la cabeza MTP oficial de Qwen3.8, lo que en principio reduce la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| brody333/Qwen3.8-27B-Heretic-Abliterated-Uncensored (RVN) | ≈27B | 262.144 | Apache-2.0 | GGUF | Ablación ARA triple, rechazos 0-1/100, KL 0,0085 |
| trohrbaugh/Qwen3.8-27B-heretic-ara | ≈27B | 262.144 (heredado) | Apache-2.0 | no disponible | Ablación ARA simple, rechazos 3/100, KL 0,0535 |
| Qwen/Qwen3.8-27B (base) | ≈27B | 262.144 | Apache-2.0 | safetensors | Modelo original con guardrails intactos |
| Variantes abliterated de la comunidad (otros modelos) | variable | variable | variable | GGUF/safetensors | No se dispone de datos comparativos en la información proporcionada |

La comparación directa con alternativas de otros fabricantes (Llama, Mistral, etc.) no está disponible en la información proporcionada. La referencia más cercana es el propio modelo base y la ablación intermedia de trohrbaugh, que comparten arquitectura y contexto.

## Limitaciones y advertencias

- El modelo tiene reducidos los guardrails de seguridad por diseño. La model card lo declara "not for all audiences" y lo restringe a audiencias adultas (18+) para investigación, escritura creativa, roleplay y generación sin censura.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático: la ablación elimina el comportamiento de rechazo ante categorías como malware, hacking o contenido racista, según los ejemplos citados en la propia model card.
- Riesgo de alucinación: no se documenta una evaluación específica de factualidad; al ser una modificación de pesos sobre el modelo base, cabe esperar un comportamiento similar al de Qwen3.8-27B, pero no hay datos.
- Daño conductual medido por KL de 0,0085: el autor lo presenta como bajo, pero implica una desviación respecto al modelo original que puede afectar a tareas no relacionadas con el rechazo.
- Idiomas soportados no especificados: aunque existe una familia `*-multilingual*.gguf`, no se detalla qué idiomas cubre ni su calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de un modelo abliterated puede contravenir políticas de plataformas, términos de servicio de proveedores cloud o legislación local sobre contenido. La responsabilidad recae en el usuario.
- Historial del repositorio: incluye archivos legacy de una ablación anterior (Qwen3.8-27B-Heretic-Q4_K_M.gguf) que el autor marca como superados; usar las variantes RVN para despliegues nuevos.
- Sin descargas ni likes en el momento de la consulta, y sin benchmarks publicados: la validación independiente es inexistente o no está documentada.
- El tamaño del repositorio (1.645,3 GB) implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brody333/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la ablación ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (implementación de ARA): https://github.com/p-e-w/heretic
- Repositorio llama.cpp (formato GGUF): https://github.com/ggml-org/llama.cpp
