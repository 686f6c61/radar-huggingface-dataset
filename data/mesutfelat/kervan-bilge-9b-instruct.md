# mesutfelat/Kervan-Bilge-9B-Instruct

## Resumen

Kervan-Bilge-9B-Instruct es un modelo de chat y generacion de texto con enfoque principal en turco, ajustado (fine-tuned) por el usuario mesutfelat a partir de BILGEM-AI/Bilge-9B-base, un modelo de 9B parametros desarrollado por TUBITAK BILGEM. El modelo deriva de una base de 9.031.693.312 parametros y esta entrenado para conversacion instruct, matemticas, seguimiento de instrucciones y llamadas a funciones en el formato `<tool_call>` de Qwen3.

Su relevancia radica en que es un modelo comunitario independiente que compite con otro ajuste de la misma base (Eurdem/Defne-Bilge-9B) en pruebas turcas. Segun la model card, obtiene un promedio superior (+2.15 puntos) sobre cuatro pruebas en turco con las etiquetas think desactivadas, aunque rinde peor en llamadas a herramientas. El modelo esta publicado en Hugging Face con licencia bilge-community-1.0, soporta idiomas tr y en, y esta empaquetado en safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base Qwen3 segun tags, transformers/safetensors) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (no se indica MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo es un ajuste de instruct a partir de Bilge-9B-base de TUBITAK BILGEM, con relacion base_model_relation: finetune y etiqueta qwen3 en el Hub, lo que apunta a una arquitectura transformer. No se detallan en la informacion disponible el numero de capas, cabezas de atencion, dimensiones ocultas ni la longitud de contexto. Tampoco se publican datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO, salvo la etiqueta dpo en el registro del Hub, que sugiere que se empleo DPO en alguna fase del ajuste.

La model card menciona que el modelo permite pensamiento opcional y que se entreno de forma adicional sobre solicitudes de herramientas (tool requests) tras una primera version. Tambien indica que las preguntas de evaluacion se filtraron para evitar solapamientos con el texto de entrenamiento. No se aportan detalles tecnicos de decodificacion especulativa, atencion lineal u otras innovaciones.

## Capacidades

- Generacion de texto en turco e ingles, orientada a conversacion multi-turno con plantilla de chat propia.
- Seguimiento de instrucciones en turco (MaXIFE turco), donde obtiene 32.5 frente a 17.5 de Defne.
- Razonamiento matematico en turco (Turkish MATH), con 59.3 frente a 56.0 de Defne.
- Conocimiento en turco (TR-MMLU), con 57.6 frente a 58.6 de Defne.
- Llamadas a funciones y tool calling en el formato de call de Qwen3, con resultados inferiores a Defne en la mayoria de subtipos, aunque superior (92.8 frente a 67.0) cuando no hay funcion adecuada y no debe emitirse llamada.
- Modo de pensamiento opcional; las pruebas reportadas se realizaron con las etiquetas think desactivadas.
- No se mencionan capacidades de vision, audio ni vision multimodal.

## Casos de uso

- Asistente conversacional en turco: el modelo esta ajustado para chat instruct en turco, por lo que resulta adecuado para atender conversaciones multi-turno con plantilla propia. No obstante, conviene verificar la longitud de contexto, no publicada.
- Generacion de instrucciones y formatos en turco: su buen rendimiento en MaXIFE turco (32.5) lo hace util para tareas que exigen seguir formatos concretos en turco, como estructuracion de textos o reescritura controlada.
- Resolucion de problemas matematicos en turco: con una puntuacion de 59.3 en Turkish MATH, puede emplearse en tutoria o generacion de soluciones paso a paso, sujeto a revision humana.
- Asistente de herramientas con rechazo controlado: destaca (92.8) cuando no existe funcion adecuada, lo que resulta util para evitar llamadas innecesarias en integraciones donde el catalogo de funciones es limitado.
- Prototipado de agentes en turco e ingles: el soporte de tool calling en formato Qwen3 permite integrarlo en flujos basicos de agentes; sin embargo, dado su rendimiento inferior en herramientas, conviene usar validacion adicional de las llamadas generadas.
- Educacion y practica de idioma turco: el modelo responde en turco y de forma conversacional, lo que puede servir para demostraciones de chat y generacion de ejemplos, con supervision humana por el riesgo de respuestas inseguras.
- Investigacion comparativa de ajustes sobre Bilge-9B: al incluir evaluacion frente a Defne-Bilge-9B, es un punto de partida para estudios sobre ajuste de modelos en turco.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, etiquetas think desactivadas, temperatura 0.6, top_p 0.9, 8 respuestas por pregunta). Negrita en el valor mejor de cada fila:

| Prueba | Preguntas | Kervan | Defne |
|---|---:|---:|---:|
| Promedio de las cuatro | 2,471 | **54.3** | 52.2 |
| Conocimiento (TR-MMLU) | 1,182 | 57.6 | **58.6** |
| Matematicas (Turkish MATH) | 500 | **59.3** | 56.0 |
| Instrucciones (MaXIFE, turco) | 540 | **32.5** | 17.5 |
| Herramientas (BFCL-TR) | 249 | 68.0 | **76.7** |

Desglose de herramientas (Kervan vs Defne):

| Tipo | Preguntas | Kervan | Defne |
|---|---:|---:|---:|
| Una funcion dada, una llamada | 50 | 73.0 | **96.8** |
| Varias funciones dadas, una llamada | 50 | 66.2 | **80.0** |
| Varias llamadas de una funcion | 49 | 56.1 | **78.6** |
| Varias llamadas de varias funciones | 50 | 51.8 | **61.0** |
| Ninguna funcion adecuada: no se desea llamada | 50 | **92.8** | 67.0 |

El promedio sin la prueba de instrucciones favorece a Defne en -2.12 puntos. Con puntuacion mas estricta la ventaja se reduce a +1.29 (no significativa). Los intervalos reportados son bootstraps emparejados.

## Requisitos de hardware

- VRAM estimada: no se proporciona en la informacion disponible. Con 9.031.693.312 parametros, la inferencia en bf16 requeriria aproximadamente 18 GB de pesos, y en cuantizacion de 8 bits en torno a 9-10 GB, pero estas cifras no estan publicadas por el autor.
- GPU recomendadas: no disponibles.
- Ajuste en GPU de consumo: no disponible (el tamano de pesos permitiria en teoria GPU de 24 GB en bf16, pero no se confirma).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (tags del Hub). No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita salvo el tag de TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TR-MMLU | MATH TR | MaXIFE | BFCL-TR | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---:|---|---|
| Kervan-Bilge-9B-Instruct | 9.03B | no disponible | 57.6 | 59.3 | 32.5 | 68.0 | bilge-community-1.0 | Hugging Face |
| Eurdem/Defne-Bilge-9B | no disponible | no disponible | 58.6 | 56.0 | 17.5 | 76.7 | no disponible | Hugging Face |
| BILGEM-AI/Bilge-9B-base | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Repeticion de texto: la model card indica que un 2.3% de las respuestas entraron en bucle en sus preguntas de desarrollo (frente a 1.1% de Defne).
- Identidad: el modelo puede equivocarse sobre su propio origen; aprobo 41 de 48 preguntas de identidad con las etiquetas think desactivadas y 39 con ellas activas.
- Consejos inseguros: la model card advierte explicitamente de que puede ofrecer asesoramiento no seguro y remite a la seccion Safety.
- Comprobaciones de publicacion no superadas: esta version fallo cuatro comprobaciones propias de publicacion (texto repetido, dos de identidad y llamadas junto a herramientas no relacionadas).
- Tool calling inferior: con una funcion y una llamada a realizar acierta el 73.0% frente al 96.8% de Defne; en general rinde peor en herramientas.
- Ventaja no amplia: el promedio lider depende de la prueba de instrucciones; sin ella, Defne esta por delante.
- Modelo comunitario independiente: no es una publicacion oficial de Bilge y no ha sido aprobado, probado, certificado ni respaldado por TUBITAK ni TUBITAK BILGEM.
- Licencia: bilge-community-1.0; deben revisarse las restricciones de uso comercial y atribucion antes de emplearlo en produccion.
- Contexto e idiomas: solo se declaran tr y en; la longitud de contexto no esta publicada.
- Riesgo de alucinacion: no se proporcionan metricas especificas de alucinacion mas alla de las pruebas de conocimiento e identidad.

## Enlaces

- Hugging Face: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo comparable (Defne): https://huggingface.co/Eurdem/Defne-Bilge-9B
- Licencia Bilge: https://bilge.gov.tr/license
