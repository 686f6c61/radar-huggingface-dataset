# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen
DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es un paquete de cuantizaciones GGUF generado por ggufvault a partir del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, que a su vez deriva de Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B. Se trata de un modelo de generación de texto de unos 4,54B parámetros con arquitectura Qwen3_5ForConditionalGeneration, afinado mediante destilación, SFT y datos matemáticos, y presentado en variantes cuantizadas de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) para su ejecución local en llama.cpp, Ollama, LM Studio y entornos compatibles.

El modelo está orientado a razonamiento, matemáticas, código y conversación multilingüe (inglés, chino, coreano, japonés, español y ruso), con soporte de plantilla ChatML lista para modo thinking y tool calling. Su relevancia radica en ofrecer una alternativa compacta y desplegable en hardware de consumo, con cuantizaciones no lineales protegidas mediante imatrix y tensores Q8_0 de salida/embedding para preservar calidad.

La designación "UNCENSORED-heretic" indica que el ajuste upstream relaja filtros de contenido, por lo que su uso en producción requiere controles adicionales. La licencia declarada es apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parámetros totales | 4,54B (4.326.350.848 pesos según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también transformers en el modelo base) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer decoder-only de aproximadamente 4,54B parámetros. La model card del repositorio cuantizado no detalla la configuración interna (capas, cabezas, dimensión), y no se indica explícitamente si incorpora mecanismos de mezcla de expertos; los parámetros activos no están disponibles.

El linaje de entrenamiento indicado incluye destilación, SFT y datos matemáticos (tags "distillation", "sft", "math", "mtp"), partiendo de Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B y refinado por xtools-at en la variante "UNCENSORED-heretic". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización se realizó con llama.cpp usando la metodología iMatrix de ggufvault, con corpus de calibración bartowski_v6 (combinación de chat, tool calling, código y chain-of-thought matemático; 40 chunks de 512 tokens, unos 20.480 tokens de calibración) y protección de tensores de salida/embedding en Q8_0.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo thinking (la plantilla se describe como "Thinking-Ready").
- Matemáticas y problemas de tipo chain-of-thought (etiqueta "math" y calibración con gsm8k).
- Generación y comprensión de código (calibración con python_code_instructions).
- Tool calling / function calling mediante bloques `<tool_call>` en la plantilla.
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- La plantilla Jinja2 embebida incluye marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque la model card no confirma que el modelo tenga capacidad multimodal efectiva.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso
- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con formato ChatML en equipos de consumo, usando cuantizaciones IQ4_XS o IQ3_M para reducir huella de memoria.
- Razonamiento matemático asistido: adecuado para resolver problemas paso a paso y explicar el procedimiento, gracias a su ajuste con datos matemáticos y modo thinking.
- Generación de código en entornos de desarrollo: puede integrarse en asistentes locales o plugins de IDE mediante llama.cpp u Ollama para autocompletado y explicación de fragmentos.
- Automatización con tool calling: la plantilla soporta bloques `<tool_call>`, lo que permite conectar el modelo a funciones externas en flujos de agentes simples.
- Atención al cliente multilingüe: cubre seis idiomas (en, zh, ko, ja, es, ru), útil para soporte en mercados internacionales con despliegue on-premise.
- Prototipado de agentes en investigación: su tamaño compacto y licencia Apache 2.0 facilitan experimentación académica con cadenas de razonamiento y evaluación de sesgos.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en GGUF, evita el envío de datos a APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; para un modelo de ~4,5B parámetros en GGUF, las cuantizaciones IQ4 rondarían aproximadamente 2,5-3 GB y IQ3_M alrededor de 2 GB, aunque estos valores son estimaciones y no aparecen en la documentación.
- GPU recomendadas: no especificadas en la información disponible; el tamaño del repositorio (8,1 GB) sugiere que el conjunto completo de cuantizaciones cabe en GPUs de consumo.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 6-8 GB de VRAM o más, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explícitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (i1-GGUF) | 4,54B | no disponible | apache-2.0 | GGUF en HF |
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF estándar) | 4,54B | no disponible | apache-2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (upstream) | no disponible | no disponible | no disponible | HF (modelo base) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | no disponible | no disponible | no disponible | HF (modelo base de la cuantización) |

No se dispone de datos de rendimiento comparado con modelos de otras familias; la comparativa se limita al linaje directo.

## Limitaciones y advertencias
- El ajuste "UNCENSORED-heretic" relaja los filtros de contenido del modelo base, lo que incrementa el riesgo de generar respuestas inapropiadas o dañinas; requiere moderación adicional en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar su fiabilidad.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Aunque la plantilla incluye marcadores de visión, no se confirma que el modelo procese imágenes o vídeo de forma efectiva.
- La licencia apache-2.0 permite uso comercial, pero el origen "UNCENSORED" puede implicar responsabilidades legales y reputacionales para el despliegue.
- El modelo es una cuantización de terceros (ggufvault); la calidad puede variar respecto al modelo base en función de la cuantización elegida (IQ3_M es la más agresiva).
- No se detallan sesgos conocidos ni evaluación por idioma; el soporte multilingüe declarado no está verificado con métricas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Cuantizaciones estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
