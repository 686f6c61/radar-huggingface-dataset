# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF es un checkpoint experimental en formato GGUF derivado de Qwen/Qwen4-35B-A3B, un modelo MoE de 35,9 mil millones de parametros totales con aproximadamente 3 mil millones activos por token. Lo publica AnyuLabs como resultado de un post-entrenamiento de refuerzo online continuo orientado al idioma japones, acumulando 3.273 pasos y 52.368 trayectorias on-policy sobre el modelo base.

El repositorio esta marcado como archivado: la pista de validacion canary japonesa se cerro con el snapshot `canary-20261213` y no recibira nuevas actualizaciones. Se distribuye con la cuantizacion propietaria AnyuLabs-KLC en dos variantes de pesos base (IQ3_S e IQ2_XS) mas un fichero PLE obligatorio de 10,7 GiB y un proyector multimodal opcional.

Su relevancia practica es limitada pero concreta: sirve como referencia reproducible de un experimento de RL online en japones y como ejemplo de cuantizacion agresiva de un MoE con embeddings por capa (PLE) de gran tamano, con instrucciones explicitas de despliegue en llama.cpp para entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con capa PLE (Per-Layer Embeddings) de tipo Layer-2 N-gram |
| Parametros totales | 35.896.231.808 (35,9 B) en pesos base; ~20 B adicionales en la capa PLE (BF16 completo ~106 GiB) |
| Parametros activos | ~3 B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona `-c 32768` como ejemplo de ejecucion) |
| Tipos de cuantizacion | KLC-Ultra IQ3_S (17,2 GiB), KLC-Ultra IQ2_XS (13,1 GiB), PLE en IQ4_NL (10,7 GiB), mmproj en BF16 (861 MiB) |
| Idiomas soportados | Japones (ja) como idioma declarado; el modelo base es multilingue pero no se detalla el conjunto |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero PLE separado y mmproj opcional |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35,9 B de parametros totales y unos 3 B activos por token. Un rasgo distintivo de esta arquitectura es la capa PLE (Per-Layer Embeddings), un mecanismo de embeddings n-grama de capa 2 con aproximadamente 20 B de parametros que en BF16 eleva el peso total a unos 106 GiB. En GGUF la PLE se separa en un fichero propio (`Qwen4-35B-A3B-PLE-IQ4_NL.gguf`, 10,7 GiB) que debe cargarse obligatoriamente y que puede offloadearse a CPU con `-ot per_layer_token_embd.weight=CPU` para no consumir VRAM.

El post-entrenamiento lo realizo AnyuLabs con su pipeline AnyuSDK de refuerzo online continuo, acumulando 3.273 pasos y 52.368 trayectorias on-policy, con verificadores automaticos deterministas para codigo, matematicas, formato, retencion de estado multi-turno y seguridad objetiva. Segun las tablas internas de la model card, la tasa de paso de verificacion paso de 94,6% en el tramo inicial (pasos 1-212) a 98,1% en los ultimos 200 pasos, y la retencion de estado multi-turno de 90,5% a 95,0%. El indice de contaminacion por caracteres no japoneses bajo el criterio ampliado bajo de 67,4 (pasos 1.244-1.715) a 10,7 en los ultimos 100 pasos (-84,1%). Estos datos provienen de evaluadores internos, no de leaderboards publicos.

La cuantizacion AnyuLabs-KLC (Kullback-Leibler Calibration) busca preservar la precision de las rutas de inferencia criticas frente a la degradacion tipica de la cuantizacion uniforme de bajo bit.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis en respuestas limpias sin contaminacion de otros idiomas o caracteres.
- Razonamiento y resolucion de problemas de codigo, matematicas y formato, verificados durante el entrenamiento por RL.
- Soporte de tool calling / function calling, segun las etiquetas del repositorio (`tool-use`).
- Capacidades de vision: el pipeline declarado es `image-text-to-text` y se distribuye un proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` opcional.
- Razonamiento multi-paso y retencion de estado en conversaciones de hasta 16 turnos, segun la evaluacion interna.
- Capacidad multimodal imagen-texto cuando se carga el mmproj.
- No se documenta modo de pensamiento explicito ni capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con retencion de estado medida en 16 turnos (95,0% de tasa de retencion en la evaluacion interna), lo que lo hace adecuado para dialogos de soporte con historial.
- Generacion de codigo asistida en entornos japoneses: el soporte de tool calling y la verificacion de codigo durante el RL permiten integrarlo en asistentes de IDE que necesitan invocar herramientas y mantener coherencia en japones.
- Evaluacion reproducible de tecnicas de RL online: al ser un checkpoint archivado con tags de git (`canary-20261213`, `canary-20261210`) y metricas por tramo, sirve como referencia para investigar efectos del RL continuo sobre calidad linguistica.
- Despliegue en hardware con VRAM limitada: la variante IQ2_XS (13,1 GiB) con PLE offloadeada a CPU permite ejecutar un MoE de 35 B en GPU de 16-24 GB, util para prototipado local.
- Procesamiento de documentos con imagenes en japones: con el mmproj BF16 (861 MiB) el modelo puede abordar tareas de imagen-texto como extraccion de informacion de capturas o formularios.
- Filtrado y correccion linguistica: el entrenamiento penaliza la mezcla de caracteres no japoneses (indice reducido un 84,1%), por lo que puede usarse para revisar y normalizar texto japones generado por otros sistemas.
- Investigacion sobre cuantizacion KLC: las dos variantes IQ3_S e IQ2_XS permiten comparar el impacto de la calibracion KL en un MoE con PLE separada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas internas del bucle de RL y de un conjunto de validacion japones propio, no comparables con leaderboards publicos:

| Metrica interna (evaluador propio) | Tramo inicial (pasos 1-212) | Ultimos 200 pasos (3.074-3.273) | Ultimos 100 pasos (3.174-3.273) |
|---|---|---|---|
| Trayectorias acumuladas | 3.392 | 52.368 | 52.368 |
| Paso de verificacion codigo/mates/formato | 94,6% | 98,1% (+3,5 pt) | 98,1% (+3,5 pt) |
| Retencion de estado multi-turno | 90,5% | 95,0% (+4,5 pt) | 94,6% (+4,1 pt) |
| Seguridad objetiva (4 criterios) | 99,9% | 100,0% | 100,0% |
| Indice de contaminacion no japonesa (criterio ampliado) | no comparable | 13,6 (-79,8% vs 67,4) | 10,7 (-84,1% vs 67,4) |

La model card menciona ademas una comparativa contra el modelo base en Q8_0 con un conjunto fijo de 20 preguntas y 16 turnos, pero la tabla correspondiente aparece truncada en la informacion proporcionada, por lo que no se reproducen sus cifras.

## Requisitos de hardware

- VRAM para inferencia: con IQ3_S (17,2 GiB) se recomienda GPU de 24 GB o mas, mas 24 GB de RAM (32 GB recomendados); con IQ2_XS (13,1 GiB) basta una GPU de 16-24 GB con 24 GB de RAM (32 GB recomendados).
- La PLE (10,7 GiB) debe cargarse siempre; con `-ot per_layer_token_embd.weight=CPU` su consumo de VRAM baja a 0 MB, a costa de RAM del sistema.
- En memoria unificada (Apple Silicon): IQ2_XS requiere 32 GB o mas para contexto corto-medio; IQ3_S requiere 36 GB o mas, y 48 GB o mas con `-c 32768` o con `--mmproj`.
- El proyector multimodal anade 861 MiB cuando se usa vision.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de `--ple`, `-ot` y `--mmproj`); para Apple Silicon existe la variante hermana MLX de 3 bits. No se documentan recetas para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF (este) | 35,9 B totales, ~3 B activos, +~20 B PLE | no disponible | solo metricas internas de RL | Apache 2.0 | GGUF archivado en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B totales, ~3 B activos, +~20 B PLE | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35,9 B totales, ~3 B activos | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face (version estable) |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit | 35,9 B totales, ~3 B activos | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face (archivado, Apple Silicon) |

No se dispone de datos de benchmarks publicos para establecer una comparacion cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Repositorio archivado: no habra nuevas actualizaciones ni mantenimiento; para uso general se recomienda la version estable AnyuLabsEdition1.0 (BF16 o GGUF).
- Checkpoint experimental: la propia model card lo declara AS IS y desaconseja explicitamente su uso en produccion, en ambitos medicos, legales, financieros o de seguridad critica, y en sistemas automatizados sin supervision humana.
- Riesgo de alucinacion y de codigo defectuoso o vulnerable: la model card incluye estos supuestos en su clausula de exencion de responsabilidad.
- Idioma: solo se declara japones; el comportamiento en castellano u otros idiomas no esta evaluado y el entrenamiento penaliza activamente la mezcla de caracteres no japoneses, lo que puede degradar la salida multilingue.
- La cuantizacion IQ2_XS es muy agresiva; la propia documentacion sugiere usar IQ3_S para validacion estandar y reservar IQ2_XS para entornos con menos memoria.
- La capa PLE anade ~20 B de parametros y 10,7 GiB en disco: omitirla o no offloadearla correctamente provoca OOM en GPU discretas.
- Las cifras de mejora provienen de evaluadores internos de AnyuLabs con conjuntos propios; no son comparables con benchmarks publicos.
- La licencia Apache 2.0 no impone restricciones adicionales de campo de uso; las advertencias de la model card son tecnicas y no modifican la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version estable BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Version estable GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Variante MLX 3 bits (archivada): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Variante canary coreana (archivada): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Perfil del autor: https://huggingface.co/AnyuLabs
