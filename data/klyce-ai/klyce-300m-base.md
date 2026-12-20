# klyce-ai/Klyce-300M-Base

## Resumen

Klyce-300M-Base es un modelo de lenguaje decoder-only de tipo Llama entrenado completamente desde cero por Klyce AI, incluido un tokenizador Byte-Level BPE personalizado de 32.768 tokens. Cuenta con 304.137.216 parámetros (aproximadamente 304,1 millones) con embeddings atados y una longitud de contexto de 2.048 tokens. Su arquitectura emplea RoPE, RMSNorm, SwiGLU y atención con GQA en proporción 4:1 (16 cabezas de consulta y 4 de clave-valor), distribuida en 24 capas con un tamaño oculto de 1.024 y un tamaño intermedio de FFN de 2.816.

El modelo se ha preentrenado con 723,0 millones de tokens procedentes de una mezcla de fineweb-edu (55 %), smollm-corpus/cosmopedia-v2 (35 %) y Wikipedia en inglés (10 %), alcanzando una pérdida de validación final de 3,257 y una perplejidad de 25,97. Se distribuye en safetensors en bfloat16 y en dos cuantizaciones GGUF (Q8_0 y Q4_K_M), además de plantillas para Ollama, lo que facilita su despliegue en entornos locales y de borde.

Su relevancia radica en que es un modelo base pequeño, con licencia Apache 2.0 y entrenado de forma íntegra desde cero, pensado como punto de partida para experimentación, fine-tuning e investigación en modelos compactos, no como asistente conversacional directo (para ello el autor remite a Klyce-300M-Instruct).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`: RoPE, RMSNorm, SwiGLU, GQA 4:1) |
| Parametros totales | 304.137.216 (~304,1 M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q8_0, Q4_K_M), plantillas Modelfile para Ollama |
| Capas | 24 |
| Tamano oculto | 1.024 |
| Tamano intermedio FFN | 2.816 |
| Cabezas de atencion | 16 de consulta / 4 de clave-valor (GQA 4:1) |
| Vocabulario | 32.768 (Byte-Level BPE propio, entrenado desde cero) |
| Tokens de preentrenamiento | 723,0 M |
| Perdida / perplejidad de validacion | 3,257 / 25,97 |
| Hardware de entrenamiento | NVIDIA A100-SXM4-40GB en bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estándar (`LlamaForCausalLM`) con normalización RMSNorm, activación SwiGLU en la FFN, embeddings rotatorios (RoPE) para la codificación posicional y atención con query/key-value grouping (GQA) en proporción 4:1, lo que reduce el coste de memoria del KV cache frente a la atención multi-cabeza completa. Dispone de 24 capas, dimensión oculta de 1.024 y dimensión intermedia de 2.816, con un total de 304.137.216 parámetros y embeddings atados entre la capa de entrada y la de salida.

El preentrenamiento se realizó desde cero, incluido el tokenizador Byte-Level BPE de 32.768 tokens, sobre 723,0 millones de tokens con la mezcla 55 % fineweb-edu (sample-10BT), 35 % smollm-corpus (cosmopedia-v2) y 10 % Wikipedia en inglés (20231101.en). El entrenamiento se llevó a cabo en una NVIDIA A100-SXM4-40GB en precisión bfloat16. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación posteriores, coherente con su condición de modelo base. La pérdida de validación final fue de 3,257 (perplejidad 25,97).

## Capacidades

- Generación de texto por continuación (modelo base de completado, sin ajuste instructivo).
- Razonamiento básico y coherencia sintáctica limitada por el tamaño y el presupuesto de cómputo.
- Generación de código y matemáticas elementales derivadas del preentrenamiento en fineweb-edu y cosmopedia-v2 (no se documentan capacidades específicas).
- Capacidad multilingüe limitada al inglés, según la etiqueta de idioma de la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- Compatible con Hugging Face `transformers`, `llama.cpp`, Ollama y text-generation-inference (tags del Hub: `text-generation-inference`, `endpoints_compatible`).

## Casos de uso

- Fine-tuning para dominios específicos: al ser un modelo base de ~304 M con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en tareas concretas (clasificación, extracción, resumen) con coste de cómputo reducido.
- Investigación en tokenización y arquitectura: permite estudiar el efecto de un tokenizador BPE propio de 32.768 tokens y configuraciones GQA en modelos compactos entrenados desde cero.
- Inferencia local en CPU o dispositivos de borde: la cuantización Q4_K_M (182,0 MB) y Q8_0 (309,4 MB) permiten ejecutar el modelo con Ollama o `llama.cpp` en portátiles y equipos sin GPU dedicada.
- Prototipado de pipelines de generación de texto: se puede integrar en `transformers` con `AutoModelForCausalLM` para validar flujos de generación antes de escalar a modelos mayores.
- Educación y demostraciones: su tamaño reducido y su entrenamiento documentado desde cero lo hacen adecuado para explicar el ciclo completo de preentrenamiento de un LLM.
- Benchmarking de cuantizaciones: comparar la degradación de perplejidad entre bfloat16, Q8_0 y Q4_K_M en un modelo de 304 M para calibrar estrategias de cuantización en modelos mayores.
- Generación de texto de continuación en aplicaciones experimentales: completar frases o párrafos en inglés con prompts cortos dentro de la ventana de 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final (3,257) y la perplejidad (25,97) tras 723,0 millones de tokens de preentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,6 GB para los pesos (580,1 MB en safetensors) más el KV cache y overhead de activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en GGUF Q8_0: ~0,31 GB de pesos; en Q4_K_M: ~0,18 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU. El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU con `llama.cpp` u Ollama.
- Opciones de despliegue: Hugging Face `transformers`, `llama.cpp`, Ollama (plantillas `Modelfile` y `Modelfile.Q8_0` incluidas), text-generation-inference (según tags del Hub).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Klyce-300M-Base | ~304,1 M | 2.048 | Apache 2.0 | safetensors, GGUF Q8_0/Q4_K_M, Ollama | Entrenado desde cero con tokenizador propio |
| SmolLM-135M / 360M (HuggingFaceTB) | 135 M / 360 M | 2.048 (versiones base) | Apache 2.0 | safetensors, GGUF | Familia compacta de referencia; Klyce usa su corpus cosmopedia-v2 |
| Qwen2.5-0.5B | ~494 M | 32.768 | Apache 2.0 | safetensors, GGUF | Mayor contexto y tamaño; multilingüe |
| Llama-3.2-1B | ~1,24 B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Mayor escala y contexto; licencia con restricciones |

La comparación se basa en datos públicos de cada familia; no se dispone de benchmarks comparativos directos publicados para Klyce-300M-Base en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base de completado, no un asistente conversacional; para chat el autor recomienda Klyce-300M-Instruct.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en inglés; el rendimiento en otros idiomas, incluido el español, no está documentado y previsiblemente será deficiente.
- Presupuesto de cómputo y volumen de datos reducidos (723,0 M tokens), lo que implica alta probabilidad de alucinaciones y conocimiento factual limitado.
- Sesgos potenciales heredados de fineweb-edu, cosmopedia-v2 y Wikipedia en inglés; no se documentan evaluaciones de sesgo.
- No se documentan capacidades de tool calling, agentes ni alineación (RLHF/DPO), por lo que no es adecuado para producción conversacional sin fine-tuning previo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo no incluye garantías de calidad para tareas críticas.
- El repositorio tiene pocas descargas (145) y ningún like en el momento de la consulta; ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klyce-ai/Klyce-300M-Base
- Modelo instructivo relacionado: https://huggingface.co/klyce-ai/Klyce-300M-Instruct
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Wikipedia (20231101.en): https://huggingface.co/datasets/wikimedia/wikipedia
