# lollix91/boccaccioAI-GGUF

## Resumen

BoccaccioAI-GGUF es la distribución en formato GGUF de BoccaccioAI, un modelo de lenguaje de 703.544.832 parámetros entrenado desde cero en italiano por Lorenzo De Lauretis (usuario lollix91). El repo principal es `lollix91/boccaccioAI`, que contiene código, checkpoints, datos y un índice RAG; este repositorio únicamente empaqueta el checkpoint de producción (`checkpoints/finetune_distill/model.pt`) en un único archivo F32 compatible con llama.cpp, Ollama y LM Studio.

El modelo emplea una arquitectura tipo LLaMA (26 capas, hidden size 1536, atención GQA 3:1 con 4 cabezas KV, FFN SwiGLU, RoPE con theta 10000, RMSNorm) con un vocabulario de 32.000 tokens BPE byte-level en italiano y embeddings compartidos entre entrada y LM head. Tras un preentrenamiento en dos fases, se realizó un fine-tuning por destilación desde Qwen3-235B sobre 65.855 ejemplos en italiano, lo que dota al modelo de un formato conversacional concreto y un contexto máximo de 2048 tokens.

Su relevancia reside en que es un modelo pequeño (menos de 3 GB en F32) entrenado íntegramente en italiano desde cero, sin reutilizar pesos ajenos, y con una conversión verificada frente al código original (diferencia máxima de logits 2,6e-05). Puede ejecutarse en GPU de 4 GB o incluso en CPU, lo que lo hace apto para despliegues locales o entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo LLaMA (26 capas, hidden 1536, GQA 3:1 con 4 KV heads, SwiGLU intermediate 4096, RoPE theta 10000, RMSNorm eps 1e-5, embeddings compartidos) |
| Parametros totales | 703.544.832 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (el fine-tuning usó 1024) |
| Tipos de cuantizacion | Únicamente F32 en este repo (no se distribuyen GGUF cuantizados; el autor indica que con 700M la cuantización degrada la calidad y F32 ocupa <3 GB) |
| Idiomas soportados | Italiano (código `it`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (F32, archivo `boccaccioAI-700M-F32.gguf`, 2.815.344.576 bytes); `Modelfile` para Ollama |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con estructura compatible con LLaMA, lo que evita modificaciones en llama.cpp para la inferencia. Los pesos se entrenaron desde cero con pesos maestros FP32 y cálculo en BF16 en precisión mixta, y el vocabulario es un tokenizador BPE byte-level italiano de 32.000 tokens. El archivo GGUF se deriva del checkpoint de producción tras las fases 1 y 2 de preentrenamiento y un fine-tuning por destilación desde Qwen3-235B con 65.855 ejemplos en italiano; según la model card no es una recuantización, sino la conversión de los pesos FP32 originales sin pérdida de precisión.

El modelo no admite más de 2048 tokens de contexto (máximo visto en training). La tokenización original añade un espacio inicial a cada segmento codificado, por lo que el template chat incorporado en el GGUF (`tokenizer.chat_template`) lo escribe explícitamente para reproducir la misma secuencia de tokens que durante el fine-tuning (marcadores `### System:`, `### Utente:`, `### Assistente:`). La conversión se verificó contra el código original con una diferencia máxima de logits de 2,6e-05 y token IDs idénticos en el template (system, un turno y multiturno).

## Capacidades

- Generación de texto en italiano con formato conversacional (chat) incorporado en el tokenizador.
- Mantenimiento de conversaciones de hasta 2048 tokens de contexto.
- Respuestas factuales en modo greedy (temperature 0.0), que el autor recomienda en producción.
- Generación libre/continuación en endpoints `/completion`, iniciando el prompt con un espacio para replicar la tokenización de entrenamiento.
- Instrucciones con mensaje de sistema opcional y flujo multiturno.
- Integración con llama.cpp (`--jinja`), Ollama (mediante `Modelfile`) y LM Studio (lectura del template desde el GGUF).
- Servidor compatible con API OpenAI a través de `llama-server`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, razonamiento extendido ni etiquetas think; no disponibles en la información proporcionada.

## Casos de uso

- Chatbot local en italiano para entornos domésticos u oficinas sin GPU dedicada: el archivo F32 (~2,8 GB con contexto completo) cabe en una GPU de 4 GB o se ejecuta íntegramente en CPU, permitiendo conversaciones de hasta 2048 tokens.
- Asistencia lingüística y corrección en italiano: el modelo está entrenado exclusivamente desde cero en italiano, con un tokenizador BPE byte-level y un formato conversacional, adecuado para reescritura, resúmenes breves o preguntas factuales sobre cultura italiana.
- Prototipado rápido con API compatible OpenAI: `llama-server -m boccaccioAI-700M-F32.gguf --jinja -ngl 99 -c 2048` expone un endpoint que permite conectar aplicaciones existentes escritas para la API de OpenAI sin cambios de cliente.
- Integración en Ollama y LM Studio: el repo incluye un `Modelfile` y un template Jinja, de modo que `ollama create boccaccioai -f Modelfile` deja el modelo listo para uso local en herramientas de escritorio.
- Educación y análisis de arquitectura: al ser un modelo entrenado desde cero con pesos FP32 verificados frente al código original, resulta útil para estudiar tokenización, template de chat y comportamiento de un 700M en un idioma no inglés.
- Extensión con RAG: el repo principal incluye un índice RAG, y este modelo puede actuar como generador de respuestas en italiano sobre documentos recuperados, siempre dentro del límite de 2048 tokens.
- Carga masiva en entornos con poca memoria: al caber en aproximadamente 2,68 GB de pesos y 104 MiB de KV cache en contexto completo (medido en RTX 3060 con llama.cpp build b13869), puede moverse en dispositivos con 4 GB de VRAM o ejecutarse en paralelo con otros procesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta mediciones de memoria y verificaciones de conversión (diferencia máxima de logits 2,6e-05 entre `LlamaForCausalLM` FP32 y `BoccaccioForCausalLM`, y token IDs idénticos en el template de chat).

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 2,8 GB en F32 con contexto de 2048 tokens; medición del autor en RTX 3060 con llama.cpp (build b13869): 2.684 MiB de pesos, 104 MiB de KV cache y 27 MiB de buffer de cálculo.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o más; se cita explícitamente RTX 3060 como entorno de prueba.
- Compatibilidad con consumer GPU: sí, en RTX 3060 (12 GB o versión de 6/8 GB) y modelos de 4 GB o superiores.
- Ejecución en CPU: soportada, según la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-completion`), Ollama mediante el `Modelfile` incluido, y LM Studio descargando `lollix91/boccaccioAI-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni métricas comparativas; la comparativa se limita a características técnicas descritas en la información disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoccaccioAI-GGUF (lollix91) | 703,5 M | 2048 | Italiano | apache-2.0 | GGUF F32 en Hugging Face; Ollama; LM Studio |
| Qwen3-235B | 235.000 M (destilador) | No disponible | Multilingüe, no detallado | No disponible | No disponible en la información |
| Modelos de tamaño comparable (700M-1B) | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: Qwen3-235B se menciona únicamente como modelo profesor en el proceso de destilación; el resto de modelos de la misma categoría no se han documentado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada, aunque el entrenamiento en un único idioma y dataset puede introducir sesgos culturales y lingüísticos propios de los datos utilizados.
- Riesgo de alucinación: plausible en preguntas factuales dado el tamaño de 700M; el autor recomienda greedy decoding (temperature 0.0) para minimizar errores factuales.
- Contexto limitado a 2048 tokens: el fine-tuning usó 1024, por lo que las secuencias muy largas degradan la calidad; no hay mecanismos extensores documentados.
- Solo italiano: el vocabulario BPE y los datos son exclusivamente italianos; no hay soporte documentado de otros idiomas.
- Restricción de formato: para aprovechar el fine-tuning debe usarse el template chat incluido; la generación libre requiere iniciar el prompt con un espacio para replicar la tokenización original.
- Licencia apache-2.0: permite uso comercial con atribución y sin garantías; verificar obligaciones de aviso de licencia en redistribuciones.
- Parámetros de producción: `temperature` 0.0-0.3, `top_k` 40 (solo con temperature >0), `repeat_penalty` 1.0 y contexto 2048.
- Disponibilidad temprana: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-31, por lo que no existe aún validación externa publicada.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/lollix91/boccaccioAI-GGUF
- Repositorio principal (código, checkpoints, datos, índice RAG): https://huggingface.co/lollix91/boccaccioAI
- llama.cpp: https://github.com/ggml-org/llama.cpp
