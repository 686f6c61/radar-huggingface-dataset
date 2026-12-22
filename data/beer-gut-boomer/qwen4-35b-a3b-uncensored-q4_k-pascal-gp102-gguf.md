# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF es una cuantizacion GGUF de 4 bits del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario Beer-Gut-Boomer. Se trata de una mezcla de expertos (MoE) de 35B de parametros totales con aproximadamente 3B activos, derivada del modelo base Qwen/Qwen4-35B-A3B bajo licencia Apache 2.0, y ajustada para eliminar las restricciones de contenido del modelo original.

La particularidad de esta cuantizacion es que esta optimizada especificamente para GPUs NVIDIA Pascal GP102 (sm_61), como Quadro P6000, Tesla P40 y GTX 1080 Ti, que carecen de Tensor Cores FP16/BF16 y dependen de unidades INT8 \_\_dp4a. El autor aplica una mezcla de precision Q4_K en los tensores MoE enrutados y Q8_0 en los tensores criticos (atencion, SSM, cabezas LM), con un total de 6,17 BPW y unos 41,5 GiB en shards principales. Incluye tambien un drafter especulativo DFlash2 (K=7) y un proyector de vision F16.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con vision y contexto de 131K en hardware Pascal de segunda mano (2x GTX 1080 Ti de 11 GB, 2x P6000 o 2x Tesla P40), un nicho de hardware con gran presencia en entornos de bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida con tronco Gated DeltaNet (SSM) y atencion; incluye vision projector |
| Parametros totales | 35B (segun nombre del modelo; no verificado por el autor) |
| Parametros activos | A3B, aproximadamente 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | 32K en 2x GTX 1080 Ti; 131K en 2x Quadro P6000 / 2x Tesla P40 |
| Tipos de cuantizacion | Q4_K (tensores MoE enrutados), Q8_0 (atencion, SSM, expertos compartidos, LM head, embeddings por capa), F32 (norms, routers, escalas); 6,17 BPW global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards principales) + GGUF para drafter DFlash2 + GGUF para proyector de vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con un tronco hibrido que combina capas de atencion con un modulo Gated DeltaNet (SSM), segun se desprende de las referencias a tensores `ssm_*` y `attn_*` en la model card. La cuantizacion mantiene 123 tensores MoE enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) en Q4_K, 431 tensores criticos en Q8_0 y 358 tensores en F32, con una auditoria declarada de 912/912 tensores. No se incluyen BF16 ni FP16 en el tronco, ni cuantizaciones IQ con tablas de busqueda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La variante "Uncensored" implica un ajuste posterior para reducir los rechazos del modelo original, pero no se documenta el metodo ni los datos empleados. La innovacion tecnica destacable es la inclusion de un drafter especulativo DFlash2 (K=7, 5 capas, Q8_0, 412 MB) para decodificacion especulativa, junto con un motor multi-GPU sFNX derivado de johnfink8/sfnx que soporta `gu_q4k_launch` y `dn_q4k_launch` con 47 registros y 0 spills.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico: el autor declara 9/10 en AIME 2024 (N=10).
- Capacidades de vision mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf` (qwen3vl_merger, projection_dim=2048).
- Soporte de agentes y razonamiento multi-paso, segun la guia AGENT_HARNESS_AND_VISION_GUIDE.md referenciada.
- Decodificacion especulativa mediante DFlash2 (K=7) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo "uncensored": reduce los rechazos del modelo base, sin documentacion del metodo.

## Casos de uso

- Inferencia en hardware Pascal de segunda mano: el modelo esta disenado para ejecutarse en 2x GTX 1080 Ti (11 GB), 2x Quadro P6000 o 2x Tesla P40, aprovechando las unidades INT8 \_\_dp4a y evitando Tensor Cores inexistentes en sm_61. Es adecuado para laboratorios o desarrolladores con GPUs antiguas de 48 GB en total.
- Asistente conversacional con contexto largo: los 131K tokens de contexto en 2x P6000/P40 permiten mantener conversaciones extensas o procesar documentos largos sin truncar.
- Analisis de imagenes y documentos con vision: el proyector F16 habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o diagramas, integrado en un pipeline multimodal.
- Agentes autonomos multi-paso: la guia de harness agentico y el soporte de decodificacion especulativa permiten ejecutar bucles de razonamiento y llamadas a herramientas en entornos con recursos limitados.
- Razonamiento matematico y resolucion de problemas: el rendimiento declarado de 90% en AIME 2024 (N=10) lo hace util para asistencia en problemas de competicion o verificacion de calculos.
- Generacion de codigo en entornos sin Tensor Cores: al mantener Q8_0 en atencion y LM head, preserva calidad en tareas de programacion mientras reduce el uso de VRAM.
- Despliegue en servidores con CPU Intel Ivy Bridge o superior: el motor sFNX evita instrucciones AVX2/FMA3/BMI2/AVX-512, permitiendo ejecucion en Xeon E5 v2 de 2013 con 32-64 GB de RAM.

## Benchmarks y rendimiento

| Benchmark | Resultado | Verificado |
|---|---|---|
| AIME 2024 (N=10) | 90,0% (9/10) | No (declarado por el autor) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,75 GiB de pesos en GPU (10,11 GiB por tarjeta en configuracion de 2 GPUs), con 20,77 GiB de embeddings residentes en RAM del host (`FNX_NGRAM=ram`). En 2x GTX 1080 Ti se verifico un uso de 8.704 MiB por tarjeta con `FNX_ARENA=1` y `FNX_GPU1_RESERVE_MIB=1024`, dejando unos 2,5 GiB libres por tarjeta.
- GPU recomendadas: 2x Quadro P6000 (48 GB totales, ~13 GiB/tarjeta, 131K de contexto), 2x Tesla P40 (48 GB totales), 2x GTX 1080 Ti (11 GB cada una, 32K de contexto). Configuraciones de 4x u 8x GTX 1080 Ti mediante `FNX_NCARD=4` u `FNX_NCARD=8`.
- Cabe en consumer GPU: si, en 2x GTX 1080 Ti (Pascal, 11 GB). No se mencionan otras consumer GPUs.
- Opciones de despliegue: motor sFNX (repositorio Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race), compatible con llama.cpp por el formato GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que DFlash2 acelera la generacion mediante decodificacion especulativa, pero no aporta cifras.
- CPU y RAM del host: Intel Xeon E5 v2 (Ivy Bridge, 2013) o superior, sin instrucciones AVX2/FMA3/BMI2/AVX-512; se recomienda 32 GB de RAM como minimo y 64 GB ideal, o `FNX_NGRAM=disk` sobre NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF | 35B totales / ~3B activos | 32K-131K segun configuracion | AIME 2024: 90% (N=10) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada. La diferencia principal frente al modelo base es la cuantizacion Q4_K/Q8_0 optimizada para Pascal y la eliminacion de restricciones de contenido; frente al hermano Q8_0, esta version reduce el uso de VRAM a cambio de una ligera perdida de precision en los tensores MoE enrutados.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": puede generar contenido que el modelo base rechazaria, lo que implica riesgos de seguridad y de cumplimiento en entornos productivos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion Q4_K en tensores MoE puede incrementar ligeramente la degradacion en tareas sensibles a la precision.
- El unico benchmark declarado (AIME 2024, N=10) tiene una muestra muy pequena y no esta verificado, por lo que su valor estadistico es limitado.
- El contexto maximo depende de la configuracion de hardware: 32K en 2x GTX 1080 Ti y 131K en 2x P6000/P40.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DFlash2 tienen la misma licencia; conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La cuantizacion esta optimizada exclusivamente para Pascal GP102 (sm_61); en otras arquitecturas puede no aprovechar las optimizaciones y requerir motores alternativos.
- No se documentan idiomas soportados ni capacidades de tool calling, lo que limita su evaluacion en escenarios multilingues o de agentes con herramientas.
- El motor sFNX es un proyecto derivado de johnfink8/sfnx; su madurez y soporte a largo plazo no estan garantizados.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano Q8_0: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Motor de inferencia sFNX: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Guia de agentes y vision: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/AGENT_HARNESS_AND_VISION_GUIDE.md
- Guia de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Drafter DFlash2 (atribucion): RadixArk/Qwen4-35B-A3B-Dflash2 (Apache 2.0)
