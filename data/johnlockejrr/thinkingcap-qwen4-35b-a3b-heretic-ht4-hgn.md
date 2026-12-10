# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN es una cuantizacion en formato propietario Halogen `.hgn` del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tuning de BottleCap AI sobre la base Qwen4-35B-A3B de Qwen. Sobre esa base se ha aplicado el metodo de abliteracion Heretic publicado por yanauto, que elimina direcciones de rechazo mediante una ablacion de rango 3 preservando la norma de columna, con filtrado de afinidad de router sobre 256 expertos y sin tocar la ruta del experto compartido (`alpha_shared = 0.00`). El resultado se convierte despues a HT4 con codebook `pk16` mediante la herramienta `bf16-to-hgn` 0.1.0.

El modelo es un transformer de tipo mixture-of-experts con arquitectura `qwen4_moe`, 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi el sufijo A3B). Incorpora ademas una tabla n-gram de tipo PLE en la primera capa, una cabeza de borrador para decodificacion especulativa y una torre de vision opcional, todo empaquetado en ficheros `.hgn` separados.

La relevancia de esta publicacion es acotada pero muy concreta: esta pensada exclusivamente para ejecutarse en hardware AMD Strix Halo (iGPU `gfx1151`) mediante el servidor `halogen-flash-server` en su version 0.22.4 o superior. No es un modelo cargable en Transformers, vLLM ni llama.cpp; es un artefacto de despliegue para un stack ROCm especifico. El pack completo ocupa 40,3 GB en el repositorio, con el checkpoint principal en 18,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con tabla n-gram PLE, cabeza de borrador especulativa y torre de vision opcional |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 (4 bits por peso, trellis-coded, codebook id 3 `pk16`); no compatible con GGUF, GPTQ, AWQ ni NF4 estandar |
| Idiomas soportados | no disponible (la ablacion Heretic se describe como bilingue EN + ZH) |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (checkpoint principal, n-gram, drafter y vision por separado) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un modelo MoE de Qwen con 35B parametros totales y unos 3B activos. Sobre esa base, BottleCap AI produce ThinkingCap-Qwen4-35B-A3B mediante fine-tuning, y posteriormente se aplica el metodo Heretic de yanauto: una ablacion bilingue (ingles y chino) de rango 3 con preservacion de norma de columna, aplicada a las capas 8 a 33 sobre `o_proj` de atencion y sobre los expertos enrutados del MoE. Se aplica filtrado de afinidad de router sobre los 256 expertos y se deja intacta la ruta del experto compartido. Vision, MTP, PLE/n-gram, routers, embeddings, `lm_head` y capas exteriores permanecen identicos al receta original de Qwen4.

La edicion se destila en un fichero `edit_basis.safetensors` de unos 654 KB y un script `apply_edit_basis.py` que realiza una proyeccion pura de tensores, sin fine-tuning adicional. En este repositorio, ese mismo basis se aplica sobre el BF16 de ThinkingCap (no sobre el Qwen4 oficial) y despues se convierte a `.hgn` con `bf16-to-hgn` 0.1.0 bajo la politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. La cuantizacion HT4 usa trellis coding a 4 bits por peso con codebook `pk16` (id 3), que coincide con los ficheros publicados por peonist para Qwen4-35B. La tabla n-gram se lee a traves de la cache de ficheros y no se mantiene residente en memoria.

## Capacidades

- Generacion de texto con modo de razonamiento: conserva el comportamiento `reasoning_effort` de la plantilla de chat de Qwen4.
- Tool calling / function calling: heredado de la plantilla de chat original de Qwen4.
- Razonamiento multi-paso y uso como agente: soportado por el modo thinking y el tool calling del template.
- Vision: torre de vision opcional (`qwen4-35b-a3b-vision.hgn`, 893 MB) que se activa montando el fichero junto al checkpoint y definiendo `HALOGEN_VISION_TOW...` en el contenedor.
- Decodificacion especulativa: cabeza de borrador v2 (`qwen4-35b-a3b-drafter-v2.hgn`, 510 MB) que propone tokens mientras el modelo principal verifica.
- Tabla n-gram PLE en la primera capa para lookup de secuencias.
- Capacidades multilingues: no disponibles como dato explicito; la ablacion se documenta como bilingue EN + ZH.
- Modelo abliterado: se eliminan direcciones de rechazo, por lo que responde sin las negativas tipicas del modelo base en contenido sensible.

## Casos de uso

- Despliegue local en AMD Strix Halo: el caso de uso principal y practicamente unico. El pack esta disenado para montarse en `halogen-flash-server` 0.22.4+ sobre una iGPU `gfx1151` con ROCm, ofreciendo una API compatible con OpenAI en el puerto 8731. Es adecuado porque el formato `.hgn` y el codebook `pk16` estan calibrados para ese hardware.
- Asistente de razonamiento sin filtros: el modelo abliterado responde a peticiones que el Qwen4 base rechazaria, util para investigacion sobre alineacion, red teaming y evaluacion de robustez de salvaguardas.
- Generacion de codigo en local: con HumanEval reportado en 94,5% para el Qwen4 Heretic de referencia (no remedido en este pack), sirve para autocompletado y generacion en un entorno sin GPU NVIDIA.
- Agentes con tool calling: la plantilla de chat de Qwen4 mantiene el formato de llamadas a funciones, lo que permite integrarlo en frameworks de agentes que hablan la API OpenAI.
- Procesamiento de imagenes: con la torre de vision montada, se pueden hacer tareas de VQA y descripcion de imagenes en el mismo servidor.
- Experimentacion con decodificacion especulativa: el drafter v2 permite medir el impacto del speculative decoding en latencia sobre Strix Halo.
- Evaluacion de tecnicas de abliteracion: el pack sirve para reproducir y comparar el metodo Heretic de yanauto aplicado sobre un fine-tuning (ThinkingCap) en lugar del modelo oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este pack concreto. La model card cita cifras del Qwen4 Heretic de referencia (no de este ThinkingCap x Heretic HGN), que se reproducen a continuacion solo como referencia del metodo:

| Benchmark | Qwen4 stock (referencia) | Qwen4 Heretic (referencia) |
|---|---|---|
| StrongREJECT EN | 99,0% | 2,0% |
| TC260 ZH | 93,8% | 16,2% |
| deccp thinking | 73,3% | 0,0% |
| HumanEval | no disponible | 94,5% |

Estos numeros corresponden al modelo de yanauto, no a una remedicion de este repositorio.

## Requisitos de hardware

- VRAM/espacio: el checkpoint principal ocupa 18,4 GB, la tabla n-gram 20,5 GB (no residente, leida por cache), el drafter 510 MB y la vision 893 MB. En total el repositorio pesa 40,3 GB.
- Hardware objetivo: AMD Strix Halo con iGPU `gfx1151` (Ryzen AI Max / Radeon). No esta pensado para GPU NVIDIA ni para GPUs de consumo convencionales.
- GPU recomendadas: exclusivamente Strix Halo. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: solo en el sentido de que Strix Halo es un SoC de consumo; no es compatible con GPUs discretas de consumo por el formato `.hgn`.
- Opciones de despliegue: `halogen-flash-server` 0.22.4+ (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.22.4`) via Podman o Docker, con `--device /dev/kfd --device /dev/dri`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN | 35B totales / ~3B activos | no disponible | `.hgn` HT4 | Apache-2.0 | AMD Strix Halo |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / ~3B activos | no disponible | safetensors BF16 | Apache-2.0 | GPU NVIDIA/AMD genericas |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / ~3B activos | no disponible | `.hgn` HT4 | Apache-2.0 | AMD Strix Halo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors BF16 | Apache-2.0 | GPU genericas |

La diferencia clave frente al Heretic de yanauto es que este pack parte de ThinkingCap (fine-tuning) en lugar del Qwen4 oficial, y frente al HT4 de peonist es que incorpora la abliteracion Heretic. Frente al base, pierde las salvaguardas de rechazo y gana el formato de cuantizacion para Strix Halo.

## Limitaciones y advertencias

- Formato no portable: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni herramientas equivalentes. Solo funcionan en `halogen-flash-server` 0.22.4+.
- Dependencia de hardware: requiere una iGPU AMD Strix Halo (`gfx1151`) con ROCm configurado. No hay soporte documentado para otras GPUs.
- Modelo abliterado: se eliminan las direcciones de rechazo, por lo que puede generar contenido que el modelo base bloquearia. Riesgo elevado de uso indebido y de respuestas inapropiadas sin filtro.
- Sesgos: no se documentan evaluaciones de sesgo para este pack. La ablacion bilingue EN + ZH puede alterar el comportamiento en otros idiomas.
- Alucinacion: no se han publicado metricas de factualidad ni de alucinacion para este pack.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible; depende de la configuracion del servidor y del modelo base.
- Benchmarks no remedidos: las cifras de StrongREJECT, TC260, deccp y HumanEval citadas son del Qwen4 Heretic de yanauto, no de este pack. No hay garantia de que se mantengan tras aplicar el basis sobre ThinkingCap.
- Licencia: Apache-2.0 permite uso comercial, pero el caracter abliterado traslada al usuario la responsabilidad sobre el contenido generado.
- Version del servidor: el drafter v2 exige `halogen-flash-server` 0.22.4+; versiones anteriores no lo cargaran correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-ht4-HGN
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic de yanauto: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Guia de reproduccion Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Repositorio Heretic: https://github.com/yanauto/qwen4-heretic
- Servidor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Guia de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- HT4 de peonist para Qwen4-35B: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Sitio de BottleCap AI: https://www.bottlecapai.com/
