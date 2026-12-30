# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive

## Resumen

Qwen3.8-27B-Abliterated-MTP-Archive es un archivo publico de derivados comunitarios no oficiales del modelo Qwen/Qwen3.8-27B, publicado por GCSA-AiLab. Se trata de un modelo denso multimodal de 27.000 millones de parametros que acepta texto, imagenes y video como entrada y genera texto, codigo o peticiones de llamada a herramientas. La variante incluye modificaciones de tipo abliteration, orientadas a reducir el comportamiento de rechazo del modelo original, y soporte opcional de multi-token prediction (MTP) para decodificacion especulativa.

El repo funciona como contenedor de cinco versiones cuantizadas (BF16, INT8, INT4, FP8 y FP4) en formato safetensors y compatible con compressed-tensors y vLLM. La arquitectura heredada del modelo base combina 64 capas con grupos de tres capas Gated DeltaNet y una capa de atencion con compuerta, con una ventana de contexto nativa de 262.144 tokens ampliable a 1.000.000 mediante YaRN.

Su relevancia es fundamentalmente experimental: permite estudiar el efecto de la abliteration sobre el comportamiento de rechazo en un modelo multimodal de gran contexto, y evaluar MTP como acelerador de inferencia. La licencia es Apache-2.0, aunque el propio autor advierte de que no es apto para produccion ni para entornos publicos sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa con atencion hibrida: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuerta; soporte MTP |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16, INT8, INT4, FP8, FP4 (formato compressed-tensors) |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parametros y 64 capas. La innovacion arquitectonica principal es la mezcla de capas: cada grupo combina tres capas Gated DeltaNet (mecanismos de atencion lineal con estado recurrente) con una capa de atencion con compuerta convencional, lo que reduce el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion. Ademas, incorpora multi-token prediction (MTP), que permite predecir varios tokens futuros por paso y habilita decodificacion especulativa para aumentar el throughput.

El derivado de GCSA-AiLab aplica tecnicas de abliteration sobre el modelo base, modificando los pesos para reducir las tendencias de rechazo del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el derivado. El ajuste de esfuerzo de razonamiento es configurable por peticion segun la documentacion del modelo base.

## Capacidades

- Generacion de texto, codigo y peticiones de llamada a herramientas (tool calling).
- Comprension de imagenes y video de forma nativa (pipeline image-text-to-text).
- Lectura de diagramas tecnicos y documentos.
- Planificacion de tareas multi-paso y revision de pasos segun los resultados de herramientas.
- Esfuerzo de razonamiento ajustable por peticion.
- Capacidades multilingues.
- Multi-token prediction (MTP) para decodificacion especulativa.
- Comprension de contenido de video y respuesta a preguntas sobre el.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar empiricamente el efecto de la abliteration sobre el comportamiento de rechazo y las tasas de generacion de contenido sensible, comparando con el modelo base sin modificar en entornos controlados.
- Evaluacion de decodificacion especulativa con MTP: los investigadores pueden medir la ganancia de throughput de MTP frente a decodificacion autoregresiva estandar en vLLM con distintas cuantizaciones.
- Documentacion tecnica multimodal: el modelo puede procesar diagramas y documentos tecnicos junto con preguntas en texto, gracias a su ventana de 262.144 tokens y su soporte nativo de imagen.
- Analisis de video en laboratorio: responder preguntas sobre contenido de video, con contexto largo para analizar secuencias extensas o transcripciones acompañadas de fotogramas.
- Generacion de codigo en pipelines de pruebas: su soporte de tool calling permite integrarlo en prototipos de agentes de codigo y evaluar su comportamiento en tareas de programacion, siempre en entornos aislados.
- Agentes multi-paso en entornos simulados: planificar y revisar pasos intermedios segun las respuestas de herramientas, con el esfuerzo de razonamiento ajustado segun la complejidad de la tarea.
- Experimentos de cuantizacion comparativa: el archivo reune BF16, INT8, INT4, FP8 y FP4, lo que facilita evaluar degradacion de calidad frente a ahorro de memoria y latencia en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 54 GB en BF16 (27B x 2 bytes) mas el coste de KV cache; unos 27 GB en INT8; unos 14 GB en INT4; el formato FP4 reduce aun mas el consumo, aunque los requisitos exactos no estan disponibles.
- En BF16 se recomienda un nodo con multiples GPU (por ejemplo, 2x A100 80 GB o 2x H100 80 GB) para cubrir pesos y contexto completo de 262.144 tokens.
- En INT8 cabe en una sola A100 80 GB o H100 80 GB con margen para el KV cache; en INT4 puede caber en una RTX 4090 (24 GB) con contexto acotado.
- En FP8 es necesaria GPU con soporte nativo (H100/H200, MI300) para aprovechar el formato.
- Opciones de despliegue: el repo esta etiquetado como compatible con vLLM y transformers; compatible con endpoints. No se menciona soporte GGUF ni llama.cpp, por lo que Ollama no esta disponible con los formatos publicados.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa via MTP puede reducir la latencia percibida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-Archive (este) | 27B densos | 262.144 (1M con YaRN) | Texto, imagen, video -> texto | Apache-2.0 | Derivado no oficial con abliteration y MTP; requiere revisar seguridad |
| Qwen/Qwen3.8-27B (base oficial) | 27B densos | 262.144 (1M con YaRN) | Texto, imagen, video -> texto | Apache-2.0 | Modelo oficial con salvaguardas intactas; referencia de comparacion |
| Versiones especificas INT8/INT4/FP8/FP4 de GCSA-AiLab | 27B densos | igual que este | igual que este | Apache-2.0 | Repos individuales para descargar solo una cuantizacion |

No hay datos de rendimiento publicados para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration reduce significativamente el filtrado de seguridad del modelo: puede generar contenido sensible, controvertido o inapropiado.
- No es apto para entornos publicos, usuarios menores de edad ni aplicaciones que exijan alta seguridad.
- Riesgo de alucinacion no mitigado; sin benchmarks publicados no se puede fijar una referencia de calidad.
- El repo pesa 139,1 GB; el propio autor recomienda descargar solo la subcarpeta de la version deseada en lugar de todo el archivo.
- El soporte real de cada cuantizacion depende del runtime y de la memoria disponible; no todas las combinaciones de contexto y cuantizacion son viables.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda uso investigador o en entornos controlados y monitorizacion humana de las salidas.
- No disponible informacion sobre sesgos especificos, tasas de alucinacion medidas ni degradacion de calidad por cuantizacion.
- Al ser un derivado comunitario no oficial, no cuenta con las garantias ni la documentacion de entrenamiento del modelo oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante INT4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8
- Variante FP4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16
- Guia de uso en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/en.md
- Detalles tecnicos en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md
