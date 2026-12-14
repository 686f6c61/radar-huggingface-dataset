# Bhangeri/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de vision publicado bajo el identificador Bhangeri/Qwen3.8-27B en Hugging Face. Segun la model card, forma parte de la familia Qwen y se presenta como la generacion mas capaz de la serie de modelos abiertos Qwen hasta la fecha, construida sobre la base arquitectonica de Qwen3.5. El modelo tiene 27.781.427.952 parametros (aproximadamente 27B), una dimension oculta de 5120 y 64 capas, y esta disenado como un modelo denso (no MoE) de despliegue compacto.

El modelo es nativo vision-lenguaje: comprende imagenes y videos, e incorpora control flexible del modo de razonamiento (thinking mode activado por defecto, desactivable por peticion, con ajuste de profundidad mediante `reasoning_effort` y retencion de contexto de razonamiento historico mediante `preserve_thinking`). La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000.

La relevancia de esta ficha es limitada por la escasez de informacion verificable: el repositorio registra 0 descargas y 1 like, fue creado y actualizado el mismo dia (2026-12-13) y no se dispone de idiomas soportados declarados ni de resultados de benchmarks completos en la informacion proporcionada. La model card incluye referencias a servicios y comparativas que no pueden contrastarse con fuentes independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; layout hibrido Gated DeltaNet + Gated Attention |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal con codificador de vision, con un layout hibrido poco habitual: 16 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention, cada una acompanada de su FFN. La Gated DeltaNet utiliza 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention emplea 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. La FFN tiene dimension intermedia de 17.408. El embedding de tokens y la salida LM son de 248.320 (con padding). Incluye Multi-Token Prediction (MTP) entrenado con multiples pasos.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento, segun la model card. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona mejoras en tareas agenticas de largo horizonte, planificacion autonoma y manejo de retroalimentacion del entorno, pero no detalla los metodos de alineacion empleados.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (thinking mode activado por defecto, desactivable por peticion).
- Ajuste de profundidad de razonamiento mediante el parametro `reasoning_effort`.
- Retencion de contexto de razonamiento de mensajes historicos mediante `preserve_thinking`.
- Comprension nativa de imagenes y videos, incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Codigo y tareas de terminal agentico (se menciona Terminal Bench 2.1 en la model card).
- Planificacion autonoma y ejecucion de tareas multi-paso de largo horizonte con manejo de retroalimentacion del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares (segun la model card).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos de ventana, manteniendo el hilo de la conversacion y recuperando informacion de mensajes previos.
- Analisis de documentos tecnicos con componentes visuales: su codificador de vision permite procesar diagramas STEM, tablas y documentos escaneados, combinando la comprension visual con el razonamiento textual para extraer conclusiones.
- Generacion de codigo en produccion: la model card declara mejoras en coding y tareas de terminal agentico, lo que lo hace adecuado para integrarse en pipelines de desarrollo asistido y automatizacion de tareas de terminal.
- Agentes autonomos de largo horizonte: con planificacion autonoma y manejo de retroalimentacion del entorno, puede encadenar pasos multi-etapa en entornos controlados, ajustando el plan segun los resultados intermedios.
- Analisis de video de larga duracion: el soporte de videos de hasta una hora permite resumir, indexar o extraer eventos de grabaciones extensas en aplicaciones de vigilancia, formacion o auditoria.
- Investigacion asistida: el modo de razonamiento configurable permite ajustar la profundidad del analisis segun la complejidad de la consulta, desde respuestas rapidas hasta razonamientos extendidos.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0 y pesos en safetensors, puede servirse con vLLM, SGLang o TokenSpeed en entornos con GPUs de capacidad media-alta.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados que compara Qwen3.8-27B con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorias (Coding, entre otras). Sin embargo, en la informacion proporcionada la tabla aparece truncada: solo se muestra la fila "Agentic terminal coding - Terminal Bench 2.1 (Terminus)" sin los valores numericos correspondientes, y el resto de filas no estan disponibles. No se pueden presentar cifras concretas sin inventar datos.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Resto de benchmarks | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano (27B parametros), los pesos en precision completa (BF16) ocuparian aproximadamente 55,6 GB (coincide con el tamano del repo), por lo que se requiere al menos una GPU de 80 GB o varias GPUs para inferencia sin cuantizar.
- GPU recomendadas: no disponible de forma explicita. Por tamano, serian necesarias A100 80GB, H100 80GB o configuraciones multi-GPU; las GPUs consumer (RTX 4090 de 24 GB) no podrian alojar los pesos en BF16 sin cuantizacion.
- Cabe en consumer GPU: no en precision completa; con cuantizacion agresiva (no confirmada para este modelo) podria requerir multiples GPUs consumer.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (segun la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card menciona explicitamente los siguientes modelos como comparables, aunque sin datos numericos utilizables en la informacion proporcionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B | 262.144 nativos (hasta 1M) | apache-2.0 | Hugging Face (transformers) |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | ~30B | no disponible | no disponible | no disponible |
| Opus4.6 Max | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como modelo generativo, es susceptible de producir contenido incorrecto, especialmente en tareas de razonamiento extendido.
- Limitaciones de contexto o idioma: la longitud de contexto nativa es de 262.144 tokens, pero la extension hasta 1.000.000 se presenta como capacidad del servicio alojado Qwen Cloud, no necesariamente del checkpoint local. Los idiomas soportados no estan declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos exactos del repositorio y de los componentes derivados (codificador de vision, tokenizer).
- Caveats para produccion: el repositorio tiene 0 descargas y 1 like, creado y actualizado el mismo dia, lo que sugiere falta de validacion comunitaria. La model card referencia servicios (Qwen Cloud) y comparativas (Opus4.6 Max, Muse Glimmer-30B) que no pueden contrastarse con fuentes independientes. La tabla de benchmarks aparece truncada en la informacion disponible. No se detallan metodos de alineacion ni composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bhangeri/Qwen3.8-27B
- Qwen Cloud (servicio alojado mencionado): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
