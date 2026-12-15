# alphaedge-ai/gemma-3-270m-it-kor-16384

## Resumen

`gemma-3-270m-it-kor-16384` es una version reducida del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai`, obtenida mediante la tecnica de *trimming* de vocabulario aplicada al idioma coreano. El proceso elimina del tokenizador todos los tokens poco frecuentes en coreano y reduce el vocabulario de 262.144 a 16.384 tokens, lo que recorta el numero de parametros totales de 268.098.176 a 110.811.776 (un 58,67% menos) y el tamano del repositorio a unos 0,2 GB.

El modelo es de tipo `gemma3_text`, esta orientado a generacion de texto conversacional y se distribuye en formato `safetensors` con pesos compatibles con la libreria `transformers`. Su interes practico radica en que permite ejecutar un modelo conversacional de la familia Gemma 3 en entornos con muy poca memoria, a costa de perder cobertura linguistica fuera del coreano.

La ficha se basa unicamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, segun la libreria y el tag del Hub) |
| Parametros totales | 110.811.776 (frente a 268.098.176 del modelo original) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se indica que el modelo base aparece con relacion `quantized` en los metadatos del Hub) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` |
| Tamano del repositorio | 0,2 GB |
| Vocabulario | 16.384 tokens (reduccion del 93,75% respecto a 262.144) |
| Modelo base | `google/gemma-3-270m-it` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3. La modificacion introducida por `alphaedge-ai` no afecta a las capas del transformer, sino exclusivamente al vocabulario del tokenizador y a las matrices de embedding y de proyeccion de salida asociadas: el vocabulario se reduce de 262.144 a 16.384 tokens, lo que explica la caida de 268.098.176 a 110.811.776 parametros.

El proceso de seleccion de tokens se realizo con la tecnica de *trimming* descrita en el blog de Hugging Face, usando como corpus de mineria 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino, RLHF o DPO tras el recorte; el modelo se presenta como una version optimizada del modelo base ya instruido (`-it`), por lo que se asume que conserva el comportamiento conversacional del original, aunque este extremo no se detalla.

## Capacidades

- Generacion de texto conversacional en coreano, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo base `gemma-3-270m-it`.
- Generacion de codigo y matematicas basicas: capacidad no verificada en la informacion disponible para esta version recortada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al coreano; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en coreano.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en coreano en dispositivos con memoria muy limitada: el modelo ocupa unos 0,2 GB en `safetensors`, por lo que puede cargarse en movil, Raspberry Pi o navegador (via WebGPU/ONNX) para tareas de chat sencillas en coreano.
- Clasificacion y etiquetado de texto coreano en pipelines de datos: al ser un modelo de 110 M de parametros, puede ejecutarse en CPU para preprocesar grandes volumenes de reseñas, tickets o comentarios en coreano.
- Generacion de respuestas cortas en formularios y chatbots de soporte: su tamano permite latencias bajas en entornos sin GPU y su plantilla de chat facilita la integracion en flujos conversacionales de un solo turno o pocos turnos.
- Prototipado rapido de aplicaciones NLP en coreano: sirve como modelo de referencia para validar pipelines de `transformers` o `text-generation-inference` antes de pasar a modelos mayores.
- Filtrado y resumen de documentos coreanos en entornos *edge*: puede desplegarse en un servicio local sin GPU para resumir o reescribir textos breves.
- Educacion e investigacion sobre *trimming* de vocabulario: el modelo es un caso practico para estudiar el impacto del recorte de vocabulario en el rendimiento y en el tamano de un LLM, comparandolo con el modelo base original.
- Generacion de datos sinteticos en coreano a pequena escala: util para aumentar datasets de entrenamiento o para tareas de *data augmentation* en proyectos con presupuesto computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en `float32` y unos 0,12-0,15 GB en `float16`/`bfloat16`, dado que el modelo tiene 110.811.776 parametros. Con cuantizacion de 8 o 4 bits (no documentada por el autor) el consumo seria inferior a 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en GPU integradas y en CPU.
- Cabe en cualquier GPU consumer actual y en dispositivos *edge* (Raspberry Pi 4/5, moviles de gama media).
- Opciones de despliegue: `transformers` (soporte oficial segun la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente `llama.cpp` u `Ollama` si se convierte a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-kor-16384` | 110,8 M | 16.384 | Coreano | Gemma Terms of Use | no disponible |
| `google/gemma-3-270m-it` | 268,1 M | 262.144 | Multilingue | Gemma Terms of Use | no disponible |
| Otros modelos recortados de la serie `-16384` de `lbourdois` | no disponible | 16.384 | Segun idioma | Segun modelo base | no disponible |

La comparativa mas directa es con su propio modelo base: el recorte reduce el tamano un 58,67% y el vocabulario un 93,75%, a cambio de perder cobertura multilingue. Frente a otros modelos de ~100 M de parametros (por ejemplo, variantes de Qwen o SmolLM), no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del coreano puede degradarse notablemente, ya que se eliminaron los tokens poco frecuentes en coreano del vocabulario.
- Riesgo de alucinacion: como cualquier modelo de 110 M de parametros, la fidelidad factual es limitada; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponible en la informacion proporcionada; se heredan los del modelo base `google/gemma-3-270m-it`.
- La licencia Gemma Terms of Use impone restricciones y obligaciones especificas para uso comercial; es necesario revisarlas antes de desplegar el modelo en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica el autor.
- No se documenta la longitud de contexto soportada tras el recorte, por lo que conviene validar el comportamiento en prompts largos antes de usarlo en produccion.
- No se han publicado benchmarks que verifiquen que el rendimiento en coreano se mantiene respecto al modelo original, pese a que el autor afirma que "deberia comportarse de forma similar".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kor-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
