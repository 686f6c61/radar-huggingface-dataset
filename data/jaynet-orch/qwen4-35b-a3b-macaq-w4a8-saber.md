# jaynet-orch/Qwen4-35B-A3B-MACaQ-W4A8-SABER

## Resumen

Qwen4-35B-A3B-MACaQ-W4A8-SABER es un empaquetado cuantizado del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud y publicado por el usuario jaynet-orch. Se trata de un modelo de arquitectura MoE (mixture of experts) con 40 capas, 256 expertos enrutados y un experto compartido, disenado para tareas multimodales de imagen-texto a texto. La version aqui presentada aplica la cuantizacion MACaQ W4A8-iu8 sobre los pesos objetivo, manteniendo el cabezal de salida (lm_head) en BF16 y promoviendo determinadas proyecciones a W8A8-iu8.

El paquete es autocontenido (aproximadamente 63,5 GB) e incluye la tabla PLE n-gram transmitida desde host, la torre de vision en BF16 y un drafter especulativo DFlash2. Esta pensado para ejecutarse exclusivamente con el motor Saber JayNet (v0.14.0 o superior) sobre dos GPU AMD Radeon AI PRO R9700, con soporte para ROCm y arquitectura RDNA4 (gfx1201). No es un checkpoint compatible con transformers ni con GGUF estandar.

Su relevancia radica en que demuestra una via de cuantizacion agresiva (W4A8) sobre un MoE de gran tamano con vision y decodificacion especulativa, manteniendo una fidelidad de logits cercana al BF16 exacto en pruebas held-out, y todo ello sobre hardware AMD de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas, 4-stream Hyper-Connections, Gated DeltaNet hibrido + QSA GQA8 disperso top-512, 256 expertos enrutados + 1 compartido |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MACaQ W4A8-iu8 en pesos objetivo (block-32 Hadamard + full-Hessian flip-refinement); W8A8-iu8 en proyecciones out; BF16 en lm_head, embeddings, routers, normas y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Packs binarios nativos de Saber JayNet (`quant: "macaq_iu8/1"`), no compatibles con transformers ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 4-stream Hyper-Connections y una combinacion hibrida de Gated DeltaNet con atencion QSA GQA8 dispersa de top-512. Incorpora 256 expertos enrutados mas un experto compartido, y una tabla PLE n-gram transmitida desde host en la capa 1. La torre de vision opera en BF16 con M-RoPE 3D para el servicio de `image_url`.

La cuantizacion MACaQ W4A8-iu8 se aplica sobre los pesos del modelo base mediante rotacion Hadamard de bloque 32 y refinamiento flip con Hessiano completo. El proceso de calibracion utilizo 91 secuencias y 156.232 tokens totales (132.730 tokens con Hessiano enmascarado), con una division del 10,5% en trayectorias de agente (33 trayectorias multiturno, 13.946 tokens de asistente enmascarados) y un 89,5% en datos generales, codigo, razonamiento y uso de herramientas procedentes de datasets publicos de Hugging Face (fineweb-edu, CodeFeedback-Filtered-Instruction, OpenThoughts-114k y hermes-function-calling-v1 + ultrachat_200k). No se emplearon datos privados.

El paquete incluye ademas un drafter especulativo DFlash2 en BF16 (754 MiB, block_size=8, taps en las capas 19, 23, 27, 31 y 35) empaquetado desde RadixArk/Qwen4-35B-A3B-Dflash2, y la torre de vision en BF16 (852 MiB por rank, 333 registros) empaquetada desde el GGUF de unsloth.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto a texto), con soporte de modo thinking mediante etiquetas think.
- Procesamiento de imagenes a traves de la torre de vision BF16 con M-RoPE 3D y servicio de `image_url`.
- Generacion de codigo y razonamiento sobre codigo, segun la composicion del corpus de calibracion (CodeFeedback, OpenThoughts).
- Soporte de tool calling y function calling, con formato nativo de chat y herramientas de Qwen4.
- Capacidades de agente y razonamiento multi-paso, reflejadas en el split de calibracion de trayectorias de agente.
- Decodificacion especulativa integrada mediante el drafter DFlash2 (block_size=8).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con soporte de imagenes (por ejemplo, capturas de pantalla o fotos de producto) gracias a la torre de vision y al formato de chat nativo, adecuado para entornos donde el usuario adjunta imagenes.
- Asistente de codigo en produccion: con soporte de tool calling y calibracion sobre CodeFeedback, puede integrarse en pipelines que requieran generar, revisar o completar codigo, invocando herramientas externas para ejecutar tests o consultar documentacion.
- Agentes autonomos multi-paso: el split de calibracion de trayectorias de agente y el soporte de function calling lo hacen apto para orquestar flujos con varias llamadas a herramientas, manteniendo coherencia en el razonamiento intermedio.
- Analisis de documentos con imagenes: la combinacion de vision y contexto de texto permite extraer informacion de capturas, diagramas o formularios y razonar sobre ellos en una misma conversacion.
- Razonamiento asistido con modo thinking: util para tareas que requieren cadenas de razonamiento largas (matematicas, planificacion) donde el modelo puede exponer su traza de razonamiento mediante etiquetas think.
- Despliegue en hardware AMD de gama profesional: pensado para servidores con dos Radeon AI PRO R9700, permite servir una API compatible con OpenAI de forma autocontenida sin depender de checkpoints BF16 externos.
- Prototipado de inferencia especulativa: el drafter DFlash2 integrado permite evaluar tecnicas de decodificacion especulativa en un MoE de 35B sobre ROCm/RDNA4.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible corresponden a la puerta de calidad held-out frente a logits BF16 exactos, no a benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Split | Metrica | MXFP4 W4A8 previo | MACaQ W4A8-iu8 (este pack) | Mejora |
|---|---|---:|---:|---:|
| Agent Assistant (4.750 tok) | Top-5 KL vs BF16 | 0,1103 | 0,0457 | −58,6% (2,41x menor) |
| Agent Assistant (4.750 tok) | Top-1 Match vs BF16 | 90,69% | 94,00% | +3,31 pp |
| General / Code / Reasoning (16.376 tok) | Top-5 KL vs BF16 | no disponible | no disponible | no disponible |
| General / Code / Reasoning (16.376 tok) | Top-1 Match vs BF16 | no disponible | no disponible | no disponible |

La evaluacion se realizo sobre 16 secuencias de validacion estrictamente disjuntas (21.126 tokens enmascarados: 8 trayectorias de agente y 8 secuencias generales/codigo/razonamiento/herramientas). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa aproximadamente 63,5 GB (59,2 GiB), distribuido en TP=2 / EP=2; se recomienda al menos 32 GB de VRAM por GPU para los pesos cuantizados (18,62 GiB) mas la tabla PLE (38,15 GiB) transmitida desde host, la vision (852 MiB por rank) y el drafter (754 MiB).
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (RDNA4, gfx1201), que es la configuracion objetivo del pack.
- Cabe en GPU de consumo: no disponible; el pack esta disenado para GPUs profesionales AMD con ROCm, no se documenta soporte para GPUs de consumo.
- Opciones de despliegue: exclusivamente Saber JayNet v0.14.0 o superior (rama `jaynet-integration`), que sirve una API HTTP compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B MACaQ W4A8) | 35B totales / ~3B activos | no disponible | W4A8-iu8 + W8A8 + BF16 | Apache-2.0 | Saber JayNet |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / ~3B activos | no disponible | BF16 | Apache-2.0 | transformers / otros |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | BF16 (drafter) | Apache-2.0 | Saber JayNet |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | GGUF (varias) | Apache-2.0 | llama.cpp y derivados |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la puerta de calidad frente a BF16 descrita en la seccion de benchmarks.

## Limitaciones y advertencias

- El pack no es compatible con transformers, GGUF, vLLM, llama.cpp, Ollama ni TGI; requiere el motor Saber JayNet v0.14.0 o superior, lo que limita su portabilidad.
- Esta disenado para ROCm sobre RDNA4 (gfx1201) y dos GPU Radeon AI PRO R9700; no se documenta funcionamiento en otras plataformas.
- La cuantizacion W4A8 introduce una desviacion respecto a BF16 (Top-1 Match del 94,00% en el split de agente), por lo que puede degradar tareas sensibles a la precision numerica.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponible; dependen del corpus del modelo base y del dataset de calibracion (fineweb-edu, CodeFeedback, OpenThoughts, hermes-function-calling, ultrachat).
- Idiomas soportados: no disponible; la ficha del pack no detalla cobertura linguistica.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion a Qwen Team, Huawei CSL (MACaQ), RadixArk (DFlash2), unsloth (vision) y GGZ14 (Saber Engine), segun el aviso NOTICE incluido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jaynet-orch/Qwen4-35B-A3B-MACaQ-W4A8-SABER
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Saber JayNet: https://github.com/jspawn/saber-jaynet
- Saber Engine original: https://github.com/GGZ14/saber-engine
- Algoritmo MACaQ: https://github.com/huawei-csl/MACaQ
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
