# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1 es una cuantizacion modular de precision mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte. Se trata de una arquitectura MoE (mixture of experts) con 15.360 expertos enrutados, cuantizada con el esquema propietario HTR-W1.1 (quarter-bit fractional trellis, generador rdna24) a una media de 1,5518 bits por peso (bpw). El objetivo declarado es que el modelo completo quepa residente en GPU y RAM (~111,6 GiB) en una unica placa AMD Strix Halo de 128 GB (gfx1151), con tablas Engram comprimidas en NVMe (~104 GB adicionales).

El modelo destaca por su estrategia de cuantizacion extrema: reparto K5/K4 en el backbone denso, un knapsack convexo global sobre los 15.360 expertos enrutados (con niveles K1.00 a K2.50), y capas MTP de borrador (DSpark-5) cuantizadas a K2.00 para decodificacion especulativa. Incluye artefactos para intercambios modulares sin recalibracion (plan de asignacion, estadisticas de enrutamiento y matrices de Fisher/Hessian).

Su relevancia es de nicho: demuestra que un MoE de gran tamano puede ejecutarse integramente en un equipo de escritorio con memoria unificada de 128 GB, a costa de una perdida de precision agresiva y de un ecosistema de inferencia muy especifico (RDNA 3.5 / gfx1151).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas MTP de borrador (DSpark-5) y tablas Engram n-gram |
| Parametros totales | No disponible (el repo pesa 269,7 GB; la cuantizacion ocupa ~111,6 GiB en GPU/RAM) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HTR-W1.1 (trellis fraccional de cuarto de bit, generador rdna24); niveles K1.00, K1.25, K1.50, K2.00, K2.50, K4, K5; media global 1,5518 bpw en expertos enrutados; tablas Engram en lm4 de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 269,7 GB); sidecars lm4 comprimidos para Engram |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 15.360 expertos enrutados, atencion con proyecciones desacopladas (wq_a, wq_b, wkv, wo_a, wo_b), expertos compartidos (shared_experts.{w1,w2,w3}) y un mecanismo Engram de tablas n-gram en capas L1 y L14. La cuantizacion HTR-W1.1 aplica un reparto diferenciado: K5 en head, expertos compartidos, wq_a, wkv, wo_b y engram.wkv; K4 en wq_b y en wo_a agrupado en 8 bloques diagonales. Sobre los expertos enrutados se resuelve un knapsack convexo global con la distribucion K1.00: 4256, K1.25: 2032, K1.50: 3751, K2.00: 3779, K2.50: 1542 (98,50 GiB en total).

La calibracion usa un pack MaCa de 8.001.536 tokens con proporcion 2K/4K/8K = 0,50/0,28/0,22, que incluye 3.497 completaciones autogeneradas on-policy por DeepSeek-V4.1 (allow_tf32=False), mas una Fisher H_out de 128 secuencias con bloques diagonales 128x128 muestreados por etiqueta sobre moe_residual, shared_experts y attn.wo_b. Se emplean scale_refit y shared_layer_su en los expertos enrutados, y una mezcla softp_sq_blend para estabilizar las colas de la distribucion. Las tablas Engram se comprimen a lm4 (4 bits) con 20,16 dB de SQNR frente a los ~101,5 GB en FP8 crudo. Se conservan hessians_dense/, alloc_plan.json y routing_stats.safetensors para permitir intercambios modulares SO4/K3+ sin recalibrar. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, RLHF/DPO).

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de gran escala.
- Decodificacion especulativa mediante 3 capas MTP DSpark-5 (mtp_00 a mtp_02, 128 expertos cada una a K2.00).
- Memoria n-gram Engram en capas L1 y L14 para recuperacion de patrones locales.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Inferencia local en estacion de trabajo con AMD Strix Halo: el modelo cabe integramente en 128 GB de memoria unificada (~111,6 GiB) con las tablas Engram en NVMe, lo que permite ejecutar un MoE de gran escala sin GPU de datacenter.
- Experimentacion en cuantizacion extrema: el repo incluye plan de asignacion, estadisticas de enrutamiento y matrices de Fisher/Hessian, utiles para investigar tecnicas de cuantizacion por debajo de 2 bpw y comparar niveles K.
- Intercambios modulares sin recalibracion: los artefactos hessians_dense/ y alloc_plan.json permiten sustituir bloques por variantes SO4 o K3+ manteniendo la calibracion existente.
- Evaluacion de decodificacion especulativa: las capas MTP DSpark-5 cuantizadas a K2.00 sirven para medir el impacto de la cuantizacion en el borrador y en la tasa de aceptacion.
- Prototipado de pipelines de generacion de texto en entornos con memoria unificada, aprovechando la licencia MIT para uso comercial interno.
- Estudio de compresion de tablas n-gram: los sidecars lm4 con 20,16 dB de SQNR permiten analizar el compromiso entre tamano (~52 GB por tabla) y fidelidad frente a FP8 (~101,5 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~111,6 GiB para el modelo residente, mas ~104 GB de sidecars Engram comprimidos en NVMe.
- GPU objetivo: una unica AMD Strix Halo de 128 GB (gfx1151, RDNA 3.5). No se documenta soporte para NVIDIA A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer con menos de 128 GB de memoria unificada.
- Opciones de despliegue: no disponible (la model card no menciona vLLM, llama.cpp, Ollama ni TGI; el esquema HTR-W1.1 y el generador rdna24 son especificos del autor).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1 | No disponible (MoE, 15.360 expertos) | No disponible | Sin benchmarks publicados | MIT | Hugging Face (hstolte) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base referenciado.

## Limitaciones y advertencias

- Cuantizacion agresiva: media de 1,5518 bpw en expertos enrutados, con niveles K1.00 en 4.256 expertos; la perdida de calidad frente al modelo base no esta cuantificada con benchmarks.
- Riesgo de alucinacion: no evaluado; la cuantizacion extrema puede degradar la coherencia en tareas de razonamiento y codigo.
- Hardware muy especifico: disenado para AMD Strix Halo (gfx1151); no hay garantia de funcionamiento en otras plataformas ni herramientas de inferencia estandar.
- Dependencia de sidecars externos: las tablas Engram (~104 GB) residen en NVMe comprimido, lo que introduce latencia de E/S y requiere gestion de ficheros adicional.
- Idiomas y contexto: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y los artefactos derivados pueden estar sujetos a condiciones adicionales no detalladas.
- Repositorio sin descargas ni likes en el momento de la consulta; ecosistema y soporte comunitario inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
