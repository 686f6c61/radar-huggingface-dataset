# Lazyshu/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje decoder-only de 49.814.726 parámetros entrenado desde cero por el desarrollador independiente Lazyshu. Utiliza una arquitectura propia denominada PyraLMNext, caracterizada por un transformer con FFN SwiGLU de tipo piramidal (más ancho en las capas iniciales y más estrecho en las finales), atención con GQA, RoPE y un tokenizador BPE byte-level personalizado de 16.384 entradas. El modelo está orientado exclusivamente al inglés y se publica bajo licencia MIT.

El modelo resuelve el problema de disponer de un SLM (small language model) completamente abierto, reproducible y entrenado de forma transparente, pensado para investigación sobre arquitecturas eficientes y para evaluación en leaderboards de modelos pequeños como Open SLM y BETU. Su contexto es de solo 1.024 tokens, lo que lo sitúa en el rango de modelos experimentales más que de asistentes de producción.

La relevancia actual de PyraLM-50M radica en su naturaleza de checkpoint único de entrenamiento (sin promediado de pesos ni merging), su arquitectura no estándar documentada con detalle y la publicación de resultados locales verificables. No obstante, cuenta con cero descargas y cero likes en Hugging Face en el momento de la consulta, y sus resultados aún no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PyraLMNext: decoder-only Transformer con FFN SwiGLU piramidal, 20 capas, GQA, RoPE, QK-Norm por cabeza y convoluciones depthwise Canon A/C |
| Parametros totales | 49.814.726 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (la model card solo documenta evaluación en FP32 nativo) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

PyraLMNext es un transformer decoder-only de 20 capas con `d_model = 512`. La atención usa GQA con 8 cabezas de consulta y 2 cabezas KV, `head_dim = 64`, RoPE con theta 10000, QK-Norm por cabeza, una puerta de salida por cabeza y una ventana local de 16 en la capa 0. El FFN SwiGLU es piramidal, con dimensiones `[1376×5, 992×5, 752×3, 736×2, 544×5]`, de modo que las capas iniciales son más anchas y las finales más estrechas. Incorpora además Block Attention Residuals con `block_attnres_size = 4`, Layer-0 Value Residual y mezcla local mediante convoluciones depthwise causales con máscara de documento y kernel 4. El tokenizador es un BPE byte-level propio de 16.384 entradas, con `bos_token = null`, `pad = 0` y `eos = 1`.

El preentrenamiento se realizó desde inicialización aleatoria sobre aproximadamente 24.600 millones de tokens de texto en inglés (web, educativo, libros de texto, enciclopedia, ciencia, sentido común y matemáticas), con optimización basada en Muon y contexto de 1.024 tokens. El post-entrenamiento usó 82.500 ejemplos y 1.600 actualizaciones con learning rate 3e-5, sobre datasets como SocialIQA, CommonsenseQA, SciQ, QASC, GSM8K, ASDiv, SVAMP, Orca-Math y aritmética generada paso a paso. Los ejemplos de opción múltiple no matemáticos usan un objetivo contrastivo con ancla CE sobre la respuesta positiva, mientras que los ejemplos matemáticos usan CE generativa; se mantiene un replay de next-token del preentrenamiento con peso de pérdida 0,4. Los pesos publicados provienen de una única trayectoria de entrenamiento continua, sin promediado ni merging.

## Capacidades

- Generación de texto causal en inglés con contexto máximo de 1.024 tokens.
- Razonamiento básico de sentido común y opción múltiple (HellaSwag, ARC, PIQA).
- Aritmética y resolución de problemas matemáticos elementales (entrenado con GSM8K, ASDiv, SVAMP y aritmética paso a paso).
- Evaluación de teoría de la mente a pequeña escala (Tiny Theory of Mind, 41,45% local).
- Inferencia densa de una sola pasada, sin modo thinking ni etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Sin capacidades multimodales (visión o audio) ni multilingües más allá del inglés.

## Casos de uso

- Investigación sobre arquitecturas eficientes: sirve como banco de pruebas para estudiar el efecto del FFN piramidal, las residuales por bloque y las convoluciones depthwise en modelos de menos de 50M de parámetros, con pesos y receta de entrenamiento reproducibles.
- Evaluación comparativa en leaderboards de SLM: su integración declarada con Open SLM y BETU permite situarlo frente a otros modelos pequeños en tareas de sentido común y aritmética con métricas estandarizadas.
- Clasificación y respuesta a preguntas de opción múltiple: el modelo está ajustado con un objetivo contrastivo para este formato, por lo que puede usarse para seleccionar la respuesta correcta en cuestionarios educativos de dominio acotado.
- Generación de explicaciones matemáticas elementales: entrenado con GSM8K, ASDiv, SVAMP y aritmética paso a paso, puede producir cadenas de razonamiento cortas para problemas de primaria y secundaria dentro de su ventana de 1.024 tokens.
- Prototipado educativo y docencia: al ser un modelo pequeño, abierto y con arquitectura documentada, es adecuado para demostrar el ciclo completo de preentrenamiento, post-entrenamiento y evaluación en cursos y talleres.
- Experimentos de destilación o inicialización: sus 49,8M de parámetros y su licencia MIT permiten usarlo como modelo base para fine-tuning ligero o como estudiante en pipelines de destilación en entornos con recursos limitados.
- Pruebas de infraestructura de inferencia: su reducido tamaño (repo de 0,2 GB) facilita validar despliegues en CPU o GPU de gama baja antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluación local en FP32, TF32 desactivado, sin BOS y contexto de 512 tokens; no verificados de forma independiente):

| Benchmark | Metrica | PyraLM-50M |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |

Resultados adicionales en el marco BETU (contexto nativo de 1.024 tokens):

| Tarea / indice BETU | Resultado local |
|---|---|
| Tiny Theory of Mind (2.000 items) | 41,45% |
| BananaMind Base Bench 1.1 (350 items) | 53,71% |
| Quality | 32,40 |
| Overall Index | 35,64 |

No se han publicado comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,2 GB de pesos (49,8M parámetros × 4 bytes), más overhead de activaciones y caché KV, muy por debajo de 1 GB en la práctica.
- En FP16/BF16 el peso sería de unos 0,1 GB, aunque la model card solo documenta evaluación en FP32 nativo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: la model card documenta únicamente `transformers` con `trust_remote_code=True`; al tratarse de una arquitectura personalizada con código remoto, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con modelos alternativos de la misma categoría (SLM de ~50M de parámetros). Como referencia estructural, la model card menciona los leaderboards Open SLM y BETU, pero no incluye cifras de modelos competidores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PyraLM-50M | 49,81M | 1.024 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no soporta castellano ni otros idiomas.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinación y de errores factuales por su tamaño reducido y su dataset de preentrenamiento limitado a 24,6B de tokens.
- Los benchmarks son resultados locales declarados por el autor y marcados como no verificados; no deben tratarse como cifras consolidadas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en producción.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agénticos.
- Sin datos publicados sobre sesgos; al entrenarse con web en inglés, es probable que herede sesgos de ese corpus.
- Aunque la licencia MIT permite uso comercial, el rendimiento del modelo en tareas reales de producción no está validado y su idoneidad comercial es muy limitada por tamaño y contexto.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-50M
- BETU SLM Leaderboard: https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard
- README en chino: https://huggingface.co/Lazyshu/PyraLM-50M/blob/main/README_zh.md
- Paper, blog o repositorio adicional: no disponible
