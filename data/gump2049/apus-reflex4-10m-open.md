# gump2049/APUS-Reflex4-10M-Open

## Resumen

APUS-Reflex4-10M-Open es un modelo multimodal de tipo image-text-to-text publicado por el usuario gump2049 en Hugging Face, derivado mediante fine-tuning del modelo base Qwen/Qwen4-35B-A3B. Segun la model card, se trata de un modelo de agente multimodal con arquitectura Sparse MoE de 35B-A3B que combina un backbone compartido con optimizaciones quirurgicas por capas: proyecciones de decision en las capas 28-39, una cabeza de decision Transformer de 64M parametros con un bucle latente de seis ranuras y un selector de memoria dispersa APUS-2KV sobre todas las capas de atencion global.

El modelo esta disenado para agentes autonomos locales: lee texto, una captura de pantalla o seis fotogramas visuales ordenados y devuelve probabilidades calibradas sobre opciones sin generar tokens de cadena de pensamiento (zero CoT), ademas de recuperar evidencia en contextos de hasta 10M tokens mediante APUS-HASA y APUS-FlashKV. Su relevancia actual radica en que propone un enfoque de memoria escalable y decision instantanea sobre un backbone MoE ya existente, sin reentrenamiento completo.

Los metadatos del Hub indican 57.240.558.390 parametros totales en los pesos completos, un tamano de repositorio de 114,7 GB, licencia Apache 2.0 e idiomas ingles y chino. A fecha de la consulta registra 138 descargas y 22 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE multimodal (base Qwen4-35B-A3B) con cabeza de decision Transformer de 64M y bucle latente de 6 ranuras; capas 28-39 optimizadas; selector de memoria dispersa APUS-2KV en capas de atencion global |
| Parametros totales | 57.240.558.390 (metadatos del Hub); la model card describe el backbone como 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B del backbone Qwen4-35B-A3B) |
| Longitud de contexto | 1M nativo, escalable hasta 10M mediante APUS-HASA y APUS-FlashKV; generacion corta y decisiones nativas por defecto en 8.192 tokens, configurable hasta 65.536 |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 segun la model card) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un backbone Sparse MoE multimodal de 35B parametros totales y 3B activos. Sobre ese backbone, la model card describe una optimizacion "quirurgica" por capas en lugar de un reentrenamiento completo: se entrenan proyecciones de decision dedicadas en las capas 28-39, una cabeza de decision Transformer de 64M parametros con un bucle latente de seis ranuras (request-local) y un selector de memoria dispersa heterogeneo APUS-2KV aplicado a todas las capas de atencion global. El objetivo declarado es preservar el razonamiento general, las capacidades multimodales y de codigo del backbone mientras se anaden decisiones probabilisticas instantaneas y memoria de 10M tokens.

La inferencia de decision admite tres profundidades: `depth=1` para puntuacion inmediata y `depth=2` o `depth=3` para que la cabeza de decision revise evidencia en las seis ranuras latentes y actualice las puntuaciones sin generar tokens de razonamiento. El servicio usa `depth=3` por defecto y la model card advierte de que pasadas adicionales pueden convertir respuestas correctas en incorrectas. Para la memoria, APUS-HASA emplea el selector APUS-2KV para identificar el historial relevante de forma independiente por cada cabeza KV; mas alla de la ventana nativa de 1M, APUS-FlashKV escribe los bloques KV originales en BF16 a NVMe durante el prefill, consulta primero la cache en RAM y recupera de SSD los bloques ausentes. A longitud maxima, esto evita tener que mantener unos 200 GiB de datos KV integramente en memoria de GPU. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto general: seguir instrucciones, responder preguntas y escribir codigo mediante el backbone multimodal compartido.
- Decisiones instantaneas: seleccionar una opcion y devolver probabilidades calibradas en una sola pasada mediante la cabeza de decision de 64M parametros, sin tokens de cadena de pensamiento.
- Razonamiento latente: bucle latente de seis ranuras que revisa evidencia y recalcula puntuaciones en T2 y T3.
- Decisiones multimodales: puntuar texto, una captura de pantalla o seis fotogramas visuales ordenados con el modulo de decision compartido.
- Memoria escalable: recuperacion de evidencia en contextos de texto de hasta 10M tokens con APUS-HASA y APUS-FlashKV.
- Contexto largo: ventana nativa de 1M tokens, con 8.192 tokens por defecto para generacion corta y decisiones nativas, configurable hasta 65.536.
- Capacidades multilingues limitadas a ingles y chino.
- La model card no menciona soporte explicito de tool calling ni function calling; no disponible como capacidades confirmadas.

## Casos de uso

- Agentes autonomos locales: el modelo puede puntuar opciones de accion sobre una captura de pantalla o seis fotogramas ordenados y devolver probabilidades calibradas en una sola pasada, lo que permite bucles de control de agente sin gastar tokens en cadenas de pensamiento.
- Analisis de documentos extensos: con hasta 10M tokens de contexto via APUS-HASA y APUS-FlashKV, es adecuado para preguntas sobre corpus muy largos (por ejemplo, expedientes o repositorios de documentacion) donde la evidencia relevante esta dispersa.
- Revision de evidencia con razonamiento latente: en tareas de decision sensible (clasificacion de incidencias, triaje de tickets), ejecutar con `depth=2` o `depth=3` permite revisar evidencia y recalibrar probabilidades sin emitir razonamiento textual.
- Evaluacion multimodal de interfaces: al aceptar una captura o seis fotogramas ordenados, puede usarse para decidir estados de UI o el siguiente paso en un flujo visual, integrnadose en pipelines de test de interfaces.
- Asistentes de codigo y software engineering: el backbone Qwen4-35B-A3B conserva generacion de codigo e instrucciones; la model card cita DeepSWE v1.1 en su evaluacion, por lo que es aplicable a tareas de desarrollo asistido.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana nativa de 1M tokens y a la recuperacion de historial relevante por cabeza KV.
- Clasificacion y enrutado de bajo coste: decisiones instantaneas con `depth=1` devuelven probabilidades calibradas para enrutar peticiones o clasificar contenido sin generar texto.

## Benchmarks y rendimiento

La model card publica resultados agregados y graficos de referencia (no tablas numericas completas):

| Benchmark | Resultado | Notas |
|---|---|---|
| Media de 6 benchmarks de contexto largo | 69,9% (#1) | Media con igual peso de seis pruebas de razonamiento, recuperacion, comprension y memoria |
| AA-LCR | 81,0% | Contexto largo |
| GPQA-Diamond | 87,4% | Razonamiento |
| CharXiv RQ | No disponible (solo grafico) | Comprension multimodal |
| VideoIndex 224K | No disponible (solo grafico) | Video/contexto largo |
| DeepSWE v1.1 | No disponible (solo grafico) | Ingenieria de software |

Los benchmarks B y C (razonamiento, comprension multimodal, coding y agentes, con evaluacion pareada 1:1) se presentan unicamente como imagenes en la model card, sin cifras textuales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica "Quick Start 96GB+ GPU". Con pesos BF16 y un repositorio de 114,7 GB, se necesita al menos un nodo con 96 GB o mas de memoria de GPU; no se publican cifras de VRAM para cuantizaciones alternativas.
- Memoria KV: a longitud maxima de 10M, APUS-FlashKV evita mantener unos 200 GiB de datos KV integramente en GPU, descargandolos a NVMe durante el prefill.
- GPU recomendadas: no disponible de forma explicita; por el requisito de 96 GB+ encajan GPU de clase servidor (A100 80GB en configuraciones multi-GPU, H100 80GB/96GB). No se indica compatibilidad con RTX 4090.
- Cabe en GPU de consumo: no, segun el requisito de 96 GB+.
- Opciones de despliegue: la model card menciona que la descarga incluye todos los pesos y el runtime de serving propio, con una guia de despliegue y API (docs/GUIDE.md). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-Reflex4-10M-Open | 57,24B totales / 3B activos (metadatos Hub) | 1M nativo, hasta 10M | 69,9% media en 6 benchmarks de contexto largo; 81,0% AA-LCR; 87,4% GPQA | Apache 2.0 | Hugging Face (gump2049) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |
| Alternativas de 35B-A3B multimodal con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona una evaluacion frente a otros tres modelos en cinco benchmarks, pero no nombra esos modelos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: la model card no cuantifica el riesgo; advierte de que pasadas adicionales del bucle latente (depth) pueden convertir respuestas correctas en incorrectas.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Contexto: las preguntas sobre documentos y las decisiones largas usan solo texto; cada peticion arranca con contexto nuevo (sin persistencia entre peticiones). La calidad de recuperacion depende del documento y la tarea. La generacion corta y las decisiones nativas usan 8.192 tokens por defecto, configurable hasta 65.536.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de produccion, ya que los metadatos no la detallan.
- Caveat de produccion: el requisito de 96 GB+ de GPU y el acceso a NVMe para el modo de 10M tokens implican infraestructura de servidor; no hay datos publicados de latencia ni throughput.
- Inconsistencia de metadatos: la model card describe un backbone 35B-A3B mientras los metadatos del Hub reportan 57,24B parametros totales; conviene verificar el layout de pesos antes de desplegar.
- Repositorio de autor independiente (gump2049) con 138 descargas y 22 likes a fecha de consulta: madurez limitada y sin datos publicados de benchmarks numericos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex4-10M-Open
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de despliegue y API (referenciada en la model card): https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/docs/GUIDE.md
- README en chino (referenciado en la model card): https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/README_zh.md
- Licencia (referenciada en la model card): https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/LICENSE
