# MouseWurX/Wicked-Dory2.0-4B-GGUF

## Resumen

Wicked Dory2.0 4B GGUF es una cuantización en formato GGUF del modelo NVIDIA Nemotron-Labs Dory2.0 4B (BF16), publicada por el usuario independiente MouseWurX mediante su método propio denominado WickTrim. El modelo base lo desarrolla NVIDIA y está etiquetado en el Hub como un modelo denso y "looped" (iterativo en profundidad) de 4,1 mil millones de parámetros, pensado para razonamiento con etiquetas think antes de responder.

La relevancia de esta ficha radica en que comprime el modelo original hasta archivos de entre 1,5 GB y 3,0 GB, manteniendo una alta fidelidad respecto a la distribución de tokens del modelo BF16. Según la model card, la variante de 1,5 GB (IQ2_S) reproduce la siguiente palabra del modelo original en el 87,0 % de los casos y la de 2,1 GB (IQ3_M) en el 93,8 %, lo que permite desplegar un modelo de razonamiento en GPU de consumo y en CPU mediante llama.cpp.

Esta release no es oficial de NVIDIA: es una cuantización de terceros con licencia OpenMDW-1.1, orientada a inferencia local y conversacional en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso iterativo ("looped"): el modelo base se etiqueta como dense + looped |
| Parametros totales | 4.116.202.816 (4,12 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (1,5 GB), IQ2_M (1,6 GB), IQ3_XXS (1,8 GB), IQ3_M (2,1 GB), IQ4_XS (2,4 GB), Q4_K_M (2,7 GB), Q5_K_M (3,0 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 (metadato Hub: other) |
| Formato de pesos | GGUF con cuantización mixta y matriz de importancia (imatrix) |

## Arquitectura y entrenamiento

La model card describe el modelo base como denso y "looped", una arquitectura en la que un bloque transformer se reutiliza de forma iterativa para aumentar la profundidad efectiva sin incrementar el número de parámetros. Los pesos originales se publican en BF16 por NVIDIA (NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16), y esta release cuantiza esos pesos a GGUF.

La cuantización emplea el pipeline WickTrim del autor: cuantización mixta (distintas precisiones por tensor) combinada con imatrix para decidir qué pesos requieren mayor precisión. El autor publica un informe técnico, código en GitHub y un vídeo explicativo; las referencias arXiv incluidas en el repositorio cubren el método y modelos base. No se dispone de información sobre tokens de entrenamiento, composición del dataset, pipeline de RLHF o DPO, ni detalles de la arquitectura del modelo base más allá de las etiquetas dense y looped.

## Capacidades

- Generación de texto en inglés con modo de razonamiento previo, mediante etiquetas think antes de la respuesta.
- Razonamiento paso a paso y resolución de problemas matemáticos y de ciencia e ingeniería (según las categorías de evaluación de la model card).
- Generación de código y texto técnico.
- Soporte de tool calling / llamadas a herramientas, con una de las mejores métricas de fidelidad del autor (93,6 % en IQ2_S, 94,5 % en IQ2_M, 95,7 % en IQ3_XXS, 96,9 % en IQ3_M).
- Uso conversacional: el repositorio está marcado como conversational y es compatible con endpoints del Hub.
- Ejecución local con llama.cpp en GPU o CPU.
- No incluye visión ni audio: la modelo card marca explícitamente Text Only.

## Casos de uso

- Asistente de razonamiento en GPU de consumo: con 2,1 GB de VRAM (IQ3_M) se puede ejecutar en tarjetas de gama media o baja y obtener respuestas con cadena de razonamiento previa, gracias a las etiquetas think del modelo base.
- Inferencia en CPU o equipos sin GPU dedicada: la variante IQ2_S (1,4 GB de memoria) permite ejecutar el modelo con llama.cpp en portátiles, sacrificando fidelidad (87,0 % de coincidencia con el BF16) por accesibilidad.
- Generación de código en local: el archivo IQ3_M conserva un 94,4 % de coincidencia en código respecto al modelo original, suficiente para autocompletado y revisión de código en estaciones de trabajo sin servicios en la nube.
- Agentes con tool calling en entornos restringidos: los archivos Q4_K_M y Q5_K_M ofrecen la máxima fidelidad disponible en el repo (3,0 GB) y el modelo soporta llamadas a herramientas según la model card.
- Procesamiento de texto técnico y científico: las métricas por dominio del autor (medicina, ciencia e ingeniería, matemáticas) indican que el modelo se puede usar para resúmenes y preguntas sobre documentación técnica.
- Pruebas de renderizado y evaluación de cuantizaciones: el repositorio documenta por archivo la memoria de VRAM y la fidelidad frente al BF16, lo que lo convierte en una referencia útil para comparar métodos de cuantización (el autor remite a los archivos de Xylolabs para ciertos tamaños en Wikipedia).
- Chat local conversacional bilingüe solo en inglés: el modelo está marcado como conversational, pero no soporta español de forma declarada; su uso en producción multilingüe no está recomendado.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo. Lo que sí publica es una métrica de fidelidad: el porcentaje de veces que cada cuantización coincide con la siguiente palabra del modelo BF16 original, desglosado por dominio.

| Archivo | Descarga | VRAM (solo pesos) | Media | Wikipedia | Código | Medicina | Ciencia e ingeniería | Matemáticas | Tool calls |
|---|---|---|---|---|---|---|---|---|---|
| 1.5GB-IQ2_S | 1,5 GB | 1,4 GB | 87,0 % | 81,4 % | 88,4 % | 84,8 % | 83,8 % | 89,9 % | 93,6 % |
| 1.6GB-IQ2_M | 1,6 GB | 1,5 GB | 88,9 % | 84,0 % | 90,0 % | 87,0 % | 86,3 % | 91,4 % | 94,5 % |
| 1.8GB-IQ3_XXS | 1,8 GB | 1,7 GB | 91,6 % | 88,1 % | 92,4 % | 90,0 % | 89,8 % | 93,5 % | 95,7 % |
| 2.1GB-IQ3_M | 2,1 GB | 1,9 GB | 93,8 % | 91,2 % | 94,4 % | 92,6 % | 92,6 % | 95,1 % | 96,9 % |
| 2.4GB-IQ4_XS | 2,4 GB | 2,2 GB | no disponible | — | — | — | — | — | — |
| 2.7GB-Q4_K_M | 2,7 GB | 2,5 GB | no disponible | — | — | — | — | — | — |
| 3.0GB-Q5_K_M | 3,0 GB | 2,8 GB | no disponible | — | — | — | — | — | — |

No hay resultados de MMLU, HumanEval o GSM8K en la información disponible. Según el autor, el archivo de 1,5 GB tiene 11 veces el error del de 2,4 GB; además, reconoce que los archivos de Xylolabs superan a los suyos en Wikipedia en los tamaños de 1,8, 2,1, 2,7 y 3,0 GB (con un 8 %, 5 %, 17 % y 26 % más de error respectivamente en esos casos).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,4 GB (IQ2_S) y 2,8 GB (Q5_K_M) para solo pesos, según las cifras del autor; es necesario añadir margen para el contexto de chat. Según la model card, al ser un modelo denso, todo excepto los embeddings debe residir en la GPU para velocidad completa.
- GPU recomendadas: el rango de tamaños lo hace viable en tarjetas de consumo como RTX 3060/4060 o superiores; el autor no especifica modelos concretos. En cualquier GPU con 4 GB o más de VRAM caben todas las variantes; las variantes pequeñas (IQ2_S, IQ2_M) caben en configuraciones de 2 GB.
- GPU de consumo: sí, cabe en la mayoría de GPU de consumo actuales, desde el rango de 2-3 GB de VRAM en adelante.
- Opciones de despliegue: llama.cpp (etiquetado en la release); el repositorio es compatible con los endpoints de Hugging Face ("endpoints_compatible"). No se menciona compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked Dory2.0 4B GGUF (esta release) | 4,12 B | no disponible | Fidelidad del 87,0 %-93,8 % frente al BF16 (festimela del autor) | OpenMDW-1.1 | Hugging Face, GGUF en 7 tamaños |
| NVIDIA Nemotron-Labs Dory2.0 4B BF16 | 4,12 B | no disponible | Modelo original de referencia | no disponible en esta ficha (base de esta cuantización) | Hugging Face |
| Xylolabs NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,12 B | no disponible | Mejor que esta release en Wikipedia en 1,8/2,1/2,7/3,0 GB según el propio autor | no disponible en esta ficha | Hugging Face |

No se incluyen comparativas con otros modelos de categoría (p. ej. Llama o Qwen de ~4 B) porque la información proporcionada no contiene datos de rendimiento de esos modelos ni del Dory2.0 frente a ellos.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos en la documentación proporcionada.
- Riesgo de alucinación: no evaluado en la model card; en cuantizaciones de baja precisión (IQ2_S) el 13,0 % de discrepancia media frente al BF16 puede acumularse a lo largo de respuestas largas de razonamiento.
- Limitación de idioma: el modelo solo está etiquetado para inglés (en); no se garantiza calidad en español.
- Limitación de modalidad: es un modelo solo de texto; no procesa imágenes ni audio.
- Licencia: OpenMDW-1.1, con restricciones que deben revisarse antes de uso comercial; el repositorio incluye un archivo LICENSE específico. El metadato del Hub figura como "other".
- Es una cuantización de terceros no oficial de NVIDIA, sin respaldo de NVIDIA; conviene validar la calidad en la tarea concreta antes de producción.
- Para Wikipedia, el autor recomienda los archivos de Xylolabs en 1,8, 2,1, 2,7 y 3,0 GB porque tienen menos error en ese dominio.
- Requiere que los pesos residan en GPU para velocidad completa al no ser un modelo MoE; con poca VRAM habrá intercambio de memoria a RAM.
- La ventana de contexto no está documentada, lo que dificulta dimensionar despliegues con conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Alternativa de cuantización (Xylolabs): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Informe técnico Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Código Lamplight: https://github.com/MouseWurX/lamplight
- Código Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/blob/main/LICENSE
- Historial de subidas: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/commits/main
- Referencias arXiv citadas en el repositorio: 2610.12582, 2611.26157, 2605.00649, 2210.17323, 2604.18556, 2407.09141, 2606.19558, 2609.07664, 1804.06334, 2011.09161, 2411.00640 (disponibles en https://arxiv.org/abs/<id>)
