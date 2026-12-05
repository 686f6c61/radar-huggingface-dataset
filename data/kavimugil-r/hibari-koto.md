# kavimugil-r/Hibari-Koto

## Resumen

Hibari-Koto1.3.1:29M es un modelo de lenguaje conversacional de 29,4 millones de parámetros entrenado desde cero por Kavimugil Rajasekar sobre el motor Hibari, una implementación propia en PyTorch que incluye tokenizador BPE a nivel de byte, bucle de entrenamiento, inferencia, capa de seguridad y exportador nativo a GGUF. Koto es el primer modelo construido con este motor y la versión 1.3.1 es su release actual: un modelo pequeño y amable pensado para conversaciones cortas, empatía y ayuda básica de escritura.

El modelo se distribuye principalmente en formato GGUF (F32, F16, Q8_0 y Q4_K_M) y está integrado en Ollama, además de ofrecer un checkpoint PyTorch (`best_model.pt`) que permite ejecutar la capa de aplicación completa del motor Hibari: capa de seguridad determinista, enrutador para tareas de reescritura, normalización de texto informal y reranking de candidatos generados.

Su relevancia es fundamentalmente didáctica y de experimentación: con 256 tokens de contexto y 29,4M de parámetros no compite en capacidades con modelos frontera, pero sí sirve como referencia completa y trazable de cómo se construye un LLM de principio a fin, con paridad verificada entre los backends PyTorch y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 8 bloques pre-norm, atención causal multi-cabeza con RoPE y KV cache, SwiGLU, RMSNorm, LM head atado a la embedding |
| Parametros totales | 29.368.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F32, F16, Q8_0 (recomendada), Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (F32, F16, Q8_0, Q4_K_M), PyTorch checkpoint (`best_model.pt`), tokenizador `tokenizer.json` de 4.096 tokens |
| Dimensión de embedding | 512 (matriz 4.096 × 512, compartida entrada/salida) |
| Tokenizador | BPE a nivel de byte, 4.096 tokens |
| Plantilla de chat | `<|system|>`, `<|user|>`, `<|assistant|>`, fin de turno `<|eos|>` (embebida en el GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clásico de 8 bloques con pre-normalización: cada bloque aplica `h = x + Attn(RMSNorm(x))` seguido de `y = h + SwiGLU(RMSNorm(h))`. La atención es multi-cabeza causal con Q/K/V sin bias, RoPE aplicado sobre Q y K, máscara causal y KV cache para generación token a token. La proyección de salida está atada a la matriz de embedding (4.096 × 512), y el tokenizador es un BPE a nivel de byte con vocabulario de 4.096 tokens.

El entrenamiento se realizó desde cero sobre el motor Hibari. La versión 1.3.1 introduce dropout residual de 0,1 durante el entrenamiento respecto a 1.3.0 (el dropout de atención permanece en 0,0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Cada GGUF incluye metadatos de procedencia `hibari.*` (versión de modelo y pesos, SHA-256 del checkpoint y del tokenizador) que permiten trazar el archivo hasta los pesos exactos. Se verificó paridad entre backends en modo greedy sobre 11 prompts: llama.cpp iguala a PyTorch en F32 11/11, F16 11/11, Q8_0 11/11 y Q4_K_M 9/11.

## Capacidades

- Generación de texto conversacional breve, orientada a charla amable y empática.
- Ayuda básica de escritura (reescritura y normalización de texto informal, solo en la capa Python del motor Hibari).
- Conversaciones multi-turno cortas mediante la plantilla de chat embebida en el GGUF.
- Capa de seguridad determinista en el motor Python: respuestas revisadas ante autolesión, violencia y peticiones dañinas (no disponible en Ollama ni llama.cpp, que devuelven la respuesta cruda del modelo).
- Reranking de varios candidatos generados por el modelo y enrutador de tareas de reescritura (solo en el motor Python).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Multilingüe: no; solo inglés.

## Casos de uso

- Aprendizaje del ciclo completo de un LLM: el repositorio incluye modelo, tokenizador, bucle de entrenamiento, inferencia y exportador GGUF, lo que permite estudiar cada etapa con un modelo que cabe en cualquier equipo.
- Experimentación con cuantización y paridad de backends: los cuatro GGUF publicados y la verificación de paridad frente a PyTorch sirven para validar pipelines de exportación y comparar fidelidad entre F32, F16, Q8_0 y Q4_K_M.
- Chat de acompañamiento ligero en local: con 17,5 MiB en Q4_K_M puede ejecutarse en dispositivos de muy bajos recursos (Raspberry Pi, portátiles antiguos) para conversaciones cortas de carácter empático.
- Base para fine-tuning educativo: al ser un modelo from-scratch con licencia MIT y checkpoint PyTorch disponible, es un punto de partida barato para experimentar con ajuste fino supervisado en tareas conversacionales simples.
- Pruebas de integración con Ollama y llama.cpp: sirve como modelo de humo para validar despliegues, plantillas de chat y metadatos de procedencia en entornos de CI.
- Demostraciones de capa de seguridad: el motor Python incorpora respuestas revisadas ante contenido dañino, útil para ilustrar arquitecturas de filtrado determinista en modelos pequeños.
- Docencia sobre tokenización BPE a nivel de byte: el tokenizador de 4.096 tokens y su `tokenizer.json` permiten analizar el comportamiento de un vocabulario pequeño en inglés.

## Benchmarks y rendimiento

La model card declara un `model-index` con la entrada "Hibari-Koto1.3.1:29M" pero sin resultados asociados. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (F32 ~112 MiB, F16 ~56 MiB, Q8_0 ~30 MiB, Q4_K_M ~17,5 MiB de pesos).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es viable incluso en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, iGPU modernas) y en dispositivos embebidos.
- Opciones de despliegue: Ollama (`ollama run kavimugil-r/Hibari-Koto1.3.1:29M`), llama.cpp (`llama-cli` con `-c 256`), y el motor Python de Hibari con el checkpoint `best_model.pt`.
- Parámetros de muestreo sugeridos por el autor: `--temp 0.5 --top-k 25 --top-p 0.85 --repeat-penalty 1.15`.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia en CPU es inmediata para respuestas cortas dentro de la ventana de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Hibari-Koto1.3.1:29M | 29,4M | 256 | en | MIT | GGUF, PyTorch | Entrenado desde cero, motor propio, capa de seguridad en Python |
| TinyLlama-1.1B | 1,1B | 2.048 | en (multilingüe limitado) | Apache 2.0 | safetensors, GGUF | Modelo pequeño de referencia con contexto mucho mayor y más parámetros |
| SmolLM-135M | 135M | 2.048 | en | Apache 2.0 | safetensors, GGUF | Alternativa pequeña con mayor contexto y ecosistema amplio |
| GPT-2 small | 124M | 1.024 | en | MIT | safetensors, GGUF | Referencia histórica de modelo pequeño from-scratch |

La comparación con estos modelos es únicamente orientativa por categoría (modelos pequeños en inglés); no se dispone de benchmarks comunes que permitan comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: no admite documentos largos ni conversaciones extensas; las respuestas quedan truncadas por diseño.
- Modelo de 29,4M de parámetros: no es fiable para hechos, razonamiento, matemáticas ni código; el propio autor lo limita a charla ligera y ayuda de escritura.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de su dominio conversacional.
- Solo inglés; no hay soporte multilingüe declarado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al entrenarse desde cero con un dataset no especificado, los sesgos son desconocidos.
- La capa de seguridad determinista solo existe en el motor Python de Hibari; Ollama y llama.cpp devuelven la respuesta cruda del modelo sin filtros.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantías de calidad para producción; no debe desplegarse en aplicaciones críticas sin evaluación adicional.
- Ecosistema muy reducido (135 descargas, 0 likes en el momento de la consulta) y autor único; el soporte y la evolución futura no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/kavimugil-r/Hibari-Koto
- Ollama: https://ollama.com/kavimugil-r/Hibari-Koto1.3.1
- Motor Hibari (GitHub, rama feature/koto-1.3.1): https://github.com/KavimugilRajasekar/Hibari/tree/feature/koto-1.3.1
- Repositorio Koto (GitHub, release 1.3.1): https://github.com/KavimugilRajasekar/Koto/tree/release/1.3.1
- Página del proyecto: https://kavimugilrajasekar.github.io/hibari/index.html
- Perfil del autor en Hugging Face: https://huggingface.co/kavimugil-r
- Perfil del autor en Ollama: https://ollama.com/kavimugil-r
- Perfil del autor en GitHub: https://github.com/KavimugilRajasekar
