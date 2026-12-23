# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated

## Resumen

Qwen3.8-27B-Abliterated es una derivacion no oficial de Qwen/Qwen3.8-27B publicada por GlobalCybersecurityAlliance (GCSA-AiLab). El modelo base es un transformer denso de 27.000 millones de parametros y 64 capas, con arquitectura hibrida que combina tres capas Gated DeltaNet por cada capa de atencion con compuerta, y soporte nativo de comprension de imagen y video (pipeline image-text-to-text). La variante "abliterated" modifica experimentalmente el comportamiento de rechazo del modelo original mediante tecnicas de abliteracion.

La relevancia de esta ficha radica en que el repositorio se distribuye como archivo publico con cinco cuantizaciones independientes (BF16, INT8, INT4, FP8 y FP4) en formato safetensors y compressed-tensors, con soporte declarado para vLLM y decodificacion especulativa mediante multi-token prediction (MTP). El contexto nativo es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN. La licencia declarada es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16, FP8, INT8, INT4, FP4 |
| Idiomas soportados | Multilingue (lista de idiomas concretos no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3.5 y la extiende con comprension nativa de imagen y video. El bloque de 64 capas se organiza en grupos que combinan tres capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con una capa de atencion con compuerta, lo que reduce el coste computacional en contextos largos respecto a un transformer de atencion completa. El modelo incorpora multi-token prediction (MTP), que permite decodificacion especulativa y aumenta el throughput de generacion cuando el runtime lo soporta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo upstream. La derivacion "abliterated" consiste en una modificacion experimental del comportamiento de rechazo del modelo base; la model card no documenta el metodo exacto ni los datos utilizados para dicha modificacion. El repositorio incluye cinco cuantizaciones separadas (BF16, INT8, INT4, FP8, FP4) con un peso total de 139,1 GB, pensadas para seleccionar una sola variante segun el presupuesto de memoria.

## Capacidades

- Generacion de texto, razonamiento y codigo, con profundidad de razonamiento ajustable por peticion (reasoning effort).
- Comprension nativa de imagenes y video: lectura de diagramas tecnicos, documentos y respuesta a preguntas sobre contenido audiovisual.
- Soporte de tool calling / function calling: el modelo puede emitir solicitudes de llamada a herramientas.
- Planificacion de tareas multi-paso y revision de pasos siguientes a partir de los resultados devueltos por herramientas.
- Capacidades multilingues (el modelo base declara soporte multilingue; la lista concreta de idiomas no esta disponible).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Etiquetas think: la model card del upstream menciona control del esfuerzo de razonamiento por peticion, lo que implica modo de razonamiento explicito.
- Entrada multimodal (texto, imagen, video) con salida de texto, codigo o solicitudes de tool call.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (262.144 tokens nativos) y consultar sistemas internos mediante tool calling para resolver incidencias sin perder el hilo de la conversacion.
- Analisis de documentacion tecnica y diagramas: al aceptar imagen como entrada, puede extraer informacion de planos, esquemas de red o diagramas de arquitectura y responder preguntas concretas sobre ellos, integrandose en flujos de ingenieria y soporte.
- Revision de video para monitorizacion: la comprension nativa de video permite resumir grabaciones, detectar eventos descritos en lenguaje natural o generar informes a partir de clips, con la advertencia de validar la salida por la modificacion de rechazo.
- Generacion de codigo en produccion: con soporte de tool calling y MTP para reducir latencia, puede integrarse en pipelines de CI/CD o asistentes de IDE que necesitan ejecutar herramientas y revisar resultados antes de proponer cambios.
- Agentes multi-paso con uso de herramientas: la capacidad de planificar y revisar pasos segun los resultados de herramientas lo hace adecuado para orquestacion de tareas que requieren varias llamadas encadenadas (busqueda, calculo, escritura de ficheros).
- Procesamiento de documentos extensos: con contexto de hasta 1.000.000 tokens usando YaRN, puede analizar contratos, informes o bases de codigo completas en una sola pasada, siempre que la memoria disponible permita cargar el contexto.
- Despliegue en entornos con recursos limitados: las variantes INT4 y FP4 permiten servir el modelo en GPU con menos memoria que la version BF16, a costa de perdida de precision que debe evaluarse por caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (27B denso, sin contar cache KV): aproximadamente 54 GB en BF16; unos 27 GB en FP8/INT8; unos 14-15 GB en INT4/FP4, con sobrecoste adicional por la cache KV, que crece con la longitud de contexto.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 con contexto largo; H100/H200 o A100 40 GB para FP8/INT8; GPU de 24 GB (RTX 4090, L40S) para INT4/FP4 con contextos moderados.
- Cabe en GPU de consumo: si, en variantes INT4/FP4 sobre RTX 4090 (24 GB) o similares, con contexto reducido; no cabe en BF16 en GPU de consumo.
- Opciones de despliegue: vLLM (soportado segun los tags y el formato compressed-tensors), transformers; llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el soporte de MTP y decodificacion especulativa deberia mejorar el throughput frente a decodificacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated (este) | 27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache-2.0 | Hugging Face, 5 cuantizaciones |
| Qwen/Qwen3.8-27B (upstream) | 27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache-2.0 | Hugging Face, oficial |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo upstream del que deriva.

## Limitaciones y advertencias

- La modificacion "abliterated" altera experimentalmente el comportamiento de rechazo del modelo base; la propia model card advierte de que puede cambiar las salvaguardas y recomienda validar salidas y medidas de seguridad antes de usar el modelo.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion, y la modificacion de rechazo puede aumentar la probabilidad de respuestas no filtradas.
- La lista concreta de idiomas soportados no esta disponible; el tag "multilingual" es generico.
- Las capacidades de entrada (imagen, video) y el contexto util dependen de los ficheros, el runtime y la memoria disponibles, segun indica la model card.
- El repositorio es un archivo publico de 139,1 GB con cinco variantes; descargar el repositorio completo es innecesario y debe seleccionarse una sola cuantizacion.
- Es una derivacion no oficial de la comunidad (GCSA-AiLab), no publicada por el equipo de Qwen; no hay garantia de mantenimiento ni de soporte.
- La licencia Apache-2.0 se hereda del upstream; deben cumplirse los terminos del modelo base y la legislacion aplicable.
- Para uso comercial en produccion debe evaluarse de forma independiente la calidad de cada cuantizacion (INT4/FP4 pueden degradar tareas de razonamiento y codigo).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante INT4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8
- Variante FP4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16
- Documentacion tecnica (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md
- Documentacion tecnica (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-zh-CN.md
