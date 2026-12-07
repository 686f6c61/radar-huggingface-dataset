# Hiakeu/MiloX1Onyx

## Resumen

MiloX1Onyx es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 251,4 millones de parámetros totales, desarrollado por Hiakeu bajo la marca HIAKEU y entrenado desde cero específicamente para español. Se trata de un decodificador con arquitectura tipo Llama en el que solo la primera capa es densa y las 13 restantes incorporan mezcla de expertos (12 expertos enrutados, top-2 activos, más un experto compartido). El modelo se distribuye con su código de arquitectura y plantilla de chat visibles en el propio repositorio, lo que permite reconstruirlo y ejecutarlo sin dependencias de librerías de terceros más allá de PyTorch, tokenizers y safetensors.

El modelo ha pasado por un pipeline de entrenamiento que incluye SFT (denominado milo-sft-2, con razonamiento regulable por bandas de tokens) y una fase de refuerzo mediante GRPO (paso 150), con recompensas verificables por código. Incorpora tokens especiales para roles de sistema, usuario, asistente, herramienta, búsqueda y etiquetas think, lo que sugiere soporte para tool calling y citación de fuentes. Su contexto máximo es de 4096 tokens y el vocabulario es un BPE español de 32768 entradas.

Su relevancia radica en ser un modelo pequeño, entrenado íntegramente desde cero para español con arquitectura MoE y razonamiento regulable, lo que lo hace interesante para experimentación en entornos con recursos limitados y para estudiar dinámicas de enrutamiento y RL en modelos compactos. No obstante, la información pública es escasa: no hay benchmarks publicados ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiloX1-MoE250M (decodificador tipo Llama con mezcla de expertos) |
| Parametros totales | 251.409.052 |
| Parametros activos | no disponible (top-2 de 12 expertos enrutados + experto compartido por capa MoE) |
| Longitud de contexto | 4096 tokens (max_pos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; existe checkpoint fp32 adicional) |
| Idiomas soportados | es (español) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, fp16) y PyTorch .pt (milox1_chat_rl.pt, fp32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de 14 bloques con pre-norm RMSNorm (eps 1e-06) en float32. La dimensión del modelo es 768, con 12 cabezas de atención y 4 cabezas KV (GQA), y QK-Norm por cabeza (RMSNorm aplicado a consultas y claves antes de RoPE, con theta 500000.0). La capa 0 es densa con MLP SwiGLU de dimensión oculta 2048; las 13 capas restantes son MoE con 12 expertos enrutados (top-2 activos, capa oculta SwiGLU de 512) más un experto compartido denso de 512 que se suma siempre. El router es un lineal con sigmoide que selecciona los dos expertos con mayor `sigmoide(logits) + expert_bias`, mezclándolos con pesos sigmoide normalizados; el sesgo de balanceo es un buffer persistente (aux-loss-free, bias_rate 0.001) y se aplica una penalización `rz` sobre logits grandes del gate. Los embeddings están atados (`lm_head` comparte tensor con `embed_tokens`). El vocabulario es un BPE español de 32768 tokens con 11 tokens especiales (ids 0-10).

El entrenamiento se realizó desde cero, seguido de SFT (milo-sft-2) con razonamiento regulable por bandas (seis niveles: ninguno, bajo, medio, alto, extra y máx, con presupuestos duros de 0 a 3400 tokens de pensamiento) y una fase de RL con GRPO (paso 150) usando recompensas verificables por código, KL a una referencia congelada y optimización del pensamiento regulable. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en español y conversación multi-turno con plantilla de chat definida (system, user, assistant, end).
- Razonamiento regulable por bandas: el nivel de esfuerzo se declara en el mensaje de sistema y el modelo ajusta la longitud del pensamiento entre 0 y 3400 tokens, con cierre forzado si no termina antes del presupuesto.
- Soporte de tool calling mediante el token `<|tool|>` y de resultados de búsqueda mediante `<|search|>`, con citación de fuentes como `[1]`, `[2]`.
- Capacidades de agente y razonamiento multi-paso a través de los turnos de herramienta y búsqueda.
- Capacidades multilingües: únicamente español declarado.
- Modo de pensamiento con etiquetas think.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional en español para atención al cliente: el modelo gestiona diálogos multi-turno con roles definidos y contexto de hasta 4096 tokens, suficiente para conversaciones de soporte de longitud moderada.
- Experimentación con arquitecturas MoE en recursos limitados: con 251,4 M de parámetros totales y pesos fp16, se puede ejecutar en una sola GPU consumer para estudiar enrutamiento, balanceo de expertos y dinámicas de carga.
- Investigación en RL para modelos pequeños: el repositorio incluye logs de RL (rl_log.csv) y metadatos del checkpoint, lo que facilita reproducir o analizar la fase GRPO con recompensas verificables.
- Generación de texto con razonamiento controlado: el ajuste por bandas permite fijar el coste de cómputo del pensamiento según la tarea (por ejemplo, nivel bajo para clasificación y nivel alto para problemas de varios pasos).
- Integración en pipelines de búsqueda aumentada: los tokens de herramienta y búsqueda permiten construir flujos donde el modelo consume resultados y cita fuentes numeradas.
- Prototipado de asistentes con tool calling en español: la plantilla de chat y el código autónomo permiten desplegar un servicio de inferencia sin dependencias de frameworks de terceros.
- Educación e investigación lingüística en español: al estar entrenado desde cero con tokenizer BPE español, sirve para estudiar tokenización y comportamiento en dominios hispanohablantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp16 ocupan aproximadamente 0,5 GB; con KV-cache y overhead de runtime, se estima un uso inferior a 2 GB en fp16 y menos de 1 GB en cuantización de 8 bits (la cuantización no está documentada oficialmente).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Para lotes grandes, una A100 o H100 no aportan ventaja significativa por el tamaño reducido.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: el repositorio incluye código autónomo (milox_model.py, milox_chat.py) que requiere solo torch, tokenizers y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el formato safetensors con arquitectura custom dificulta su uso directo en esos motores sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiloX1Onyx | 251,4 M (MoE, top-2) | 4096 | no disponible | Hugging Face (custom) | Español, desde cero, RL con GRPO |
| Qwen2.5-0.5B | 494 M (denso) | 32768 | Apache 2.0 | Hugging Face, vLLM, llama.cpp | Multilingüe, benchmarks publicados |
| SmolLM2-360M | 362 M (denso) | 8192 | Apache 2.0 | Hugging Face, llama.cpp | Inglés principalmente, benchmarks publicados |
| TinyLlama-1.1B | 1,1 B (denso) | 2048 | Apache 2.0 | Hugging Face, amplio ecosistema | Inglés, benchmarks publicados |

La comparación es orientativa: MiloX1Onyx es el único de la lista entrenado específicamente para español y con arquitectura MoE en este rango de tamaño, pero carece de benchmarks públicos y de licencia declarada, lo que limita su comparación rigurosa con alternativas consolidadas.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- No hay benchmarks publicados que permitan evaluar su calidad frente a alternativas; el rendimiento real es desconocido.
- Contexto máximo de 4096 tokens, inferior al de modelos comparables de tamaño similar.
- Entrenado únicamente en español; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación inherente a modelos pequeños entrenados desde cero con datos no documentados.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni procesos de mitigación de sesgos.
- El razonamiento regulable depende de que el modelo respete el presupuesto del nivel; el cierre forzado puede truncar pensamientos y degradar la respuesta.
- La arquitectura custom y el formato de pesos limitan el uso con motores de inferencia estándar (vLLM, llama.cpp, Ollama) sin trabajo de conversión.
- El repositorio incluye código ejecutable (verificar_repo.py, milox_chat.py) que debe revisarse antes de ejecutar en producción.
- El tokenizer BPE español de 32768 entradas puede tener cobertura limitada en dominios técnicos o de código.

## Enlaces

- Hugging Face: https://huggingface.co/Hiakeu/MiloX1Onyx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
