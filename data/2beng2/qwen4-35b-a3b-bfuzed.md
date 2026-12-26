# 2beng2/Qwen4-35B-A3B-BFuzed

## Resumen
Qwen4-35B-A3B-BFuzed es un empaquetado del modelo Qwen4-35B-A3B de Qwen para el motor de inferencia BFuzed, creado por 2beng2. El modelo base es un transformer de arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos por token, pensado para ejecutarse en una sola GPU de consumo.

El empaquetado ofrece cuatro niveles de cuantizacion dirigidos al motor BFuzed, desde un nivel sin perdida (BFuzed16) que reproduce bit a bit los pesos BF16 oficiales hasta tres niveles con perdida (BFuzed8.88, BFuzed7.89 y BFuzed6.59) que reducen el tamano del archivo a cambio de divergencia KL.

La relevancia de este paquete radica en la combinacion de cuantizacion trellis de expertos (formato EXL3 de ExLlamaV3), el uso de RAM del sistema y SSD como tiers adicionales para los expertos, y la integracion de decodificacion especulativa (MTP y draft model DFlash2) que mantiene la salida bit-identica a la decodificacion normal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 niveles BFuzed: BFuzed16 (sin perdida, 16 bits expertos comprimidos), BFuzed8.88 (40,3 GB), BFuzed7.89 (35,8 GB), BFuzed6.59 (29,9 GB); niveles con perdida usan formato trellis EXL3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .bfuzed (motor BFuzed); draft model en .safetensors; tokenizer tiktoken.model |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye una tabla de embeddings por capa (PLE, per-layer embedding) de 41,0 GB que es necesaria para todos los niveles del empaquetado. La arquitectura completa y el proceso de entrenamiento del modelo base no se detallan en la informacion disponible.

BFuzed no reentrena el modelo: es un empaquetado de los pesos oficiales. El nivel BFuzed16 comprime los pesos expertos a 16 bits reproduciendo bit a bit el checkpoint BF16 oficial (cada logit coincide). Los niveles con perdida aplican cuantizacion trellis EXL3 de ExLlamaV3 a los pesos de expertos, con una divergencia KL media por token sobre ventanas de WikiText de 0,0114 (8,88), 0,0155 (7,89) y 0,0225 (6,59) frente al modelo BF16. El motor soporta decodificacion especulativa mediante MTP y un draft model DFlash2 (0,8 GB), sin alterar la salida textual.

## Capacidades
- Generacion de texto autoregresiva con un checkpoint bit-exacto disponible en BFuzed16 (logits identicos al modelo BF16 oficial).
- Razonamiento y generacion de codigo (el rendimiento medido se realiza con un prompt de codigo corto).
- Arquitectura MoE con 3.000 millones de parametros activos, orientada a inferencia de baja latencia en consumo.
- Decodificacion especulativa nativa: MTP y draft model DFlash2 con salida bit-identica a la decodificacion normal.
- Reparto de expertos en tiers de memoria: GPU, RAM del sistema y SSD.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistencia de programacion en escritorio: con 3.000 millones de parametros activos y 198-392 tokens/s en una RTX 5090 segun nivel, el modelo sirve para autocompletado y generacion de codigo en IDE local con un draft model DFlash2 que acelera la respuesta manteniendo el texto bit-identico.
- Evaluacion de modelos en una sola GPU de consumo: BFuzed16 permite reproducir exactamente los logits del checkpoint BF16 oficial para investigacion de reproducibilidad sin servidores multi-GPU.
- Servicios de generacion de texto sobre hardware heterogeneo: el reparto de expertos entre VRAM, RAM y SSD permite desplegar el modelo en equipos con GPU de menor capacidad aceptando latencia adicional de acceso a memoria.
- Comparativa de calidad frente a cuantizacion: los niveles con perdida documentan KLD frente a BF16, utiles para medir el impacto de comprimir expertos en tareas de codigo o WikiText.
- Pipelines de analisis textual batch: los niveles BFuzed6.59 y 7.89 reducen el espacio a 29,9-35,8 GB (mas la tabla PLE de 41,0 GB) para procesar grandes volumenes de texto en una unica maquina.
- Prototipado de agentes y tool calling: siempre que se verifiquen estas capacidades en el modelo base, el empaquetado se puede servir con el motor BFuzed en Linux o Windows con GPU NVIDIA sin infraestructura de servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Se disponen de medidas de velocidad de decodificacion (tokens/s, prompt de codigo corto, 320 tokens generados, decodificacion greedy) en RTX 5090:

| Nivel | Decodificacion normal | MTP | DFlash2 |
|---|---|---|---|
| BFuzed16 | 198 | 244 | 272 |
| BFuzed8.88 | 226 | 283 | 325 |
| BFuzed7.89 | 238 | 304 | 342 |
| BFuzed6.59 | 254 | 370 | 392 |

Calidad documentada como divergencia KL media por token sobre WikiText frente a BFuzed16 (modelo BF16):

| Nivel | Bits expertos (media, sin PLE) | Tamano | KLD vs BFuzed16 |
|---|---|---|---|
| BFuzed16 | 16 (comprimido) | 52,7 GB | 0 (bit-exacto) |
| BFuzed8.88 | 8,88 | 40,3 GB | 0,0114 |
| BFuzed7.89 | 7,89 | 35,8 GB | 0,0155 |
| BFuzed6.59 | 6,59 | 29,9 GB | 0,0225 |

## Requisitos de hardware
- VRAM estimada: no se indica VRAM en la informacion, pero el tamano de los archivos de pesos es de 52,7 GB (BFuzed16), 40,3 GB (8,88), 35,8 GB (7,89) y 29,9 GB (6,59), mas una tabla PLE de 41,0 GB necesaria en todos los niveles. El motor esta disenado para ejecutarse en una GPU de consumo con RAM del sistema y SSD como tiers adicionales para los expertos.
- GPU recomendadas: NVIDIA (el motor es solo para NVIDIA GPU, Windows/Linux). Las unicas medidas publicadas son en RTX 5090.
- Compatibilidad con GPU de consumo: si, el autor indica que los cuatro niveles caben en una GPU de consumo, con RAM y SSD como apoyo.
- Opciones de despliegue: motor BFuzed (Windows/Linux, NVIDIA GPU). No se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 198-254 tokens/s en decodificacion normal en RTX 5090; 244-370 con MTP y 272-392 con DFlash2 segun nivel.
- Requisitos de software: el motor BFuzed, de lanzamiento pendiente de enlace segun la model card; tokenizer tiktoken.model incluido.
- Repo de 200,5 GB en total al contener todos los niveles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| 2beng2/Qwen4-35B-A3B-BFuzed | 35B totales / 3B activos | no disponible | bit-exacto (BFuzed16) hasta KLD 0,0225 (6.59) | Apache 2.0 | Hugging Face (37 descargas) |
| Alternativas de cuantizacion para el mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos para comparar con alternativas como GGUF, AWQ o GPTQ del mismo checkpoint.

## Limitaciones y advertencias
- Requiere un motor especifico (BFuzed) no distribuido todavia como enlace en la model card; sin el, los archivos .bfuzed no son directamente utilizables.
- Los niveles BFuzed8.88, 7.89 y 6.59 son con perdida (divergencias KL de 0,0114, 0,0155 y 0,0225); solo BFuzed16 es bit-exacto.
- La tabla PLE de 41,0 GB es necesaria en todos los niveles, por lo que el requisito real de almacenamiento supera el tamano del archivo de modelo.
- No hay datos publicados de benchmarks academicos (MMLU, HumanEval, GSM8K), ni de comportamiento multilingue, tool calling o agentes para este empaquetado.
- Idiomas soportados no disponibles en la informacion.
- La longitud de contexto no esta indicada.
- El rendimiento medido es unicamente en RTX 5090 y con un prompt de codigo corto de 320 tokens; no hay datos de latencia en otras GPUs.
- Riesgo de alucinacion: no documentado para este empaquetado; hereda las caracteristicas del modelo base.
- La decodificacion especulativa (MTP, DFlash2) se debe configurar para mantener la identidad bit a bit de la salida; sin ella el modelo funciona igual pero mas lento.
- Licencia Apache 2.0 permite uso comercial; los archivos redistribuidos (draft model DFlash2 y formato EXL3) mantienen sus propias licencias Apache 2.0 y MIT respectivamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/2beng2/Qwen4-35B-A3B-BFuzed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Formato de cuantizacion EXL3 (ExLlamaV3): https://github.com/turboderp-org/exllamav3
- Motor BFuzed: enlace no disponible en la model card
