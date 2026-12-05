# legeriergeek/trime-3.00

## Resumen

trime-3.00 es un modelo de lenguaje de 99,6 millones de parámetros entrenado desde cero por un agente de codificación autónomo (Nexus Auto sobre OpenCode) bajo la supervisión de legeriergeek. El objetivo del proyecto no es competir en capacidad, sino medir el suelo de coste de un preentrenamiento legítimo: el entrenamiento completo costó 3,00 dólares, aproximadamente 1 dólar por cada mil millones de tokens procesados. El modelo se publica con licencia Apache 2.0 y pesos en safetensors.

La arquitectura es un transformer decoder de estilo LLaMA con 16 capas, dimensión 640, 10 cabezas de atención de 64 dimensiones y vocabulario BPE de 32.768 tokens, con una longitud de contexto máxima de 2048 tokens. Incorpora innovaciones propias de la línea modded-nanogpt: QK-RMSNorm, MLP con activación ReLU², embeddings de entrada y salida atados y soft-capping de logits con tanh a 30. Se entrenó con 3,2 mil millones de tokens (unas 32 veces el número de parámetros, aproximadamente 1,6 veces la ratio Chinchilla) en una única RTX 3080 de 20 GB alquilada en vast.ai durante unas 19 horas.

Su relevancia es metodológica: demuestra que un run de preentrenamiento reproducible y con hiperparámetros canónicos puede completarse por el precio de un almuerzo, y documenta con detalle la ingeniería de bajo nivel (stream de datos determinista a nivel de byte, loss chunked para la cabeza atada, transferencia de checkpoints tolerante a proxies inestables) que hizo posible ese coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo LLaMA (pre-RMSNorm, RoPE, sin biases, QK-RMSNorm, MLP ReLU², softcap tanh 30, embeddings atados) |
| Parametros totales | 99.637.888 (78,7M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (máximo de secuencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (entrenado principalmente en inglés; el resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas / dimension | 16 capas × 640 dim, 10 cabezas × 64 dim de cabeza |
| Vocabulario | 32.768 BPE |
| Tokens de entrenamiento | 3,2 mil millones |
| Hardware de entrenamiento | 1× RTX 3080 20 GB (vast.ai, 0,127 $/h) |
| Coste de entrenamiento | 3,00 USD (~19 h a 42,9k tokens/s) |

## Arquitectura y entrenamiento

El backbone sigue el diseño LLaMA: pre-RMSNorm, RoPE, proyecciones sin bias y embeddings de entrada/salida atados (Press & Wolf 2017), lo que libera el presupuesto de la cabeza de 21M de parámetros para invertirlo en profundidad. Sobre esa base añade QK-RMSNorm (normalización RMS por cabeza de queries y keys antes de RoPE, al estilo ViT-22B y Chameleon), MLP con activación ReLU² de dimensión 4× y dos matmuls, inicialización a cero de las proyecciones residuales de salida y soft-capping de logits con tanh a 30 para estabilidad en fp16.

El entrenamiento usa un esquema de dos optimizadores: Muon (momentum 0,95, Nesterov, 5 iteraciones de Newton-Schulz, lr 0,03) sobre todas las matrices ocultas y AdamW (β 0,9/0,95, lr 1,5e-3) sobre embeddings y normalizaciones. El schedule es WSD: 250 pasos de warmup, fase estable larga y decaimiento lineal hasta 0,1× en el último 10% de los pasos. El batch es de 262.144 tokens por paso (128 ventanas), en bf16 con torch.compile y sin gradient checkpointing, con un pico de memoria de 9,7 GB. Se aplicó un currículo de longitud: el 90% de los pasos a secuencia 1024 y el 10% final a 2048 para pulir el contexto largo. En total, 12.207 pasos de optimizador sin divergencias ni OOM.

Los datos siguen la receta de SmolLM2 (arXiv:2502.02737) con mezcla ponderada: FineWeb-Edu (sample-10BT) al 72%, Cosmopedia-v2 al 15%, OpenWebMath al 8% y code-search-net Python al 5%. El streaming es determinista a nivel de byte con buffer de shuffle con semilla, verificado idéntico entre dos máquinas distintas. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con gramática coherente a nivel de frase.
- Conocimiento factual básico (el modelo conoce, por ejemplo, la capital de Francia).
- Razonamiento matemático elemental, favorecido por el 8% de OpenWebMath en la mezcla.
- Generación de código Python básico, gracias al 5% de code-search-net.
- Respuestas a preguntas simples de cultura general dentro de su ventana de 2048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible más allá del inglés.

## Casos de uso

- Investigación sobre eficiencia de entrenamiento: sirve como referencia reproducible para estudiar el suelo de coste de un run de preentrenamiento con hiperparámetros canónicos, comparando la curva de loss frente al presupuesto en dólares.
- Docencia y formación: permite ilustrar de principio a fin el pipeline completo (tokenizador, mezcla de datos, schedule WSD, Muon + AdamW) en un entorno de una sola GPU consumer.
- Prototipado rápido de pipelines de inferencia: con 99,6M de parámetros y pesos safetensors, es útil para validar integraciones con transformers, vLLM o llama.cpp antes de escalar a modelos mayores.
- Generación de texto de relleno y datos sintéticos simples: adecuado para pruebas de carga, benchmarks de throughput o generación de corpus de baja exigencia en inglés.
- Experimentos de alineación y evaluación: al ser un modelo pequeño y de licencia permisiva, sirve como base para probar técnicas de fine-tuning, DPO o evaluación de sesgos sin coste significativo.
- Reproducción de recetas: el modelo documenta su mezcla de datos y hiperparámetros con suficiente detalle como para replicar el run y verificar la reproducibilidad byte a byte del stream de datos.
- Base para ablaciones arquitectónicas: su combinación de QK-RMSNorm, ReLU² y embeddings atados lo convierte en un punto de partida barato para estudiar el efecto de variaciones en cada componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: 42,9k tokens/s, 12.207 pasos de optimizador, pico de 9,7 GB de memoria y 19 horas de wall-clock en una RTX 3080.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,2 GB para los pesos (99,6M de parámetros), más overhead de activaciones y caché KV para 2048 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,1 GB; en 4 bits, menos de 0,1 GB (estimaciones teóricas, no publicadas por el autor).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja concurrencia.
- GPU de datacenter (A100, H100) no necesarias; el modelo se entrenó en una RTX 3080 de 20 GB.
- Opciones de despliegue: transformers (librería declarada), y por tamaño es compatible con llama.cpp, Ollama y vLLM, aunque no se documenta conversión oficial a GGUF.
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Coste de entrenamiento |
|---|---|---|---|---|---|
| trime-3.00 | 99,6M | 2048 | 3,2B | Apache 2.0 | 3 USD |
| SmolLM2-135M | 135M | 8192 | 2T | Apache 2.0 | no disponible (64×H100) |
| GPT-2 small | 124M | 1024 | ~40B | MIT | no disponible |
| Pythia-160M | 160M | 2048 | 300B | Apache 2.0 | no disponible |

La comparación relevante no es de capacidad sino de eficiencia: trime-3.00 usa entre tres y cuatro órdenes de magnitud menos tokens que SmolLM2-135M o Pythia-160M, con un contexto menor (2048 frente a 8192 en SmolLM2) y un coste documentado de 3 USD. Los datos de rendimiento de los modelos comparados no se incluyen aquí porque no se han proporcionado en la información disponible.

## Limitaciones y advertencias

- Capacidad muy limitada: con 3,2B tokens de entrenamiento, el modelo tiene conocimiento factual superficial y fallará en tareas de razonamiento complejo, matemáticas avanzadas o código no trivial.
- Riesgo alto de alucinación: la model card admite explícitamente que el modelo tiene "opiniones incorrectas sobre la luna, pero gramaticales"; no debe usarse en producción para tareas que requieran veracidad.
- Contexto corto: 2048 tokens limita conversaciones multi-turno largas y el procesamiento de documentos extensos.
- Idioma: entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Sin alineación: no se documenta RLHF, DPO ni filtrado de seguridad, por lo que puede generar contenido sesgado, tóxico o inapropiado.
- Sesgos de los datos: hereda los sesgos de FineWeb-Edu, Cosmopedia-v2, OpenWebMath y code-search-net, sin que se documenten mitigaciones.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; es un artefacto de investigación, no un modelo con validación comunitaria.
- Autoría atípica: el modelo fue entrenado y evaluado por un agente autónomo, lo que dificulta la auditoría independiente de las decisiones tomadas durante el run.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/legeriergeek/trime-3.00
- Perfil del autor: https://huggingface.co/legeriergeek
- Paper de la receta de datos SmolLM2: https://arxiv.org/abs/2502.02737
- Nexus Auto (agente de codificación): https://fireworks.ai
- OpenCode (entorno del agente): https://opencode.ai
