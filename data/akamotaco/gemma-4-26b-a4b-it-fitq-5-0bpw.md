# akamotaco/gemma-4-26B-A4B-it-FITQ-5.0bpw

## Resumen

`akamotaco/gemma-4-26B-A4B-it-FITQ-5.0bpw` es un checkpoint cuantizado del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, producido con el formato FITQ (Fewest-Instruction Trellis Quantization) desarrollado por Morrowmake. Se trata de una cuantizacion a 5.0 bits por peso (bpw) que reduce el peso en disco a 17,44 GB (16,24 GiB) manteniendo, segun el autor, una calidad practicamente indistinguible del modelo original en BF16.

El modelo base es un transformer MoE multimodal de 30 capas con 128 expertos enrutados (8 activos por token), 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, con una ventana de contexto nativa de 262.144 tokens (256K). Acepta entradas de imagen y texto (pipeline `image-text-to-text`) y esta orientado a uso conversacional e instrucciones.

La relevancia de este checkpoint es doble: por un lado, demuestra que es posible comprimir un MoE multimodal de este tamano a menos de 17 GB con perdida de calidad medida y acotada; por otro, esta pensado para sistemas de memoria unificada (single-GPU o unified memory) como el AMD Ryzen AI Max+ 395, donde el autor publica benchmarks de inferencia reales a 262K de contexto. La licencia es Apache 2.0 y el formato de pesos es propietario (`model.fitq`), lo que limita su uso a las herramientas del ecosistema FITQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (30 capas, 128 expertos enrutados, 8 activos por token) |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | 262.144 tokens (256K nativo) |
| Tipos de cuantizacion | FITQ 5.0 bpw: `plain8` (8-bit) en proyecciones densas, trellis mixto `t3p5`–`t6` en expertos, `int8row` en embeddings y vision tower |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (contenedor propietario FITQ 1.0, un unico archivo de 17,440 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de 30 capas con 128 expertos enrutados, de los cuales se activan 8 por token, lo que da lugar a 26B parametros totales y unos 4B activos. Incluye una torre de vision para el procesamiento de imagenes y un proyector que las integra en el espacio de tokens del modelo de lenguaje. La ventana de contexto nativa es de 262.144 tokens.

El checkpoint aqui descrito no ha sido reentrenado: es una cuantizacion post-entrenamiento del BF16 original. El proceso FITQ emplea calibracion con cobertura de seis dominios (`chat`, `code`, `math`, `multilingual`, `structured`, `tools`; 832 filas x 2.048 tokens), asignacion de anchura mixta guiada por Hessiano, redondeo one-sided en los expertos enrutados y LDLQ sobre el Hessiano de la cabeza de salida. Las proyecciones densas de atencion (`q/k/v/o_proj`) y del MLP compartido se mantienen en 8 bits (`plain8`, 206 tensores), los expertos enrutados usan trellis de anchura mixta (predominantemente `t5` y `t6`) y embeddings y torre de vision usan `int8row`. La verificacion cubre los 12.625 tensores con SHA-256. No se dispone de informacion sobre el dataset de preentrenamiento, el volumen de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262K tokens.
- Razonamiento y matematicas: el dominio `math` es el que mejor conserva la calidad tras la cuantizacion (Top-1 del 95,88% frente al BF16).
- Generacion de codigo: dominio `code` con Top-1 del 85,85% y mejora de perplejidad relativa del 12,31%.
- Capacidades multimodales: entrada de imagen y texto (`image-text-to-text`) con torre de vision cuantizada a int8.
- Soporte de tool calling y estructuras: el dominio `tools` mantiene un Top-1 del 91,42% y el `structured` del 82,56%.
- Capacidades multilingues: presentes en el modelo base, aunque el checkpoint muestra la mayor degradacion relativa en el dominio `multilingual` (Top-1 del 68,18%).
- Decodificacion especulativa: el autor menciona un drafter MTP opcional en Q8_0 para acelerar la decodificacion.

## Casos de uso

- Asistente conversacional de contexto largo: con 262K tokens de ventana puede mantener conversaciones multi-turno con historiales extensos o documentos completos adjuntos sin truncar.
- Analisis de documentos con imagenes: al aceptar image-text-to-text, sirve para extraer informacion de capturas, diagramas o formularios combinados con texto en un mismo prompt.
- Generacion de codigo en pipelines: el dominio `code` conserva el 85,85% de Top-1 y la perplejidad mejora un 12,31%, por lo que es adecuado para autocompletado y generacion de funciones en entornos de desarrollo.
- Razonamiento matematico y verificacion: el dominio `math` apenas se degrada (Top-1 del 95,88%), lo que lo hace util para resolucion de problemas paso a paso y comprobacion de calculos.
- Agentes con tool calling: el dominio `tools` mantiene el 91,42% de Top-1, adecuado para orquestacion de funciones y flujos multi-paso con llamadas a APIs.
- Despliegue en estaciones de trabajo con memoria unificada: el checkpoint esta pensado para sistemas single-GPU o unified memory (por ejemplo, AMD Ryzen AI Max+ 395 con 96 GB), donde el autor reporta inferencia a 262K de contexto.
- Procesamiento de datos estructurados: el dominio `structured` (82,56% Top-1) permite generar JSON, tablas y esquemas con fidelidad razonable.

## Benchmarks y rendimiento

Evaluacion de calidad del autor frente al BF16 original (48 documentos, 33.087 tokens puntuados, activacion A8, acumulacion FP32):

| Modo | KL media (nats/tok) | Ratio vs suelo BF16 | Top-1 | Top-5 | Cambios HC (p>=0,90) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| Suelo BF16 (bs=1 vs 16) | 0,4596 | 1,00x | 85,07% | — | — | -2,32% |
| FITQ 5.0 bpw (A8) | 0,5341 | 1,16x | 81,04% | 94,22% | 2,85% | -2,72% |

Desglose por dominio (A8, FP32):

| Dominio | Documentos | Tokens | KL media | Top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,7923 | 72,93% | +1,24% |
| code | 8 | 5.513 | 0,4191 | 85,85% | -12,31% |
| math | 8 | 6.415 | 0,0951 | 95,88% | -1,30% |
| multilingual | 8 | 6.093 | 0,9172 | 68,18% | +0,45% |
| structured | 8 | 3.910 | 0,3725 | 82,56% | -1,74% |
| tools | 8 | 2.225 | 0,2829 | 91,42% | -7,44% |

Benchmark de ejecucion del autor en AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395, 96 GB de VRAM reservada, Windows 11, contexto 262K, proyector de vision BF16, drafter MTP Q8_0 opcional, temperatura 0): la informacion proporcionada se trunca en la tabla de tiempos de carga, VRAM dedicada, prefill y decodificacion, por lo que los valores concretos de latencia y throughput no estan disponibles.

## Requisitos de hardware

- VRAM estimada: el archivo `model.fitq` ocupa 17,44 GB (16,24 GiB), con 15,681 GiB correspondientes a pesos de texto en GPU. A 262K de contexto el autor reporta una reserva de VRAM dedicada en su benchmark, pero el valor concreto no esta disponible en la informacion proporcionada.
- GPU recomendadas: el autor realizo la conversion en una NVIDIA RTX PRO 6000 Blackwell (96 GB). El checkpoint esta pensado para single-GPU o sistemas de memoria unificada; el benchmark de ejecucion se hizo en AMD Ryzen AI Max+ 395 con 96 GB de VRAM reservada.
- Compatibilidad consumer: por tamano (16,24 GiB) no cabe en GPUs de 8-12 GB; requiere al menos 24 GB de VRAM para contexto corto, y mas para contextos largos. El autor no publica pruebas en RTX 4090.
- Nota de paralelismo: construido sin `--tp-safe`, con compatibilidad nativa TP=1; no esta preparado para tensor parallelism multi-GPU.
- Opciones de despliegue: exclusivamente el runtime del ecosistema FITQ (`gufo` + `gemma4-fitq-ext` en el caso del autor). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor publica una tabla de tiempos de carga, prefill y decodificacion, pero los valores no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Gemma 4 26B-A4B-it FITQ 5.0 bpw) | 26B totales / ~4B activos | 262K | Apache 2.0 | `model.fitq` | Cuantizado a 5.0 bpw, 16,24 GiB, TP=1 |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / ~4B activos | 262K | Apache 2.0 | safetensors (BF16) | Modelo base sin cuantizar; mayor peso en disco |
| Q8_0 del mismo modelo base | 26B totales / ~4B activos | 262K | Apache 2.0 | GGUF | ~25 GiB segun el autor; mayor tamano que FITQ 5.0 bpw |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos solo son utilizables con las herramientas FITQ (`fitq`, `gufo`), lo que limita la portabilidad frente a GGUF o safetensors.
- Sin tensor parallelism: `Native TP compat: TP=1`; no apto para despliegues multi-GPU con paralelismo tensorial.
- Mayor degradacion en `multilingual`: Top-1 del 68,18% y 7,84% de cambios de alta confianza, el dominio mas afectado por la cuantizacion.
- Mayor degradacion en `chat`: Top-1 del 72,93% y 5,46% de cambios de alta confianza, con un aumento de perplejidad del 1,24%.
- Ruido de enrutamiento MoE: la propia comparacion del profesor BF16 consigo mismo arroja un suelo de 0,4596 nats/tok, por lo que parte de la diferencia medida no es atribuible a la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas soportados: no disponibles en la model card; el rendimiento multilingue medido sugiere cautela en produccion con idiomas distintos del ingles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del formato FITQ de Morrowmake.
- Verificacion de integridad: el autor publica hashes SHA-256 del contenedor y de los pesos; conviene comprobarlos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/akamotaco/gemma-4-26B-A4B-it-FITQ-5.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Runtime gufo: https://github.com/akamotaco/gufo_win
- Extension gemma4-fitq-ext: https://github.com/akamotaco/gufo_win/tree/gemma4-fitq-ext
