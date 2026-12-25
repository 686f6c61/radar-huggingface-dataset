# andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap

## Resumen

`andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap` es un paquete de pesos auxiliares para decodificacion especulativa sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (un MoE Mistral de 95.000 millones de parametros totales y 7.000 millones activos). No es un modelo generativo autonomo: contiene un drafter EAGLE-3 de tres taps disenado para acelerar la inferencia del modelo base mediante verificacion especulativa, junto con un pack de cuantizacion quirurgica opcional para capas concretas de expertos.

El repositorio lo publica el usuario `andginja` (no Mistral AI) y esta orientado a un entorno muy especifico: `spark.cu v10.0` sobre una unica NVIDIA DGX Spark con GPU GB10 (`sm_121a`). Incluye dos ficheros: `eagle3_v10_crown.safetensors` (209,48 MiB) con el drafter EAGLE-3 de 51,15 millones de tokens de entrenamiento, y `v10_turbo_qtip2b_eora16_6lprot.bin` (10,31 GiB), un pack QTIP-2b + SVD-EoRA r=16 para 22 capas W1 profundas del MoE.

Su relevancia es practica: segun la model card, permite alcanzar hasta 144,1 tok/s en una sola DGX Spark con una degradacion de calidad de apenas -0,13 pp frente a BF16 nativo en un conjunto de certificacion de 962 problemas, lo que interesa a quien despliegue modelos MoE grandes en hardware compacto y quiera exprimir el rendimiento sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete auxiliar de decodificacion especulativa EAGLE-3 (3 taps, 3-Tap HASS) sobre un modelo base MoE tipo transformer; el drafter contiene una capa de entrada y cabezas de prediccion a lo largo de la trayectoria del modelo base |
| Parametros totales | Modelo base: 95B (no se desglosa el reparto entre drafter y ek pack en la informacion disponible) |
| Parametros activos | 7B (modelo base, segun la denominacion 95B-A7B) |
| Longitud de contexto | No disponible de forma explicita; la model card cita pruebas de KL a 262K tokens y evalua un contexto de "262K KL", por lo que se infiere soporte de al menos 262.000 tokens en el base, aunque no se documenta el contexto maximo del drafter |
| Tipos de cuantizacion | Drafter en WHT16-NVFP4 con QAT; pack opcional QTIP-2b + SVD-EoRA r=16; el modelo base usa MXFP4 nativo para W2 y para capas no intervenidas |
| Idiomas soportados | No disponibles en esta ficha; los depende del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Licencia | mistral-5-ecosystem (campo `license: other` con `license_name: mistral-5-ecosystem`) |
| Formato de pesos | Dos formatos: `safetensors` (209,48 MiB) para el drafter y `.bin` (10,31 GiB) para el pack QTIP/EoRA |
| Tamano del repo | 12,2 GB |
| Fecha de creacion / actualizacion | 2026-12-21 / 2026-12-24 |

## Arquitectura y entrenamiento

El componente principal es un drafter EAGLE-3 de tres taps ("3-Tap" y "HASS 3-Tap") entrenado sobre trazas de 100K ejemplos con ventana `K=7`, y con 51,15 millones de tokens de entrenamiento. El drafter se cuantiza con WHT16-NVFP4 mediante QAT (quantization-aware training), lo que permite ejecutar la prediccion especulativa en 4 bits sin perder calidad. La model card reporta una esperanza de longitud de aceptacion `E[L]@K7 = 3,299` y una divergencia KL del tronco (`trunk KL`) de `0,0000`, es decir, que la verificacion del modelo base no se degrada por el hecho de usar decodificacion especulativa.

El segundo componente es un pack de cuantizacion "quirurgica" opcional: 22 capas W1 profundas del bloque MoE se sustituyen por pesos QTIP-2b con una correccion SVD-EoRA de rango 16 (`SVD-EoRA r=16`), manteniendo exactas en MXFP4 nativo las 6 capas sensibles y el 100% de las matrices W2. La model card sugiere que este pack se valido con un procedimiento de certificacion sobre 962 problemas. No hay informacion sobre el dataset de entrenamiento del modelo base, ni sobre composicion, RLHF o DPO; esos detalles pertenecen a `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Capacidades

- Decodificacion especulativa de alto rendimiento: el drafter predice hasta `K=7` tokens que el modelo base verifica, con una media de aceptacion de 3,299 tokens por paso segun la model card.
- Tres presets de ejecucion: `v10-lossless` (`k=10` exacto, cuantizacion 4 bits nativa sin ficheros extra), `v10-crown` (por defecto, 4 bits nativo sin ficheros extra) y `v10-turbo` (adaptativo con pack QTIP-2b + SVD-EoRA).
- Integracion con `spark.cu v10.0` sobre NVIDIA GB10 (`sm_121a`) para despliegue en una DGX Spark.
- Validacion autocontenida con sha256 y tamano por fichero.
- Construido sobre el base MoE 95B-A7B, por lo que hereda las capacidades del base (razonamiento, codigo, tool calling y multimodalidad si el base las soporta; esta ficha no documenta cuales).
- No hay soporte de cuantizacion GGUF, ni de vLLM, llama.cpp u Ollama documentado en esta ficha.

## Casos de uso

- Servicio de inferencia en una DGX Spark: desplegar el modelo base 95B-A7B con `spark.cu v10.0` y el drafter EAGLE-3 3-Tap aumenta el rendimiento de 131,1 tok/s (preset `v10-lossless`) a 137,6 tok/s (crown) y 144,1 tok/s (turbo) en C1, sin sacrificar calidad apreciable.
- Evaluacion de calidad en produccion: el preset `v10-crown` obtiene un 79,47% de media en 962 problemas frente al 79,60% del BF16 nativo (-0,13 pp), un margen utilizable para A/B testing de despliegues cuantizados.
- Maximizacion de throughput en periferia: en C16/C32 el preset `v10-turbo` alcanza 292,0 y 373,5 tok/s, util para batch tier en entornos no multi-GPU.
- Workflows con contexto largo: el drafter se valida con KL a 262.000 tokens (0,0089 en `v10-lossless`, 0,0100 en `v10-crown`, 0,0340 en `v10-turbo`), lo que sirve para pipelines de resumen o analisis documental con entradas extensas en una sola Spark.
- Investigacion en decodificacion especulativa: los presets reportan `K=7` y `k=10` exacto, `E[L]@K7 = 3,299` y trayectorias de 100K, lo que permite estudiar intercambios entre longitud de aceptacion, KV y calidad en MoE de 7B activos.
- Optimizacion de coste por token: frente a mover el modelo base a GPUs de datacenter, el pack ofrece cifras de throughput en 4 bits nativo con KL controlada (0,0100 en `v10-crown`), util para presupuestos donde la latencia y no la tasa de acierto extrema del modelo es el cuello de botella.
- Reproducibilidad de artefactos: al publicar SHA-256 de cada fichero, sirve de base para pipelines de integridad en entornos de investigacion que replican resultados de `spark.cu`.

## Benchmarks y rendimiento

Datos publicados en la model card (certificacion de 962 problemas en `spark.cu v10.0`, una DGX Spark):

| Preset | 1× DGX Spark C1 | C16 / C32 | 262K KL | 962-Bench Avg | Notas |
|---|---:|---:|---:|---:|---|
| `v10-lossless` | 131,1 tok/s | 288,4 / 373,8 | 0,0089 | 78,25% | `k=10` exacto, 4 bits nativo, 0 ficheros extra |
| `v10-crown` | 137,6 tok/s | 288,4 / 373,8 | 0,0100 | 79,47% | 4 bits nativo, -0,13 pp vs BF16 nativo 79,60% |
| `v10-turbo` | 144,1 tok/s | 292,0 / 373,5 | 0,0340 | 79,12% / 80,64% | Requiere `v10_turbo_qtip2b_eora16_6lprot.bin`; preset adaptativo por encima de BF16 nativo |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores corresponden a una certificacion de 962 problemas propia del autor y a metricas de throughput/KL del propio sistema, no a benchmarks academicos independientes.

## Requisitos de hardware

- VRAM estimada: el drafter ocupa 209,48 MiB en safetensors; el pack QTIP/EoRA son 10,31 GiB adicionales. El modelo base `NemoChonk-Nano-95B-A7B-Preview` necesita los recursos propios de un MoE de 95B con 7B activos, no desglosados en esta model card.
- GPU recomendadas: 1× NVIDIA DGX Spark con GPU GB10 (`sm_121a`) es el unico entorno verificado segun la model card.
- Cabe en consumer GPU: no hay evidencia en la informacion disponible de que se haya probado en RTX 4090, A100 o H100; el proyecto `spark.cu` esta orientado a la arquitectura GB10 y usa el set de instrucciones de NVIDIA GB10.
- Opciones de despliegue: exclusivamente `spark.cu v10.0` segun la model card. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 131,1 a 144,1 tok/s en C1 (batch 1), 288,4 a 292,0 tok/s en C16 y 373,5 a 373,8 tok/s en C32, medidos en una DGX Spark.
- Descarga recomendada: 209 MB (`eagle3_v10_crown.safetensors`) para `v10-crown`; 10,31 GiB extra si se usa `v10-turbo`.

## Comparativa con modelos similares

| Aspecto | `andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap` | `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | Drafter EAGLE-3 generico como referencia (no disponible) |
|---|---|---|---|
| Tipo | Drafter EAGLE-3 3-Tap + pack QTIP/EoRA | Modelo base MoE 95B-A7B | Drafter EAGLE-3 para modelos de otros tamanos |
| Parametros | 51,15M tok de entrenamiento en el drafter; 95B totales / 7B activos en el base | 95B totales / 7B activos | No disponible |
| Contexto | Probar KL hasta 262K en el sistema verificado | Depende del base | No disponible |
| Rendimiento | Hasta 144,1 tok/s en 1× DGX Spark con 79,12% en 962-Bench | BF16 nativo: 79,60% en 962-Bench | No disponible |
| Licencia | mistral-5-ecosystem | vista en el repo base | No disponible |
| Disponibilidad | Repo HF publico, licencia sujeta a terminos de Mistral | Repo HF publico | No disponible |

La model card no cita comparativas con drafter EAGLE-3 de terceros ni con otros sistemas de decodificacion especulativa, por lo que no se dispone de cifras externas para contrastar.

## Limitaciones y advertencias

- El repositorio es un paquete de drafter y pesos auxiliares, no un modelo autonomo: no puede usarse sin el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` ni sin `spark.cu v10.0`.
- Verificado unicamente en 1× NVIDIA DGX Spark con GB10 (`sm_121a`). No hay evidencia de que funcione en RTX 4090, H100 o A100.
- La licencia `mistral-5-ecosystem` es una licencia `other`; antes de uso comercial conviene revisar los terminos del ecosistema Mistral aplicables al `NemoChonk-Nano-95B-A7B-Preview`. No se detalla aqui su alcance.
- La model card no documenta idiomas soportados; dependera del base.
- El preset `v10-turbo` introduce un KL de 0,0340 a 262K frente a 0,0089 y 0,0100 de los otros presets; es un compromiso de calidad por velocidad y no debe tomarse como equivalente.
- No hay revision independiente: los benchmarks (962-Bench, KL, throughput) son certificados por el propio autor, y el repositorio tiene 0 descargas y 1 like en el momento de la consulta.
- Repositorio reciente (creado el 2026-12-21, actualizado el 2026-12-24), por lo que la estabilidad de la API y de `spark.cu` puede cambiar.
- La GPU GB10 y el soporte `sm_121a` pueden requerir un driver CUDA concreto para compilacion JIT; no se documenta la version minima en la model card.
- El drafter se entreno sobre trazas de 100K y ventana `K=7`; no se documenta generalizacion a contextos o lotes fuera de los testeados (C1, C16, C32).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyecto `spark.cu`: https://github.com/andginja/spark.cu
- Fichero drafter: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap/blob/main/eagle3_v10_crown.safetensors
- Fichero pack QTIP/EoRA: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap/blob/main/v10_turbo_qtip2b_eora16_6lprot.bin
