# dhorse123/mt_slm_ctx_compress-3b-120k

## Resumen
mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado (LoRA fusionado) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario dhorse123 para la arena de evaluacion "ctx_compress-3b-120k" de Microtensor. Su tarea especifica es compactar la sesion completa de un agente de programacion de hasta 120.000 tokens en un resumen estructurado de nueve encabezados. No es un modelo de proposito general, sino una herramienta de compresion de contexto orientada a pipelines de agentes.

El modelo conserva la arquitectura hibrida GraniteMoE del modelo base de IBM (combinacion de atencion y capas de estado, con mezcla de expertos) y sus 3.191.396.096 parametros en bf16. El repositorio ocupa 6,4 GB y los pesos se distribuyen en formato safetensors, cargables con AutoModelForCausalLM. La licencia es "other", bajo el nombre microtensor-submission, vinculada a los terminos de Microtensor.

Su relevancia es acotada pero concreta: resuelve el problema de la ventana de contexto en agentes de codigo de larga duracion, transformando transcripciones extensas en resumenes manejables. Al derivar de un modelo Apache 2.0 y estar disenado para una arena de evaluacion, sirve como referencia para quien investigue tecnicas de compresion de contexto en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoE hibrida (granitemoehybrid) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (entrada de la tarea de compresion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | other (microtensor-submission) |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde) |
| Metodo de ajuste | LoRA fusionado en los pesos base |
| Precision | bf16 |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura GraniteMoE hibrida del base ibm-granite/granite-4.0-h-micro, que combina mecanismos de atencion con capas de estado (state space) y mezcla de expertos. El ajuste se realizo mediante LoRA, posteriormente fusionado en los pesos base, segun el fichero training/recipe.json incluido en el repositorio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica declarada es la tarea en si: comprimir sesiones de agente de hasta 120.000 tokens en un resumen con nueve encabezados fijos. El repositorio separa los pesos operativos (raiz, cargables con AutoModelForCausalLM) del registro de entrenamiento (directorio training/), que no se puntua en la arena. No se especifican detalles sobre decodificacion especulativa ni optimizaciones de atencion adicionales.

## Capacidades
- Compresion de contexto: transforma transcripciones de sesiones de agente de codigo de hasta 120.000 tokens en un resumen estructurado de nueve encabezados.
- Generacion de texto y resumenes largos, heredada del modelo base Granite.
- Razonamiento sobre codigo y trazas de agente, orientado a la tarea de compactacion.
- Carga directa con AutoModelForCausalLM en bf16.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Compresion de sesiones de agente de programacion: el modelo toma una transcripcion de hasta 120.000 tokens y la reduce a un resumen de nueve encabezados, permitiendo que un agente posterior opere con contexto manejable sin perder el hilo de la tarea.
- Memoria persistente de agentes de larga duracion: integrado como paso de postprocesamiento al cerrar una sesion, genera un resumen que se inyecta como contexto inicial en la siguiente interaccion.
- Evaluacion en la arena ctx_compress-3b-120k de Microtensor: sirve como referencia para comparar tecnicas de compresion de contexto entre modelos.
- Investigacion sobre compresion de contexto: al ser un ajuste LoRA fusionado sobre un base Apache 2.0, permite analizar el efecto del ajuste en tareas de resumen estructurado.
- Reduccion de costes de inferencia en pipelines de agentes: al condensar el historial, se disminuye el numero de tokens enviados a modelos mayores en cada turno.
- Generacion de informes de sesion para auditoria: el resumen de nueve encabezados puede almacenarse como registro estructurado de lo ocurrido en una sesion de codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas memoria para el contexto; con 120.000 tokens de entrada el coste de KV cache es elevado y requiere GPU de gran memoria.
- GPU recomendadas: A100 80 GB o H100 para contextos completos de 120.000 tokens; GPU consumer de 24 GB (RTX 4090) pueden alojar los pesos pero no el contexto maximo.
- Cabe en GPU consumer para contextos cortos o con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: carga con AutoModelForCausalLM de Transformers; vLLM, llama.cpp u Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | 120.000 tokens (entrada) | Compresion de contexto | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Modelos de resumen genericos (p. ej. variantes de 3 B) | ~3 B | variable | Resumen | variable | Hugging Face |

La comparativa con alternativas especificas de compresion de contexto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo especializado: no esta pensado para uso general fuera de la tarea de compresion de contexto.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Granite.
- Riesgo de alucinacion: presente en cualquier modelo generativo; en resumenes de sesiones largas puede omitir o distorsionar detalles.
- Limitacion de contexto: la ventana de 120.000 tokens es el maximo de entrada de la tarea; superarlo requiere truncado.
- Idiomas soportados: no declarados, lo que impide garantizar calidad multilingue.
- Licencia: "other" bajo microtensor-submission, con terminos en microtensor.cloud/terms; revisar antes de uso comercial, ya que el base es Apache 2.0 pero el ajuste impone condiciones adicionales.
- Madurez: 7 descargas y 0 likes, sin benchmarks publicados; no recomendable para produccion sin evaluacion propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dhorse123/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia: https://www.microtensor.cloud/terms
