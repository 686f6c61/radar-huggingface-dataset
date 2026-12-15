# 2beng2/Qwen4-35B-A3B-BFuzed

## Resumen

Qwen4-35B-A3B-BFuzed es un empaquetado especializado del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) para el motor de inferencia BFuzed. Lo publica el usuario 2beng2 con licencia Apache 2.0 y ofrece cuatro niveles de compresion en un unico formato propietario `.bfuzed`: un nivel sin perdida que reproduce bit a bit los pesos oficiales en BF16, y tres niveles con perdida basados en cuantizacion trellis EXL3 que reducen el tamano de 52,7 GB a 29,9 GB.

La relevancia de este paquete reside en que permite ejecutar un modelo MoE de 35B en una unica GPU de consumo (el autor reporta pruebas en RTX 5090) usando RAM del sistema y, si es necesario, SSD como niveles adicionales para los expertos. Incorpora ademas un modelo draft DFlash2 para decodificacion especulativa, con la garantia de que la salida de texto es identica bit a bit a la decodificacion plana. El repositorio ocupa 200,5 GB e incluye la tabla de embeddings por capas (`ple/`, 41,0 GB) y el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin perdida (BFuzed16), EXL3 trellis de 8,88 / 7,89 / 6,59 bits por experto (niveles con perdida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bfuzed` (formato propietario del motor BFuzed) + sidecar `.f16sum` de checksum y `SHA256SUMS.txt` |
| Tamano del repositorio | 200,5 GB (incluye `ple/`, `tokenizer/`, `dflash2/` y los cuatro ficheros de modelo) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Modelo draft (speculative decoding) | RadixArk/Qwen4-35B-A3B-Dflash2 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos por token. El empaquetado BFuzed no modifica la arquitectura ni reentrena: reorganiza los pesos en un formato que el motor BFuzed puede leer por niveles (VRAM, RAM y SSD) para los expertos, e incluye una tabla de embeddings por capas (`ple/`) que se lee desde disco o RAM y no se mantiene en VRAM.

El nivel BFuzed16 es sin perdida: el autor afirma que cada logit coincide con el checkpoint oficial BF16. Los niveles BFuzed8.88, 7.89 y 6.59 aplican cuantizacion trellis EXL3 (formato de ExLlamaV3, licencia MIT) solo a los pesos de los expertos, con divergencia KL media por token frente a BFuzed16 de 0,0114, 0,0155 y 0,0225 respectivamente (medida en ventanas de WikiText). El paquete incluye el modelo draft DFlash2 para decodificacion especulativa, que acelera la generacion sin alterar la salida (texto bit-identico a la decodificacion plana).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (las capacidades concretas del base no estan detalladas en la informacion proporcionada).
- Decodificacion especulativa con dos modos: MTP (multi-token prediction) y DFlash2, ambos con salida bit-identica a la decodificacion plana.
- Ejecucion con niveles de memoria: expertos repartidos entre VRAM, RAM del sistema y SSD.
- Verificacion de integridad mediante sidecar `.f16sum` y `SHA256SUMS.txt`.
- Soporte de chat template y tokenizador oficiales de Qwen4-35B-A3B.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una GPU de consumo: con el nivel BFuzed6.59 (29,9 GB) y el reparto de expertos entre VRAM, RAM y SSD, el modelo puede ejecutarse en una RTX 5090 sin necesidad de un servidor multi-GPU.
- Generacion de codigo asistida en estacion de trabajo: el autor reporta 392 tokens/s con BFuzed6.59 + DFlash2 en RTX 5090 con un prompt corto de codigo (320 tokens, greedy), lo que permite autocompletado e iteracion interactiva en local.
- Evaluacion de calidad frente a compresion: los cuatro niveles con KLD medido permiten elegir el punto de equilibrio tamano/calidad para un pipeline concreto (por ejemplo, BFuzed16 para validacion de referencia y BFuzed6.59 para produccion con restricciones de memoria).
- Reproducibilidad de resultados: el nivel BFuzed16 reproduce bit a bit el checkpoint BF16 oficial, util para auditoria de experimentos y comparacion de logits frente al modelo original.
- Servicio de chat con contexto de codigo: el chat template oficial incluido en `tokenizer/` permite desplegar conversaciones multi-turno; la longitud de contexto concreta no esta documentada en la informacion disponible.
- Despliegue en entornos con GPU NVIDIA en Windows o Linux: el motor BFuzed soporta ambos sistemas, lo que cubre estaciones de trabajo y servidores con GPU NVIDIA.

## Benchmarks y rendimiento

El autor publica velocidades de decodificacion en RTX 5090 (tokens/s, prompt corto de codigo, 320 tokens, greedy):

| Nivel | Plano | MTP | DFlash2 |
|---|---|---|---|
| BFuzed16 | 198 | 244 | 272 |
| BFuzed8.88 | 226 | 283 | 325 |
| BFuzed7.89 | 238 | 304 | 342 |
| BFuzed6.59 | 254 | 370 | 392 |

Calidad relativa (KLD media por token en ventanas de WikiText frente a BFuzed16):

| Nivel | Tamano | Bits por experto (media, sin PLE) | KLD vs BFuzed16 |
|---|---|---|---|
| BFuzed16 | 52,7 GB | 16 (comprimido) | 0 (bit-exacto) |
| BFuzed8.88 | 40,3 GB | 8,88 | 0,0114 |
| BFuzed7.89 | 35,8 GB | 7,89 | 0,0155 |
| BFuzed6.59 | 29,9 GB | 6,59 | 0,0225 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA obligatoria (el motor BFuzed soporta Windows y Linux). El autor reporta pruebas en RTX 5090.
- VRAM: depende del nivel. Los ficheros de modelo ocupan entre 29,9 GB (BFuzed6.59) y 52,7 GB (BFuzed16); la tabla `ple/` (41,0 GB) se lee desde disco o RAM y no se mantiene en VRAM. Los expertos pueden repartirse entre VRAM, RAM del sistema y SSD.
- Cabe en GPU de consumo: si, segun el autor, en una unica GPU de consumo con RAM del sistema como apoyo (el ejemplo concreto reportado es RTX 5090).
- Opciones de despliegue: exclusivamente el motor BFuzed (el autor indica que el enlace al release se publicara en la model card). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.bfuzed` es propietario.
- Throughput: 198-254 tokens/s en modo plano y hasta 392 tokens/s con DFlash2 en RTX 5090 (prompt corto de codigo, 320 tokens, greedy).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BFuzed (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | `.bfuzed` / motor BFuzed | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 / motores estandar | Hugging Face (modelo oficial) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | draft para decodificacion especulativa | no disponible | Apache 2.0 | safetensors | Hugging Face (incluido en `dflash2/`) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor propietario: los ficheros `.bfuzed` solo se ejecutan con el motor BFuzed, cuyo release aun no estaba enlazado en la model card en el momento de la consulta.
- Requiere GPU NVIDIA; no hay soporte documentado para CPU, AMD o Apple Silicon.
- Los niveles con perdida (8.88, 7.89, 6.59) introducen divergencia respecto al BF16 oficial (KLD de 0,0114 a 0,0225 en WikiText); para tareas sensibles a la precision conviene usar BFuzed16.
- El repositorio ocupa 200,5 GB, aunque el fichero de modelo elegido sea menor, por la tabla `ple/` (41,0 GB) y los cuatro niveles incluidos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: es un empaquetado reciente y sin validacion comunitaria publicada.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el draft DFlash2 tienen sus propias condiciones (ambos Apache 2.0) y la cuantizacion EXL3 es MIT.
- El rendimiento reportado (hasta 392 tokens/s) corresponde a un prompt corto de codigo de 320 tokens en RTX 5090; no hay datos para contextos largos ni para otras GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2beng2/Qwen4-35B-A3B-BFuzed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- ExLlamaV3 (formato de cuantizacion EXL3): https://github.com/turboderp-org/exllamav3
