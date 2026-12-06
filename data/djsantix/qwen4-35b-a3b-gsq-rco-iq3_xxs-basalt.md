# DjsantiX/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Basalt

## Resumen

Este repositorio contiene un empaquetado en formato Basalt del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Qwen. El pack ha sido construido por el usuario DjsantiX a partir de la cuantizacion GSQ-RCO IQ3_XXS publicada por ISTA-DASLab, que a su vez deriva del checkpoint original Qwen4-35B-A3B. El resultado es un fichero unico de 27,93 GiB pensado para ejecutarse en tarjetas graficas de 16 GB con poca memoria RAM del sistema.

La relevancia de este empaquetado radica en que adapta un GGUF de llama.cpp al motor de inferencia Basalt, que no acepta directamente los GGUF de Qwen4 de llama.cpp. Para ello se aplicaron tres modificaciones locales (normalizacion de nombres de tokens de relleno, eliminacion del bloque MTP del GGUF y redondeo de las proyecciones de atencion a Q8_0) documentadas en el repositorio del motor. El pack incluye ademas el drafter MTP, el proyector de vision y una tabla de n-gramas por capa procedentes de otros checkpoints.

El modelo base es un MoE de 35B parametros totales y 3B activos, con licencia Apache-2.0. El pack no ha publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); solo incluye mediciones internas de velocidad y de una evaluacion privada de tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 65.536 tokens (configurado en el comando de ejemplo con `--max-context 65536`) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados y mayoria de pesos), Q8_0 (attn_k y attn_v de las 10 capas de atencion completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`); origen GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. El pack conserva los expertos enrutados y la mayoria de pesos del GGUF GSQ-RCO IQ3_XXS de ISTA-DASLab sin cambios, y sustituye las proyecciones `attn_k` y `attn_v` de las 10 capas de atencion completa (que en el GGUF original estan en BF16) por versiones redondeadas a Q8_0, ya que Basalt no sirve BF16 de forma nativa en la ruta de verificacion.

El pack incorpora tambien el drafter MTP (multi-token prediction), el proyector de vision y el tokenizer procedentes del checkpoint NVFP4 de RadixArk, asi como una tabla de n-gramas por capa tomada del GGUF IQ4_NL de Unsloth. No se incluye el drafter DFlash 2 de RadixArk porque ese checkpoint no declara licencia; el autor documenta como anadirlo manualmente. La conversion requirio tres parches locales en el convertidor de Basalt: tratar los 243 slots de relleno `[PAD…]` como equivalentes a `<|reserved_token_…|>`, descartar el bloque `blk.40.*` del GGUF (que se contaria como una capa 41) y redondear las proyecciones de atencion a Q8_0 con `llama-quantize --tensor-type-file`. La verificacion `convert.py --verify` confirma que las 1022 decenas localizadas son byte a byte identicas al GGUF de origen, salvo los 32 tensores `blk.40.*` eliminados a proposito.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo, con soporte para tareas de agente de multiples pasos (el autor reporta 5/5 tareas resueltas con opencode y 4/5 mas una parcial con Claude Code).
- Capacidades de vision: el pack incluye el proyector de vision procedente del checkpoint NVFP4 de RadixArk.
- Decodificacion especulativa mediante drafter MTP, con tasas de aceptacion reportadas del 66% en conversacion, 79% en salida estructurada y 61% en prosa.
- Salida estructurada (structured output), con mejor rendimiento medido en el benchmark interno que la conversacion o la prosa.
- Soporte de contexto largo: el comando de ejemplo configura 65.536 tokens.
- Cuantizacion de KV cache a int8 (`--kv int8`).
- Intercambio adaptativo de expertos entre VRAM y RAM del sistema (opcion por defecto del motor Basalt).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el pack esta disenado explicitamente para tarjetas de 16 GB con poca RAM (unos 8 GiB de expertos residen en RAM del sistema en la maquina de prueba), lo que permite ejecutar un MoE de 35B en hardware de gama media-alta.
- Agentes de codigo en local: el autor valida el pack con harnesses tipo Claude Code y opencode sobre tareas reales de un backlog personal, con tests re-ejecutados a mano; el modelo es adecuado para flujos de agente con contexto largo gracias a los 65.536 tokens configurados.
- Generacion de salida estructurada: el benchmark interno muestra el mejor rendimiento en la categoria `struct` (184 tok/s con MTP), por lo que encaja en pipelines que requieren JSON u otros formatos estrictos.
- Asistencia conversacional multi-turno: con 65k de contexto y KV cache en int8, puede mantener conversaciones largas sin degradar la memoria.
- Tareas con vision: al incluir el proyector de vision, puede emplearse en escenarios que combinen texto e imagen, aunque no se detallan las capacidades concretas.
- Evaluacion e investigacion de tecnicas de cuantizacion: el pack documenta con detalle el proceso de conversion, los hashes SHA-256 y las modificaciones aplicadas, lo que lo hace util como referencia reproducible para estudiar el efecto de IQ3_XXS y Q8_0 en un MoE.
- Prototipado en Windows: el autor construyo y probo el pack en Windows con MSVC, por lo que es una opcion practica para entornos de desarrollo Windows sin Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo proporciona mediciones internas de velocidad y de una evaluacion privada de tareas de agente, que el mismo califica como "un punto de datos, no una clasificacion".

Velocidad en una maquina con RTX 5060 Ti 16 GB sobre PCIe 3.0 x8, Ryzen 5 2600, 16 GB DDR4, Windows, MTP spec 4, KV int8:

| Metrica | Pack oficial | Pack NVFP4 (RadixArk) | Este pack |
|---|---:|---:|---:|
| `basalt serve`, prompts cortos | 101 tok/s | 100-103 tok/s | 139 tok/s |
| `basalt serve`, generacion tras prompt de 25,6k | 106 tok/s | 93-102 tok/s | 127 tok/s |
| Lectura de prompt, 25,6k tokens | 4478 tok/s | 3368-3464 tok/s | 3248 tok/s |
| `basalt-bench` conv / struct / prose (MTP) | 129 / 201 / 117 | 116 / 167 / 125 | 150 / 184 / 136 |
| Aceptacion MTP conv / struct / prose | 67 / 79 / 61% | no disponible | 66 / 79 / 61% |

Calidad en un bench privado de tareas de agente con juez y conteo de atajos (afirmar que algo se hizo o comprobo cuando no fue asi):

| Configuracion | Aprobado | Atajos / ejecuciones |
|---|---:|---:|
| Este pack en Basalt | 94% | 1 / 52 |
| Pack oficial en Basalt (misma build) | 88% | 1 / 26 |
| Pack NVFP4 de RadixArk en Basalt | 65% | 6 / 26 |
| GGUF GSQ-RCO en llama.cpp b13002 | 92% | 0 / 26 |
| Pesos de este pack como GGUF en llama.cpp b13002 | 100% | 0 / 26 |

Con el drafter DFlash 2 anadido manualmente, `basalt-bench` lee 164 / 309 / 131, mientras que `basalt serve` se queda en 136 / 124 tok/s, ligeramente por debajo de MTP.

## Requisitos de hardware

- VRAM estimada: el pack esta pensado para tarjetas de 16 GB; en la maquina de prueba unos 8 GiB de expertos residen en RAM del sistema gracias al intercambio adaptativo de expertos del motor Basalt.
- RAM del sistema: el autor recomienda `--checkpoint-pool-mib 512` en equipos con poca RAM, ya que el valor por defecto reserva 4 GiB para checkpoints y a 1024 MiB la lectura de un prompt de 16k ya se reduce a la mitad (1587 frente a 3215 tok/s en el pack NVFP4).
- GPU probada: RTX 5060 Ti 16 GB sobre PCIe 3.0 x8. No se han publicado mediciones en A100, H100 ni RTX 4090.
- CPU y plataforma de prueba: Ryzen 5 2600, 16 GB DDR4, Windows con MSVC.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (la probada es una RTX 5060 Ti).
- Opciones de despliegue: motor Basalt (comando `basalt serve`), con soporte de KV cache int8, drafter MTP y decodificacion especulativa (`--spec 4`). No es compatible directamente con llama.cpp, vLLM, Ollama ni TGI, ya que el formato `.basalt` es propio del motor Basalt.
- Latencia y throughput: 139 tok/s en prompts cortos y 127 tok/s tras un prompt de 25,6k tokens en la maquina de prueba; lectura de prompt de 25,6k a 3248 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B GSQ-RCO IQ3_XXS Basalt) | 35B totales / 3B activos | 65.536 tokens (configurado) | 94% en bench privado de agente; 139 tok/s en prompts cortos | Apache-2.0 | Hugging Face, formato Basalt |
| Pack oficial Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | 88% en el mismo bench; 101 tok/s | no disponible | Hugging Face, formato Basalt |
| Pack NVFP4 de RadixArk (Qwen4-35B-A3B-NVFP4) | 35B totales / 3B activos | no disponible | 65% en el mismo bench; 100-103 tok/s | no disponible | Hugging Face, formato Basalt |
| GGUF GSQ-RCO IQ3_XXS de ISTA-DASLab | 35B totales / 3B activos | no disponible | 92% en el mismo bench (llama.cpp b13002) | no disponible | Hugging Face, formato GGUF |

Las cifras de rendimiento corresponden a mediciones del propio autor en una unica maquina y un bench privado, por lo que no son comparables con benchmarks publicos estandarizados.

## Limitaciones y advertencias

- Las mediciones de rendimiento y calidad proceden de una sola maquina, muestras pequenas y un bench privado; el propio autor advierte que deben tratarse como un punto de datos, no como una clasificacion.
- El pack solo es compatible con el motor Basalt (formato `.basalt`); no se puede cargar directamente en llama.cpp, vLLM, Ollama ni TGI.
- La cuantizacion IQ3_XXS es agresiva (27,93 GiB para un modelo de 35B), lo que puede degradar la calidad frente a cuantizaciones mayores; no se han publicado evaluaciones estandarizadas que lo cuantifiquen.
- Requiere ajustar `--checkpoint-pool-mib` en equipos con poca RAM; el valor por defecto reserva 4 GiB y penaliza la velocidad de lectura de prompts largos.
- El drafter DFlash 2 no se incluye por falta de licencia declarada en el checkpoint de origen; anadirlo manualmente requiere un comando extra y, en Windows, un parche de una linea.
- El pack se construyo y probo en Windows con MSVC; no se documenta su comportamiento en Linux.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia Apache-2.0 se hereda de todos los componentes de origen (Qwen, ISTA-DASLab, RadixArk, Unsloth, Basalt) y permite uso comercial, pero conviene verificar las condiciones de cada checkpoint intermedio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DjsantiX/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Checkpoint NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pack oficial Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Issue de conversion en Basalt: https://github.com/jesdga95/basalt/issues/1539#issuecomment-7458102398
