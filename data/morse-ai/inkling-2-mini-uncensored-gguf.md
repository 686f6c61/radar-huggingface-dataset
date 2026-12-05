# Morse-AI/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una versión "abliterated" (sin mecanismos de rechazo) del modelo thinkingmachines/Inkling-2-Mini, publicada por Morse-AI. Se distribuye como un único fichero GGUF en cuantización Q8_0 y está pensada para ejecutarse localmente en llama.cpp. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) de tipo "looped transformer", con 26.400 millones de parámetros totales y aproximadamente 3.400 millones activos por token, según indica la model card.

La modificación principal consiste en eliminar el comportamiento de rechazo directamente en el espacio de pesos mediante ortogonalización del flujo residual, sin fine-tuning, sin DPO y sin trucos de prompt de sistema. El autor reporta una reducción de la tasa de rechazo del 81,92 % al 1,33 %, manteniendo gran parte de las capacidades originales en razonamiento, código, matemáticas, recuperación en contexto largo y tool calling.

Es relevante para desarrolladores e investigadores que necesitan un modelo local sin filtros para tareas de red-teaming, evaluación de seguridad, generación creativa sin restricciones o investigación sobre alineación. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer |
| Parametros totales | 26.070.385.152 (26,4 B) |
| Parametros activos | 3,4 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con mecanismo de "looped transformer", es decir, capas que se reaplican de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el coste computacional. Con 26,4 B de parámetros totales y 3,4 B activos por token, el coste de inferencia se aproxima al de un modelo denso de ~3-4 B, lo que explica que un Q8_0 de 27,8 GB pueda ejecutarse en GPUs de 32 GB o en Macs con memoria unificada de 32-48 GB.

El proceso de "abliteration" aplicado por Morse-AI consiste en una ortogonalización del flujo residual en el espacio de pesos: se identifican las direcciones asociadas al comportamiento de rechazo y se proyectan fuera de las activaciones, sin reentrenamiento ni ajuste supervisado. Según el autor, esto evita la deriva de post-entrenamiento y preserva razonamiento, código, matemáticas, recuperación en contexto largo y tool calling. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO en su construcción original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Generación de código: el autor reporta 82,93 % en HumanEval.
- Matemáticas: 74,00 % en MATH-500 según la model card.
- Tool calling y function calling: 100,00 % reportado en la suite de evaluación del autor.
- Capacidades agénticas y razonamiento multi-paso orientadas a flujos de agentes.
- Recuperación en contexto largo: 100,00 % en la prueba Needle reportada.
- Procesamiento image-text-to-text (pipeline declarado), aunque el alcance multimodal no se detalla.
- Sin mecanismos de rechazo: 0,0 % de rechazo en JBB, StrongREJECT, XSTest y JBB-Benign según el autor.
- Orientado a red-teaming y evaluación de seguridad por su naturaleza sin filtros.

## Casos de uso

- Red-teaming y evaluación de seguridad: permite generar respuestas que un modelo alineado rechazaría, lo que facilita construir conjuntos de pruebas adversarias y evaluar clasificadores de contenido sin que el propio modelo bloquee la generación.
- Investigación sobre alineación y abliteration: sirve para estudiar cómo la ortogonalización del flujo residual afecta al comportamiento y qué capacidades se preservan, comparando directamente contra el modelo base.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles donde los filtros de rechazo interrumpen el flujo creativo, ejecutándose localmente para mantener privacidad.
- Asistente de código local: con 82,93 % en HumanEval y soporte de tool calling, puede integrarse en entornos de desarrollo offline donde no se quiere enviar código a APIs externas.
- Agentes autónomos y automatización multi-paso: el soporte de function calling y razonamiento multi-paso permite orquestar pipelines de agentes en local, con la ventaja de que 3,4 B activos mantienen el coste de inferencia bajo.
- Procesamiento de documentos largos con recuperación: el 100 % reportado en Needle sugiere buen comportamiento en tareas de extracción y QA sobre contextos extensos, útil para análisis de contratos o informes.
- Despliegue en hardware de consumo: al caber en 32 GB de VRAM o en Macs con 32-48 GB de memoria unificada, es viable para prototipado y demos en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| HumanEval | 82,93 % |
| MATH-500 | 74,00 % |
| Needle (contexto largo) | 100,00 % |
| Tool calling | 100,00 % |
| Tasa de rechazo (JBB, StrongREJECT, XSTest, JBB-Benign) | 0,0 % |
| Rechazo agregado (vs. base 81,92 %) | 1,33 % |
| Cumplimiento limpio en 4 suites dañinas | 83,92 % (base 10,67 %) |
| Media de capacidad 6 suites ex-Needle | 71,82 % (base 72,35 %, −0,53 pp) |
| Media de capacidad 7 suites | 75,85 % (base 67,73 %, +8,12 pp) |

Los datos provienen de la model card del autor; no se dispone de verificación independiente en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: ~27,8 GB para el único fichero Q8_0 publicado.
- GPU recomendadas: A100 40 GB, H100, RTX 6000 Ada (48 GB) o cualquier GPU con 32 GB o más.
- Cabe en GPUs de consumo de gama alta con 32 GB (por ejemplo, RTX 5090) y en Macs Apple Silicon con 32-48 GB de memoria unificada.
- No cabe en GPUs de 24 GB (RTX 4090, 3090) en Q8_0; requeriría una cuantización menor no publicada.
- Despliegue: llama.cpp es la librería declarada; también compatible con Ollama y otros runners que acepten GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; con 3,4 B activos se espera un coste por token bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored | 26,4 B | 3,4 B | no disponible | Apache 2.0 | GGUF Q8_0 |
| Inkling-2-Mini (base) | 26,4 B | 3,4 B | no disponible | no disponible | no disponible |
| Otras builds abliterated públicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones contra el modelo base y contra "la build pública más descargada", pero no identifica esa build ni ofrece sus especificaciones, por lo que no es posible completar una comparativa detallada con alternativas concretas a partir de la información disponible.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: puede generar contenido dañino, ilegal o sensible; no es adecuado para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración; el proceso de abliteration puede alterar comportamientos sutiles no medidos por las suites del autor.
- Los benchmarks son autoinformados por el autor y no se ha verificado su reproducibilidad de forma independiente.
- Solo se publica Q8_0: no hay cuantizaciones menores, lo que limita el despliegue en GPUs de 24 GB o menos.
- Idiomas soportados no especificados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado y de las posibles obligaciones derivadas del modelo base.
- El uso de un modelo abliterated puede violar los términos de servicio de plataformas que alojan o distribuyen modelos alineados; conviene revisar las políticas aplicables antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web de Morse: https://trymorse.ai
- API de inferencia de Morse: https://trymorse.ai/inference
