# alesha-pro/LingSante-3.1-air-VL-W4A16

## Resumen

LingSante-3.1-air-VL-W4A16 es una cuantización INT4 del modelo multimodal médico LingSante-3.1-air-VL desarrollado por inclusionAI (Ant Group), publicada por el usuario alesha-pro. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 124.850 millones de parámetros totales y aproximadamente 5.500 millones activos por token, disenado especificamente para tareas de salud y medicina con capacidad de procesamiento de imagen y texto.

La relevancia de esta version cuantizada radica en que el checkpoint original en BF16 ocupa 232,55 GiB y requiere GPUs de centro de datos de 80-141 GB. Esta cuantizacion W4A16 reduce el peso a 70,85 GiB, permitiendo su despliegue completo en 4 GPUs consumer RTX 3090 (96 GB) manteniendo vision, razonamiento y tool calling intactos, gracias a que solo se cuantizan los expertos enrutados (96,75% de los parametros) mientras el resto de subsistemas permanece en BF16/F32.

El modelo soporta una ventana de contexto de 262.144 tokens mediante YaRN 2x, con una arquitectura hibrida que combina 35 capas de atencion lineal KDA con 7 capas de atencion Gated MLA, lo que permite una cache KV de memoria casi constante incluso en contextos muy largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration (MoE hibrida: 35 capas KDA linear attention + 7 capas Gated MLA, 512 expertos enrutados) |
| Parametros totales | 124.848.460.496 (124,85B) |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 262.144 tokens (256K, via YaRN 2x) |
| Tipos de cuantizacion | W4A16 simetrica INT4, group_size=32, clipping MSE-optimal por grupo; resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de 42 capas que combina dos mecanismos de atencion: 35 capas de atencion lineal KDA (constante en memoria, aproximadamente 18 MiB por secuencia y GPU) y 7 capas de Gated MLA con latente comprimido de 576 dimensiones. El modelo cuenta con 512 expertos enrutados, 40 expertos compartidos y 40 routers, con un tamano de intermedio MoE de 768. Incluye un codificador de vision basado en qwen3_moe_vit con proyector multimodal.

La cuantizacion aplicada es selectiva: solo se cuantizan los 61.440 tensores de expertos enrutados (96,75% de los parametros) a INT4 W4A16 simetrico con group_size=32 y clipping MSE-optimal, mientras que los 1.123 tensores restantes (codificador de vision, proyector, embeddings, lm_head, MLPs densos, expertos compartidos, routers y todas las capas de atencion) permanecen en BF16/F32 sin tocar. El layout `pack-quantized` de compressed-tensors es compatible de forma nativa con Marlin W4A16 en Ampere, Ada, Hopper y Blackwell, y el group_size=32 permite TP=4 (moe_intermediate_size 768 se divide en 192 por GPU, divisible entre 32). No se han publicado detalles sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal con modo de pensamiento (reasoning parser `ling3`).
- Procesamiento de imagen y texto (image-text-to-text): OCR nativo, analisis de imagenes medicas y documentos.
- Tool calling / function calling nativo (tool-call parser `ling3`).
- Razonamiento multi-paso y soporte para agentes.
- Capacidades medicas y de salud (tags medical, healthcare).
- Contexto largo de hasta 262.144 tokens con cache KV BF16 sin perdida.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Analisis de imagenes medicas: el modelo puede procesar radiografias, ecografias o informes escaneados junto con texto clinico gracias a su codificador de vision BF16 intacto, adecuado para tareas de apoyo al diagnostico y triaje documental.
- Asistencia clinica conversacional: gestion de dialogos multi-turno con historiales de paciente extensos aprovechando la ventana de 256K tokens y la cache KV de memoria casi constante.
- Extraccion de informacion de historiales: procesamiento de documentos medicos largos (informes, analiticas, notas de evolucion) para estructurar datos mediante tool calling.
- Generacion de resumenes de literatura medica: ingesta de articulos o guias clinicas extensas y sintesis con razonamiento multi-paso.
- Despliegue en infraestructura propia con GPUs consumer: al caber en 4x RTX 3090 (96 GB), permite ejecutar un modelo medico de 124B en entornos con presupuesto limitado sin depender de GPUs de centro de datos.
- Agentes de soporte sanitario: integracion en pipelines con SGLang o vLLM usando los parsers `ling3` para orquestar consultas a bases de datos clinicas mediante function calling.
- OCR y digitalizacion de documentacion clinica: extraccion de texto de formularios, recetas e informes escaneados con el codificador de vision.

## Benchmarks y rendimiento

Rendimiento medido en 4x RTX 3090 (96 GB, PCIe 3.0, TP=4, SGLang 0.5.23, contexto maximo 262.144, single-request, 256 tokens de salida, thinking desactivado):

| Benchmark | Tokens de prompt | TTFT | Prefill | Velocidad de decodificacion | VRAM pico/GPU |
|---|---|---|---|---|---|
| Texto 1K | 981 | 0,372 s | no disponible | 138,9 tok/s | no disponible |
| Texto 200K | ~200.000 | no disponible | no disponible | 99,9 tok/s | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 70,85 GiB de pesos en total (aproximadamente 18,4 GiB por GPU con TP=4); cache KV BF16 sin perdida de hasta 286.593 tokens en 96 GB.
- Hardware minimo verificado: 4x RTX 3090 (24 GB cada una, sm_86), 96 GB totales, con P2P habilitado.
- El checkpoint BF16 original requiere 4x GPUs de 80-141 GB (A100/H100); esta cuantizacion lo reduce a GPUs consumer de 24 GB.
- No cabe en una unica GPU consumer; requiere al menos 4 GPUs de 24 GB en TP=4.
- Opciones de despliegue: SGLang 0.5.23 (verificado), vLLM (soportado por tags), transformers. Compatible con kernels Marlin W4A16 en Ampere, Ada, Hopper y Blackwell.
- Throughput medido: 138,9 tok/s a 1K de prompt y 99,9 tok/s a 200K en 4x RTX 3090.
- No habilitar decodificacion especulativa NEXTN/MTP: el modelo upstream no incluye capas MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Cuantizacion | Licencia | Hardware minimo |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-W4A16 (este) | 124,85B / 5,5B | 256K | W4A16 INT4 (70,85 GiB) | MIT | 4x 24 GB |
| LingSante-3.1-air-VL (base BF16) | 124,85B / 5,5B | 256K | BF16 (232,55 GiB) | MIT | 4x 80-141 GB |
| Ling-3.0-flash-VL-int4 (Ant Group) | no disponible | no disponible | INT4 pack-quantized | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos medicos multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo orientado a salud: no debe usarse como sustituto del criterio clinico profesional; riesgo de alucinacion en contextos medicos con consecuencias potencialmente graves.
- Sesgos conocidos: no disponible (no se documentan en la informacion proporcionada).
- Idiomas soportados no especificados; el rendimiento fuera del ingles o chino es incierto.
- Aunque la cuantizacion preserva los subsistemas sensibles en BF16, la cuantizacion INT4 de los expertos puede introducir degradacion sutil en tareas de razonamiento complejo no medida en los benchmarks publicados.
- Requiere configuracion correcta de TP=4 y group_size=32 para compatibilidad con Marlin; otros valores de group_size fallan la comprobacion de divisibilidad.
- No habilitar NEXTN/MTP: el modelo no incluye capas especulativas y su activacion provocaria errores.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el uso clinico recae en el desplegador.
- El repo tiene pocas descargas (332) y likes (3); no es una publicacion oficial del autor del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/alesha-pro/LingSante-3.1-air-VL-W4A16
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Licencia MIT: https://opensource.org/licenses/MIT
- Perfil del autor de la cuantizacion: https://x.com/superalesha
