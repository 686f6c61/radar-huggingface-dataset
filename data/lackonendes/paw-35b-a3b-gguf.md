# lackonendes/PAW-35B-A3B-GGUF

## Resumen

PAW-35B-A3B-GGUF es una cuantizacion extrema del modelo Qwen/Qwen3.6-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen. La publica el usuario lackonendes bajo el identificador PAW-35B-A3B y utiliza un formato propietario denominado PAW trellis, que comprime los pesos hasta 1,5415 bits por peso (bpw) y reduce el artefacto a unos 7,86 GB. El objetivo es claro: ejecutar un modelo de 35.000 millones de parametros teoricos en una unica GPU de 24 GB de memoria, algo imposible con cuantizaciones convencionales de 4 bits.

La relevancia de esta ficha reside en su caracter experimental. El autor declara una velocidad de 133,7 tok/s en cargas mixtas y 182,7 tok/s en generacion de codigo sobre una RTX 3090, con una retencion del 97,0 % en GSM8K respecto al modelo padre y una perdida de en torno al 6 % en tareas de codigo (HumanEval+ y MBPP+). Es, por tanto, una propuesta de compromiso agresivo entre huella de memoria y calidad.

Conviene subrayar que no se trata de un GGUF estandar: requiere el fork llama-paw y no funciona con llama.cpp de serie. Ademas, el autor solo ha validado el modo sin razonamiento explicito, lo que limita su uso en produccion a escenarios acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), formato de pesos PAW trellis |
| Parametros totales | 35B segun el nombre del modelo; 4.189.562.496 parametros reportados en safetensors (dato inconsistente con la denominacion) |
| Parametros activos | A3B segun la nomenclatura (aproximadamente 3B activos); no disponible el desglose exacto |
| Longitud de contexto | Hasta 128k segun la documentacion de servicio (KV en q8_0); calidad por encima de ~28k tokens no medida |
| Tipos de cuantizacion | Trellis-coded a 1,54150390625 bpw (formato PAW propietario); KV cache en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF con arquitectura `paw` (requiere llama-paw, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con capas de mezcla de expertos en el que solo se activa una fraccion de los parametros por token (de ahi la denominacion A3B, en torno a 3.000 millones activos). Esta ficha no dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO) del modelo original, por lo que esos datos deben consultarse en la model card de Qwen.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la compresion. El codec trellis-coded PAW agrupa los pesos en una rejilla y los codifica con una tasa efectiva de 1,5415 bpw, muy por debajo de los 2-3 bpw habituales en cuantizaciones de baja precision. El autor añade decodificacion especulativa mediante un drafter dflash (`--spec-type draft-dflash`), que explica el incremento del 35 % en velocidad frente a un servicio naive con salida identica byte a byte. El KV cache cuantizado a q8_0 ahorra 966 MiB a 128k de contexto y requiere una compilacion con flash attention habilitado.

## Capacidades

- Generacion de texto conversacional multi-turno, con la etiqueta de pipeline `conversational`.
- Razonamiento aritmetico y de sentido comun: retencion del 97,0 % en GSM8K respecto al modelo padre (97,5 %).
- Generacion de codigo: retencion del 94,0 % en HumanEval+ y del 93,3 % en MBPP+.
- Razonamiento en modo sin thinking obligatorio (`enable_thinking:false`); el modo con etiquetas think no esta medido y el autor advierte de un comportamiento en bucle.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion en infraestructuras de inferencia tipo API.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en una unica GPU de 24 GB: el modelo cabe en una RTX 3090 o RTX 4090 con el fork llama-paw, lo que permite desplegar un MoE de 35B en hardware de consumo para prototipos de atencion al cliente con contexto de hasta 28k tokens validado.
- Generacion de codigo en entornos con restricciones de memoria: con 182,7 tok/s en cargas de codigo, resulta viable para autocompletado en IDE o generacion de tests, asumiendo la perdida de calidad del 6 % frente al padre.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K: al mantener el 97 % de la precision del modelo original, es adecuado para tutoria automatizada, validacion de calculos o generacion de explicaciones paso a paso en modo sin thinking.
- Experimentacion en investigacion sobre cuantizacion extrema: sirve como referencia para estudiar la relacion entre bpw y retencion de capacidades, con metricas publicadas y verificables (McNemar con p=0.035 y p=0.008).
- Procesamiento de documentos largos en local: con KV en q8_0 y 128k de ventana teorica, permite resumir o extraer informacion de contratos e informes, siempre que el contenido no supere el umbral de ~28k tokens donde la calidad esta validada.
- Despliegue de bajo coste en estaciones de trabajo con una sola GPU: para equipos que no pueden justificar una A100 o H100, esta cuantizacion ofrece un MoE de gran tamano a cambio de asumir el fork y el modo sin razonamiento.
- Evaluacion comparativa de codecs de compresion: util para equipos que investigan formatos alternativos a GGUF estandar y quieren medir el impacto en latencia y calidad.

## Benchmarks y rendimiento

| Benchmark | PAW-35B-A3B | Modelo padre (Q8_0) | Retencion |
|---|---|---|---|
| GSM8K | 97,0 % | 97,5 % | 99,5 % relativa |
| HumanEval+ | 94,0 % de retencion | referencia | 94,0 % |
| MBPP+ | 93,3 % de retencion | referencia | 93,3 % |
| Velocidad (mixta) | 133,7 tok/s | no disponible | — |
| Velocidad (codigo) | 182,7 tok/s | no disponible | — |

Las mediciones se realizaron en una RTX 3090 con arneses identicos byte a byte contra una medicion propia del padre en Q8_0, segun declara el autor. La significancia estadistica de la perdida en codigo se verifico con McNemar pareado (HumanEval+ p=0,035; MBPP+ p=0,008). No se han publicado resultados de MMLU ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,86 GB para los pesos; con KV en q8_0 a 128k se añaden cerca de 966 MiB, por lo que el total se mantiene por debajo de los 10 GB en el caso extremo.
- GPU recomendadas: RTX 3090 (medida por el autor), RTX 4090 y cualquier GPU con 24 GB o mas; tambien cabe en GPUs de 12-16 GB con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090, 4090, 4080 y modelos con 16 GB o mas segun la longitud de contexto.
- Opciones de despliegue: exclusivamente el fork llama-paw (https://github.com/irawanw/llama-paw); llama.cpp estandar, Ollama, vLLM y TGI no son compatibles con la arquitectura `paw`.
- Latencia y throughput: 133,7 tok/s en cargas mixtas y 182,7 tok/s en codigo sobre una RTX 3090, con decodificacion especulativa dflash activada.
- Requisito adicional: compilacion con flash attention habilitada para usar KV cuantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAW-35B-A3B-GGUF | 35B (A3B activos) | 128k (calidad validada ~28k) | 1,5415 bpw trellis | Apache 2.0 | Requiere llama-paw |
| Qwen3.6-35B-A3B (padre) | 35B (A3B activos) | No disponible | Q8_0 y otras estandar | Apache 2.0 | llama.cpp, vLLM, TGI |
| Cuantizaciones GGUF convencionales del padre (Q4_K_M, Q3_K) | 35B (A3B activos) | No disponible | 3-4 bpw | Apache 2.0 | llama.cpp estandar |

La ventaja diferencial frente al padre y a las cuantizaciones convencionales es la huella: 7,86 GB frente a los aproximadamente 18-20 GB de un Q4_K_M de un modelo de ese tamano. El coste es la dependencia de un fork no estandar y la perdida medible en codigo. No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada para comparar calidad de forma directa.

## Limitaciones y advertencias

- La generacion de codigo retiene entre el 93 % y el 96 % del padre segun la tarea; el deficit es estadisticamente significativo y no ruido.
- El modo con razonamiento explicito (etiquetas think) no esta medido y el autor advierte de un comportamiento en bucle; `enable_thinking:false` es obligatorio.
- La calidad en contexto largo por encima de aproximadamente 28k tokens no esta medida, pese a soportar hasta 128k.
- No funciona con llama.cpp estandar ni con servidores de inferencia convencionales: requiere el fork llama-paw, lo que complica el mantenimiento y la portabilidad.
- El KV cuantizado exige una compilacion con flash attention habilitada.
- Existe una inconsistencia entre el nombre del modelo (35B) y el recuento de parametros reportado en safetensors (4.189.562.496), que conviene verificar antes de dimensionar el hardware.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en tool calling, por lo que no se recomienda su uso en produccion sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork de terceros traslada el riesgo de mantenimiento al equipo desplegador.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lackonendes/PAW-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fork llama-paw: https://github.com/irawanw/llama-paw
- Scorecard del autor: https://huggingface.co/lackonendes/PAW-35B-A3B-GGUF/blob/main/SCORECARD.md
- Guia de servicio: https://huggingface.co/lackonendes/PAW-35B-A3B-GGUF/blob/main/SERVING.md
- Perfil del autor en X: https://x.com/nawariokra
- Apoyo al autor: https://ko-fi.com/lackonendes
