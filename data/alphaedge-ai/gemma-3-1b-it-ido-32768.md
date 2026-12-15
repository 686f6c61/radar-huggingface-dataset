# alphaedge-ai/gemma-3-1b-it-ido-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-ido-32768` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-1b-it`, publicada por el usuario `alphaedge-ai` y optimizada para el idioma ido (ISO 639-1: `io`). El proceso de trimming reduce el vocabulario original de 262.144 tokens a 32.768, lo que disminuye el numero total de parametros de 999.885.952 a 735.644.800 (un 26,43% menos) y reduce el tamano del repositorio a 1,5 GB.

El modelo conserva la arquitectura `gemma3_text` de la familia Gemma 3 de Google, pero reemplaza el tokenizador y la matriz de embeddings por una version adaptada al ido, idioma construido con base en esperanto y hablado por una comunidad pequena. El resultado es un modelo conversacional ligero, con licencia Gemma, pensado para despliegues con huella de memoria reducida en un idioma de bajos recursos.

Su relevancia radica en demostrar una tecnica de compresion de vocabulario aplicable a modelos pequenos (1B) para idiomas minoritarios: mantiene el comportamiento del modelo base en el idioma objetivo con una fraccion del coste de almacenamiento y de inferencia en la capa de embeddings. No obstante, el modelo pierde cobertura en otros idiomas al eliminar tokens poco frecuentes en ido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (`gemma3_text`), transformer decoder-only |
| Parametros totales | 735.644.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior posible via herramientas estandar) |
| Idiomas soportados | ido (`io`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 262.144; reduccion del 87,50%) |
| Modelo base | google/gemma-3-1b-it |
| Relacion con el base | quantized / trimmed |
| Dataset de mineria | lbourdois/fineweb-2-trimming (62.111 textos) |
| Libreria | transformers |
| Tamano del repositorio | 1,5 GB |
| Descargas / likes | 64 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`: un transformer decoder-only de la familia Gemma 3, con atencion por ventanas deslizantes y atencion global alternada segun el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha reentrenado el modelo desde cero; se ha aplicado la tecnica de **trimming** descrita en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026).

El trimming consiste en reducir el vocabulario del tokenizador a los 32.768 tokens mas relevantes para el idioma objetivo (ido) y recortar en consecuencia las matrices de embeddings de entrada y de salida. Para seleccionar los tokens se minaron 62.111 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado elimina el 87,50% de las entradas del vocabulario y reduce el numero de parametros en un 26,43%, manteniendo el resto de capas del transformer intactas.

No se dispone de informacion sobre el numero de tokens de entrenamiento original de Gemma 3 1B, la composicion exacta del dataset de preentrenamiento ni si se aplico RLHF o DPO; estos datos corresponden al modelo base y no se detallan en la model card del derivado.

## Capacidades

- Generacion de texto conversacional en ido, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del ajuste instructivo (`-it`) del modelo base.
- Generacion de codigo y matematicas: capacidad heredada del base, aunque degradada fuera del ido por la perdida de tokens.
- Soporte de tool calling y function calling: no documentado en la model card; debe verificarse empiricamente.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ido; el autor advierte explicitamente que el rendimiento en otros idiomas puede degradarse.
- Capacidad especial: no se documenta modo thinking, vision ni audio en esta variante (la familia Gemma 3 incluye variantes con vision, pero esta es text-only).

## Casos de uso

- **Generacion de texto en ido**: el modelo puede producir respuestas conversacionales en ido con una huella de memoria reducida, adecuado para proyectos de preservacion o divulgacion de esta lengua construida.
- **Chatbots ligeros para comunidades ido**: con 735M de parametros y 32.768 tokens de vocabulario, es viable desplegar un asistente conversacional en un servidor modesto o incluso en hardware de consumo.
- **Traduccion asistida ido-otro idioma**: como modelo instructivo puede servir de base para tareas de traduccion, aunque el autor advierte de la perdida de cobertura fuera del ido.
- **Generacion aumentada por recuperacion (RAG) en ido**: su tamano permite integrarlo en pipelines de RAG con embeddings externos para responder preguntas sobre documentacion en ido.
- **Prototipado rapido de aplicaciones NLP en ido**: el repo de 1,5 GB y la compatibilidad con `transformers` y TGI facilitan experimentacion en entornos con recursos limitados.
- **Fine-tuning ligero sobre dominio ido**: al ser un modelo pequeno con vocabulario ya adaptado, es una base razonable para LoRA o fine-tuning completo en corpus especificos en ido.
- **Evaluacion de tecnicas de trimming**: util como referencia para investigadores que estudian compresion de vocabulario en modelos de 1B para idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta metricas de compresion (reduccion de vocabulario del 87,50% y de parametros del 26,43%) y no incluye evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en precision completa (fp32) los 735M de parametros ocupan aproximadamente 2,9 GB; en bf16/fp16 unos 1,5 GB; en cuantizacion de 8 bits alrededor de 0,8 GB; en 4 bits alrededor de 0,4-0,5 GB.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM en bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes con amplio margen.
- **Consumer GPU**: si, cabe holgadamente en GPUs de consumo como RTX 3060/4060 en bf16 y en GPUs integradas o CPUs con cuantizacion a 4 bits.
- **Opciones de despliegue**: `transformers` (soporte nativo), Text Generation Inference (TGI, etiqueta `text-generation-inference` presente), endpoints compatibles, y previsiblemente llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ido-32768 | 735.644.800 | 32.768 | no disponible | Gemma Terms of Use | ido |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | Gemma Terms of Use | multilingue |
| Otros derivados trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | Gemma Terms of Use | segun idioma |

El modelo se compara principalmente con su base `google/gemma-3-1b-it`: comparte arquitectura y licencia, pero reduce parametros en un 26,43% y vocabulario en un 87,50% a cambio de especializarse en ido. No se dispone de datos de rendimiento comparativo ni de otros modelos trimmed concretos en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: hereda los sesgos del modelo base Gemma 3 1B; no se documenta evaluacion de sesgos especifica para esta variante.
- **Riesgo de alucinacion**: como todo modelo generativo de 1B, puede alucinar; el trimming no reduce este riesgo y puede agravarlo en dominios fuera del ido.
- **Limitaciones de idioma**: el autor advierte que el modelo puede no funcionar bien en otros idiomas, ya que se eliminaron tokens poco frecuentes en ido del vocabulario.
- **Restricciones de licencia**: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Debe revisarse la licencia antes de uso comercial.
- **Caveats para produccion**: no se han publicado benchmarks de calidad; el modelo tiene solo 64 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente. La longitud de contexto no esta documentada en la model card.
- **Compatibilidad**: al modificar el tokenizador, no es intercambiable con el tokenizador de `google/gemma-3-1b-it`; cualquier pipeline debe usar el tokenizador del repo derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ido-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
