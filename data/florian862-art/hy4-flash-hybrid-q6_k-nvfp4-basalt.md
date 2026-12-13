# florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt

## Resumen

Hy4-flash Hybrid 25L-Q6_K / 16L-NVFP4 para Basalt es un empaquetado comunitario cuantizado del modelo multimodal `tencent/Hy4-flash`, un transformer de mezcla de expertos (MoE) con 220.000 millones de parametros totales y 12.000 millones activos por token. El pack combina dos esquemas de cuantizacion en un unico fichero `.basalt` v2: los 25 estratos MoE mas sensibles (L01–L08 y L17–L33) en Q6_K y los 16 restantes (L09–L16 y L34–L41) en NVFP4, con el objetivo de maximizar la fidelidad frente al checkpoint BF16 original manteniendo un tamano manejable.

Lo desarrolla el usuario independiente `florian862-art` a partir del checkpoint oficial BF16 de Tencent y del pack autocontenido `jesdga/Hy4-flash-Basalt`, que aporta pesos densos, proyecciones Q8_0, tabla Engram E4M3, torre de vision SigLIP2 en BF16, tokenizer y un drafter especulativo DFly2 en BF16. El pack esta disenado para ejecutarse en el motor de inferencia Basalt sobre hardware con 192 GB de RAM y una o dos GPUs NVIDIA Blackwell, y es compatible con el formato estandar sin necesidad de parches.

Su relevancia radica en que reduce el error de divergencia (KLD medio 0,13973 frente a 0,209 del pack NVFP4 oficial) a costa de 21,6 GiB adicionales de disco, lo que lo convierte en la opcion de mayor fidelidad dentro de la familia de packs hibridos publicados para este modelo. El contexto, los idiomas y la licencia heredan las condiciones del modelo base de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 220.000 millones |
| Parametros activos | 12.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (25 estratos MoE), NVFP4 (16 estratos MoE), Q8_0 (proyecciones), E4M3 (tabla Engram), BF16 (torre de vision y drafter) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | `.basalt` v2 (Q6_K, NVFP4, Q8_0, BF16, F8_E4M3_RAW) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 220.000 millones de parametros totales y 12.000 millones activos, disenado para tareas multimodales de imagen a texto. El pack incorpora la torre de vision SigLIP2 en BF16, una tabla Engram de 59,0 GiB en formato E4M3 que permanece mapeada en memoria (mmap) sobre SSD NVMe y no se contabiliza en la RAM cargada, proyecciones Q8_0 y un drafter especulativo DFly2 en BF16 para decodificacion especulativa.

La cuantizacion se realizo directamente desde los safetensors BF16 oficiales de `tencent/Hy4-flash` mediante redondeo determinista y sin calibracion (`quantize_row_q6_K_ref` de ggml), sin pesos de terceros ni datos de calibracion. Los 25 estratos MoE con mayor sensibilidad se mantienen en Q6_K y los 16 restantes en NVFP4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes mediante la torre de vision SigLIP2 incluida en el pack.
- Decodificacion especulativa mediante el drafter DFly2 en BF16, que acelera la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo acepta pares imagen-texto y puede generar descripciones detalladas o responder preguntas sobre el contenido visual, aprovechando la torre SigLIP2 en BF16 incluida en el pack.
- Procesamiento de documentos escaneados en chino e ingles: al soportar ambos idiomas y entrada visual, puede extraer y resumir texto de imagenes de documentos en flujos de digitalizacion.
- Asistencia conversacional bilingue (en/zh): adecuado para atencion al cliente o soporte interno en organizaciones que operan en ambos mercados, con generacion de texto de alta fidelidad gracias al KLD reducido del pack.
- Investigacion sobre cuantizacion: el pack sirve como referencia reproducible para estudiar el impacto de esquemas hibridos Q6_K/NVFP4 en la calidad de un MoE de 220.000 millones de parametros, con metricas KLD y Top-1 publicadas.
- Despliegue en estaciones de trabajo con 192 GB de RAM: permite ejecutar un modelo de 220.000 millones de parametros en hardware de gama alta de consumo profesional (2× RTX 5070 Ti o 1× RTX 5090) sin recurrir a clústeres.
- Evaluacion comparativa de motores de inferencia: util para medir el rendimiento de Basalt frente a otras soluciones en cargas multimodales con decodificacion especulativa.
- Generacion de codigo y matematicas: no disponible en la informacion proporcionada.

## Benchmarks y rendimiento

Resultados medidos con `basalt-bench --kld 100 --kld-base hy4flash-bf16-base.kld` (T=1, perplejidad base 18,4162, `--gpu-mode split --kv fp8`) sobre 2× RTX 5070 Ti 16 GB, Intel Core Ultra 7 270K Plus (24 nucleos) y 192 GB DDR5, comparando 100 fragmentos y 25.500 filas frente al BF16:

| Pack | Tamano en disco | RAM cargada (total) | KLD medio | KLD mediano | KLD p99 | Top-1 | \|dlogp\| medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 oficial (`Hy4-flash-NVFP4.basalt`) | 147,8 GiB | 77,8 GiB (85,4) | 0,209 | no disponible | ~3,21 | 86,14% | no disponible |
| Este pack (25L Q6_K / 16L NVFP4) | 169,6 GiB | 100,0 GiB (107,2) | 0,13973 | no disponible | 2,4752 | 89,29% | no disponible |
| Pack Q5_K / Q4_K-Q5_K | 159,7 GiB | 91,0 GiB (98,2) | 0,14435 | no disponible | 2,4083 | 88,86% | no disponible |
| Pack Q4_K / Q3_K compacto | 139,7 GiB | 71,0 GiB (78,2) | 0,23735 | no disponible | 3,7949 | 85,08% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,2 GiB en GPU adicionales a la RAM del sistema, segun la model card.
- RAM recomendada: 192 GB (funciona de forma ajustada con 128 GB); la tabla Engram de 59,0 GiB permanece en mmap sobre SSD NVMe y no cuenta en la RAM cargada.
- GPU recomendadas: NVIDIA Blackwell, por ejemplo 2× RTX 5070 Ti de 16 GB o 1× RTX 5090 de 32 GB.
- Cabe en GPU de consumo: si, en RTX 5070 Ti y RTX 5090 con el modo `--gpu-mode split` de Basalt.
- Opciones de despliegue: motor Basalt (formato `.basalt` v2 estandar, sin parche de motor); en CPU AVX2 se recomienda la PR #955 para kernels K-quant multi-token.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD medio / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (25L Q6_K / 16L NVFP4) | 220B totales / 12B activos | no disponible | 0,13973 / 89,29% | tencent-hy-license | Hugging Face (comunidad) |
| Hy4-flash-NVFP4 oficial | 220B totales / 12B activos | no disponible | 0,209 / 86,14% | tencent-hy-license | Hugging Face (oficial) |
| Hy4-flash Hybrid Q5_K / Q4_K-Q5_K | 220B totales / 12B activos | no disponible | 0,14435 / 88,86% | tencent-hy-license | Hugging Face (comunidad) |
| Hy4-flash Hybrid Q4_K / Q3_K compacto | 220B totales / 12B activos | no disponible | 0,23735 / 85,08% | tencent-hy-license | Hugging Face (comunidad) |

## Limitaciones y advertencias

- Es un pack no oficial mantenido por un autor comunitario; no cuenta con el respaldo de Tencent ni del equipo de Basalt.
- La licencia `tencent-hy-license` impone condiciones especificas para uso comercial que deben revisarse en el enlace oficial antes de desplegar en produccion.
- Solo soporta ingles y chino; no hay cobertura documentada de otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible, por lo que no puede garantizarse un rendimiento adecuado en tareas de contexto largo.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de sesgo o factualidad para este pack.
- El pack requiere 192 GB de RAM para un funcionamiento holgado; con 128 GB el margen es ajustado y puede degradar el rendimiento.
- El rendimiento en CPU depende de kernels AVX2/AVX-512 y de la PR #955; en configuraciones sin estas extensiones la velocidad puede ser notablemente inferior.
- El tamano de 182,1 GB en disco y la tabla Engram de 59,0 GiB en NVMe exigen almacenamiento rapido y suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Pack autocontenido de referencia: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Model card de Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- PR #955 (kernels AVX2 K-quant): https://github.com/jesdga95/basalt/pull/955
- PR #938 (reparto dinamico multi-GPU): https://github.com/jesdga95/basalt/pull/938
- PR #1225 (correccion de split en 64 GB): https://github.com/jesdga95/basalt/pull/1225
- PR #1239: https://github.com/jesdga95/basalt/pull/1239
- Pack Q5_K / Q4_K-Q5_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack Q4_K / Q3_K compacto: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Apoyo al autor: https://ko-fi.com/florian862art
