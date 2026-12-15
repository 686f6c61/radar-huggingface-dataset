# alphaedge-ai/gemma-3-270m-it-ukr-16384

## Resumen

`gemma-3-270m-it-ukr-16384` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai`. La poda se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 262.144 tokens a 16.384, lo que reduce el numero total de parametros de 268.098.176 a 110.811.776 (un 58,67% menos) y el tamano del repositorio a unos 0,2 GB. El modelo esta optimizado para ucraniano (`uk`), que es el unico idioma declarado en los metadatos.

La tecnica de trimming consiste en identificar los tokens del vocabulario original mas relevantes para el idioma objetivo (aqui, ucraniano) a partir de un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y eliminar el resto. El resultado es un modelo mucho mas ligero que deberia comportarse de forma similar al original en ucraniano, pero que previsiblemente rendira peor en otros idiomas porque los tokens no usados en el idioma seleccionado han desaparecido del vocabulario.

Es relevante ahora porque demuestra una via practica de adaptar modelos pequenos de la familia Gemma 3 a un idioma concreto reduciendo drasticamente el coste de memoria y almacenamiento, sin reentrenar los pesos del transformer. El modelo conserva la licencia Gemma y la arquitectura `gemma3_text` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), modelo base `google/gemma-3-270m-it` |
| Parametros totales | 110.811.776 (frente a 268.098.176 del original; reduccion del 58,67%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 16.384 tokens (frente a 262.144 del original; reduccion del 93,75%) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 de Google (informe tecnico arXiv:2503.19786). No se ha reentrenado: la adaptacion consiste en una poda del vocabulario del tokenizador y del embedding asociado, de modo que los pesos restantes corresponden al modelo original.

El proceso de trimming se apoyo en un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, a partir del cual se seleccionaron los 16.384 tokens mas relevantes para ucraniano. Al eliminar los tokens no usados en ese idioma, se reduce el numero de filas de la matriz de embeddings y de la proyeccion de salida, lo que explica la caida del 58,67% en parametros totales. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas propias mas alla de la propia tecnica de trimming descrita en el blog de Hugging Face.

## Capacidades

- Generacion de texto conversacional en ucraniano, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo `-it` original, en la medida en que el vocabulario reducido lo permita.
- Capacidad multilingue muy limitada: solo ucraniano esta declarado; el resto de idiomas previsiblemente degradados por la eliminacion de tokens.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.
- Compatible con `text-generation-inference` y con endpoints compatibles segun los tags del Hub.

## Casos de uso

- Generacion de texto en ucraniano en entornos con recursos muy limitados: el modelo ocupa unos 0,2 GB en safetensors, por lo que puede cargarse en dispositivos de borde o en CPU para tareas de generacion corta.
- Prototipado rapido de asistentes conversacionales en ucraniano: la plantilla de chat y el formato transformers permiten integrarlo en unos pocos lineas de codigo.
- Clasificacion o etiquetado de textos en ucraniano mediante generacion condicionada, aprovechando el bajo coste de inferencia.
- Filtrado y resumen de documentos ucranianos en pipelines de bajo presupuesto, donde un modelo de 110 millones de parametros es suficiente para tareas acotadas.
- Educacion e investigacion sobre tecnicas de trimming de vocabulario: sirve como caso reproducible para estudiar el impacto de reducir el vocabulario de 262.144 a 16.384 tokens.
- Despliegue en entornos sin GPU dedicada: al caber en memoria de CPU y en GPUs de gama baja, es adecuado para demos y pruebas de concepto en ucraniano.
- Base para experimentos de ajuste fino ligero (LoRA) en ucraniano, dado su reducido tamano de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110,8 millones de parametros y pesos en safetensors de unos 0,2 GB, la huella en memoria es muy reducida (del orden de cientos de MB en funcion de la precision y del contexto).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer de gama baja y en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos cientos de MB de VRAM libre, aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; no se documentan otras opciones como llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-ukr-16384` | 110.811.776 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (38 descargas) |
| `google/gemma-3-270m-it` (base) | 268.098.176 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados por idioma | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es directamente comparable con su base `google/gemma-3-270m-it`: reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de perder cobertura multilingue fuera del ucraniano. No se dispone de datos de rendimiento comparativo publicado.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para ucraniano; el rendimiento en otros idiomas previsiblemente sera deficiente porque se han eliminado tokens no usados en el idioma seleccionado.
- No hay benchmarks publicados que confirmen el rendimiento real frente al modelo original.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a dichos terminos y el modelo no esta afiliado ni respaldado por Google.
- El modelo es una poda de vocabulario sin reentrenamiento posterior, por lo que puede presentar degradaciones en tareas que dependan de tokens eliminados.
- Riesgo de alucinacion propio de un modelo de 110 millones de parametros; no se documentan mitigaciones.
- Longitud de contexto no disponible en la informacion proporcionada.
- Popularidad muy baja (38 descargas, 0 likes), lo que reduce la probabilidad de soporte comunitario o validacion externa.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-ukr-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
