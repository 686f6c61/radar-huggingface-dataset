# alphaedge-ai/gemma-3-270m-it-tam-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-tam-16384` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para tamil mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El recorte reduce el numero total de parametros un 58,67%, pasando de 268.098.176 a 110.811.776 parametros, y el tamano del repositorio se situa en 0,2 GB. El modelo lo publica el usuario `alphaedge-ai` y se apoya en la metodologia de trimming documentada por Loick Bourdois en el blog de Hugging Face.

La relevancia de este modelo radica en que demuestra una tecnica de compresion agresiva aplicada a un modelo pequeno de la familia Gemma 3: al eliminar los tokens del vocabulario poco frecuentes en tamil, se reduce drasticamente la huella de memoria y el numero de parametros de la capa de embeddings, manteniendo un comportamiento esperado similar al original en ese idioma. El precio a pagar es una perdida casi total de competencia multilingue fuera del tamil.

El modelo se distribuye en formato safetensors bajo la licencia Gemma Terms of Use, con 60 descargas y 0 likes en el momento de la consulta, y esta pensado para generacion de texto conversacional en tamil con `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, `gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; soporta carga con `torch_dtype="auto"`) |
| Idiomas soportados | tamil (`ta`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Metrica | Original (`gemma-3-270m-it`) | Recortado (`tam-16384`) | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 262.144 tokens | 16.384 tokens | 93,75% |
| Parametros | 268.098.176 | 110.811.776 | 58,67% |
| Tamano del repo | no disponible | 0,2 GB | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con atencion por bloques y las innovaciones introducidas por la familia Gemma 3 (informe tecnico arXiv:2503.19786). No se ha realizado un reentrenamiento completo: la modificacion consiste en reducir el vocabulario del tokenizador a los 16.384 tokens mas relevantes para tamil y recortar en consecuencia las matrices de embeddings de entrada y salida, lo que explica la reduccion de parametros del 58,67%.

El proceso de seleccion de tokens (mining) se realizo sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, siguiendo el metodo de trimming descrito en el blog de Hugging Face. El modelo base `google/gemma-3-270m-it` ya incorpora ajuste de instrucciones (instruction tuning); este derivado conserva ese ajuste sobre el vocabulario reducido. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en esta variante.

## Capacidades

- Generacion de texto conversacional en tamil, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento basico y respuesta a instrucciones heredados del ajuste de instrucciones del modelo base.
- Generacion de codigo y matematicas: capacidad limitada por el tamano de 110,8 M de parametros y por la reduccion del vocabulario, no verificada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas practicamente al tamil, ya que los tokens de otros idiomas fueron eliminados del vocabulario.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo es exclusivamente de texto (`gemma3_text`).

## Casos de uso

- Generacion de texto conversacional en tamil en entornos con recursos muy limitados: el modelo ocupa 0,2 GB en safetensors y 110,8 M de parametros, por lo que puede ejecutarse en CPU o en GPU de gama baja para chatbots ligeros en tamil.
- Prototipado rapido de asistentes en tamil: gracias a la plantilla de chat y a la integracion con `transformers`, se puede desplegar un asistente conversacional basico en tamil con pocas lineas de codigo y sin infraestructura GPU dedicada.
- Clasificacion y etiquetado de texto en tamil: el modelo puede utilizarse como base para tareas de generacion condicionada (resumenes cortos, reescritura, respuestas a preguntas simples) en corpus en tamil.
- Inferencia en el borde (edge) y dispositivos embebidos: la reduccion del 58,67% en parametros y del 93,75% en vocabulario lo hace adecuado para entornos con memoria restringida donde el modelo original de 268 M no cabria.
- Servicio de text-generation-inference: el modelo declara compatibilidad con TGI y endpoints, por lo que puede desplegarse detras de una API compatible con el estandar de Hugging Face para servir peticiones en tamil.
- Experimentacion academica sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en un modelo de 270 M de parametros, con el dataset de mining publicamente disponible.
- Generacion de datos sinteticos en tamil a pequena escala: util para aumentar corpus en tamil en pipelines de bajo coste, siempre que se revise la calidad de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" en tamil, sin cifras concretas de MMLU, HumanEval, GSM8K ni evaluaciones especificas en tamil.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 110,8 M de parametros, en fp32 ocupa aproximadamente 0,44 GB de pesos; en fp16/bf16 unos 0,22 GB; en cuantizacion de 8 bits unos 0,11 GB y en 4 bits unos 0,06 GB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (TGI, declarado en los tags), y en principio cualquier runtime compatible con safetensors; no se mencionan GGUF, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-tam-16384` | 110.811.776 | 16.384 | no disponible | tamil | Gemma Terms of Use | Hugging Face (60 descargas) |
| `google/gemma-3-270m-it` (base) | 268.098.176 | 262.144 | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros derivados trimmed de Gemma 3 270M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra la ganancia en tamano (58,67% menos parametros y 93,75% menos vocabulario) a cambio de perder cobertura multilingue. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera del tamil: la model card advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron los tokens poco frecuentes en tamil.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de Gemma 3 hereda los sesgos del modelo base.
- Riesgo de alucinacion: con solo 110,8 M de parametros, la probabilidad de generar contenido incorrecto o inventado es alta, especialmente en tareas de razonamiento o conocimiento factual.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada; conviene verificarla en la configuracion del modelo antes de usarlo en produccion.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use de Google; es necesario revisar las condiciones de uso comercial y de redistribucion de dichos terminos.
- No afiliacion con Google: el modelo no esta afiliado ni respaldado por Google, segun la propia model card.
- Caveat de produccion: el proceso de trimming puede introducir artefactos en la tokenizacion (tokens fusionados o eliminados) que afecten a la calidad de las salidas; se recomienda evaluar en tamil antes de desplegar.
- Popularidad muy baja: 60 descargas y 0 likes; no hay evidencia comunitaria de calidad ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tam-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mining: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
