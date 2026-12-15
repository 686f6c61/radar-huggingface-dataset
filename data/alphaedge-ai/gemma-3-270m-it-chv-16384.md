# alphaedge-ai/gemma-3-270m-it-chv-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-chv-16384` es una version recortada (*trimmed*) del modelo `google/gemma-3-270m-it` de Google, especializada en el idioma chuvasio (codigo ISO `cv`). El autor, alphaedge-ai, ha aplicado la tecnica de *vocabulary trimming* descrita por Hugging Face para reducir el vocabulario del modelo de 262.144 a 16.384 tokens, lo que elimina el 93,75 % de las entradas del vocabulario y reduce el numero total de parametros un 58,67 %, pasando de 268.098.176 a 110.811.776 parametros.

El objetivo es obtener un modelo conversacional mucho mas ligero en memoria y disco (el repositorio ocupa 0,2 GB) manteniendo un comportamiento similar al original para el idioma objetivo. Es relevante para despliegues en entornos con recursos muy limitados (edge, CPU, movil) y para investigacion sobre adaptacion de vocabularios a idiomas de bajos recursos como el chuvasio.

Al tratarse de un recorte de vocabulario y no de un reentrenamiento completo, el modelo hereda la arquitectura y el conocimiento del Gemma 3 270M original, pero pierde capacidad para idiomas distintos del chuvasio cuyos tokens hayan sido eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivada de Gemma 3 270M |
| Parametros totales | 110.811.776 (frente a 268.098.176 del original) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, `torch_dtype="auto"`) |
| Idiomas soportados | Chuvasio (`cv`); el resto de idiomas puede degradarse al haberse eliminado tokens del vocabulario |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia `gemma3_text`, derivado directamente de `google/gemma-3-270m-it` (relacion `quantized` en los metadatos del Hub). No se ha reentrenado desde cero: la intervencion consiste en un *trimming* del vocabulario, es decir, en la seleccion de un subconjunto de 16.384 tokens relevantes para el chuvasio y el recorte de las matrices de embedding y de la capa de salida (LM head) a ese nuevo tamano. Esto explica la reduccion del 58,67 % en parametros y del 93,75 % en vocabulario.

El proceso de minado de tokens se realizo sobre 77.005 textos del dataset `lbourdois/fineweb-2-trimming`, un conjunto orientado a la seleccion de vocabulario por idioma. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original de Gemma 3 270M ni sobre si hubo etapas de RLHF o DPO, mas alla de que el modelo base es la variante `-it` (instruction-tuned) de Google. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en chuvasio, heredada del ajuste de instrucciones del modelo base.
- Razonamiento basico y respuesta a instrucciones de un solo turno, limitado por el tamano de 270M (110,8M tras el recorte).
- Generacion de codigo y matematicas: capacidad muy limitada por el tamano del modelo base; no es su caso de uso principal.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamano del modelo lo hace poco adecuado.
- Capacidades multilingues: restringidas practicamente al chuvasio tras el recorte de vocabulario.
- Capacidad especial: no se documentan modos de razonamiento extendido, vision ni audio en esta variante (solo `text-generation`).

## Casos de uso

- Generacion de texto en chuvasio en entornos de bajos recursos: el modelo ocupa 0,2 GB en disco y 110,8M parametros, por lo que puede ejecutarse en CPU o en dispositivos edge para tareas de generacion de texto y asistencia conversacional en chuvasio.
- Prototipado rapido de asistentes conversacionales en chuvasio: con `apply_chat_template` y el formato de mensajes `user`/`assistant`, se puede desplegar un chatbot basico en un portatil sin GPU.
- Investigacion sobre trimming de vocabularios: sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario de 262.144 a 16.384 tokens en un modelo de 270M, comparando calidad antes y despues.
- Fine-tuning ligero en chuvasio: al tener solo 110,8M parametros, es viable ajustarlo con LoRA o QLoRA en una unica GPU consumer para tareas especificas (clasificacion, resumen, generacion de respuestas).
- Generacion de contenido educativo o divulgativo en chuvasio: util para producir textos cortos, traducciones aproximadas o borradores en un idioma de bajos recursos donde los modelos grandes no suelen estar optimizados.
- Despliegue en pipelines de CI/CD o servicios serverless: el reducido tamano permite incluirlo en contenedores pequenos o funciones serverless con latencia baja, siempre que el dominio de idioma sea el chuvasio.
- Evaluacion comparativa de tecnicas de compresion: como referencia para medir la perdida de calidad de un modelo instruction-tuned tras el recorte de vocabulario frente al original de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas para chuvasio; solo indica que el modelo recortado "deberia comportarse de forma similar al original" para el idioma objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tener 110,8M parametros, en FP16/BF16 ocupa aproximadamente 0,22 GB de pesos; en FP32 unos 0,44 GB. Con cuantizacion a 8 bits o 4 bits el consumo baja a decenas de MB, aunque no se documentan formatos GGUF en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU y en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` presente en los metadatos) y endpoints compatibles (`endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-chv-16384` | 110.811.776 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face (45 descargas) |
| `google/gemma-3-270m-it` | 268.098.176 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face (modelo base) |
| Otros modelos trimmed de Gemma 3 270M | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |
| Modelos multilingues de ~100M-300M (p. ej. Qwen2.5-0.5B) | ~500M | No disponible | No disponible | Apache 2.0 (Qwen2.5) | Hugging Face |

La comparativa mas directa es con el modelo base `google/gemma-3-270m-it`: el recortado es un 58,67 % mas pequeno en parametros y un 93,75 % mas pequeno en vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo publicados para confirmar la equivalencia de calidad en chuvasio.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 270M; no se documentan evaluaciones de sesgo especificas para chuvasio.
- Riesgo de alucinacion: alto, como en cualquier modelo de 270M y especialmente tras el recorte de vocabulario, que puede degradar la coherencia en contextos fuera del dominio chuvasio.
- Limitaciones de contexto o idioma: el recorte de vocabulario elimina tokens no frecuentes en chuvasio, por lo que el rendimiento en otros idiomas (incluido el castellano) puede degradarse significativamente. La longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribucion de Google. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene solo 45 descargas y 0 likes en el Hub, lo que sugiere escasa validacion comunitaria; no se han publicado benchmarks ni evaluaciones de calidad. No se documentan formatos GGUF ni soporte de llama.cpp/Ollama, por lo que el despliegue en entornos sin `transformers` requeriria conversion manual. Al ser un modelo derivado de un modelo base instruction-tuned, el formato de prompt debe respetar la plantilla de chat de Gemma (`apply_chat_template`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-chv-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
