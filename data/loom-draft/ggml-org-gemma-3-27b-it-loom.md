# loom-draft/ggml-org-gemma-3-27b-it-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom para el checkpoint GGUF `gemma-3-27b-it-Q4_K_M.gguf` de Gemma 3 27B Instruct, publicado por el equipo `ggml-org`. El paquete lo genera la herramienta `loom-port` (sin intervención de un LLM) y lo distribuye el usuario `loom-draft` bajo licencia MIT, con el objetivo de ejecutar el modelo sobre GPUs AMD concretas: la APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

Loom es un runtime alternativo a llama.cpp que compila los pesos a programas `.loom` y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El interés del paquete está en ofrecer una vía de inferencia nativa para hardware AMD que habitualmente queda fuera del soporte optimizado de CUDA, con un preset de contexto de 113.664 tokens por petición y 4 peticiones concurrentes.

El modelo subyacente, Gemma 3 27B Instruct, es un transformer denso de Google DeepMind con capacidades multimodales (entrada de imagen) y ventana de contexto larga. Conviene subrayar que este paquete Loom no soporta entrada de imagen, no implementa tool calling ni modo de razonamiento, y que las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir para esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), empaquetado como programas Loom generados desde GGUF |
| Parametros totales | 27 mil millones (modelo base Gemma 3 27B) |
| Parametros activos | no aplicable (modelo denso, no MoE) |
| Longitud de contexto | 113.664 tokens por petición (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (único checkpoint incluido) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (paquete Loom); el modelo base Gemma 3 se rige por los términos de Google |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| API | Estilo OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Version del runtime | `hrx-loom[hf]==0.2.0` |

## Arquitectura y entrenamiento

El paquete no entrena nada: toma el GGUF `gemma-3-27b-it-Q4_K_M.gguf` sin modificarlo y lo traduce a programas `.loom` mediante `loom-port`. El resultado son kernels generados específicamente para las arquitecturas AMD gfx1151 y gfx1201, más un `llm_config.json` con la configuración de la que se derivaron los programas, un `tokenizer.json` y un `model.json` con los hashes sha256 de los ficheros de origen que verifica `loom-fetch`.

El modelo subyacente es un transformer denso de 27.000 millones de parámetros de la familia Gemma 3, con atención de ventana deslizante y contexto largo, y con un proyector visual para entrada de imagen en su versión original. En este paquete el proyector no se aprovecha, ya que Loom no soporta entrada de imagen. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO en la documentación consultada. La innovación técnica del paquete es el propio pipeline de generación de kernels: `loom-port` produce código de dispositivo sin un LLM en el bucle, y el runtime admite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y precarga de pesos en host (`--parameter_mode=preload`).

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 113.664 tokens por petición, adecuada para documentos largos.
- Hasta 4 peticiones concurrentes con consistencia verificable (puerta `consistency`).
- Muestreo configurable (temperature, top_k, seed), aunque la model card marca el estado de muestreo como "no determinado".
- Lectura de logits en host (`llm.logits`) para inspección de distribuciones.
- Sin soporte de tool calling ni function calling (marcado como "not applicable").
- Sin modo de razonamiento ni etiquetas think (marcado como "not applicable").
- Sin decodificación especulativa (marcado como "not applicable").
- Sin entrada de imagen, aunque el modelo Gemma 3 original la soporte.
- Sin entrada ni salida de audio.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional autoalojado sobre hardware AMD: el paquete permite servir Gemma 3 27B en una APU Strix Halo o en una R9700 sin depender de CUDA, usando `loom-serve` y un endpoint compatible con OpenAI.
- Procesamiento de documentos largos: con 113.664 tokens de contexto por petición se pueden resumir contratos, informes o expedientes completos en una sola llamada, sin troceado.
- Sustitución de un endpoint OpenAI en prototipos: al exponer `/v1/chat/completions`, los clientes existentes pueden apuntar a `http://127.0.0.1:8080` cambiando solo la URL base.
- Laboratorio de evaluación de runtimes: útil para comparar el comportamiento de Loom frente a llama.cpp sobre el mismo GGUF, con puertas de corrección (`golden`, `compare`, `logits`) diseñadas para detectar divergencias token a token.
- Despliegue en estaciones de trabajo con GPU AMD profesionales: la R9700 de 32 GB permite mantener el modelo Q4_K_M residente y atender hasta 4 conversaciones concurrentes.
- Generación de texto por lotes en local: con `--pool_backing=fixed` y precarga de pesos se puede mantener un servicio estable para tareas de redacción, clasificación o extracción sobre textos largos.
- Entorno de desarrollo sin conectividad: al materializarse los ficheros con `loom-fetch`, el paquete puede replicarse en máquinas aisladas tras la descarga inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo y para Radeon AI PRO R9700 "no se han vuelto a medir" para esta versión del paquete, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en ambas GPUs.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 27B ocupa del orden de 16-17 GB en pesos; a ello hay que sumar la caché KV para 113.664 tokens de contexto, que puede ser considerable y que el preset gestiona con un pool de memoria fijo.
- GPU objetivo declaradas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), esta última con memoria unificada.
- No se documenta soporte para GPUs NVIDIA, Apple Silicon ni ROCm sobre otras arquitecturas en esta ficha.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas dentro de este paquete, aunque llama.cpp se usa como referencia de corrección.
- Concurrencia máxima configurada: 4 peticiones.
- Latencia y throughput: no disponibles; las filas de rendimiento de la model card están pendientes de remedición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este paquete (Gemma 3 27B IT Q4_K_M en Loom) | 27B densos | 113.664 tokens | `.loom` + GGUF de origen | MIT (paquete) | AMD gfx1151, gfx1201 |
| `ggml-org/gemma-3-27b-it-GGUF` | 27B densos | según runtime | GGUF | términos de Gemma 3 | CPU, CUDA, Metal, ROCm vía llama.cpp |
| Gemma 3 27B IT en llama.cpp | 27B densos | según configuración | GGUF | términos de Gemma 3 | amplio soporte de backends |

La comparación relevante es de empaquetado y runtime, no de modelo: el checkpoint es idéntico al GGUF de `ggml-org`, y la diferencia estriba en el soporte nativo de Loom para GPUs AMD concretas y en las puertas de corrección frente a llama.cpp. No se dispone de datos de rendimiento comparado para cuantificar la diferencia.

## Limitaciones y advertencias

- Sin evidencia de corrección: todas las puertas de la model card figuran como no remedidas, por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Sin benchmarks de rendimiento: no se puede afirmar que Loom sea más rápido o más lento que llama.cpp en este paquete.
- Sin tool calling, sin modo de razonamiento y sin decodificación especulativa: no apto para pipelines de agentes que dependan de function calling.
- Sin entrada de imagen, pese a que el modelo Gemma 3 la soporta en su versión original.
- El estado del muestreo aparece como "no determinado", lo que introduce incertidumbre sobre la reproducibilidad de la generación.
- Licencia del paquete MIT, pero el modelo base Gemma 3 se rige por los términos de uso de Google; conviene revisar las condiciones de uso comercial del modelo subyacente antes de producción.
- Soporte limitado a dos GPUs AMD concretas; no hay información sobre otras arquitecturas.
- Riesgo de alucinación y sesgos: inherentes al modelo Gemma 3 27B; no se documentan evaluaciones específicas en este paquete.
- Repositorio con 0 descargas, 0 likes y tamaño de 0,0 GB en el momento de la consulta: señales de un paquete recién publicado y sin validación comunitaria.
- El contexto de 113.664 tokens por petición con 4 peticiones concurrentes implica un consumo de memoria KV elevado que debe dimensionarse con el pool fijo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-27b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-27b-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
