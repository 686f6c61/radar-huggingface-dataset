# ggufvault/LFM2.5-8B-A1B-i1-GGUF

## Resumen

LFM2.5-8B-A1B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo LFM2.5-8B-A1B de LiquidAI, publicado por el usuario ggufvault. El modelo base es un transformer de tipo MoE (arquitectura `Lfm2MoeForCausalLM`, familia `lfm2_moe`) con 8.467.856.832 parámetros totales y una ventana de contexto máxima de 128.000 tokens, orientado a despliegue en el borde (edge) y ejecución local.

El repositorio ofrece una única cuantización disponible actualmente: IQ4_NL generada con iMatrix (imatrix), con un tamaño de fichero de 4,93 GB y un requisito mínimo estimado de ~6,0 GB de RAM o VRAM. Está preparado para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, e incluye formatos de prompt ChatML con soporte de tool calling.

Su relevancia radica en que permite ejecutar un modelo MoE de ~8,5B parámetros en hardware de consumo con cuantización no lineal de 4 bits (~4,50 bpw) que, según el autor de la cuantización, supera a Q4_K_S en precisión con un tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (`lfm2_moe`), transformer MoE |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (125K segun la model card) |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw); unica cuantizacion publicada en este repo |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan) |
| Tamano del repo | 4,9 GB |
| Tamano del fichero principal | 4,93 GB (LFM2.5-8B-A1B.i1-IQ4_NL.gguf) |
| RAM/VRAM minima estimada | ~6,0 GB |
| Modelo base | LiquidAI/LFM2.5-8B-A1B |
| Linea de ascendencia | LiquidAI/LFM2.5-8B-A1B-Base |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Lfm2MoeForCausalLM` (familia `lfm2_moe`), un transformer con mezcla de expertos (MoE). Los metadatos del Hub indican 8.467.856.832 parámetros totales, pero no se especifica el número de parámetros activos por token ni el número de expertos o su configuración de enrutamiento. La ventana de contexto máxima declarada es de 128.000 tokens.

La cuantización IQ4_NL se ha generado con llama.cpp aplicando una importance matrix (imatrix) y protección de tensores de salida y embeddings en Q8_0. Según la model card, las cuantizaciones I-Quants no lineales ofrecen mejor calidad por bit en el rango de <= 4,5 bpw mediante clustering no lineal guiado por imatrix, y funcionan especialmente bien en NVIDIA cuBLAS, AMD rocBLAS y Apple Metal, con una ligera penalización de velocidad en inferencia pura en CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional en formato ChatML (`<|im_start|>`, `<|im_end|>`).
- Soporte de tool calling / function calling nativo mediante `--jinja` en llama-server y el formato `<tool_call>` documentado en la model card.
- Capacidades multilingües en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Modo conversacional (tag `conversational`).
- Orientado a despliegue en el borde (tags `edge`, `lfm2.5`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 128.000 tokens de contexto, ejecutándose en Ollama o llama.cpp sobre una GPU de consumo con ~6 GB de VRAM, lo que lo hace adecuado para asistentes de escritorio sin dependencia de la nube.
- Atención al cliente automatizada: la ventana de 128K tokens permite mantener el historial completo de una conversación y documentación de producto en el contexto, y el soporte de tool calling permite consultar sistemas de ticketing o bases de conocimiento mediante function calling.
- Integración en pipelines de agentes: el formato `<tool_call>` documentado y el soporte de `--jinja` en llama-server permiten conectar el modelo a frameworks de agentes que necesiten invocar herramientas externas de forma estructurada.
- Generación y asistencia de código en entornos locales: al ser un MoE de 8,47B parámetros con cuantización de 4 bits, puede servir como copiloto de código en IDE mediante un servidor OpenAI-compatible (`llama-server --port 8080`), sin salida de datos a terceros.
- Procesamiento multilingüe: con soporte para ocho idiomas (incluido español), es adecuado para tareas de traducción, resumen o clasificación de documentos en entornos multilingües con requisitos de soberanía de datos.
- Despliegue en dispositivos con recursos limitados: la cuantización IQ4_NL de 4,93 GB y el requisito de ~6 GB de memoria lo hacen viable en portátiles con GPU de 8 GB o en configuraciones con offload híbrido GPU+CPU mediante llama.cpp.
- Chatbot integrado en Open WebUI o LM Studio: la model card incluye configuraciones listas para usar (Modelfile de Ollama, `llama-swap` YAML y conexión OpenAI-compatible), lo que facilita su puesta en marcha como backend de interfaces web locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~6,0 GB para la cuantización IQ4_NL (fichero de 4,93 GB más ~1-2 GB de margen para KV-cache, según la guía de la model card).
- GPU recomendadas: no se especifican modelos concretos; la model card indica que las I-Quants rinden mejor en NVIDIA cuBLAS, AMD rocBLAS y Apple Metal, y algo más lentas en CPU pura.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB de VRAM o más (con `-ngl 99` para offload completo); también es viable con offload híbrido GPU+CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y `llama-swap`.
- Latencia y throughput: no disponibles. La model card no proporciona cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion disponible | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-i1-GGUF (este repo) | 8,47B | 128.000 | IQ4_NL (4,93 GB) | other | MoE, 8 idiomas, tool calling |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B | 128.000 | Pesos originales (no GGUF) | other | Modelo original sin cuantizar |
| Alternativas de ~8B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de ~8B orientados a edge) en los datos proporcionados, por lo que no se puede establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos concretos; es imprescindible revisar la licencia del modelo base LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial.
- Solo se publica una cuantización (IQ4_NL); no hay opciones de mayor precisión (Q8_0, FP16) ni de menor tamaño (IQ3, IQ2) en este repositorio, lo que limita el ajuste fino de calidad frente a memoria.
- Las cuantizaciones I-Quants pueden ser más lentas que las K-Quants en inferencia pura en CPU.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No se especifican los parámetros activos del MoE ni el número de expertos, lo que dificulta estimar el coste real de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación de la cuantización.
- El formato de prompt requiere ChatML estricto (`<|im_start|>` / `<|im_end|>`); el tool calling requiere `--jinja` en llama-server para funcionar de forma nativa.
- No se documentan sesgos conocidos ni limitaciones específicas por idioma en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Fichero IQ4_NL: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF/resolve/main/LFM2.5-8B-A1B.i1-IQ4_NL.gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base (Base): https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature
