# eduardoworrel/Salamandra-2B-GDPR-LGPD-LoRA

## Resumen

Salamandra-2B-GDPR-LGPD-LoRA es un adaptador LoRA con cabecera de puntero (pointer head) entrenado sobre el modelo base BSC-LT/salamandra-2b-instruct, desarrollado por el usuario eduardoworrel. El modelo resuelve una tarea muy concreta de clasificación binaria: dada una cláusula de una política de privacidad y un requisito de transparencia, responde Sí o No en un único forward pass, devolviendo además una probabilidad y un margen de confianza. Está especializado en el Reglamento General de Protección de Datos (GDPR) en inglés y en la Lei Geral de Proteção de Dados (LGPD) en portugués.

La relevancia del modelo reside en su enfoque "System 1": en lugar de generar texto con un LLM, utiliza una cabecera de atención entrenada que compara el estado oculto de la decisión con el estado oculto del final de cada opción, produciendo una probabilidad calibrada en una sola pasada. Esto lo hace adecuado para entornos de bajos recursos, incluido un runtime de navegador mediante ONNX int4 y WebGPU a través de la librería s1s2.

El adaptador se distribuye como pesos PEFT y una cabecera separada en safetensors, con licencia GPL-3.0 derivada de los datos de entrenamiento GDPR-Transparency-200. Su ámbito es deliberadamente estrecho: evalúa si un pasaje aborda un requisito de transparencia, no si una política cumple la ley.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Salamandra-2B) + cabecera de puntero (atención q/k de dimensión 256) |
| Parámetros totales | 2B en el modelo base; el adaptador LoRA y la cabecera añaden un número no disponible de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Salamandra-2B) |
| Tipos de cuantización | El adaptador se distribuye en safetensors; existe una variante ONNX int4 para navegador |
| Idiomas soportados | Inglés (GDPR) y portugués (LGPD) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (PEFT LoRA + head.safetensors); ONNX int4 en el repo hermano |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA sobre el modelo instructivo Salamandra-2B del Barcelona Supercomputing Center con una cabecera de puntero independiente. La decisión se calcula como P(opción) = softmax_k(q(h_decide) · k(h_option_end) / 16), donde h_decide es el estado oculto en el punto de decisión y h_option_end el estado oculto al final de cada opción candidata. Las opciones están fijadas literalmente: " Yes" y " No" en inglés, " Sim" y " Não" en portugués; cualquier otra palabra altera el prompt y rompe la cabecera.

El entrenamiento se realizó sobre políticas de privacidad de aplicaciones (GDPR en inglés, con identificadores de ítems del corpus GDPR-Transparency-200) y políticas brasileñas (LGPD en portugués, corpus Claudinha con un anotador por cláusula), más datos sintéticos Kev de tipo legacy_policy y composicional. La variante principal reportada es la "Kev-faithful" (2 épocas, regla de learning rate de Kev, merge en fp32); existe una variante conjunta (1 época, merge en bf16) con resultados notablemente inferiores. El modelo no se entrenó con datos CCPA, que se usa únicamente como prueba de transferencia zero-shot. La separación System 1 / System 2 y la idea de puerta por margen provienen de CT0 de Alias Robotics.

## Capacidades

- Clasificación binaria Sí/No de si un pasaje de política de privacidad aborda un requisito de transparencia concreto.
- Salida con probabilidad calibrada y margen de confianza en un único forward pass.
- Soporte de dos idiomas: inglés (GDPR) y portugués (LGPD).
- Transferencia zero-shot a CCPA en inglés (sin entrenamiento específico).
- Patrón System 1 / System 2: respuesta tipada rápida con posibilidad de invocar un modo de razonamiento bajo demanda mediante política de margen.
- Ejecución en navegador mediante ONNX int4 y WebGPU con la librería s1s2.
- No soporta tool calling, agentes multi-paso, visión ni audio; no es un modelo generativo de propósito general.

## Casos de uso

- Auditoría automatizada de políticas de privacidad: procesar cláusulas de políticas de aplicaciones y determinar si abordan requisitos de transparencia del GDPR, con probabilidad y margen para priorizar revisiones humanas.
- Cumplimiento LGPD en portugués: analizar políticas brasileñas cláusula a cláusula para detectar menciones a requisitos de transparencia, aprovechando el corpus Claudinha.
- Triaje previo a revisión legal: usar el margen de confianza como puerta para derivar solo los casos ambiguos a un revisor humano o a un modo System 2 más costoso.
- Despliegue en navegador o en el borde: integrar la variante ONNX int4 con WebGPU para clasificar políticas sin enviar texto a un servidor, útil en herramientas de privacidad del usuario.
- Monitorización continua de cambios en políticas: ejecutar clasificaciones rápidas de bajo coste sobre versiones sucesivas de una política para detectar modificaciones en secciones de transparencia.
- Investigación sobre cumplimiento normativo: generar etiquetas a escala sobre corpus de políticas para estudios comparativos entre GDPR y LGPD, con la salvedad de que la salida indica si el pasaje aborda el requisito, no si cumple la ley.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test held-out, balanced accuracy de la cabecera de puntero, pesos fp32, variante Kev-faithful (2 épocas):

| Conjunto | Balanced accuracy (%) |
|---|---|
| GDPR (inglés), n = 558 | 81,9 |
| LGPD (portugués), n = 802 | 78,2 |
| CCPA (inglés, transferencia zero-shot), n = 420 | 75,0 |

Variante conjunta (1 época, merge bf16) para comparación:

| Conjunto | Kev-faithful (%) | Conjunta (%) |
|---|---|---|
| GDPR | 81,9 | 59,5 |
| LGPD | 78,2 | 67,1 |
| CCPA | 75,0 | 65,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en bf16 requiere aproximadamente 4-5 GB; en cuantización int4 la variante ONNX baja a un rango de 1-2 GB (estimación no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con soporte bf16 para la versión transformers/PEFT; la variante ONNX int4 está pensada para WebGPU en navegador.
- Cabe en GPU de consumo: sí, el modelo base de 2B es apto para tarjetas consumer con suficiente VRAM; la variante int4 está diseñada para ejecución en navegador.
- Opciones de despliegue: transformers + PEFT + safetensors para la versión de referencia; ONNX Runtime con WebGPU mediante la librería s1s2 para navegador. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño de un solo forward pass sugiere latencia baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salamandra-2B-GDPR-LGPD-LoRA | 2B (base) + adaptador | No disponible | Clasificación binaria con pointer head | GPL-3.0 | Hugging Face (PEFT + ONNX) |
| BSC-LT/salamandra-2b-instruct | 2B | No disponible | LLM generativo instructivo | Apache-2.0 | Hugging Face |
| Modelos de clasificación de políticas de privacidad genéricos | No disponible | No disponible | Clasificación supervisada | Variable | No disponible |

No se dispone de datos de benchmarks de modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con políticas de aplicaciones (GDPR en inglés) y políticas brasileñas (LGPD en portugués, un anotador por cláusula); CCPA nunca se usó en entrenamiento.
- El modelo indica si un pasaje aborda un requisito de transparencia, no si la política cumple la ley; no constituye asesoramiento legal.
- Las opciones están fijadas literalmente (" Yes"/" No" en inglés, " Sim"/" Não" en portugués); traducciones u otras palabras rompen la cabecera.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en pasajes ambiguos o fuera de dominio.
- Licencia GPL-3.0 derivada de los datos GDPR-Transparency-200; restringe el uso comercial que no cumpla con las obligaciones de la GPL.
- La variante conjunta muestra una degradación notable frente a la Kev-faithful, lo que sugiere sensibilidad a la receta de entrenamiento.
- No se documentan sesgos específicos ni cobertura de idiomas más allá del inglés y el portugués.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Salamandra-2B-GDPR-LGPD-LoRA
- Variante ONNX int4 para navegador: https://huggingface.co/eduardoworrel/Salamandra-2B-GDPR-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/BSC-LT/salamandra-2b-instruct
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Datos GDPR-Transparency-200: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha (LGPD): https://zenodo.org/records/13371639
- Receta y cabecera de puntero (Kev): https://github.com/jaredpalmer/kev
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
