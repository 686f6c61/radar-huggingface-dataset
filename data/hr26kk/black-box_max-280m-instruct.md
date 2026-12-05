# HR26kk/BLACK-BOX_max-280M-Instruct

## Resumen

BLACK-BOX_max-280M-Instruct es un modelo de lenguaje de tipo decoder-only transformer, ajustado por instrucciones, desarrollado por Kunal Kumar (usuario HR26kk en Hugging Face). Se trata de un derivado del modelo base HR26kk/BLACK-BOX_max-280M, sobre el que se ha aplicado un proceso de SFT (supervised fine-tuning) para tareas de conversación y redacción de borradores de respuesta. El modelo declara una especialización concreta: "CampusPulse Emotion-Calibrated Reply Drafting, Briefs & SmolTalk Chat", es decir, generación de respuestas calibradas emocionalmente y resúmenes breves en un contexto de chat.

Arquitectura compacta de 28 capas, dimensión oculta 768 y 12 cabezas de atención con GQA 3:1 (4 cabezas KV), con un total real de 317.765.888 parámetros almacenados en safetensors (el autor declara 280.017.152 parámetros únicos, presumiblemente excluyendo embeddings atados). Emplea SwiGLU, pre-RMSNorm con QK-RMSNorm adicional, RoPE con theta 500000 y contexto nativo de 2048 tokens. El tokenizador es el de SmolLM2-360M (BPE byte-level, vocabulario de 49.152).

Su relevancia radica en ser un modelo pequeño (menos de 320M parámetros) entrenado desde cero y ajustado para instrucciones, con licencia Apache 2.0, lo que permite desplegarlo en hardware muy modesto y modificarlo libremente. No obstante, se trata de un modelo con escasa tracción (43 descargas, 0 likes) y sin benchmarks publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlackBoxMaxForCausalLM (decoder-only transformer) |
| Parametros totales | 317.765.888 (safetensors); el autor declara 280.017.152 únicos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (nativo, RoPE theta 500000) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantización estándar de transformers/llama.cpp, no verificada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 28 capas, dimensión oculta de 768 y MLP con activación SwiGLU de dimensión intermedia 3072. La atención usa 12 cabezas de consulta y 4 cabezas clave-valor (GQA con ratio 3:1, head_dim 64). Incorpora pre-RMSNorm y una QK-RMSNorm adicional con epsilon 1e-6, técnica habitual para estabilizar el entrenamiento en modelos pequeños. La codificación posicional es RoPE con theta 500000, y el contexto nativo es de 2048 tokens. Los embeddings están atados (tied embeddings) y el tokenizador es el de SmolLM2-360M con vocabulario de 49.152.

El autor declara un volumen de entrenamiento de 3.761.766.400 tokens acumulados entre preentrenamiento y "healing", sobre el dataset HuggingFaceTB/smollm-corpus, seguido de un ajuste supervisado (SFT) para alineamiento conversacional con plantilla ChatML. No se especifica si hubo RLHF, DPO u otras fases de alineamiento, ni la composición exacta del dataset de SFT. El modelo requiere `trust_remote_code=True` porque incluye código propio (`configuration_blackbox.py` y `modeling_blackbox.py`).

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Redacción de borradores de respuesta con calibración emocional (tarea CampusPulse declarada por el autor).
- Generación de resúmenes breves ("briefs") y respuestas concisas.
- Chat multi-turno dentro de la ventana de 2048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Redacción de borradores de respuesta en atención al cliente: el modelo puede generar respuestas breves y con tono controlado en inglés, adecuado para prototipos de sistemas de soporte donde el coste computacional es crítico.
- Clasificación y generación de respuestas cortas en chatbots de nicho: su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja para demos y entornos de desarrollo.
- Generación de resúmenes breves de conversaciones: dentro de sus 2048 tokens de contexto puede condensar hilos de chat cortos en "briefs".
- Experimentación académica con modelos pequeños: sirve como base para estudiar SFT, GQA y QK-Norm en modelos de menos de 320M parámetros.
- Prototipado rápido de asistentes conversacionales: al ser Apache 2.0 y requerir poca VRAM, es útil para validar pipelines de chat antes de escalar a modelos mayores.
- Fine-tuning adicional sobre dominios específicos: su licencia permisiva y su tamaño permiten reentrenarlo en una sola GPU consumer para tareas verticales en inglés.
- Educación y demostraciones de inferencia local: se puede cargar con `transformers` en portátiles con GPU modesta para enseñar conceptos de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,3 GB solo para pesos (317,7M parámetros × 4 bytes), más overhead de activaciones y caché KV.
- En fp16/bf16: alrededor de 0,65 GB de pesos; en cuantización de 8 bits, unos 0,32 GB; en 4 bits, unos 0,16 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia lenta.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado por el autor). No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI; la naturaleza de código personalizado puede complicar la conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| BLACK-BOX_max-280M-Instruct | 317,7M (280M únicos) | 2048 | Apache 2.0 | en | Código personalizado, sin benchmarks |
| SmolLM2-360M-Instruct | 361,8M | 8192 | Apache 2.0 | en (principalmente) | Modelo de referencia de Hugging Face, con benchmarks publicados |
| Qwen2.5-0.5B-Instruct | 494M | 32768 | Apache 2.0 | multilingüe | Mayor contexto y soporte multilingüe |
| TinyLlama-1.1B-Chat | 1,1B | 2048 | Apache 2.0 | en | Mayor tamaño, ampliamente evaluado |

La comparación cuantitativa de rendimiento no está disponible porque BLACK-BOX_max-280M-Instruct no publica benchmarks. En términos de contexto y ecosistema, SmolLM2-360M-Instruct y Qwen2.5-0.5B-Instruct ofrecen ventanas mayores y mejor documentación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre smollm-corpus, puede heredar sesgos de datos web en inglés.
- Riesgo de alucinación: elevado en un modelo de 280M parámetros sin benchmarks de fidelidad; no debe usarse en producción sin validación humana.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto corto: 2048 tokens limita conversaciones largas y documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_blackbox.py` antes de desplegarlo.
- Sin benchmarks publicados ni validación independiente: no hay evidencia objetiva de calidad frente a alternativas del mismo tamaño.
- Escasa tracción (43 descargas, 0 likes) y fecha de creación futura en los metadatos (2026), lo que sugiere un proyecto muy reciente o poco consolidado.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HR26kk/BLACK-BOX_max-280M-Instruct
- Modelo base: https://huggingface.co/HR26kk/BLACK-BOX_max-280M
- Perfil del autor: https://huggingface.co/HR26kk
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
