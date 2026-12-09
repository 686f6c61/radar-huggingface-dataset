# FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2

## Resumen

Qwen4-35B-A3B-lowmem-NPU2 es un empaquetado del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), adaptado por FastFlowLM para su ejecución en PCs con memoria limitada equipados con NPU AMD XDNA 2. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, distribuidos en 256 expertos enrutados (8 activos por token) más un experto compartido. La innovación de este paquete concreto reside en su estrategia de reparto: los expertos enrutados se ejecutan en CPU desde archivos mapeados en memoria (paginados desde disco), mientras que el resto de componentes (atención, proyecciones Gated DeltaNet, mezcladores de hiperconexión, experto compartido y lm_head) se ejecutan en la NPU.

El paquete emplea el formato propietario `q4nx` de FLM y solo es cargable mediante el runtime FastFlowLM (versión 1.0.16 o superior). Está pensado para máquinas donde los 22,2 GB que fija el paquete completo en la NPU resultan excesivos: este paquete reduce esa cifra a 4,0 GB. El modelo acepta texto e imagen y produce texto, con una ventana de contexto de 128K tokens, modos de esfuerzo de razonamiento configurables y soporte de tool calling.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con capacidades multimodales en hardware de consumo (portátiles con Ryzen AI 300 o Ryzen AI MAX) sin necesidad de GPU dedicada, a costa de una mayor divergencia respecto al modelo BF16 y de un rendimiento inferior en prefill que el paquete completo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, proyecciones Gated DeltaNet, mezcladores de hiperconexión y torre de visión; 40 capas |
| Parametros totales | 35B (aproximado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Expertos enrutados: mezcla IQ3_S, IQ2_S, IQ2_XXS, IQ3_XXS, IQ2_XS, IQ1_M (3,25 bits/peso de media); atención, Gated DeltaNet, hiperconexión, experto compartido y lm_head: Q8_0; embeddings de token: Q5_K; embeddings n-gram: Q8_0; torre de visión: BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM, no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas. Cada capa contiene 256 expertos enrutados de los que se activan 8 por token, más un experto compartido siempre activo, lo que da lugar a unos 3.000 millones de parámetros activos sobre un total de 35.000 millones. La arquitectura incorpora proyecciones Gated DeltaNet, mezcladores de hiperconexión y una torre de visión que permite la entrada de imágenes. El paquete incluye además un fichero de embeddings n-gram (`Qwen4-35B-A3B-engram-Q8_0.gguf_file`, 21,8 GB) que se lee desde disco por token y no se carga en memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card del paquete no los detalla. La innovación técnica destacable de este empaquetado es la separación de cómputo: los expertos enrutados se toman byte a byte del GGUF GSQ-RCO IQ3_XXS publicado por ISTA-DASLab (revisión `44ffdcf`, Apache 2.0), que selecciona el formato de cada tensor para minimizar la pérdida a su tamaño, y se ejecutan en CPU con paginación desde disco; el resto de tensores proviene de `Qwen4-35B-A3B-NPU2` y se ejecuta en la NPU. Esta división permite que las páginas de los expertos sean cache de fichero que el sistema operativo puede liberar bajo presión de memoria.

## Capacidades

- Generación de texto y razonamiento con cuatro niveles de esfuerzo configurables: `off`, `low`, `high` (por defecto) y `xhigh`.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`): acepta entrada multimodal y produce texto.
- Tool calling / function calling integrado.
- Soporte de conversaciones multi-turno con contexto de hasta 128K tokens.
- Capacidades de razonamiento multi-paso y uso como agente.
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Modo de razonamiento con etiquetas think (según la model card del modelo base, no detallado en este paquete).

## Casos de uso

- Asistente conversacional local en portátiles con Ryzen AI: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto ejecutándose íntegramente en la NPU y CPU del equipo, sin GPU dedicada ni conexión a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Análisis de documentos largos con imágenes: gracias a la ventana de 128K y a la torre de visión, puede procesar informes, contratos o manuales que combinen texto y figuras, respondiendo preguntas sobre su contenido. Un prompt de 32K tokens empieza a responder en unos 99 segundos.
- Automatización de tareas con tool calling: integrable en flujos de agente que invoquen APIs o funciones externas, aprovechando el soporte nativo de function calling y los modos de razonamiento configurables para equilibrar latencia y precisión.
- Asistencia de código en local: generación y explicación de código en un entorno de desarrollo sobre hardware de consumo, con la ventaja de mantener el código dentro del equipo.
- Procesamiento por lotes en segundo plano: para tareas donde el throughput no es crítico (clasificación, resumen, extracción de información), el modelo puede ejecutarse con límites de memoria de 10-16 GB manteniendo velocidades de decodificación de 7-14 tokens/s.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar pipelines image-text-to-text en hardware AMD Ryzen AI antes de escalar a infraestructura mayor, usando `flm serve` para exponer el modelo como servicio local.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad y divergencia respecto al modelo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

Divergencia KL respecto a BF16 (47 prompts de chat, matemáticas, código e imagen; greedy; media de log-probabilidades top-20 del primer token de respuesta):

| Paquete | Expertos | `model.q4nx` | KLD |
|---|---|---|---|
| `Qwen4-35B-A3B-NPU2` | Q4_K | 22,2 GB | 0,37 |
| **Este paquete** | GSQ-RCO IQ3_XXS mix | 15,7 GB | 0,88 (1,31 con el motor publicado) |
| (no publicado) | Q3 en todo | 18,1 GB | 0,89 |
| (no publicado) | GSQ-RCO IQ2_S mix | 13,6 GB | 1,12 |

Velocidad en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 16 núcleos, 128 GB), FLM v1.0.16, modo de energía Performance:

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---|---|---|---|---|---|
| Prefill (tokens/s) | 350 | 353 | 338 | 331 | 329 | 324 |
| Decode (tokens/s) | 14,5 | 14,6 | 14,1 | 14,2 | 14,0 | 13,4 |

Otros equipos (sin límite de memoria, `flm bench` 1K / 2K):

| Sistema | Prefill 1K / 2K (tokens/s) | Decode 1K / 2K (tokens/s) | Memoria del servidor |
|---|---|---|---|
| Ryzen AI 9 HX 370, Linux | 239 / 201 | 12,1 / 12,0 | 28 GB |
| Ryzen AI 9 HX 470, Windows | 164 / 162 | 7,5 / 7,3 | 23 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: el paquete requiere un procesador de la serie Ryzen AI 300 o Ryzen AI MAX.
- CPU con soporte AVX-512 VNNI obligatorio.
- Memoria fijada por la NPU: 4,0 GB (frente a 22,2 GB del paquete completo). Tras un prompt de 2K tokens el proceso retiene unos 8,3 GB no liberables (4,0 GB fijados por la NPU más 4,3 GB de memoria de trabajo), además de unos 13,5 GB de cache de fichero correspondientes a expertos y filas n-gram ya accedidos.
- Descarga: 38,4 GB. El paquete completo `qwen4:35b-a3b` ocupa 45,0 GB.
- Rendimiento con límites de memoria (arranque en frío, `flm bench` 1K / 2K):

| Límite de memoria | Prefill 1K / 2K (tokens/s) | Decode 1K / 2K (tokens/s) |
|---|---|---|
| 24 GB | 345 / 311 | 14,3 / 14,2 |
| 16 GB | 301 / 293 | 14,3 / 13,4 |
| 12 GB | 188 / 236 | 9,1 / 8,7 |
| 10 GB | 174 / 230 | 7,7 / 7,1 |

- Arranque: la carga tarda unos 5 segundos. Con la cache de fichero vacía, la primera respuesta corta empieza a los 1,2 segundos y decodifica a unos 11 tokens/s mientras se leen las páginas de los expertos desde disco; una vez cacheadas, 0,3 segundos y 14 tokens/s.
- Prompts largos: un prompt de 32K tokens empieza a responder en unos 99 segundos; uno de 126K tokens, en unos 7,5 minutos (unos 290 tokens/s de prefill); la decodificación se mantiene en torno a 14 tokens/s.
- Despliegue: exclusivamente mediante el runtime FastFlowLM (FLM >= v1.0.16), con los comandos `flm run qwen4-lowmem:35b-a3b` o `flm serve qwen4-lowmem:35b-a3b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo convencionales: el diseño está orientado a NPU AMD con CPU de apoyo, no a GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria NPU | Prefill 2K (tokens/s) | Decode (tokens/s) | Licencia |
|---|---|---|---|---|---|---|
| **Este paquete** | 35B totales / ~3B activos | 128K | 4,0 GB | 353 | 14,6 | Apache 2.0 |
| `Qwen4-35B-A3B-NPU2` | 35B totales / ~3B activos | 128K | 22,2 GB | 735 | 15,0 | Apache 2.0 |
| Qwen4-35B-A3B (base, BF16) | 35B totales / ~3B activos | 128K | no disponible | no disponible | no disponible | Apache 2.0 |

La comparativa con alternativas de otros ecosistemas (por ejemplo, modelos MoE de tamaño similar ejecutables en GPU) no está disponible en la información proporcionada, ya que el paquete solo es compatible con el runtime FLM y hardware AMD Ryzen AI.

## Limitaciones y advertencias

- Formato propietario: los pesos en formato `q4nx` solo se cargan con FastFlowLM; no son portables a otros runtimes.
- Divergencia mayor respecto a BF16 que el paquete completo: KLD de 0,88 (1,31 con el motor publicado) frente a 0,37. Los expertos de 3 bits hacen el modelo más sensible al redondeo.
- Requisitos de hardware estrictos: NPU AMD XDNA 2 y CPU con AVX-512 VNNI; no funciona en otras plataformas.
- Rendimiento en Windows inferior al de Linux en decodificación con expertos en CPU (7,5 frente a 12,1 tokens/s en equipos comparables); el autor indica que hay una corrección en curso.
- La decodificación usa todos los núcleos de CPU para los expertos, por lo que otras cargas de trabajo en el sistema la ralentizan.
- Con poca memoria disponible, el rendimiento cae notablemente: con límite de 10 GB la decodificación baja a 7,1-7,7 tokens/s.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no especificados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los pesos de ISTA-DASLab reutilizados.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente (8 de diciembre de 2026) sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete completo para NPU: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Repositorio ROCm/FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FastFlowLM: https://github.com/ROCm/FastFlowLM/releases
- Sitio web de FastFlowLM: https://fastflowlm.com/
- Documentación de FastFlowLM: https://fastflowlm.com/docs/
- Anuncio de FastFlowLM en AMD: https://www.amd.com/en/blogs/2026/fastflowlm-joins-amd-to-advance-ai-inference.html
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
