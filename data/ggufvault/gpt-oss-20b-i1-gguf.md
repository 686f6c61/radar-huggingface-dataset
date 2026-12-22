# ggufvault/gpt-oss-20b-i1-GGUF

## Resumen

`ggufvault/gpt-oss-20b-i1-GGUF` es una recopilación de cuantizaciones GGUF del modelo base `openai/gpt-oss-20b`, publicada por el usuario ggufvault. El modelo original lo desarrolla OpenAI y emplea la arquitectura `GptOssForCausalLM` (familia `gpt_oss`), con 20,91 mil millones de parámetros y una ventana de contexto máxima de 131.072 tokens. Esta variante concreta está pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La particularidad de esta edición, denominada i1-GGUF, es el uso de cuantizaciones no lineales de tipo `IQ` (IQ4_NL, IQ4_XS, IQ3_M e IQ2_M) calibradas con una matriz de importancia (imatrix) sobre un corpus híbrido de chat, tool calling, código y cadena de pensamiento. Los tensores de salida y de embeddings se mantienen en Q8_0 para preservar calidad, lo que permite ofrecer versiones de 2 a 4 bits por peso con una degradación más controlada que las cuantizaciones estáticas K-quants.

El modelo es relevante porque combina un contexto de 128K, plantilla de chat Harmony de OpenAI con soporte de herramientas integradas (browser y python) y una licencia Apache 2.0 permisiva, todo en un tamaño que puede ejecutarse en hardware de consumo con cuantizaciones agresivas. La fecha de creación del repositorio es diciembre de 2026 y el tamaño total del repo es de 49,9 GB, correspondiente al conjunto de todos los ficheros GGUF publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (familia gpt_oss) |
| Parametros totales | 20.914.757.184 (20,91 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M, IQ2_M (con tensores output/embedding en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-20b`, con arquitectura `GptOssForCausalLM` y 20,91 B de parámetros totales. La información disponible no detalla si se trata de un transformer denso o de una arquitectura mixta con mezcla de expertos, ni el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

Lo que sí documenta esta ficha es el proceso de cuantización: las versiones IQ se generaron con llama.cpp usando una matriz de importancia calibrada sobre el corpus `bartowski_v6`, descrito como un conjunto híbrido de chat, tool calling, código y cadena de pensamiento. La composición citada incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización se etiqueta como `kaggle_27b_q8` con referencia `bartowski_v6`, y protege los tensores de salida y de embeddings en Q8_0. La plantilla de chat Harmony de OpenAI se incluye embebida en el GGUF (16.714 caracteres, compatible con `--jinja`), con tokens de parada `<|return|>` y `<|end|>`.

## Capacidades

- Generación de texto conversacional con plantilla Harmony de OpenAI/GPT-OSS.
- Razonamiento y cadena de pensamiento, con parámetro `reasoning_effort` en la plantilla de chat (por defecto "medium").
- Soporte de tool calling / function calling mediante la plantilla Harmony, que renderiza definiciones de herramientas en formato TypeScript.
- Soporte de herramientas integradas declaradas en la plantilla: `browser` y `python`.
- Capacidad de agentes y razonamiento multi-paso, inferida del soporte de herramientas y del canal de razonamiento de la plantilla.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener el historial completo de una sesión y documentación de producto sin truncar.
- Asistente de código en local: con cuantizaciones IQ4_NL o IQ4_XS puede ejecutarse en estaciones de trabajo con GPU de consumo y usarse para autocompletado, revisión y generación de fragmentos de código, aprovechando el corpus de calibración con instrucciones de Python.
- Agentes con acceso a herramientas: la plantilla Harmony permite definir funciones en TypeScript y declarar herramientas integradas `browser` y `python`, lo que habilita flujos de agente que consultan la web o ejecutan código para resolver tareas.
- Análisis de documentos largos: con 128K de contexto se pueden resumir contratos, informes técnicos o expedientes completos en una sola pasada, sin necesidad de chunking agresivo.
- Razonamiento matemático asistido: el modo de razonamiento con `reasoning_effort` configurable y la calibración sobre GSM8K lo hacen adecuado para tutores o asistentes que explican paso a paso la resolución de problemas.
- Despliegue en entornos sin conectividad: al ser GGUF y compatible con llama.cpp, Ollama y LM Studio, puede ejecutarse en equipos aislados o en el borde, sin depender de APIs externas.
- Prototipado rápido de aplicaciones conversacionales: la plantilla de chat embebida y la compatibilidad con `--jinja` simplifican la integración en servidores locales y en Open WebUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` y el uso de `openai/gsm8k` en el corpus de calibración, pero no incluye tablas con métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa basada en el tamaño de los ficheros GGUF publicados (repo de 49,9 GB con varias cuantizaciones), las versiones IQ2_M e IQ3_M deberían situarse en el rango de 8-12 GB y las IQ4_XS/IQ4_NL en torno a 12-14 GB, pero estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño de las cuantizaciones IQ2/IQ3 es plausible su ejecución en GPUs de consumo con 12-16 GB de VRAM, pero el autor no lo documenta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiqueta `vllm` presente en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gpt-oss-20b-i1-GGUF | 20,91 B | 131.072 | apache-2.0 | GGUF (IQ2/IQ3/IQ4) | Cuantización imatrix con tensores Q8_0 |
| openai/gpt-oss-20b | 20,91 B | 131.072 | apache-2.0 | safetensors | Modelo base original |
| ggufvault/gpt-oss-20b-GGUF | 20,91 B | 131.072 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estáticas del mismo autor |
| Otros modelos de ~20 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base de OpenAI, hereda los sesgos del modelo original, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; las cuantizaciones de 2 y 3 bits (IQ2_M, IQ3_M) tienden a incrementar la degradación de calidad respecto a 4 bits, aunque el autor no publica métricas comparativas.
- Limitaciones de contexto o idioma: el contexto máximo es de 131.072 tokens, pero no se especifica el rendimiento efectivo en el límite de la ventana. Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: la cuantización IQ requiere soporte de llama.cpp actualizado; la plantilla Harmony debe aplicarse correctamente para que el tool calling funcione; el repositorio tiene un tamaño de 49,9 GB y contiene múltiples ficheros, por lo que conviene descargar solo la cuantización deseada.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de likes o descargas elevadas (1.729 descargas) sugieren un proyecto reciente y con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante con K-quants estáticas: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
