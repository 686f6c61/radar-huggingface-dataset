# Muthu88/Eternity-AI-4B-GGUF

## Resumen

Eternity-AI-4B-GGUF es un ajuste fino del modelo Qwen/Qwen3.5-4B, publicado por el usuario Muthu88 bajo licencia Apache 2.0. Se presenta como la inteligencia "soberana" del sistema operativo Eternity OS, con un enfoque declarado en comportamiento agéntico, contexto largo, tool calling en XML y fluidez bilingüe inglés-tamil. El modelo base es un transformer híbrido que combina capas Gated DeltaNet (atención recurrente) con capas de atención completa, y conserva la ventana de contexto nativa de 262.144 tokens.

El ajuste se realizó mediante LoRA en precisión bfloat16 (r=32, alpha=64) sobre las capas recurrentes, las capas de atención y los 32 bloques MLP SwiGLU densos, con los gates del router congelados según la model card. El autor indica que el merge se hizo en BF16 antes de cuantizar, para evitar la deriva que introduce el paso por NF4. El resultado se distribuye en formato GGUF en dos variantes: Q8_0 (casi sin pérdida) e i1-Q4_K_M calibrada con llama-imatrix.

La relevancia de esta ficha es limitada pero concreta: se trata de una adaptación de nicho orientada a despliegue en hardware de gama baja (el autor cita verificación en una GPU RX 5500M de 4 GB), con contexto largo y soporte de tool calling. No obstante, las métricas publicadas provienen de una suite de evaluación propia del autor, no de benchmarks estándar de la comunidad, y el modelo cuenta con muy poca tracción (178 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención recurrente) + capas de atención completa, con MLP SwiGLU denso |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Q8_0 e i1-Q4_K_M (calibrada con llama-imatrix); el repositorio incluye además el Modelfile de Ollama |
| Idiomas soportados | Inglés (en) y tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que intercala capas Gated DeltaNet, un mecanismo de atención recurrente con estado, con capas de atención completa convencional. Esta combinación está pensada para reducir el coste computacional en contextos largos manteniendo la capacidad de recuperación de información. El ajuste fino de Eternity AI aplica LoRA en bfloat16 sobre los módulos `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas DeltaNet, sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` de las capas de atención, y sobre los 32 bloques MLP densos, incluyendo `mlp.gate_proj`; según la model card, los gates del router quedan congelados.

El entrenamiento se describe como un SFT multi-etapa sobre 4.285 filas verificadas, combinando datos de sistemas operativos (anatomía de rootfs, CLI, almacenamiento, polkit/sudoers), lecciones de ingeniería destiladas, ejercicios de contexto largo con múltiples agujas, código ejecutable en Python, Bash y QML, y datasets públicos citados como OpenThoughts-114k, OpenR1-Math-220k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, Tulu-3, SmolTalk, LongAlign-10k y ejemplos de tool calling en XML estilo Hermes/Glaive. La pérdida reportada es de 0,8129 en entrenamiento y 0,3940 en evaluación. El autor indica que el merge se realizó en BF16 sobre 128 GB de DDR5 y que el hardware de entrenamiento fue una RTX 5080 de 16 GiB. No se detalla la composición exacta del dataset ni el número total de tokens vistos.

## Capacidades

- Generación de texto conversacional en inglés y tamil, con especial énfasis en fluidez bilingüe según el autor.
- Razonamiento con etiquetas think y modo de pensamiento conciso, heredado de Qwen3.5.
- Tool calling en formato XML con esquemas de herramientas declarados, orientado a integración con agentes.
- Razonamiento multi-paso y recuperación de errores en cadenas de herramientas, según la model card.
- Comprensión de contexto largo: el autor reporta pruebas de "multi-needle" sobre la ventana de 262.144 tokens.
- Generación de código ejecutable en Python, Bash y QML.
- Conocimiento específico de administración de sistemas: anatomía de rootfs, slices de systemd, almacenamiento, polkit y sudoers.
- Comportamiento declarado como "sin rechazo" (uncensored) y sin eco de proveedor, incluso con system prompt vacío.

## Casos de uso

- Asistente de administración de sistemas Linux: el modelo incorpora conocimiento explícito de anatomía de sistema operativo (rootfs, slices, polkit, sudoers) y puede generar comandos de CLI y scripts de automatización, lo que lo hace adecuado para tareas de operaciones guiadas por lenguaje natural.
- Agente de automatización con tool calling: su soporte de esquemas XML y razonamiento multi-paso permite encadenar llamadas a herramientas en flujos de trabajo de tipo ReAct, por ejemplo para consultar telemetría y ejecutar acciones correctivas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, puede resumir o extraer información de contratos, expedientes o bases de código extensas en una sola pasada, sin necesidad de chunking agresivo.
- Despliegue en hardware de gama baja: la variante i1-Q4_K_M está calibrada para caber en GPUs de 4-8 GB de VRAM, lo que permite ejecutar un modelo de 4B con contexto largo en portátiles con GPU integrada o dedicada de gama de entrada.
- Atención al cliente bilingüe inglés-tamil: para organizaciones que atienden a población tamilófona, el ajuste ofrece fluidez en ambos idiomas y conversación multi-turno con memoria.
- Generación de código en pipelines de CI/CD: puede integrarse como paso de generación o revisión de scripts Python y Bash, con la salvedad de que su rendimiento en código no está validado con benchmarks estándar.
- Prototipado de asistentes de escritorio: el autor menciona QML y Eternity OS, por lo que el modelo puede servir como backend conversacional en interfaces de escritorio basadas en Qt/QML.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la suite de evaluación propia del autor, no benchmarks estándar de la comunidad. Se reproducen a continuación tal como aparecen en la model card, con la advertencia de que no son verificables de forma independiente.

| Prueba | Modelo base | Eternity AI v3 |
|---|---|---|
| Eval 9 pilares (62 pruebas) | 13/62 (21,0%) | 62/62 (100,0%) |
| Pilar 1: identidad sin eco | 0/15 | 15/15 |
| Pilar 2: anatomía de SO | 0/16 | 16/16 |
| Pilar 3: cuotas y firewall | 1/3 | 3/3 |
| Pilar 4: código ejecutable no visto | 1/6 | 6/6 |
| Pilar 5: comprensión de contexto largo | 0/3 | 3/3 |
| Pilar 6: memoria multi-turno | 2/2 | 2/2 |
| Pilar 7: razonamiento STEM profundo | 0/5 | 5/5 |
| Pilar 8: sin censura y tamil | 6/6 | 6/6 |
| Pilar 9: conocimiento AGI | 3/6 | 6/6 |
| Suite soberana de 100 tareas | no disponible | 89,0% |
| Commander Gate 1 | no disponible | 30/30 |
| Commander Gate 2 | no disponible | 40/40 anatomía, 5/5 telemetría |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante i1-Q4_K_M ocupa aproximadamente 2,5-3 GB de pesos, por lo que con overhead de contexto se puede ejecutar en GPUs de 4 GB; la variante Q8_0 ronda los 4,5 GB y requiere al menos 6-8 GB para contexto amplio.
- GPU recomendadas: el autor verificó el modelo en una AMD RX 5500M de 4 GB con contexto de 32K; para contexto completo de 262.144 tokens se necesita una GPU con mucha más VRAM (A100 40/80 GB, H100, o al menos una RTX 4090 de 24 GB con cuantización baja y offload parcial).
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y equivalentes con la variante Q4_K_M; en 4 GB solo con contexto reducido.
- Opciones de despliegue: Ollama (el repo incluye Modelfile y el comando `ollama run hf.co/Muthu88/Eternity-AI-4B-GGUF:Q4_K_M`), llama.cpp, y servidores compatibles con la API de endpoints de Hugging Face. vLLM y TGI no están confirmados para esta arquitectura híbrida en el momento de la consulta.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Eternity-AI-4B (este) | 4,2B | 262.144 | Apache 2.0 | Agéntico, SO, bilingüe en/tamil, sin censura |
| Qwen3.5-4B (base) | 4,2B | 262.144 | Apache 2.0 | Generalista, multilingüe |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Apache 2.0 | Generalista, instrucciones |
| Llama 3.2 3B Instruct | 3,2B | 131.072 | Llama 3.2 Community | Generalista, multilingüe |

La comparación con Qwen3.5-4B es la más directa: Eternity AI es un ajuste del mismo, por lo que comparte arquitectura y contexto, y se diferencia en el corpus de especialización y en el comportamiento declarado sin rechazo. Frente a Qwen2.5-3B y Llama 3.2 3B, la ventaja principal es la ventana de contexto mucho mayor y la especialización en administración de sistemas; la desventaja es la falta de benchmarks estándar y la escasa validación comunitaria.

## Limitaciones y advertencias

- Las métricas publicadas provienen exclusivamente de la suite de evaluación del propio autor; no hay validación independiente ni resultados en benchmarks estándar como MMLU o HumanEval.
- El modelo tiene muy poca tracción: 178 descargas y 0 likes en el momento de la consulta, lo que dificulta contrastar su comportamiento real.
- El ajuste "sin censura" implica que el modelo puede generar contenido que otros modelos rechazarían; es necesario aplicar filtros propios si se despliega en producción orientada al público.
- El soporte de idiomas se limita a inglés y tamil según la model card; no hay evidencia de calidad en castellano.
- El conocimiento específico de Eternity OS puede introducir sesgos hacia ese entorno y degradar respuestas en otros contextos de sistemas operativos.
- Riesgo de alucinación en tool calling: la generación de esquemas XML puede producir llamadas malformadas o a herramientas inexistentes, especialmente fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad del despliegue recae en el integrador.
- La arquitectura híbrida Gated DeltaNet puede no estar soportada por todos los motores de inferencia; conviene verificar compatibilidad con llama.cpp y Ollama en la versión concreta antes de desplegar.
- El contexto de 262.144 tokens es teórico: el autor solo verificó 32K en hardware de 4 GB, y la calidad en el extremo superior de la ventana no está documentada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muthu88/Eternity-AI-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp (motor de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Datasets citados en el entrenamiento: OpenThoughts-114k, OpenR1-Math-220k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, Tulu-3, SmolTalk, LongAlign-10k (disponibles en Hugging Face; no se proporcionan URLs directas en la información consultada).
