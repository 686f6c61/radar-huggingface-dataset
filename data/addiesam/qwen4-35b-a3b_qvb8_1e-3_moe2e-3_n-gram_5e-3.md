# addiesam/Qwen4-35B-A3B_qvb8_1e-3_moe2e-3_n-gram_5e-3

## Resumen

Qwen4-35B-A3B_qvb8_1e-3_moe2e-3_n-gram_5e-3 es un paquete de pesos comprimidos del modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con mezcla de atencion lineal y completa) generado por el usuario addiesam mediante QVB8, un esquema de compresion con cota certificada del error L-infinito. No es un modelo nuevo ni un ajuste fino: es una version cuantizada del checkpoint bf16 original (113,6 GB) que reduce el peso en disco a 51,5 GB manteniendo una garantia formal de que el error de cada peso restaurado frente al original es inferior a un umbral tau (0,001 general, 0,002 en las 20.992 matrices de expertos MoE y 0,005 en la tabla n-gram).

El paquete esta pensado para ejecutarse en el motor de inferencia propio QVB8 (v1.5.1 o superior), que descodifica los pesos comprimidos en la GPU dentro de sus propios kernels CUDA. No carga en transformers ni en otros motores. Su proposito es permitir ejecutar un modelo de aproximadamente 35.000 millones de parametros totales con activacion dispersa (A3B) en hardware modesto: el autor documenta ejecucion en 2 x V100 de 16 GB con parte de los expertos y la cache KV en RAM del host, respondiendo prompts de 100.023 tokens sin agotar memoria.

La relevancia es doble: por un lado, demuestra un flujo de compresion con garantia de error por elemento (frente a aproximaciones como NVFP4, cuyo error maximo por elemento el autor mide en un 17,5% del mayor peso del bloque); por otro, ofrece una via practica para servir modelos MoE grandes en GPUs de consumo o de generacion anterior. El coste es fidelidad: la divergencia KL frente al original es 0,101, frente a 0,077 del paquete hermano con expertos a tau 1e-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y completa, cabeza MTP y torre de vision (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B en el modelo base (metadatos del Hub para este paquete: 828.760.723 tensores de pesos completos) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el autor documenta un prompt de 100.023 tokens procesado sin OOM |
| Tipos de cuantizacion | QVB8 con cota L-infinito: tau 0,001 general, 0,002 en expertos MoE, 0,005 en tabla n-gram; media de 7,71 bits por peso en los tensores comprimidos (8,5 en la tabla n-gram) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QVB8 (no compatible con transformers); incluye model.safetensors con los tensores exactos en bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, que combina capas de atencion lineal con capas de atencion completa, incorpora una cabeza de prediccion multi-token (MTP) y una torre de vision. Este paquete no entrena ni modifica el modelo: comprime sus pesos. Los routers MoE, los pesos de residual con compuerta, las proyecciones in_proj_a e in_proj_b de la atencion lineal, las normas y compuertas, y la torre de vision se conservan exactos en bf16 dentro de model.safetensors; el resto se comprime con QVB8.

La innovacion tecnica es el esquema de compresion certificada: para cada peso restaurado, el error frente al valor bf16 original queda acotado por tau, lo que permite razonar sobre la fidelidad por elemento en lugar de solo sobre metricas agregadas de salida. Los 21.435 tensores comprimidos incluyen las 20.992 matrices de expertos y 128 fragmentos de tabla n-gram; los expertos de cada carpeta (layers_00 a layers_39, mas mtp) se empaquetan en bundles de 256 expertos para respetar el limite de 20.000 archivos por repositorio del Hub. El paquete esta certificado para restauracion en fp16, aunque el motor ejecuta con activaciones bf16. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y matematicas, con soporte de modo thinking (etiquetas think) segun el modelo base.
- Generacion de codigo.
- Entrada de imagen: la torre de vision se almacena exacta en bf16 y se activa con --vision on en el motor.
- Prediccion multi-token (MTP) para decodificacion especulativa, integrada en la arquitectura del modelo base.
- Tabla n-gram de 21,8 GB para decodificacion asistida por n-gramas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y comportamiento agentico: no confirmados en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Servicio de un MoE de 35B en dos GPUs de 16 GB: el paquete esta disenado para 2 x V100 o 2 x RTX 4080 con tensor parallel en fp16, con parte de los expertos y la cache KV en RAM del host (unos 31 GB), lo que permite desplegar el modelo en infraestructura de generacion anterior.
- Procesamiento de documentos largos: el autor documenta un prompt de 100.023 tokens prellenado en 710 s y respondido sin agotar memoria, adecuado para analisis de contratos, informes o bases de codigo extensas.
- Investigacion sobre cuantizacion con garantias: el paquete sirve como referencia reproducible de compresion con cota L-infinito y permite comparar su divergencia KL (0,101) frente al paquete a tau 1e-3 (0,077) y al ruido de redondeo bf16 (0,070).
- Inferencia multimodal en hardware limitado: con la torre de vision exacta y --vision on, se pueden procesar imagenes junto con texto sin sacrificar precision en el codificador visual.
- Despliegue en entornos con poca VRAM y mucha RAM: las opciones --expert-host, --kv-host y --static-ctx del motor permiten ajustar cuantos expertos y cuanto KV residen en host, util para servidores con GPUs pequenas y memoria del sistema abundante.
- Evaluacion comparativa de esquemas de cuantizacion: util para equipos que deciden entre QVB8 y formatos de 4 bits midiendo fidelidad por elemento y por salida, dado que el autor publica mediciones de error maximo por elemento (17,5% del mayor peso del bloque en NVFP4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son de fidelidad y de velocidad:

| Metrica | Resultado |
|---|---|
| Divergencia KL frente al original bf16 (este paquete, expertos 2e-3) | 0,101 |
| Divergencia KL del paquete 1e-3 | 0,077; acuerdo top-1 90,7% |
| Divergencia KL de referencia bf16 CPU vs GPU (solo redondeo) | 0,070; top-1 91,6% |
| VRAM en tarjetas (2 x V100 16 GB, tensor parallel, fp16) | ~14,7 / 15,6 GiB |
| Decodificacion | ~8-13 tok/s (expertos en host leidos por PCIe) |
| Prefill | ~140-340 tok/s (decrece con el contexto) |
| Prompt de 100.023 tokens | prellenado en 710 s, respondido sin OOM |

## Requisitos de hardware

- VRAM estimada: ~14,7-15,6 GiB por tarjeta en la configuracion probada de 2 x V100 16 GB; requiere unos 31 GB de RAM del host para expertos parciales y cache KV.
- La tabla n-gram de 21,8 GB se descarga a disco con QV_NGRAM_DEVICE=disk y no consume VRAM.
- GPUs recomendadas: 2 x V100 16 GB (probado), 2 x RTX 4080 clase 16 GB; el autor menciona GB10 para mediciones de fidelidad.
- Cabe en GPU de consumo: si, en dos tarjetas de 16 GB con las opciones de host RAM del motor.
- Despliegue: exclusivamente mediante el motor QVB8 v1.5.1 o superior (github.com/addiesam/qvb8); no compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: ~8-13 tok/s en decodificacion y ~140-340 tok/s en prefill en la configuracion de 2 x V100; no medido en GB10 para velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (QVB8, expertos 2e-3) | 35B totales, 3B activos | No disponible (prompt de 100k verificado) | KL 0,101; 51,5 GB en disco | Apache 2.0 | Hugging Face + motor QVB8 |
| Paquete hermano QVB8 1e-3 (addiesam) | 35B totales, 3B activos | No disponible | KL 0,077; 55,7 GB en disco | Apache 2.0 | Hugging Face + motor QVB8 |
| Qwen4-35B-A3B original (bf16) | 35B totales, 3B activos | No disponible | Referencia; 113,6 GB en disco | Apache 2.0 (segun modelo base) | Hugging Face, transformers |
| NVFP4 / 4 bits (referencia de error) | No aplica | No aplica | Error maximo por elemento 17,5% del mayor peso del bloque; 41-61% de elementos con error > 0,001 | No aplica | Herramientas de cuantizacion de 4 bits |

## Limitaciones y advertencias

- Perdida de fidelidad medible: KL 0,101 frente al original, superior al 0,077 del paquete 1e-3 y al 0,070 del propio ruido de redondeo bf16; el autor recomienda el paquete 1e-3 si la VRAM lo permite.
- Dependencia total del motor QVB8 v1.5.1 o superior: no carga en transformers ni en otros motores, lo que limita la portabilidad y el ecosistema de herramientas disponible.
- Rendimiento en decodificacion bajo (~8-13 tok/s) cuando los expertos residen en RAM del host y se leen por PCIe.
- El prefill se degrada a medida que crece el contexto (~140-340 tok/s); un contexto de 1M de tokens no esta medido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base, no evaluados aqui.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base puede tener terminos adicionales que deben verificarse en su propia model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.
- No medido: velocidad en GB10, contexto de 1M de tokens y ejecucion en tarjeta bf16 de 16 GB.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen4-35B-A3B_qvb8_1e-3_moe2e-3_n-gram_5e-3
- Paquete hermano 1e-3: https://huggingface.co/addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QVB8: https://github.com/addiesam/qvb8
- Release del motor v1.5.1: https://github.com/addiesam/qvb8/releases
