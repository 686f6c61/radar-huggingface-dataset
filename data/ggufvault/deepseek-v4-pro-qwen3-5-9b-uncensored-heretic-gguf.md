# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, una variante afinada por la comunidad sobre `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`. El paquete está pensado para ejecución local directa en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. Lo publica ggufvault, un perfil especializado en conversiones GGUF.

El modelo subyacente tiene 9,41B parámetros según la model card (9.197.093.888 parámetros reportados en los metadatos del Hub) y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML compatible con modo de razonamiento. La ficha declara soporte para inglés, chino, coreano, japonés, español y ruso, licencia Apache 2.0 y un pipeline de generación de texto conversacional, lo que lo hace apto para despliegue en estaciones de trabajo con 8-16 GB de VRAM según el nivel de cuantización elegido.

Su relevancia actual radica en que condensa en un único paquete GGUF un modelo afinado con SFT y RL (etiqueta `gspo`) y con capacidad de tool calling, algo poco habitual en modelos de menos de 10B parámetros distribuidos como cuantizaciones estáticas listas para producción local. La fecha de publicación (diciembre de 2026) y el tamaño del repositorio (31,7 GB en total) indican que incluye varios niveles de cuantización simultáneamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen 3.5) |
| Parametros totales | 9,41B (model card) / 9.197.093.888 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas, K-Quants); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio base en formato transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration` con plantilla ChatML de Qwen, cuya versión verbatim con soporte de jinja2 (8.735 caracteres) se incorpora en la clave `tokenizer.chat_template` de los GGUF. La plantilla incluye marcadores para contenido multimodal (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y vídeo, así como etiquetas think para el modo razonamiento y un bloque `<tools>` para function calling. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`.

Las etiquetas de la model card indican que el modelo base se obtuvo mediante destilación (distillation) desde DeepSeek y afinado con SFT seguido de RL usando GSPO (Group Sequence Policy Optimization). No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo DPO. La cuantización se realizó con calibración sobre un corpus híbrido denominado `bartowski_v6` (chat multi-turno + tool calling + CoT matemático + código), combinando `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibración).

## Capacidades

- Generación de texto conversacional multi-turno en formato ChatML con soporte de rol de sistema.
- Modo de razonamiento (thinking mode) mediante etiquetas think, heredado del linaje Qwen 3.5.
- Tool calling / function calling según la plantilla `<tools>` y `<tool_call>` incluida en el chat template.
- Capacidad de chain-of-thought matemático, evidenciada por el uso de GSM8K en la calibración.
- Generación de código, evidenciada por el uso de `python_code_instructions_18k_alpaca` en la calibración.
- Multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Soporte multimodal potencial a nivel de plantilla (imágenes y vídeo), sin confirmación de que los pesos sean multimodal.
- Compatible con despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en estación de trabajo: gracias a la plantilla ChatML y a las cuantizaciones Q4_K_M (aptas para portátiles con 8-12 GB de VRAM), se puede ejecutar como servicio en Ollama para conversaciones multi-turno sin enviar datos a terceros.
- Automatización de código en entornos sin conexión: la calibración incluye instrucciones Python y el modelo admite tool calling, por lo que puede integrarse en asistentes de edición de código locales (LM Studio o llama.cpp con servidor HTTP) para generar parches y sugerencias offline.
- Razonamiento matemático con modo pensamiento: el soporte de etiquetas think y la inclusión de GSM8K en la calibración permiten usar el modelo para resolver problemas paso a paso, inspeccionando la traza intermedia antes de la respuesta final.
- Agentes con herramientas en local: la plantilla soporta `<tools>` y `<tool_call>`, de modo que el modelo puede invocar funciones registradas en un harness tipo Open WebUI o una aplicación propia con llama.cpp.
- Atención multilingüe para usuarios europeos y asiáticos: con cobertura declarada de español, ruso, japonés, coreano y chino, es adecuado para clasificación de tickets o resúmenes en esos idiomas sin necesidad de traducir previamente.
- Prototipado de aplicaciones sobre DeepSeek/Qwen sin depender de infraestructura cloud: al ser Apache 2.0 y estar incluido entre los modelos GGUF descargables, sirve como base para desarrolladores que quieran experimentar con un 9B afinado antes de escalar a modelos mayores.
- Evaluación de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M en un mismo repositorio, es útil para medir el impacto de la cuantización en precisión y velocidad dentro de un mismo modelo base.
- Investigación sobre modelos "uncensored" y su seguridad: el repositorio permite comparar el comportamiento del modelo con y sin los ajustes de alineamiento adicionales del autor/base, dentro de un marco controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo describe el corpus de calibración (bartowski_v6, GSM8K, OpenHermes-2.5, python_code_instructions_18k_alpaca) y parámetros de cuantización (`--chunks 40`, `--chunk 512`), sin reportar métricas de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parámetros):
  - Q8_0: ~10 GB de pesos + overhead (~11-12 GB de VRAM).
  - Q6_K: ~7,5 GB de pesos (~8,5-9 GB de VRAM).
  - Q5_K_M: ~6,5 GB de pesos (~7,5-8 GB de VRAM).
  - Q4_K_M: ~5,5 GB de pesos (~6,5-7 GB de VRAM).
- GPU recomendadas: RTX 4080 o 4090 (16-24 GB) soportan Q8_0 sin problemas; RTX 4070/3070 (8-12 GB) van bien con Q4_K_M o Q5_K_M; A100/H100 no son necesarias salvo para servir muchas peticiones en paralelo.
- Compatibilidad con GPU de consumo: sí, especialmente en Q4_K_M (cabe en GPUs de 8 GB con margen) y Q5_K_M (10-12 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con OpenAI (`endpoints_compatible`).
- Latencia y throughput: no disponible en la información proporcionada. Se espera que dependa fuertemente del nivel de cuantización y del backend; con Q4_K_M y una RTX 4090 se sitúa habitualmente por encima de decenas de tokens por segundo para modelos de ~9B, pero no se aportan cifras verificadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (GGUF de ggufvault, este) | 9,41B | no disponible | no disponible | apache-2.0 | GGUF, repo transformers base |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (base sin cuantizar) | ~9,4B | no disponible | no disponible | apache-2.0 | transformers |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (linaje upstream) | ~9B | no disponible | no disponible | no disponible | transformers |
| Qwen 3.5 9B oficial (referencia de familia, no el fine-tune) | ~9B | no disponible | no disponible | apache-2.0 | transformers, GGUF comunitarios |

Nota: no se dispone de benchmarks comparativos oficiales en la información proporcionada; la comparativa se limita a linaje, licencia y formatos de distribución.

## Limitaciones y advertencias

- El sufijo "UNCENSORED" indica que el alineamiento de seguridad ha sido reducido o eliminado por el autor del fine-tune, lo que implica mayor probabilidad de responder a solicitudes sensibles sin rechazo. El despliegue en producción debe ir acompañado de moderación externa.
- Riesgo de alucinación típico de modelos de ~9B, especialmente en razonamiento de varios pasos y tool calling compuesto.
- No se han publicado evaluaciones de calidad ni de seguridad; no hay garantía formal de precisión tras el ajuste del autor.
- La longitud de contexto no está declarada; no debe asumirse un contexto amplio para chatbots multi-turno prolongados.
- Los idiomas soportados son los declarados (en, zh, ko, ja, es, ru); el rendimiento en otros idiomas puede degradarse sustancialmente.
- Aunque la plantilla contiene marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), la información disponible no confirma que los pesos GGUF soporten entrada multimodal real; trátese como capacidad potencial hasta verificar.
- La licencia Apache 2.0 cubre el paquete GGUF y presumiblemente el modelo base, pero el origen de datos de entrenamiento del fine-tune no es público, por lo que los compromisos de uso comercial dependen en última instancia del autor upstream.
- El repositorio tiene un tamaño total de 31,7 GB, lo que exige espacio en disco suficiente para descargar varias cuantizaciones.
- La fecha de creación (2026-12-14) y la actualización (2026-12-24) indican que el modelo es reciente; la comunidad todavía no ha publicado comparativas de rendimiento ni guías de integración independientes.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base no cuantizado: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio alternativo de iQuants (IMATRIX): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Datasets de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
