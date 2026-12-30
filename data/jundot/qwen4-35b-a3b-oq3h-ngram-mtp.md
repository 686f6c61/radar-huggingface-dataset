# Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp

## Resumen

Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2, nivel oQ3) del modelo multimodal Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) de 35 000 millones de parametros totales y 3000 millones activos. Lo publica el usuario Jundot dentro del ecosistema oMLX, una implementacion de MLX orientada a ejecucion local en hardware Apple Silicon.

El checkpoint combina el modelo de lenguaje cuantizado (35,038B parametros logicos en 16,773 GB), el codificador de vision (0,447B en 0,893 GB), una cabecera de prediccion multi-token MTP (0,859B en 0,492 GB) y una tabla de embeddings n-gram de 20,480B que se conserva en BF16 y ocupa 40,961 GB. El total del repositorio es de 59,1 GB, con una media efectiva de 8,323 bits por peso si se incluye la tabla n-gram y de 3,997 bits por peso si se excluye.

Su relevancia radica en la combinacion de tres tecnicas: cuantizacion mixta con codigos trellis (que mejora la fidelidad respecto a la cuantizacion afin estandar a igual tamano), offload de la tabla n-gram a SSD (que reduce el peso residente en memoria a 18,2 GB / 16,9 GiB) y decodificacion especulativa mediante MTP. El modelo base integra Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje; Gated DeltaNet + Qwen Sparse Attention (QSA), Gated Residual streams, cabecera MTP y embedding n-gram |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B LM + 20,480B n-gram + 0,859B MTP + 0,447B vision); modelo base de 35B |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis 3-bit, 3.5-bit, 4-bit y 6-bit con row scale; afin 4-bit (grupo 64), 6-bit (grupo 64), 8-bit (grupos 64 y 128); BF16 para la tabla n-gram y parte de los pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato oQh trellis v2, libreria MLX (18,2 GB / 16,9 GiB residentes con SSD N-gram Offload) |

Distribucion de almacenamiento por componente:

| Componente | Parametros logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35,038B | 16,773 GB / 15,621 GiB |
| Embedding n-gram | 20,480B | 40,961 GB / 38,148 GiB |
| Vision | 0,447B | 0,893 GB / 0,832 GiB |
| Cabecera MTP | 0,859B | 0,492 GB / 0,458 GiB |
| Total | 56,823B | 59,119 GB / 55,058 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de 35B parametros con 3B activos que sustituye parte de la atencion clasica por Gated DeltaNet, un mecanismo de atencion lineal de estado recurrente, combinado con Qwen Sparse Attention (QSA) para las capas que requieren atencion completa. Incorpora flujos residuales con compuerta y una cabecera de prediccion multi-token (MTP) que habilita decodificacion especulativa. El checkpoint anade, ademas, un embedding n-gram de 20,48B parametros que actua como memoria de n-gramas para el decodificador y que se mantiene en BF16 sin cuantizar.

La cuantizacion se realizo con el planificador oQ de oMLX en precision mixta sobre formato trellis (oQh v2). En lugar de niveles uniformes, los codigos trellis asignan bits de forma no uniforme segun el tensor, lo que concentra la precision donde mas importa: el 36,87 % de los pesos logicos permanece en BF16 (fundamentalmente la tabla n-gram) y el resto se reparte entre trellis de 3, 3,5, 4 y 6 bits y bloques afin de 4, 6 y 8 bits. No se dispone de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes mediante el codificador de vision incluido en el checkpoint (0,447B parametros).
- Capacidad de prediccion multi-token (MTP) para decodificacion especulativa.
- Uso de memoria de n-gramas de 20,48B parametros, almacenable en SSD mediante SSD N-gram Offload.
- Ejecucion en Apple Silicon a traves de MLX y oMLX 0.8.6rc2 o posterior.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en equipos Apple Silicon: el checkpoint permite ejecutar un modelo MoE de 35B con capacidad de vision en memoria unificada de 18,2 GB con SSD N-gram Offload activado, usando MLX y oMLX.
- Documentos escaneados y capturas de pantalla: la combinacion vision-lenguaje permite extraer texto o describir contenido de imagenes desde una aplicacion de escritorio en local, sin depender de servicios en la nube.
- Prototipado de pipelines multimodal de bajo coste: con cuantizacion de 3 bits y una ventana residente de memoria reducida, es adecuado para entornos de desarrollo con recursos limitados que no pueden albergar el BF16 del modelo base.
- Evaluacion de cuantizacion trellis: el checkpoint sirve como referencia para comparar la divergencia KL de oQh frente a oQe o frente al BF16 en tareas de texto, codigo y vision (tabla de calidad incluida en la model card).
- Aplicaciones offline en portatiles Mac: la reduccion a 16,9 GiB residentes permite desplegar el modelo en MacBooks de gama alta con 32 GB o superior, algo inviable con el modelo original.
- Experimentacion con decodificacion especulativa MTP: la cabecera MTP incluida permite medir ganancias de velocidad en entornos de investigacion con MLX.
- Generacion de codigo asistida con entrada visual: a partir de capturas o diagramas, el modelo puede analizar imagenes y producir codigo en un entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona datos de calidad en forma de divergencia KL frente al modelo BF16, no de benchmarks estandar:

| Nivel | Tamano oQe / oQh | KL Aya (oQe -> oQh) | KL Codigo (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

Segun la model card, este build (BF16 n-gram en lugar de 4-bit) mide KL Aya 0,103 y KL Codigo 0,00957, frente a 0,106 y 0,00912 del oQ3h-mtp con tabla n-gram de 4 bits.

## Requisitos de hardware

- VRAM / memoria residente estimada: 18,2 GB / 16,9 GiB con SSD N-gram Offload activado, mas KV cache y buffers de ejecucion. Sin offload, la tabla n-gram de 41,0 GB se carga en memoria, lo que eleva el requisito por encima de 55 GiB.
- Hardware objetivo: Apple Silicon con MLX. No se especifican modelos de GPU NVIDIA (A100, H100, RTX 4090) porque el formato oQh v2 es exclusivo de oMLX.
- Encaje en consumer GPU: no disponible; el formato depende de MLX y no de CUDA.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior a traves del formato oQh trellis v2. Otros motores MLX no pueden cargar este formato; oMLX 0.8.6rc2 exige activar Trust Remote Code porque el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput estimados: no disponible. La model card indica que la decodificacion de oQh es "unos pocos por ciento mas lenta" que la de oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano residente | Contexto | Licencia | Motor |
|---|---|---|---|---|---|---|
| Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp | 35B LM, 3B activos (56,8B con n-gram y MTP) | oQh trellis 3-bit (3,997 b/w sin n-gram) | 18,2 GB con SSD N-gram Offload | no disponible | Apache 2.0 | oMLX >= 0.8.6rc2 |
| Qwen/Qwen4-35B-A3B (base) | 35B LM, 3B activos | BF16 | no disponible | no disponible | Apache 2.0 | MLX, vLLM, etc. |
| Versiones oQe de oMLX (oQ2 / oQ3 / oQ4) | mismo modelo base | cuantizacion afin mixta estandar MLX | 13,09 / 16,68 / 21,01 GB | no disponible | Apache 2.0 | cualquier motor MLX compatible |
| oQ3h-mtp (tabla n-gram 4-bit) | mismo modelo base | oQh trellis 3-bit con n-gram 4-bit | ~16,8 GB LM | no disponible | Apache 2.0 | oMLX >= 0.8.6rc2 |

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargar el formato oQh v2.
- En oMLX 0.8.6rc2 hay que activar Trust Remote Code porque el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio. Es un riesgo de seguridad a evaluar en entornos de produccion.
- El checkpoint ocupa 59,1 GB en disco por la tabla n-gram en BF16 de 41,0 GB; sin SSD N-gram Offload no cabe en equipos de memoria unificada habitual.
- La cuantizacion a 3 bits introduce divergencia respecto al BF16 medible en KL (0,106 en Aya y 0,00912 en codigo para oQ3h-mtp, segun la model card), lo que puede degradar tareas sensibles a precision.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni limites de alucinacion.
- La decodificacion es unos pocos por ciento mas lenta que en oQe, a cambio de mayor calidad a igual tamano.
- Restricciones de uso comercial: la licencia Apache 2.0 la permite, pero las limitaciones del formato oQh v2 a oMLX condicionan el despliegue.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
