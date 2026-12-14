# gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta describe la variante publicada por el usuario gbuzhf en Hugging Face: una cuantización GGUF UD-Q4_K_XL del modelo base, modificada mediante una edición de rechazo (abliteration) para eliminar las respuestas de negativa, y empaquetada junto con un fork parcheado de llama.cpp (`llama-q4-cp10`) que permite servir el modelo con 8 GB de VRAM y 32 GB de RAM.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño en hardware de consumo. Con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, la variante cuantizada a Q4_K_XL ocupa un espacio manejable, y el fork de llama.cpp añade decodificación especulativa por n-gramas, expertos en CPU con work-stealing y kernels de atención dispersa que permiten alcanzar hasta 425.984 tokens de contexto en una GPU de 8 GB.

La relevancia actual reside en la combinación de tres factores: la licencia Apache-2.0 (permite uso comercial), la capacidad de ejecutarse en portátiles con GPU de gama media y el contexto extremo habilitado por las modificaciones del runtime. El autor documenta un caso de uso de agente autónomo que generó un juego en three.js de 1.781 líneas en 73 minutos sobre un RTX 3070 Ti Laptop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); detalles de atención no disponibles |
| Parametros totales | 35.000 millones (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | hasta 425.984 tokens con `llama-q4-cp10` y K/V en q4_1; 262.144 tokens con K/V en q8_0 |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (dos shards); también disponible IQ3_XXS (GSQ-RCO de ISTA-DASLab) y una variante de alta precisión con K/V en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia a cambio de requerir memoria para todos los expertos. La model card menciona gates DeltaNet en la variante de alta precisión (en F32), lo que sugiere componentes de atención lineal o híbrida, aunque no se detalla la composición exacta de las capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La modificación abliterated aplica una edición de direcciones de rechazo sobre 78 tensores, y el fork `llama-q4-cp10` permite aplicarla en tiempo de carga mediante la variable `LLAMA_ABLIT_DIRS` con un fichero de direcciones de 427 KB. Las innovaciones técnicas documentadas pertenecen al runtime, no al modelo: decodificación especulativa por n-gramas (hasta +128% en copia literal), atención dispersa en prefill y decode, caché de expertos calientes y reparto de expertos entre GPU y CPU.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking), con velocidades de 24,5 t/s en modo thinking según el autor.
- Generación de código: el autor documenta la escritura de un juego completo en three.js de 1.781 líneas y 71 KB en una sola pasada.
- Uso como agente autónomo multi-paso: el caso documentado incluye 39 ejecuciones en navegador, 10 comprobaciones de visión y 19 parches sin intervención humana.
- Capacidades de visión: la demo menciona comprobaciones visuales realizadas por el agente, aunque no se detalla si la visión es nativa del modelo o se realiza mediante herramientas externas.
- Memoria persistente en formato Arrow (plantilla de chat Arrow 4.2.2) para sesiones de agente largas.
- Contexto extremo: hasta 141.814 tokens utilizados en una llamada real y 425.984 tokens máximos configurados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo de agentes autónomos de programación: el modelo puede mantener sesiones de decenas de miles de tokens con memoria Arrow y ejecutar ciclos de escritura, prueba y depuración. El caso documentado (juego completo en 73 minutos) demuestra su idoneidad para tareas de código de larga duración en hardware de consumo.
- Servicio de inferencia en portátiles con GPU de 8 GB: gracias al fork `llama-q4-cp10` y al reparto de expertos entre GPU y CPU, se puede desplegar un MoE de 35B en un RTX 3070 Ti Laptop con 32 GB de RAM, algo inviable con llama.cpp estándar a contextos largos.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto en q8_0 o 425.984 en q4_1, el modelo puede ingerir libros completos, bases de código o expedientes sin fragmentación.
- Generación de código en producción con contexto de repositorio: la ventana de contexto permite incluir múltiples ficheros y el historial de cambios; la velocidad de 27,1 t/s en código es suficiente para asistentes interactivos.
- Investigación sobre alineación y edición de comportamiento: la variante abliterated, con la edición aplicable en tiempo de carga, permite estudiar el efecto de eliminar direcciones de rechazo sin modificar los pesos en disco.
- Copia y transformación literal de texto: la decodificación especulativa por n-gramas alcanza 138,9 t/s en copia literal, útil para tareas de reescritura, formateo o extracción estructurada sobre textos largos.
- Despliegue en entornos con restricciones de hardware: la licencia Apache-2.0 y la posibilidad de ejecución en CPU+GPU mixta facilitan su uso en estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del runtime, no benchmarks de calidad (MMLU, HumanEval, GSM8K no están publicados en la información disponible).

| Metrica | llama.cpp estandar | llama-q4-cp10 | Variacion |
|---|---|---|---|
| Decode en chat sin contexto (mediana de 6 chats, 512 tokens) | 29,0 t/s | 36,9 t/s | +27% |
| Decode tras prompt de 93k tokens | 22,1 t/s | 29,6 t/s | +34% |
| Copia literal de 3,3k tokens (n-gram drafts) | 61,0 t/s | 138,9 t/s | +128% |
| Prefill con prompt de 93k tokens | 1.070 t/s | 911 t/s | -15% |

Equipo de la medición: RTX 5060 Ti 16 GB, Xeon E5-2696 v4, build Linux, todos los expertos de las 41 capas en CPU. En el portátil con RTX 3070 Ti de 8 GB, el build de Windows decodifica a 40-45 t/s en los mismos tres chats.

## Requisitos de hardware

- VRAM: 8 GB suficientes para el modelo cuantizado con expertos en CPU y contexto de hasta 425.984 tokens (K/V en q4_1); 16 GB permiten todas las capas de expertos en GPU según la medición con RTX 5060 Ti.
- RAM del sistema: 32 GB recomendados para alojar los expertos en CPU.
- GPU recomendadas: RTX 3070 Ti Laptop (8 GB), RTX 5060 Ti (16 GB); no hay datos para A100 o H100 en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más con el fork `llama-q4-cp10`.
- Opciones de despliegue: llama.cpp parcheado (`llama-q4-cp10`, con binarios para Windows y Linux en el repo); no se mencionan vLLM, TGI ni Ollama.
- Almacenamiento: el repo completo ocupa 131,5 GB; la variante de alta precisión añade 10,6 GB.
- Latencia y throughput: 27,1 t/s en código, 24,5 t/s en thinking, 19 t/s a ~140k tokens de contexto, 40-45 t/s en el portátil de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, abliterated GGUF) | 35B totales / ~3B activos | hasta 425.984 tokens (runtime parcheado) | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base de la cuantización) | 35B totales / ~3B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |
| ISTA-DASLab GSQ-RCO IQ3_XXS de Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache-2.0 | IQ3_XXS en el mismo repo |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento con alternativas. Las otras dos entradas son variantes del mismo modelo base, no modelos distintos.

## Limitaciones y advertencias

- La edición abliterated elimina las respuestas de rechazo, lo que implica que el modelo puede generar contenido que el modelo original rechazaría; no hay evaluación de seguridad publicada.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas estándar es desconocido.
- El contexto máximo de 425.984 tokens depende del fork `llama-q4-cp10` y de K/V en q4_1; con llama.cpp estándar o K/V en q8_0 el límite baja a 262.144 tokens.
- El prefill es un 15% más lento que en llama.cpp estándar en el equipo medido, lo que penaliza prompts largos.
- La variante de alta precisión ocupa 10,6 GB más de disco y provoca compactaciones de contexto más frecuentes en sesiones de agente largas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El despliegue requiere binarios parcheados específicos; no se documenta compatibilidad con vLLM, TGI u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Modelo base de la cuantización: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Demo del juego (Space): https://huggingface.co/spaces/gbuzhf/torchlight-depths
- Directorio de la demo y transcripción: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/demo_dungeon-crawler
- Benchmarks stock vs cp10: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/benchmarks/stock-vs-cp10
- Variante de alta precisión: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Variante ISTA IQ3_XXS uncensored: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/ISTA-GSQ-RCO-IQ3_XXS-Uncensored
