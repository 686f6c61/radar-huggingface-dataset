# Jwuthrich/selfjev-4b-merged

## Resumen

SelfJev-4B es un modelo de decisión estructurada construido sobre el backbone Qwen3.5-4B y publicado por el desarrollador Jwuthrich. Su propósito no es la generación libre de texto, sino responder preguntas cerradas sobre un documento y un conjunto de opciones proporcionadas por el usuario, devolviendo probabilidades calibradas para cada opción. Esto lo orienta a tareas de enrutamiento, verificación, moderación y clasificación con salida probabilística.

El repositorio contiene el checkpoint fusionado completo (aproximadamente 9,3 GB de pesos), con el adaptador LoRA de SelfJev ya incorporado en los pesos de Qwen3.5-4B, de modo que no requiere descargar una base ni un adaptador por separado. Conserva la disposición original del checkpoint, incluidas las capas de visión sin modificar, aunque el entrenamiento y la evaluación de SelfJev se centran en texto.

La relevancia del modelo radica en su enfoque de inferencia: en lugar de generar una respuesta token a token, su motor por defecto comparte el cómputo del documento entre las distintas preguntas y puntúa directamente los candidatos. El autor reporta resultados de referencia obtenidos con el motor TreeServer sobre el adaptador de origen, no sobre esta versión fusionada, que solo ha superado comprobaciones de integridad de tensores y dos pruebas sintéticas en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, con pesos de visión conservados) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone y se ajusta mediante un adaptador LoRA que posteriormente se fusiona en los pesos base, generando este checkpoint único. La arquitectura subyacente es un transformer de aproximadamente 4,66 mil millones de parámetros, y el repositorio mantiene la estructura original del checkpoint, incluidas las capas de visión heredadas de la base, si bien SelfJev se entrena y evalúa exclusivamente para texto.

El entrenamiento se orienta a la decisión estructurada: el modelo recibe un documento y un conjunto de preguntas con opciones candidatas, y aprende a puntuar cada opción en lugar de generar texto libre. El motor de inferencia por defecto (TreeServer) comparte el cómputo del documento entre preguntas y puntúa directamente los candidatos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor advierte que las etiquetas de los conjuntos propios están verificadas por IA y no por anotadores humanos.

## Capacidades

- Decisión binaria: devuelve la probabilidad de "sí" para preguntas de verificación, guardrails y detección.
- Selección única: elige una opción entre varias y devuelve las probabilidades asociadas, útil para enrutamiento, intención y categorización.
- Puntuación ordenada: asigna una puntuación y probabilidades sobre niveles definidos por el usuario, orientado a revisión y calificación.
- Selección múltiple: identifica todas las opciones que cumplen un criterio y devuelve probabilidades por opción, para etiquetado y listas de comprobación.
- Revisión de respuestas de IA: verificación, evaluación, puntuación, guardrails y detección de jailbreak, según los conjuntos de evaluación del autor.
- Acceso mediante SDK de Python o API HTTP.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido, audio: no disponible.

## Casos de uso

- Enrutamiento de mensajes de clientes: el modelo recibe el texto y un conjunto de categorías y devuelve la opción seleccionada con probabilidades, lo que permite derivar el ticket al equipo adecuado y aplicar umbrales de confianza.
- Verificación de afirmaciones: ante un documento y una aserción, devuelve la probabilidad de que sea correcta, adecuado para pipelines de comprobación de hechos o validación de contenido.
- Guardrails en producción: clasifica respuestas de un LLM como seguras o no seguras mediante preguntas binarias, con la probabilidad como señal para bloquear o escalar.
- Detección de jailbreak: la revisión de respuestas de IA incluye detección de intentos de evasión, lo que permite integrar el modelo como filtro previo o posterior a un sistema generativo.
- Calificación y revisión de contenido: puntúa respuestas o textos sobre niveles definidos (por ejemplo, calidad o cumplimiento de política), devolviendo la distribución de probabilidad sobre los niveles.
- Etiquetado múltiple: identifica todas las etiquetas aplicables a un documento y devuelve probabilidades por etiqueta, útil para clasificación de incidencias o listas de comprobación.
- Autohospedaje en GPU propia: el tamaño de 4B y el formato safetensors permiten desplegarlo en infraestructura controlada, con acceso mediante SDK o API HTTP.

## Benchmarks y rendimiento

Los resultados de referencia corresponden al adaptador de origen evaluado con el motor TreeServer, no a esta versión fusionada, que no ha sido evaluada por separado con vLLM.

| Evaluacion | Preguntas | SelfJev-4B | Jev API |
|---|---:|---:|---:|
| Decisiones de texto | 1.991 | 95,7% | 97,2% |
| Revisión de respuestas de IA | 946 | 93,1% | 92,5% |
| Tareas de fuentes públicas | 3.300 | 83,4% | 82,1% |

En la misma prueba de 1.991 preguntas de decisión de texto, Eikos-4B registró un 92,8% con el adaptador de tareas del proyecto. En S1Bench (13 subconjuntos públicos, 3.880 elementos), SelfJev-4B Vision obtuvo 74,8 de precisión macro, frente a 68,9 de lev y 76,1 de Jev con el mismo arnés.

| Modelo | Tamano | Imagenes | Licencia | Decisiones de texto | Revision de respuestas de IA | Tiempo decisiones (s) | Tiempo revision (s) |
|---|---|---|---|---|---|---|---|
| Jev 1.13 (API, referencia) | no disponible | no | API de pago | 97,2 | 92,5 | — | — |
| openjev | 27B | si | CC-BY-NC-4.0 | 96,8 | 92,6 | 753 | 329 |
| SelfJev-4B Vision | 4B | si | Apache-2.0 (código) | 94,7 | 90,7 | 100 | 41 |
| Plumb-4B | 4,2B | no | Apache-2.0 | 93,4 | 84,1 | 471 | 164 |
| jpt-4b | 4,5B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 4,66 mil millones de parámetros, los pesos en safetensors ocupan aproximadamente 9,3 GB, por lo que la inferencia en precisión nativa requiere del orden de 10-12 GB de VRAM contando memoria de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; el autor cita una NVIDIA L40S para sus mediciones comparativas.
- GPU de consumo: por tamaño, plausible en tarjetas con 12-16 GB o más, aunque no se confirma compatibilidad ni cuantizaciones.
- Opciones de despliegue: transformers y el motor propio TreeServer con SDK de Python o API HTTP; el autor indica que esta versión fusionada no se ha evaluado con vLLM.
- Latencia y throughput: en las comparativas del autor, SelfJev-4B Vision tardó 100 s en el conjunto de decisiones de texto y 41 s en el de revisión de respuestas de IA sobre una L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decisiones de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfJev-4B (este) | 4,66B | no disponible | 95,7% (adaptador de origen) | no disponible | Hugging Face |
| openjev | 27B | no disponible | 96,8% | CC-BY-NC-4.0 | Hugging Face |
| Plumb-4B | 4,2B | no disponible | 93,4% | Apache-2.0 | Hugging Face |
| Eikos-4B | 4B | no disponible | 92,8% (protocolo del proyecto) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados publicados corresponden al adaptador de origen con TreeServer; este checkpoint fusionado solo ha pasado comprobaciones de integridad y dos pruebas sintéticas en GPU, sin evaluación independiente con vLLM.
- Las etiquetas de los conjuntos propios están verificadas por IA, no por anotadores humanos.
- El conjunto de fuentes públicas es un benchmark de desarrollo reutilizado repetidamente, por lo que existe riesgo de sobreajuste a la evaluación.
- El autor reconoce que sigue siendo necesaria una evaluación independiente y fresca.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación específico.
- El modelo está diseñado para decisión sobre opciones predefinidas, no para generación libre; usarlo fuera de ese esquema puede degradar la calidad de las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jwuthrich/selfjev-4b-merged
- Adaptador compacto: https://huggingface.co/Jwuthrich/selfjev-4b
- Versión con visión: https://huggingface.co/Jwuthrich/selfjev-4b-vision
- Código fuente: https://github.com/Jwuthri/SelfJev
- Dataset de evaluación: https://huggingface.co/datasets/Jwuthrich/selfjev-decision-bench
- Informe de decisiones de texto: https://github.com/Jwuthri/SelfJev/blob/master/reports/selfjev_4b_treeserver/eval2/report.json
- Informe de revisión de respuestas de IA: https://github.com/Jwuthri/SelfJev/blob/master/reports/selfjev_4b_treeserver/eval_llm/report.json
- Informe de tareas de fuentes públicas: https://github.com/Jwuthri/SelfJev/blob/master/reports/selfjev_4b_treeserver/test/report.json
- Informe de Eikos-4B: https://github.com/Jwuthri/SelfJev/blob/master/reports/eikos_4b/eval2/report.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- openjev: https://huggingface.co/openjev/openjev
- Plumb-4B: https://huggingface.co/crh225/plumb-4b
- jpt-4b: https://huggingface.co/kirp/jpt-4b
