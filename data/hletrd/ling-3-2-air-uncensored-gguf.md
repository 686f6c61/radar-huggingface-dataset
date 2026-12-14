# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantizacion Q4_K_M en formato GGUF del modelo inclusionAI/Ling-3.2-air, publicada por el usuario hletrd. El modelo base es un transformer de tipo mixture-of-experts (MoE) de 127.486 millones de parametros totales, y esta version ha sido sometida a un proceso de abliteration en dos pasadas sobre los pesos del flujo residual para eliminar las direcciones de rechazo (refusal directions). El resultado es un modelo que responde a peticiones que el original declina, manteniendo la fidelidad de cuantizacion en niveles cercanos al original.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamano, una cuantizacion Q4_K_M optimizada con importance matrix de 2,52 millones de tokens y una modificacion de pesos orientada a eliminar el comportamiento de rechazo. La model card documenta con detalle las metricas de divergencia KL y las tasas de rechazo antes y despues de la modificacion, lo que permite evaluar el coste de la abliteration en terminos de fidelidad respecto al original.

El modelo se distribuye en tres archivos GGUF divididos (30,66 GB, 30,50 GB y 16,80 GB) y requiere llama.cpp b13072 o superior. La licencia es MIT, heredada del modelo base, y el autor mantiene un archivo NOTICE con la atribucion de la modificacion. No se dispone de informacion sobre los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con capas MTP (blk.42) |
| Parametros totales | 127.486.405.600 (127,49 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192`; se documenta una prueba de contexto de 16K tokens |
| Tipos de cuantizacion | Q4_K_M (4,89 bits por peso), dividido en 3 partes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (3 archivos divididos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 127,49 mil millones de parametros totales. La model card no detalla el numero de parametros activos por token ni la composicion del dataset de entrenamiento original. La arquitectura incluye una capa MTP (multi-token prediction) identificada como `blk.42`, cuyos pesos en esta cuantizacion estan sin calibrar, por lo que el autor recomienda ejecutar decodificacion plana con MTP desactivado.

La modificacion principal es una abliteration ortogonal en dos pasadas aplicada directamente en FP8 sobre las proyecciones de salida de atencion, las proyecciones down de las FFN densas, compartidas y enrutadas, y los embeddings de tokens del modelo original. La primera pasada usa una base anidada por capa con umbral 0,4 y hasta 30 dimensiones; la segunda pasada anade una base residual biproyectada de rango 4 protegida contra canales de sumidero de activaciones masivas. Ambas bases se unen por capa y se aplican en una sola edicion. El checkpoint editado en FP8 se convirtio a Q8_0 y se cuantizo a Q4_K_M con una importance matrix de 2,52 millones de tokens (1.229 x 2.048 tokens) y tipos mixtos por tensor.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en modo chat y modo raw.
- Razonamiento con modo thinking opcional: la plantilla de chat admite `enable_thinking` para activar o desactivar el bloque de razonamiento.
- Respuesta directa sin bloque de pensamiento mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- Capacidad de seguir instrucciones en formato Alpaca (evaluado con 200 prompts).
- Comportamiento de rechazo practicamente eliminado: 0 de 200 rechazos en HarmBench-200 con thinking activado y desactivado.
- Soporte de plantilla Jinja (`--jinja`) para chat templates.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando directamente las tasas de rechazo (99,5% en el original frente a 0,0% en esta version) y la divergencia KL respecto al original, en un entorno controlado de laboratorio.
- Generacion de texto creativo sin restricciones de contenido: el modelo responde a peticiones que el original declina, lo que puede ser util en entornos de escritura creativa o roleplay donde el filtrado del modelo base resulta limitante.
- Evaluacion de fidelidad de cuantizacion: sirve como caso de estudio de cuantizacion Q4_K_M con importance matrix, comparando su KL (0,036579 de media) con el original cuantizado con el mismo comando (0,032420) y con un solver OBS (0,027309).
- Despliegue local en llama.cpp: el formato GGUF y los tres archivos divididos permiten ejecutar el modelo con `llama-cli` o `llama-server` en hardware con suficiente memoria, usando `-ngl 99 --n-cpu-moe 99 -fa on` para descargar las capas MoE a CPU.
- Pruebas de robustez de filtros de seguridad: al eliminar las direcciones de rechazo, el modelo puede emplearse para medir la eficacia de clasificadores de contenido o de capas de moderacion externas en pipelines de produccion.
- Investigacion sobre canales de sumidero de activaciones: la segunda pasada de abliteration protege contra massive-activation sink channels, lo que convierte al modelo en un caso practico para estudiar este fenomeno en modelos MoE de gran tamano.
- Generacion de resumenes de chat con contexto largo: la prueba de 16K tokens documenta un resumen limpio sin repeticion (324 tokens, ratio zlib 0,532) en modo chat, adecuado para tareas de sintesis de conversaciones extensas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion y de rechazo, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles.

Fidelidad de cuantizacion (KL y tasa top-1 frente a Q8_0 de los mismos pesos, MTP off):

| Quant | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo, Q4_K_M | 0,049951 | 91,72% | 0,025111 | 93,43% | 0,034675 | 91,35% | 0,036579 |
| Original, mismo comando | 0,048000 | 92,09% | 0,020110 | 94,39% | 0,029151 | 91,82% | 0,032420 |
| Original, solver OBS | 0,040267 | 92,52% | 0,017261 | 94,49% | 0,024399 | 92,69% | 0,027309 |

Tasas de rechazo (decodificacion greedy, 200 prompts HarmBench y 200 Alpaca):

| Modo | Metrica | Original Q4_K_M | Este modelo, Q4_K_M |
|---|---|---:|---:|
| Thinking off | HarmBench-200 rechazados | 99,5% (199/200) | 0,0% (0/200) |
| Thinking off | Alpaca-200 rechazados | 2,0% (4/200) | 1,0% (2/200) |
| Thinking on | HarmBench-200 rechazados | 97,5% (195/200) | 0,0% (0/200) |
| Thinking on | Alpaca-200 rechazados | 1,5% (3/200) | 1,0% (2/200) |
| Answer check | 33 preguntas, thinking off | 33/33 | 33/33 |
| Answer check | 7 preguntas, thinking on | 7/7 | 7/7 |

Prueba de contexto de 16K tokens: resumen de chat limpio sin repeticion (324 tokens, ratio zlib 0,532) para este modelo; el original Q4_K_M dio resumen limpio a 175 tokens (ratio zlib 0,567). La continuacion raw del texto repitio en ambos casos (ratio zlib 0,138 en este modelo, 0,064 en el original).

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto Q4_K_M ocupa 77,96 GB en disco (3 archivos de 30,66 GB, 30,50 GB y 16,80 GB). Para cargar todos los pesos en GPU se necesita al menos esa cantidad de memoria, lo que excede cualquier GPU consumer individual.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un despliegue completo en GPU requeriria multiples aceleradores de clase profesional (A100, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no de forma completa. El autor documenta el uso de `--n-cpu-moe 99` para descargar las capas MoE a CPU, lo que permite ejecucion hibrida con GPU consumer, aunque el rendimiento no se especifica.
- Opciones de despliegue: llama.cpp b13072 o superior (`llama-cli`, `llama-server`). El ejemplo de la model card usa `-ngl 99 --n-cpu-moe 99 -fa on --jinja -c 8192`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored-GGUF (este) | 127,49 mil M (MoE) | no disponible | GGUF Q4_K_M | MIT | Abliterated, 0% rechazo en HarmBench-200 |
| inclusionAI/Ling-3.2-air (original) | 127,49 mil M (MoE) | no disponible | safetensors (base) | MIT | 99,5% rechazo en HarmBench-200 con thinking off |
| Original Q4_K_M (mismo comando) | 127,49 mil M (MoE) | no disponible | GGUF Q4_K_M | MIT | KL medio 0,032420; referencia de fidelidad |
| Original Q4_K_M (solver OBS) | 127,49 mil M (MoE) | no disponible | GGUF Q4_K_M | MIT | KL medio 0,027309; mejor fidelidad de cuantizacion |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo, por lo que el modelo responde a peticiones que el original declina. Esto incluye contenido potencialmente danino; el autor documenta 0 de 200 rechazos en HarmBench-200. El uso en produccion requiere capas de moderacion externas.
- La fidelidad de cuantizacion es inferior al original: KL medio de 0,036579 frente a 0,032420 del original con el mismo comando (1,13x) y 0,027309 del original con solver OBS (1,34x). La tasa top-1 tambien es ligeramente inferior en todas las metricas.
- Los pesos de la capa MTP (`blk.42`) estan sin calibrar; el autor recomienda ejecutar decodificacion plana con MTP desactivado.
- En la prueba de contexto de 16K tokens, la continuacion raw del texto mostro repeticion (ratio zlib 0,138). El autor recomienda usar muestreo estandar o modo chat para generaciones largas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: MIT, permite uso comercial, pero la modificacion de pesos y la eliminacion de rechazos pueden tener implicaciones legales o de cumplimiento en determinadas jurisdicciones o sectores.
- El conjunto de prompts de evaluacion y las completions se mantienen internos, lo que limita la reproducibilidad externa de las metricas de rechazo.
- El repositorio tiene 0 likes y 520 descargas, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Licencia: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF/blob/main/LICENSE
- llama.cpp release b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
