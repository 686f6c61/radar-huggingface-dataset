# hex-community/minicpm5-15b-a2.5b

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y 2.500 millones activos por token. Esta ficha concreta corresponde a la conversion publicada por hex-community, que transforma los pesos originales al formato HNF v10 para su uso con el motor de inferencia local Hector-engine-v1.1 (C++/CUDA). No se trata de un modelo nuevo, sino de una redistribucion cuantizada del modelo base de OpenBMB.

La relevancia de esta publicacion radica en que empaqueta el modelo en dos ficheros de entre 9,05 y 9,58 GB que caben en tarjetas graficas de consumo de 11-12 GB, manteniendo velocidades de decodificacion de 172-208 tokens por segundo en una RTX 4070 Ti. El modelo soporta generacion de texto con modo de razonamiento hibrido y tool calling con una sintaxis XML propia.

El modelo es solo texto (la version original no incluye vision), tiene 28 capas con atencion con puerta (gated attention), la primera densa y las 27 restantes con 160 expertos cada una, de los cuales 16 estan activos mas uno compartido. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion con puerta (gated attention); 28 capas, 1 densa y 27 con 160 expertos (16 activos + 1 compartido) |
| Parametros totales | 15.000 millones |
| Parametros activos | 2.500 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQ44 (expertos, MLP densa y embedding), HQ52 (atencion y cabeza de salida), HQ8 (variante dense8); router bias en FP32 |
| Idiomas soportados | no disponible (la model card original no se incluye en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Hector); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 28 capas. La primera capa es densa y las 27 restantes contienen 160 expertos cada una, con 16 expertos activos por token mas un experto compartido. La atencion incorpora puertas (gated attention), un mecanismo que modula la contribucion de las proyecciones de atencion. El modelo base fue entrenado por OpenBMB; los detalles sobre numero de tokens, composicion del dataset y fases de RLHF o DPO no estan disponibles en la informacion proporcionada.

La conversion de hex-community no reentrena el modelo: renombra y reempaqueta los tensores en el contenedor HNF v10 (uniendo las matrices por experto en un unico tensor por capa) y los cuantiza. La calibracion usa la importancia por columna calculada a partir de 8192 tokens de texto de calibracion (model cards, codigo Python y documentacion), medida de forma independiente para cada experto. El sesgo del router se mantiene en FP32. El tokenizador y la plantilla de chat van embebidos en el fichero.

## Capacidades

- Generacion de texto en modo estandar y en modo de razonamiento hibrido (hybrid thinking).
- Tool calling / function calling con sintaxis XML propia del modelo: `<function name="..."><param name="...">...</param></function>`, con resultados en `<tool_response>`.
- Razonamiento multi-paso orientado a agentes, segun la etiqueta `tool-calling` de la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la evaluacion de fidelidad se hizo sobre textos en espanol, pero no se documenta la cobertura de idiomas).
- Sin vision: el modelo original es exclusivamente texto de entrada y salida.
- Sin soporte de audio.

## Casos de uso

- Asistentes de codigo en local: el modelo cabe en una RTX 4070 Ti de 12 GB y decodifica a 208 tokens/s, lo que permite autocompletado y generacion de funciones en el IDE sin depender de la nube.
- Agentes con tool calling: la sintaxis XML estructurada permite integrar llamadas a funciones (clima, busquedas, APIs internas) en flujos de agente; el motor anuncia el soporte como `ready.tools.syntax = "minicpm_xml"`.
- Procesamiento por lotes en estaciones de trabajo con GPU de consumo: con 9 GB de VRAM ocupada, se puede ejecutar en paralelo con otras tareas en una GPU de 12 GB.
- Despliegue en hardware heredado: funciona en RTX 2080 Ti (Turing) a 192 tokens/s, lo que lo hace util para laboratorios con GPUs de generaciones anteriores.
- Escenarios con offload parcial a RAM: en tarjetas de 8 GB el motor mantiene los expertos mas usados en VRAM (122 de 160 por capa) y decodifica a 133-146 tokens/s, adecuado para prototipado en portatiles con GPU discreta.
- Razonamiento hibrido para tareas de analisis: el modo thinking permite separar el razonamiento interno de la respuesta final en tareas de clasificacion o extraccion de datos.
- Evaluacion de fidelidad de cuantizacion: util como referencia para investigadores que comparan tecnicas de cuantizacion (HQ44 frente a HQ8) sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad frente a la implementacion oficial en transformers con computo fp32, sobre dos textos en espanol (654 y 1086 posiciones), con teacher forcing:

| Fichero | Texto tecnico: coincidencia / KL | Texto narrativo: coincidencia / KL |
|---|---|---|
| `hq44` | 91,0 % / 0,058 | 89,3 % / 0,071 |
| `hq44-dense8` | 92,7 % / 0,032 | 91,8 % / 0,039 |

Rendimiento de decodificacion (256 tokens, todo en VRAM, motor `helios_runtime`):

| Fichero | RTX 4070 Ti (12 GB) | RTX 2080 Ti (11 GB) |
|---|---|---|
| `hq44` | 208 tokens/s | 192 tokens/s |
| `hq44-dense8` | 179 tokens/s | 172 tokens/s |

Un prompt de 682 tokens se procesa en 0,17 s en la RTX 4070 Ti. Con offload simulado a 8 GB (122 de 160 expertos por capa en VRAM) la decodificacion fue de 133-146 tokens/s; con 6 GB (79 expertos), de 70-73 tokens/s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,05 GB para `hq44` y 9,58 GB para `hq44-dense8`, con todos los pesos en VRAM.
- GPU recomendadas: RTX 4070 Ti (12 GB) y RTX 2080 Ti (11 GB) son las probadas. Cualquier GPU RTX desde Turing hasta Blackwell es compatible segun la model card.
- Cabe en GPU de consumo: si, en tarjetas de 11-12 GB. En 8 GB y 6 GB funciona con offload parcial de expertos a RAM (no probado en hardware real, solo simulado).
- Opciones de despliegue: exclusivamente el motor Hector-engine-v1.1 (`helios_runtime`), rama `minicpm5`, commit `d6f324f` o posterior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque el formato HNF v10 es propietario.
- Latencia y throughput: 208 tokens/s en RTX 4070 Ti y 192 tokens/s en RTX 2080 Ti con `hq44`; prefill de 682 tokens en 0,17 s en la 4070 Ti.
- Estado del soporte: el soporte esta en curso y no forma parte de ninguna release del motor, por lo que Hex no puede cargar estos ficheros hasta que se publique una version. No se han probado tarjetas reales de 8 GB ni 6 GB, ni Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (HNF, hex-community) | 15B | 2,5B | no disponible | Apache 2.0 | HNF v10, solo Hector-engine |
| MiniCPM5-15B-A2.5B (original OpenBMB) | 15B | 2,5B | no disponible | Apache 2.0 | safetensors, transformers |
| Otros MoE de ~15B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos MoE de tamano similar en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- El soporte en el motor esta en curso: los ficheros no se pueden cargar hasta que se publique una release de Hector-engine-v1.1 que incluya la rama `minicpm5`.
- El formato HNF v10 es propietario y solo funciona con Hector-engine; no es portable a otros runners.
- La atencion del modelo es sensible a la cuantizacion, segun la propia model card; por eso se usa HQ52 o HQ8 para la atencion y la cabeza de salida.
- Las metricas de fidelidad miden la coincidencia con la implementacion original, no la calidad general de las respuestas.
- No se han probado tarjetas reales de 8 GB ni 6 GB, ni el sistema operativo Windows.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se remite a la model card original de OpenBMB.
- Cobertura de idiomas no documentada; la evaluacion de fidelidad se hizo solo con textos en espanol.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversion no ofrece garantias sobre el comportamiento del modelo en produccion.
- El modelo no tiene vision ni audio; es exclusivamente texto.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/hex-community/minicpm5-15b-a2.5b
- Modelo original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Hector-engine-v1.1: https://github.com/andres-agv/Hector-engine-v1.1
