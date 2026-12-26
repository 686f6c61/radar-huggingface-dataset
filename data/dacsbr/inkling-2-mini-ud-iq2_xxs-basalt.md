# DACSBR/Inkling-2-Mini-UD-IQ2_XXS-Basalt

## Resumen

Inkling-2-Mini-UD-IQ2_XXS-Basalt es un empaquetado cuantizado a 2 bits de Inkling-2-Mini, un modelo de mezcla de expertos (MoE) desarrollado por Thinking Machines Lab, convertido al formato Basalt por el usuario DACSBR. El objetivo es permitir la ejecución de un modelo MoE de grandes dimensiones en tarjetas gráficas consumer de 16 GB, incluyendo en el archivo un drafter DSpark de Thinking Machines Lab para decodificación especulativa.

El paquete ocupa 10,6 GB y elimina el codificador de visión: es un modelo exclusivamente de texto. La cuantización de 2 bits introduce una pérdida de calidad medible (KLD media de 0,0852 y 87,84 % de coincidencia top-1 frente a la versión oficial de referencia), por lo que el propio autor recomienda comparar antes con el paquete de 19,6 GB `jesdga/Inkling-2-Mini-Basalt`, mucho más fiel al modelo original.

Es relevante ahora porque demuestra que es posible servir localmente un MoE con decodificación especulativa y contextos de hasta 160K en hardware consumer Blackwell (sm_120), aunque con dependencias de motor y de generación muy recientes: requiere Basalt construido desde `main` en el commit `9705eb4e` (25 de diciembre de 2026) o posterior, ya que la versión 0.11.0 no incluye el soporte necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) en formato Basalt; cuantización UD-IQ2_XXS con bloques de expertos en dNVFP4/NVFP4-MX8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 160K según la planificación de memoria con `--kv nvfp4` (no medido a esas longitudes); prefill medido a 16K y 64K |
| Tipos de cuantizacion | 2 bits (UD-IQ2_XXS) para el cuerpo, con bloques de expertos en dNVFP4/MX8; KV cache opcional en `nvfp4` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con Model Acceptable Use Policy del modelo original) |
| Formato de pesos | `.basalt` (`Inkling-2-Mini-UD-IQ2_XXS-dNVFP4.basalt`, 10 565 550 993 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de Thinking Machines Lab, una arquitectura de mezcla de expertos. El paquete aquí presentado es una conversión de la cuantización GGUF `Inkling-2-Mini-UD-IQ2_XXS.gguf` de unsloth (revisión `8078d149`), realizada con `tools/convert/convert.py --gguf` de Basalt tras añadir soporte en los PR #3633 y #3960. Durante la conversión los bloques de expertos se conservan tal cual estaban almacenados, incluidos los NVFP4, sin una segunda cuantización. El drafter especulativo DSpark se toma de `mtp.safetensors` del repositorio original `thinkingmachines/Inkling-2-Mini`.

No hay información en la ficha sobre tokens de entrenamiento, composición del dataset ni métodos de alineación como RLHF o DPO del modelo original. La innovación destacable en este empaquetado es la propia conversión a formato Basalt con los bloques de expertos preservados en NVFP4 y la inclusión del drafter DSpark en el mismo archivo, lo que habilita decodificación especulativa dentro del motor.

## Capacidades

- Generación de texto exclusivamente: el paquete se construyó sin el codificador de visión.
- Razonamiento, código y matemáticas heredados del modelo base Inkling-2-Mini (no detallados en la ficha).
- Decodificación especulativa mediante el drafter DSpark incluido en el archivo.
- Contexto largo: la planificación de memoria del motor admitió hasta 160K con KV cache en `nvfp4` en un escenario simulado con 9,3 GiB de VRAM libre.
- Ejecución híbrida GPU/CPU: los expertos que no caben en VRAM se ejecutan desde RAM del sistema, gestionado por el motor Basalt.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información.

## Casos de uso

- Inferencia local en tarjetas consumer de 16 GB: el paquete completo (10,6 GB) cabe en una RTX 5060 Ti 16 GB o similar, permitiendo servir el modelo sin infraestructura en la nube.
- Prototipado de aplicaciones de chat con contexto largo: con KV cache en `nvfp4` el motor admitió contextos de hasta 160K en la simulación, útil para resúmenes de documentos extensos o análisis de repositorios.
- Evaluación de cuantización de 2 bits sobre MoE: este empaquetado sirve para medir el impacto de la cuantización ultra-baja en calidad (KLD 0,0852, top-1 87,84 %) frente al paquete de referencia NVFP4-MX8 (KLD 0,0030, top-1 97,83 %).
- Despliegue en estaciones de trabajo con GPU Blackwell y RAM amplia: el modo híbrido permite ejecutar el modelo en tarjetas de 12 GB volcando parte de los expertos a RAM del sistema (medido en simulación: 98 tok/s en conversación con ~9,3 GiB de VRAM libre).
- Generación estructurada local: el modo `structured` obtuvo la mayor tasa de decodificación (242,3 tok/s en RTX 5060 Ti), adecuado para extracción de datos JSON en pipelines ligeros.
- Comparación de motores de inferencia: al derivar del mismo GGUF usado en pruebas con llama.cpp, permite contrastar rendimiento entre Basalt y llama.cpp (0,0860 KLD y 87,89 % top-1 en llama.cpp vs. 0,0852 y 87,84 % en este paquete).
- Investigación sobre decodificación especulativa: la inclusión del drafter DSpark facilita experimentos con speculative decoding en MoE cuantizados.

## Benchmarks y rendimiento

Calidad frente al lanzamiento oficial (Wikitext-2, 100 fragmentos de 512 tokens, expertos del oficial descauntizados a BF16):

| Paquete | KLD media | Coincidencia top-1 |
|---|---:|---:|
| Este paquete | 0,0852 | 87,84 % |
| El mismo GGUF en llama.cpp | 0,0860 | 87,89 % |
| Paquete oficial, NVFP4-MX8 | 0,0030 | 97,83 % |

Rendimiento en `basalt-bench --community` (Basalt 0.11.0, commit `e9fcca5574`), una RTX 5060 Ti 16 GB a 180 W, Windows, Ryzen 9 9900X, tokens/s:

| Decode | Conversación | Estructurado | Prosa | Prefill 16K | Prefill 64K |
|---:|---:|---:|---:|---:|---:|
| 195,5 | 132,1 | 242,3 | 106,4 | 3 039 | 2 605 |

Escenario simulado en tarjeta de 12 GB (VRAM libre ~9,3 GiB, expertos restantes en RAM del sistema), build `4bad20f5b1` (21 de diciembre de 2026), tokens/s:

| VRAM libre | Conversación | Estructurado | Prosa | Prefill 16K |
|---|---:|---:|---:|---:|
| ~9,3 GiB | 98 | 240 | 106 | 2 769 |

Como referencia, la ejecución NVFP4 más rápida en la tabla comunitaria de Basalt el 26 de diciembre de 2026 logró 188,3 tok/s en decode y 4 838 tok/s de prefill a 16K en la misma tarjeta, aunque con Linux y PCIe 5.0, por lo que no son entornos idénticos.

## Requisitos de hardware

- VRAM estimada: 10,6 GB para el modelo completo en GPU única; 9,3 GiB libres permiten ejecución híbrida con expertos en RAM (simulado, no ejecutado en tarjeta real de 12 GB).
- GPU recomendadas: NVIDIA Blackwell con capacidad sm_120 (obligatorio por Basalt). El autor cita RTX 5060 Ti 16 GB y tarjetas RTX 50 de 12 GB.
- Cabe en GPU consumer: sí, en Blackwell de 16 GB; en Blackwell de 12 GB con volcado parcial de expertos a RAM del sistema.
- Opciones de despliegue: motor Basalt (build desde `main` en `9705eb4e` o posterior; 0.11.0 no soporta el archivo). No se ofrece GGUF utilizable directamente en llama.cpp, aunque el paquete original `Inkling-2-Mini-UD-IQ2_XXS.gguf` sí existe en un sloth.
- Latencia y throughput: 195,5 tok/s decode, 3 039 tok/s prefill 16K en RTX 5060 Ti 16 GB a 180 W.
- KV cache: opción `--kv nvfp4` para contextos largos; el motor admitió hasta 160K en la simulación.
- Descarga y arranque: `hf download DACSBR/Inkling-2-Mini-UD-IQ2_XXS-Basalt Inkling-2-Mini-UD-IQ2_XXS-dNVFP4.basalt --local-dir models` y `bin/basalt serve models/Inkling-2-Mini-UD-IQ2_XXS-dNVFP4.basalt`, con `--max-context N` para ampliar contexto.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad (top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DACSBR/Inkling-2-Mini-UD-IQ2_XXS-Basalt (este) | 10,6 GB | hasta 160K (planificación) | 87,84 % | Apache-2.0 | Hugging Face, build de Basalt desde `main` |
| jesdga/Inkling-2-Mini-Basalt (NVFP4-MX8) | 19,6 GB | no disponible | 97,83 % | Apache-2.0 | Hugging Face, motor Basalt |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | referencia | Apache-2.0 | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF (IQ2_XXS) | no disponible | no disponible | 87,89 % (en llama.cpp) | Apache-2.0 | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- Calidad reducida de forma sustancial: la cuantización de 2 bits explica una coincidencia top-1 del 87,84 % frente al 97,83 % del paquete NVFP4-MX8; la pérdida proviene de la cuantización, no de la conversión.
- El autor recomienda usar el paquete de 19,6 GB si el hardware lo permite: es más fiel al modelo y procesa prompts largos más rápido.
- Exclusivamente texto: sin codificador de visión, no soporta entradas de imagen.
- Dependencia estricta de hardware: requiere GPU NVIDIA Blackwell (sm_120); no funciona en GPUs anteriores.
- Dependencia de versión del motor: necesita Basalt compilado desde `main` en `9705eb4e` o posterior; la versión 0.11.0 no puede cargar el archivo.
- Los datos de 12 GB son simulados, no medidos en tarjeta real; el autor solicita reportes reales en la pestaña Community.
- Contextos largos penalizan rendimiento: cuanto más contexto se solicita, más expertos migran a RAM.
- Licencia Apache-2.0, pero con restricciones adicionales: el modelo original incluye una Model Acceptable Use Policy enlazada desde su página; conviene revisarla antes de uso comercial.
- No es un lanzamiento oficial de Thinking Machines Lab, Unsloth ni Basalt.
- Sesgos y riesgo de alucinación: no documentados en la ficha; el riesgo general de alucinación se amplifica por la cuantización de 2 bits.
- Idiomas soportados no disponibles; no verificable para producción multilingüe.
- Repositorio recién creado (26 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria independiente.
- Verificar integridad del archivo: SHA-256 `82b37203810f450133158f8327ead618f3e36a6b9e13dad5da7231f394684e3f`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DACSBR/Inkling-2-Mini-UD-IQ2_XXS-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete de referencia: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- GGUF de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión (Benchmarks de calidad): https://github.com/jesdga95/basalt/blob/main/docs/precision/inkling2.md
- PR #3633 (soporte GGUF): https://github.com/jesdga95/basalt/pull/3633
- PR #3960: https://github.com/jesdga95/basalt/pull/3960
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
