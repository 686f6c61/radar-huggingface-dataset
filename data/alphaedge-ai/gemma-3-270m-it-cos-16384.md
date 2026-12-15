# alphaedge-ai/gemma-3-270m-it-cos-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-cos-16384` es una variante reducida del modelo `google/gemma-3-270m-it`, obtenida mediante la tecnica de *trimming* de vocabulario y optimizada para el idioma corso (`co`). El autor, `alphaedge-ai`, parte del modelo instructivo original de Google y recorta su vocabulario de 262.144 a 16.384 tokens, lo que reduce el numero total de parametros de 268.098.176 a 110.811.776 (un 58,67 % menos) y el tamano del repositorio a unos 0,2 GB.

El objetivo es disponer de un modelo conversacional muy ligero, con una huella de memoria mucho menor, capaz de mantener un rendimiento similar al original en corso. La contrapartida es que los tokens eliminados del vocabulario corresponden a otros idiomas, por lo que el modelo no deberia emplearse fuera del idioma para el que fue recortado.

Es relevante ahora porque demuestra una via practica de especializacion y compresion de modelos pequenos: en lugar de reentrenar desde cero, se eliminan del vocabulario los tokens poco frecuentes en el corpus objetivo y se ajustan las matrices de embeddings y de salida. El modelo esta publicado con licencia Gemma y es compatible con `transformers`, `text-generation-inference` y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 (modelo recortado); 268.098.176 en el original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | Corso (`co`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con alrededor de 270 millones de parametros en su version original. Sobre esa base, el autor aplica la tecnica de *trimming* descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens (una reduccion del 93,75 %), seleccionando los tokens mas relevantes para el corso y eliminando el resto. Como consecuencia, las matrices de embeddings de entrada y de proyeccion de salida se recortan en las filas correspondientes, lo que explica la bajada de parametros totales.

La seleccion de tokens se realizo a partir de 108.548 textos del conjunto `lbourdois/fineweb-2-trimming`, un dataset especifico para experimentos de trimming. No se indica en la informacion disponible si hubo un reentrenamiento posterior, ajuste fino adicional o calibracion tras el recorte, ni se detallan datos sobre RLHF, DPO o composicion completa del corpus de entrenamiento original. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio proceso de trimming.

## Capacidades

- Generacion de texto conversacional en corso, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredadas de la version instructiva original (`-it`), aunque limitadas por el recorte de vocabulario.
- Generacion de codigo y matematicas: capacidad residual del modelo base, no garantizada tras el trimming y no evaluada para corso.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: restringidas al corso; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de texto en corso en aplicaciones web o moviles: el modelo ocupa unos 0,2 GB en disco y puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para asistentes ligeros que respondan en corso sin depender de la nube.
- Prototipado de chatbots conversacionales en corso: al conservar la plantilla de chat de Gemma 3, se puede integrar directamente con `transformers` y con endpoints compatibles con `text-generation-inference` para pruebas de concepto.
- Traduccion o reescritura asistida dentro del ecosistema linguistico corso: util como base para tareas de parafraseo o generacion de variantes textuales en un corpus limitado.
- Educacion y preservacion linguistica: generacion de ejercicios, definiciones o textos de apoyo en corso con un modelo de bajo coste computacional que puede desplegarse en entornos con recursos limitados.
- Filtrado y clasificacion de texto en corso: al ser un modelo pequeno, puede emplearse para tareas auxiliares de etiquetado o generacion de resumenes breves en pipelines de datos.
- Investigacion sobre compresion de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en modelos pequenos y comparar el equilibrio entre tamano, cobertura linguistica y calidad.
- Despliegue en dispositivos perifericos o entornos embebidos: su reducido numero de parametros permite inferencia local en CPU, util para aplicaciones sin conexion en comunidades corsoparlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de tamano y vocabulario (reduccion del 93,75 % en vocabulario y del 58,67 % en parametros) y afirma que el modelo deberia comportarse de forma similar al original en corso, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110,8 millones de parametros, en precision completa (fp32) ocuparia aproximadamente 0,44 GB de pesos; en fp16/bf16 unos 0,22 GB; en cuantizacion de 8 bits alrededor de 0,11 GB y en 4 bits unos 0,06 GB. A esto hay que sumar la memoria del contexto y del tokenizador, por lo que en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente. En entornos de servidor, A100 o H100 no son necesarias.
- Cabe en consumer GPU: si, en cualquier GPU consumer actual y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` y endpoints compatibles; no se documentan integraciones con llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-cos-16384` | 110,8 M | No disponible | Corso | Gemma Terms of Use | Hugging Face (38 descargas) |
| `google/gemma-3-270m-it` | 268,1 M | No disponible | Multilingue (original) | Gemma Terms of Use | Hugging Face |
| Otros modelos recortados de la familia Gemma 3 | No disponible | No disponible | Segun idioma objetivo | Gemma Terms of Use | Hugging Face (serie de trimming de lbourdois) |

La comparativa directa mas relevante es con el modelo original `google/gemma-3-270m-it`: el recortado tiene un 58,67 % menos de parametros y un vocabulario de 16.384 tokens frente a 262.144, pero pierde cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar calidad de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de este tamano; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el modelo esta pensado exclusivamente para corso; el autor advierte de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens de sus vocabularios. La longitud de contexto no esta documentada.
- Restricciones de licencia: se rige por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribucion antes de integrarlo en produccion. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el numero de descargas es muy bajo (38) y no hay likes ni evaluaciones publicas; conviene validar la calidad en el caso de uso concreto antes de desplegarlo. No se documentan procesos de ajuste posteriores al trimming, por lo que la calidad tras el recorte no esta garantizada mas alla de la afirmacion del autor.
- El recorte de vocabulario implica que cualquier texto fuera del corso puede tokenizarse de forma ineficiente o incorrecta, afectando a la calidad de la generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-cos-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
