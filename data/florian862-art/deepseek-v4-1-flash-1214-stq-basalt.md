# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Basalt es un paquete cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario florian862-art en Hugging Face. Se trata de una cuantizacion STQ (Structured Trellis Quantization) con codificacion `PAIR1` v8 sobre los 40 niveles MoE (15.360 expertos enrutados) del modelo original, disenada para ejecutarse en el motor Basalt v0.8.0+ sobre estaciones de trabajo con GPU NVIDIA y CPUs con AVX2. El modelo base es un transformer MoE multimodal de DeepSeek con backbone nativo en MXFP8/BF16, proyector de vision BF16, drafter especulativo DSpark en Q8_0 y tabla Engram convertida a Q6_K.

La propuesta central es reducir el requisito de memoria de un modelo de gran escala a 122-217 GiB de RAM+VRAM activas, con los 150 GiB de flujos Engram transmitidos directamente desde NVMe mediante `--ple-io direct` (0 GiB en RAM). El repositorio ocupa 1704,3 GB en disco. La licencia declarada es MIT y el pipeline es image-text-to-text, con soporte de ingles y chino. Con 731.609 descargas y 25 likes, es un paquete popular dentro de la serie STQ del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (backbone nativo MXFP8/BF16, 40 capas MoE, 15.360 expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ `PAIR1` v8 con asignacion mixta de bits por experto; backbone MXFP8/BF16; proyector de vision BF16; drafter DSpark Q8_0; Engram Q6_K |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (archivo unico autocontenido); libreria Basalt |
| Tamano en disco | 1704,3 GB (repo); paks individuales de 279-374 GiB |
| RAM+VRAM activa | 122-217 GiB (segun tier de bpw) |
| Flujos Engram | 150,2 GiB en NVMe, 0 GiB en RAM con `--ple-io direct` |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Motor requerido | Basalt v0.8.0+ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con 40 capas MoE y 15.360 expertos enrutados. La cuantizacion STQ `PAIR1` aplica codificacion trellis estructurada sobre tiles de pesos rotados con Hadamard, asignacion mixta de bitrate por experto (mayor precision para expertos de alto impacto, menor para expertos frios) y compensacion de error consciente de activaciones, operando cerca del limite teorico de compresion de Shannon. Se preservan intactos el backbone nativo MXFP8/BF16 (atencion, expertos compartidos, embeddings y `lm_head`), el proyector de vision BF16 y el drafter especulativo DSpark en Q8_0.

La cuantizacion se realizo integramente desde los pesos oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214` con un pipeline propio de calibracion STQ, sin pesos GGUF de terceros ni expertos repackeados. La tabla Engram se convirtio a Q6_K con una similitud coseno superior a 0,9997 frente a MXFP8, ahorrando 38,6 GiB en disco. El pack `1.750bpw-v2` (actualizacion del 22 de diciembre de 2026) mejora un 3,9% la KLD multi-dominio en 6 de 6 grupos de dominio, suma 0,68 pp en WikiText-2 Top-1 y aumenta la aceptacion del drafter DSpark sin bucles. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con entrada de imagen y texto.
- Razonamiento y generacion de codigo en el modelo base (capacidades heredadas de DeepSeek-V4.1-Flash-1214; no se detallan en la model card).
- Decodificacion especulativa mediante el drafter DSpark en Q8_0, que acelera la generacion.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion con presupuesto de memoria reducido: 122-217 GiB de RAM+VRAM activas y 0 GiB de RAM para los flujos Engram.
- Multi-GPU con modo `--gpu-mode peer` y slots peer compactos.
- Kernels de decodificacion optimizados manualmente en CUDA y AVX2 con descompresion de pesos al vuelo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni otras modalidades.

## Casos de uso

- Inferencia local de un modelo multimodal de gran escala en estaciones de trabajo con GPU NVIDIA: el pack permite ejecutar DeepSeek-V4.1-Flash-1214 con 122-217 GiB de RAM+VRAM activas en lugar de requerir el modelo completo en memoria, gracias a la cuantizacion STQ y a la transmision de los flujos Engram desde NVMe.
- Analisis de imagenes y documentos con descripcion textual: el pipeline image-text-to-text y el proyector de vision BF16 permiten procesar imagenes acompanadas de instrucciones en ingles o chino.
- Despliegue en entornos con RAM limitada pero NVMe rapido: `--ple-io direct` mantiene 0 GiB de RAM para la tabla Engram, lo que hace viable el modelo en maquinas con 192 GiB de RAM sin spill a SSD (0,0% de spill segun el autor).
- Servicio multi-GPU con reparto de expertos: el modo `--gpu-mode peer` y los slots peer compactos permiten distribuir los expertos enrutados entre varias GPU para maximizar el numero de expertos residentes en VRAM.
- Generacion acelerada con decodificacion especulativa: el drafter DSpark en Q8_0 reduce la latencia de generacion en el modelo MoE, donde el cuello de botella es el ancho de banda de memoria (DDR5/PCIe) y no el computo.
- Evaluacion e investigacion de tecnicas de cuantizacion trellis: el pack sirve como referencia reproducible para comparar KLD multi-dominio, Top-1 en codigo y estabilidad de bucles frente a cuantizaciones escalares o por bloques.
- Prototipado de aplicaciones bilingues en ingles y chino sobre hardware de escritorio con CPU AVX2 y GPU consumer o profesional, aprovechando los kernels AVX2 wide-decode.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas internas de la cuantizacion:

| Metrica | Resultado |
|---|---|
| KLD multi-dominio (v2 vs v1) | -3,9% en 6/6 grupos de dominio |
| WikiText-2 Top-1 (v2 vs v1) | +0,68 pp |
| Similitud coseno Engram Q6_K vs MXFP8 | > 0,9997 |
| Spill a SSD con 192 GiB de RAM | 0,0% |
| Bucles en generacion | 0 |

## Requisitos de hardware

- VRAM+RAM activa: 122-217 GiB segun el tier de bpw seleccionado (el tier `1.750bpw-v2` requiere 122 GiB activos).
- Disco: 279-374 GiB por pack `.basalt`; el repositorio completo ocupa 1704,3 GB. Se recomienda NVMe para los 150,2 GiB de flujos Engram.
- RAM del sistema: 192 GiB elimina el spill a SSD segun el autor; con menos RAM el modelo sigue funcionando pero con trafico a disco.
- GPU: no se especifican modelos concretos; el pack esta disenado para estaciones de trabajo con GPU NVIDIA y soporta multi-GPU con `--gpu-mode peer`. No cabe en GPU consumer de VRAM estandar (24 GB) por el tamano del modelo; requiere configuraciones multi-GPU o GPU de datacenter.
- CPU: se requieren kernels AVX2 para el decodificador optimizado.
- Despliegue: exclusivamente mediante el motor Basalt v0.8.0+ (soporte nativo de DeepSeek-V4.1-Flash-1214 integrado via PR #2694 y STQ `PAIR1` v8 via PR #1793, #2215 y #2422). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que los kernels CUDA y AVX2 descomprimen pesos al vuelo en nanosegundos y que el cuello de botella es el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (este) | no disponible (MoE, 15.360 expertos) | no disponible | STQ PAIR1 v8, 122-217 GiB activos | MIT | Basalt v0.8.0+ |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MXFP8/BF16 nativo | no disponible en esta ficha | no disponible |
| Cuantizaciones GGUF convencionales de modelos MoE comparables | no disponible | no disponible | escalar/bloque | variable | llama.cpp |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada. El autor senala que la comparacion debe hacerse por KLD multi-dominio medido, Top-1 en codigo y estabilidad de bucles, no por la etiqueta de bpw.

## Limitaciones y advertencias

- Solo funciona con el motor Basalt v0.8.0+; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar.
- Requiere 122-217 GiB de RAM+VRAM activas y 279-374 GiB de disco por pack, ademas de NVMe para los flujos Engram; no es viable en equipos consumer convencionales.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- La cuantizacion introduce perdida de calidad respecto al modelo base; el autor recomienda evaluar KLD y Top-1 medidos en lugar de asumir equivalencia por bpw.
- No se documentan capacidades de tool calling, agentes ni modo thinking en la model card; no deben asumirse.
- El modelo es una cuantizacion de terceros (florian862-art) no oficial de DeepSeek; la licencia MIT declarada aplica al pack, pero no se detallan las condiciones de la licencia del modelo base en la informacion disponible.
- La model card esta truncada en la informacion proporcionada; pueden existir secciones adicionales con advertencias o requisitos no recogidos aqui.
- Riesgo de alucinacion y sesgos inherentes al modelo base: no cuantificados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de soporte nativo DeepSeek-V4.1-Flash-1214: https://github.com/jesdga95/basalt/pull/2694
- PR STQ PAIR1 v8: https://github.com/jesdga95/basalt/pull/1793
- PR multi-GPU peer mode: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y routing de VRAM: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
