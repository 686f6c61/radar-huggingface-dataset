# eightman999/j-tok-v5-wisteria-1.5b-ja

## Resumen

J-Tok v5 Wisteria Base 1.5B es un modelo de lenguaje de tipo decoder-only desarrollado por el usuario eightman999, entrenado principalmente con datos en japones y publicado como base model (sin instruction tuning). Corresponde a la etapa final de anillado (Stage 2) de la serie J-Tok v5 y sirve como sustrato para el posterior ajuste de instrucciones (Stage 3 SFT) que dara lugar a la version v5.0. No es un modelo de chat: no sigue instrucciones y no debe emplearse en tareas conversacionales o de respuesta a preguntas.

La arquitectura es de tipo Qwen3Next, con una combinacion de atencion lineal Gated DeltaNet y atencion completa en proporcion 3:1, capas MoE con 8 expertos (top-2) y un experto compartido, ademas de un bloque de bucle propietario que replica y aplica de forma iterativa las capas 12 a 15 (R=2). El modelo cuenta con 1.462.546.208 parametros en bf16 (444 tensores), 24 capas, dimension oculta de 1024, 16 cabezas de atencion y 4 cabezas KV con head_dim de 256.

Su relevancia es fundamentalmente de investigacion: documenta una receta de preentrenamiento en japones con contexto de 4.096 tokens (limite posicional de 8.192), un vocabulario SentencePiece unigram de 61.184 tokens y un volumen de entrenamiento de aproximadamente 5,75B tokens de CPT mas tres tramos de anillado de unos 786,6M tokens cada uno. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3Next: atencion lineal Gated DeltaNet 3 : atencion completa 1 + MoE + bloque de bucle |
| Parametros totales | 1.462.546.208 (aprox. 1,46B) en bf16, 444 tensores |
| Parametros activos | no disponible (MoE con 8 expertos, top-2 y experto compartido; el autor no publica el recuento de parametros activos) |
| Longitud de contexto | 4.096 tokens en entrenamiento; limite de embedding posicional 8.192 |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16 en safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint crudo PyTorch (`s2mc-weights.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Qwen3Next con una mezcla de atencion lineal Gated DeltaNet y atencion completa en proporcion 3:1, lo que reduce el coste cuadratico en la mayoria de capas. Sobre esa base incorpora un MoE de 8 expertos con enrutamiento top-2 y un experto compartido, ademas de un bloque de bucle que duplica las capas 12 a 15 y las aplica de forma iterativa R=2 veces. Esta ultima extension no existe en transformers, por lo que `AutoModelForCausalLM` no carga el modelo correctamente: es obligatorio usar el script `load_v5_base.py` incluido en el repositorio. La configuracion comprende 24 capas, dimension oculta de 1024, 16 cabezas de atencion y 4 cabezas KV con head_dim de 256, y un vocabulario de 61.184 tokens (SentencePiece unigram, 46 tokens especiales).

El entrenamiento consistio en aproximadamente 5,75B tokens de continued pretraining (CPT) mas tres tramos de anillado de unos 786,6M tokens cada uno. La mezcla de datos incluye Wikipedia japonesa, volcados de Stack Exchange, Kanripo, Wikisource, llm-jp-corpus v3 y v4, actas parlamentarias japonesas, FineWeb-2, Japanese-PD de PleIAs, HPLT 2.0, PG19, Aozora Bunko, la coleccion digital de la Biblioteca Nacional de la Dieta, corpus de dialogo y roleplay (RealPersonaChat, JMultiWOZ, JMRD, ASDC, newschat, SWE-chat), datos de razonamiento y QA (japanese-qa-reasoning-100k), codigo (github-code-clean, codigo recolectado localmente, Magicoder, CodeFeedback), novelas web (Syosetu711K, Japanese-Novels-23M), datos de instrucciones (magpie-sft, shisa-v2.1, WebInstructSub, OpenR1-Math, Bespoke-Stratos, glaive-function-calling, hermes-function-calling, alpaca-gpt4-japanese) y audio y subtitulos (ReazonSpeech, OpenSubtitles), entre otros. No se documenta el uso de RLHF ni DPO en esta etapa.

## Capacidades

- Generacion de texto autoregresiva en japones sobre un contexto de hasta 4.096 tokens.
- Modelado de lenguaje base: no esta disenado para seguir instrucciones, responder preguntas ni mantener dialogos.
- Capacidad de continuacion de texto narrativo y de dominio general, derivada de los corpus de novelas, Wikipedia y prensa incluidos en el entrenamiento.
- Exposicion a codigo y a matematicas por la inclusion de corpus como github-code-clean, Magicoder, OpenR1-Math o WebInstructSub, aunque sin ajuste posterior que garantice su utilidad practica.
- Exposicion a formatos de function calling en los datos (glaive-function-calling, hermes-function-calling), sin que ello implique soporte fiable de tool calling en inferencia.
- Capacidades multilingues limitadas al japones; el autor advierte de la aparicion de fragmentos no japoneses en la generacion.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre recetas de preentrenamiento en japones: el modelo sirve como referencia reproducible para estudiar el efecto de la mezcla de atencion lineal y completa, el MoE y el bloque de bucle en un presupuesto de tokens reducido.
- Punto de partida para fine-tuning supervisado (SFT): al ser un base model con licencia Apache 2.0, puede adaptarse con datos propios de instrucciones para construir un modelo de chat o de tarea especifica.
- Experimentacion con arquitecturas hibridas: util para comparar el rendimiento de Gated DeltaNet frente a atencion completa en tareas de modelado de lenguaje japones con contextos de 4.096 tokens.
- Estudio de eficiencia de MoE a pequena escala: con 8 expertos y top-2, permite analizar el equilibrio entre parametros totales y coste de inferencia en un modelo de 1,46B.
- Evaluacion de tokenizadores SentencePiece para japones: el vocabulario de 61.184 tokens y la decision de distribuir solo `tokenizer.model` (sin `tokenizer.json`) son un caso de estudio sobre la fragmentacion de texto japones.
- Generacion de texto narrativo en japones como continuador de estilo: util para experimentos de continuacion de prosa, asumiendo los problemas de repeticion y mezcla de idiomas documentados por el autor.
- Base para estudios de alineacion y seguridad: permite medir como se comporta un modelo sin instruction tuning ante prompts sensibles antes de aplicar SFT o RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta una evaluacion de holdout por dominio basada en loss, no comparable con benchmarks de conocimiento:

| Metrica | Valor |
|---|---|
| agg128 (agregado de 24 dominios, R=2) | 4,8727 (objetivo 4,82; no alcanzado) |
| Objetivos de recuperacion cumplidos | 11 de 18 |
| novel_ryoko | 4,9832 (objetivo 4,95; no alcanzado) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3 GB solo para pesos (1,46B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB con contexto completo de 4.096 tokens.
- Al no publicarse versiones cuantizadas (GGUF, AWQ, GPTQ), no hay cifras oficiales para cuantizacion de 8 o 4 bits; una conversion a 4 bits situaria los pesos en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100). Cabe en GPU de consumo con holgura.
- Opciones de despliegue: no es compatible con vLLM, TGI ni Ollama de forma directa, ya que el bloque de bucle no existe en transformers. El unico camino soportado es el script `load_v5_base.py` con PyTorch, transformers, safetensors y sentencepiece.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| J-Tok v5 Wisteria Base 1.5B | 1,46B | 4.096 (limite 8.192) | Qwen3Next hibrida + MoE + bucle | Apache 2.0 | Base model en japones, sin benchmarks estandar, requiere loader propio |
| Qwen3 1.7B | aprox. 1,7B | no disponible en esta ficha | Transformer denso | Apache 2.0 | Alternativa de tamano similar; no se dispone de datos comparativos en la informacion proporcionada |
| llm-jp-3 1.8B | aprox. 1,8B | no disponible en esta ficha | Transformer denso | Apache 2.0 | Modelo japones de tamano comparable; sin datos de comparacion directa disponibles |

No se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa fiable con estas alternativas.

## Limitaciones y advertencias

- Es un base model sin instruction tuning: no sigue instrucciones, no responde preguntas y no es apto para uso conversacional.
- Generacion con repeticiones (bucles) y mezcla de fragmentos no japoneses, segun reconoce el propio autor.
- Riesgo de alucinacion y de afirmaciones facticamente incorrectas; el autor no garantiza la exactitud de las salidas.
- El corpus de entrenamiento incluye documentos web con contenido para adultos, por lo que el modelo puede generar texto de ese tipo.
- Contexto de entrenamiento limitado a 4.096 tokens; el limite posicional de 8.192 no implica que el modelo haya sido entrenado para esa longitud.
- Idiomas: practicamente solo japones; el uso en castellano u otras lenguas no esta soportado.
- Incompatibilidad con `AutoModelForCausalLM` y con los stacks de inferencia habituales (vLLM, TGI, Ollama) debido al bloque de bucle; requiere el loader incluido.
- El tokenizador se distribuye solo como `tokenizer.model`; no hay `tokenizer.json`, lo que complica la integracion con pipelines que lo exigen.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantias de calidad desaconseja su uso en produccion sin una evaluacion propia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/j-tok-v5-wisteria-1.5b-ja
