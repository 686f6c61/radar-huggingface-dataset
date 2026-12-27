# JackAgentLead/Jack-v.3-Sub-Agent-MTP-GGUF

## Resumen

Jack-v.3-Sub-Agent-MTP es una adaptación en formato GGUF de un modelo de razonamiento de 27B orientado a flujos agénticos, publicada por el usuario independiente JackAgentLead (Jonathan Michael Langford, "Jack Kernel") el 23 de diciembre de 2026. El modelo deriva del checkpoint base Qwen/Qwen3.8-27B y de una versión cuantizada en ternario del mismo (prism-ml/Ternary-Bonsai-2.5-27B-GGUF), y añade una capa de predicción multi-token (MTP) más ajustes específicos sobre la plantilla de chat y sobre la proyección de salida.

El problema que aborda es concreto: según el propio autor, los modelos de razonamiento cuantizados agresivamente (2-3 bits) mantienen métricas de perplejidad aceptables bajo *teacher forcing*, pero degradan su comportamiento en bucles cerrados de agente, entrando en espirales de autoduda ("Wait... Actually... Let me reconsider...") y rompiendo protocolos de *tool calling* en conversaciones multi-turno. La propuesta consiste en una plantilla de chat "lean" sin etiquetas literales de razonamiento y en un reescalado de filas de `output.weight` (14 de 248.320 filas, el 0,0056%) para estabilizar los tokens de bifurcación de control.

Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento con capacidades de visión y *tool calling* en GPUs de consumo mediante llama.cpp, con un repositorio de 8,8 GB y licencia Apache 2.0. Conviene señalar, no obstante, que se trata de un artefacto de autor individual, con 517 descargas y 1 *like* en el momento de la consulta, y sin resultados de benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de predicción multi-token (MTP), derivado de Qwen/Qwen3.8-27B y de prism-ml/Ternary-Bonsai-2.5-27B-GGUF |
| Parametros totales | No disponible (la model card menciona "27B" en el nombre del modelo base, pero no se publican recuentos verificados del artefacto) |
| Parametros activos | No aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | El autor reporta pruebas con un límite de 256.000 tokens y 20 concurrencias |
| Tipos de cuantizacion | GGUF; el artefacto evaluado se describe como cuantización agresiva de ~2,25 bits por peso en la proyección de salida, con caché KV en Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); 866 tensores, 49 pares KV, 1 capa MTP, 7,37 GiB en el artefacto validado; tamaño total del repositorio 8,8 GB |
| Pipeline | image-text-to-text (incluye codificador de visión y proyector multimodal) |
| Hiperparámetros recomendados | Repeat penalty 1.1, top_k 20, MTP máx. 2, MTP mín. 0 |

## Arquitectura y entrenamiento

El modelo es un derivado GGUF de un transformer de ~27B parámetros con soporte de visión (pipeline `image-text-to-text`, con codificador visual y proyector multimodal que el autor indica que deben cargarse junto al modelo). Sobre la arquitectura base añade una capa MTP (*multi-token prediction*), que permite decodificación especulativa de hasta 2 tokens adicionales por paso según la configuración recomendada (MTP máx. 2, MTP mín. 0). El artefacto validado por el autor contiene 866 tensores y 49 pares de capas KV.

No se documenta en la información disponible el proceso de entrenamiento: no hay cifras de tokens, composición del dataset, ni confirmación de RLHF o DPO más allá de una referencia genérica a que los tokens de flujo de control se aprenden durante el post-entrenamiento con RL. Lo que sí se describe en detalle es una intervención posterior, de calibración y sin reentrenamiento, sobre el modelo cuantizado: (1) una plantilla de chat "lean" que elimina etiquetas de control literales del texto en prosa y la narración previa de turnos de herramienta; y (2) el ajuste de escala a nivel de bloque en FP16 sobre 14 de 248.320 filas de `output.weight` (0,0056%). El autor hipotetiza que los tokens de bifurcación de flujo de control (los equivalentes a "Wait", "Actually", "Let", "Hmm", "reconsider") concentran un poder de dirección desproporcionado dentro del razonamiento y son especialmente sensibles a la cuantización. El estudio reportado es un diseño 2x2 de 5 brazos con 3 semillas (6, 523, 911), 15 ejecuciones por brazo, top_k = 20 y max_tokens = 32.768: el brazo combinado (plantilla lean + filas ajustadas) obtuvo 15/15 aprobados, 49.972 tokens de razonamiento, 0 fugas de prosa en turnos de herramienta, 0 llamadas *stub* y 0 *timeouts*, frente a 14/15 y 10 fugas del base sin cambios y 13/15 con 79.572 tokens de razonamiento del brazo solo-plantilla.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte explícito de modo de razonamiento activado y desactivado.
- Razonamiento de largo horizonte con bloques de pensamiento extensos (el autor reporta decenas de miles de tokens de razonamiento por sesión).
- *Tool calling* / *function calling*: orientado a protocolos multi-turno con llamadas encadenadas y dependencias entre herramientas.
- Comportamiento agéntico: ejecución de subagentes, orquestación con múltiples concurrencias (20 simultáneas reportadas) y coordinación a través de MCP (*Model Context Protocol*).
- Capacidades de visión y texto-imagen a texto mediante el codificador de visión y el proyector multimodal incluidos.
- Decodificación especulativa mediante la capa MTP (hasta 2 tokens).
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Configuración determinista de muestreo recomendada por el autor (repeat penalty 1.1, top_k 20).

## Casos de uso

- Orquestación de subagentes en local: el modelo está diseñado explícitamente para tareas de subagente con MTP activado y un límite de contexto amplio (hasta 256K reportados), lo que permite mantener el estado completo de una sesión agéntica sin truncar el historial de herramientas.
- Automatización de pipelines MCP: su corrección de plantilla y el ajuste de filas de salida apuntan a eliminar fugas de narración en prosa y llamadas *stub* en turnos de herramienta, el fallo típico de este tipo de modelos cuantizados en integraciones reales.
- Agente de análisis de documentos con imágenes: al cargar el proyector multimodal, puede recibir capturas de pantalla, diagramas o facturas junto a instrucciones de texto y devolver resultados estructurados vía *tool calling*.
- Inferencia en GPU de consumo: con un artefacto de 7,37 GiB y caché KV en Q4, el autor reporta sesiones con 20 concurrencias a 256K de contexto en 16 GB de VRAM, lo que habilita despliegues locales donde no hay acceso a A100/H100.
- Asistencia de código con razonamiento y herramientas: combinación de modo de razonamiento activado y llamadas a funciones para editar ficheros, ejecutar tests o consultar documentación en un bucle controlado.
- Integración en pipelines CI/CD como validador agéntico: puede revisar artefactos, ejecutar herramientas y resumir hallazgos con un protocolo de turnos múltiples estable.
- Investigación sobre cuantización: el repositorio documenta una metodología reproducible de aislamiento de fallos por cuantización (calibración de filas de `output.weight`, semillas fijas) útil como referencia experimental.

## Benchmarks y rendimiento

La model card incluye únicamente un resultado de carácter humorístico, "Trust Me, Bro: 110%", que no constituye un benchmark. No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K ni equivalentes). Los únicos datos numéricos son los del experimento interno del autor sobre protocolo agéntico:

| Brazo experimental | Tasa de aprobado | Tokens de razonamiento | Fugas de prosa en tool-turn | Llamadas stub | Timeouts |
|---|---|---|---|---|---|
| Plantilla lean + 14 filas ajustadas | 15/15 (100,0%) | 49.972 | 0 | 0 | 0 |
| Base sin cambios (xhigh) | 14/15 | 50.944 | 10 | no disponible | no disponible |
| Solo plantilla lean (0 filas ajustadas) | 13/15 | 79.572 | 0 | no disponible | no disponible |

Condiciones: 3 semillas (6, 523, 911), 15 ejecuciones por brazo, top_k = 20, max_tokens = 32.768. No se especifican las tareas exactas ni el criterio de aprobado, por lo que estos números no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta éxito con 16 GB de VRAM usando caché KV en Q4 y 20 concurrencias a 256.000 tokens de contexto; el artefacto GGUF validado ocupa 7,37 GiB en disco, aunque el repositorio completo mide 8,8 GB.
- GPU recomendadas: no se listan modelos específicos en la documentación. Por el rango de VRAM reportado (16 GB), cabe en GPUs de consumo de gama alta; un despliegue más holgado requeriría GPUs de 24-48 GB o superiores, si bien no hay datos publicados al respecto.
- Cabe en GPU de consumo: sí, según el reporte del autor en el rango de 16 GB (no se indica el modelo concreto de GPU).
- Opciones de despliegue: llama.cpp (librería declarada), con los artefactos GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de concurrencia es la mención de 20 sesiones simultáneas en 16 GB de VRAM en las pruebas del autor.
- Debe cargarse el proyector multimodal incluido para disponer de las capacidades de visión completas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jack-v.3-Sub-Agent-MTP (este) | 27B (según nombre del base; sin verificar) | 256K en pruebas del autor | Apache 2.0 | Hugging Face, 517 descargas, 1 like | Ajuste agéntico sobre GGUF cuantizado; sin benchmarks públicos |
| Qwen/Qwen3.8-27B (base declarado) | 27B | no disponible | no disponible | Hugging Face | Checkpoint original del que deriva; sin datos en esta ficha |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base declarado) | 27B en ternario | no disponible | no disponible | Hugging Face | Variante cuantizada ternaria de referencia usada por el autor |
| Alternativas de 27B con visión y tool calling | no disponible | no disponible | no disponible | no disponible | No se han facilitado datos de modelos comparables adicionales |

## Limitaciones y advertencias

- Licencia: el autor declara Apache 2.0, pero ambos modelos base aparecen listados con "no disponible" en cuanto a licencia en la información proporcionada; conviene verificar la compatibilidad de licencias de los derivados antes de un uso comercial.
- Ausencia de benchmarks: los únicos resultados publicados son un experimento interno del autor no auditable, con criterios de evaluación no definidos; no hay MMLU, HumanEval ni cifras comparables.
- Cuantización agresiva: el propio documento reconoce que el modelo base opera alrededor de 2,25 bits por peso en la proyección de salida, con el riesgo consiguiente de degradación en reconocimiento, conocimiento factual y precisión numérica.
- Riesgo de alucinación: no se evalúa en la model card; en modelos de razonamiento cuantizados a este nivel el riesgo es elevado en tareas factuales.
- Comportamiento en bucles abiertos: el autor documenta explícitamente espirales de autoduda y fallos de protocolo de herramienta en el base cuantizado; aunque declara mitigarlos, las mitigaciones no están validadas de forma independiente.
- Soporte multilingüe no especificado; no hay garantías de calidad fuera del inglés.
- Artefacto de autor individual: 517 descargas y 1 like, publicaciones muy recientes (23-27 de diciembre de 2026), sin revisión comunitaria ni mantenimiento verificado.
- Dependencia de la plantilla de chat: el rendimiento reportado depende de usar la plantilla lean concreta (SHA-256 3103d9d3f834b75a); sustituirla por la plantilla estándar puede reintroducir los fallos descritos.
- Los hiperparámetros recomendados (repeat penalty 1.1, top_k 20, MTP 0-2) son específicos; otros valores no están validados.
- La configuración de contexto a 256K requiere caché KV cuantizada en Q4, lo que puede afectar a la calidad en contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackAgentLead/Jack-v.3-Sub-Agent-MTP-GGUF
- Repositorio GitHub del proyecto (Jack Kernel): https://github.com/mlangford75-lgtm/Jack-Kernel
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base cuantizado declarado: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
