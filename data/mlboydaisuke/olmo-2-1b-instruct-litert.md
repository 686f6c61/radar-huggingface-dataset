# mlboydaisuke/OLMo-2-1B-Instruct-LiteRT

## Resumen

OLMo-2-1B-Instruct-LiteRT es una conversion del modelo allenai/OLMo-2-0425-1B-Instruct al formato LiteRT-LM (`.litertlm`) para inferencia on-device, realizada por el usuario mlboydaisuke con el conversor oficial `litert-torch` de Google. El objetivo es llevar la familia OLMo-2 de AllenAI, completamente abierta (pesos, datos y codigo de entrenamiento bajo Apache-2.0), a dispositivos moviles y equipos de escritorio mediante el runtime LiteRT-LM, el mismo motor que usa la coleccion oficial `litert-community/*`.

Con 1.000 millones de parametros en una arquitectura transformer decoder-only, el modelo se cuantiza a pesos int4 mediante blockwise (bloque 32) con recorte optimo OCTAV y embedding en INT8, produciendo un unico archivo `model.litertlm` de aproximadamente 0,93 GB. La ventana de contexto del KV cache es de 4096 tokens. El bundle incluye tokenizer y plantilla de prompt en formato Tulu (`<|user|>` / `<|assistant|>`, token de parada `<|endoftext|>`), por lo que no hacen falta ficheros adicionales.

Su relevancia practica es que permite ejecutar un modelo de chat instructivo de 1B en un telefono (verificado en iPhone 17 Pro) y en macOS/Linux/Windows, incluyendo un servidor local con API compatible con OpenAI, con una velocidad de decodificacion de ~24 tok/s en iPhone 17 Pro y ~138 tok/s en Mac M-series con GPU Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Olmo2ForCausalLM, QK-norm, post-norm reordenada) |
| Parametros totales | 1B (base: allenai/OLMo-2-0425-1B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 (KV cache) |
| Tipos de cuantizacion | int4 blockwise (bloque 32) + OCTAV con clipping optimo, simetrica; embedding en INT8; computo entero |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, ~0,93 GB) |

## Arquitectura y entrenamiento

El modelo base es OLMo-2-0425-1B-Instruct de AllenAI, un transformer decoder-only con normalizacion QK y post-norm reordenada. Segun la model card, el conversor oficial `litert-torch` (`export_hf`) soporta `Olmo2ForCausalLM` sin codigo personalizado: QK-norm y la post-norm reordenada se traducen a operaciones genericas. El modelo convertido no ha sido reentrenado; se trata de una cuantizacion del modelo base, con relacion `base_model_relation: quantized`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base OLMo-2. La conversion aplica un recipe int4 blockwise (bloque 32) + OCTAV y embedding INT8. La unica innovacion tecnica documentada en esta ficha es el formato `.litertlm`, que empaqueta tokenizer y plantilla de prompt junto con los pesos para inferencia on-device; una actualizacion del 2026-08-30 reemplazo la seccion del tokenizer embebido (que llevaba por error el pre-tokenizer por defecto de GPT-2 en lugar de la regex propia del modelo) sin cambiar los pesos.

## Capacidades

- Generacion de texto para chat instructivo (pipeline `text-generation`), con plantilla Tulu nativa.
- Razonamiento aritmetico y resolucion de problemas matematicos basicos (medido en GSM8K).
- Conversacion multi-turno acotada a 4096 tokens de contexto.
- Ejecucion on-device en Android (via Google AI Edge Gallery o API Kotlin de LiteRT-LM) y en escritorio (CLI de LiteRT-LM, macOS/Linux/Windows).
- Servidor local con API compatible con OpenAI mediante `litert-lm serve`.
- Soporte de backend CPU y GPU en el runtime LiteRT-LM.
- No consta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de chat offline en Android: distribucion del archivo `model.litertlm` y uso en Google AI Edge Gallery para conversaciones privadas sin red, gracias a los 4096 tokens de contexto y a un footprint de ~1,2 GB.
- Integracion en aplicaciones Android propias: usando la API Kotlin `com.google.ai.edge.litertlm:litertlm-android` para asistentes embebidos, ayuda contextual o resumen de notas en dispositivos con 8 GB de RAM.
- Prototipado de servicios locales con API compatible OpenAI: despliegue con `litert-lm serve` en portatiles para pruebas de integracion con clientes que esperan la API de OpenAI antes de migrar a un modelo mayor.
- Automatizacion de tareas de razonamiento aritmetico ligero: resolucion de problemas como los de GSM8K en entornos sin conexion, con expectativa de ~63 % de acierto en este formato cuantizado.
- Herramientas de escritorio en Mac M-series: generacion de texto interactiva a ~138 tok/s para asistencia de redaccion o autocompletado en terminal.
- Demos educativas y de investigacion: estudio de cuantizacion int4 en modelos de 1B y de pipelines de conversion `litert-torch`, con el modelo y el proceso completamente reproducibles bajo Apache-2.0.

## Benchmarks y rendimiento

GSM8K (n=100, greedy, 0-shot chain-of-thought, mismo prompt y extraccion de respuesta para todas las filas):

| Configuracion | GSM8K |
|---|---|
| bf16 (referencia) | 72,0 % |
| Este modelo: LiteRT int4 (blockwise + OCTAV) | 63,0 % |

La model card senala que un build int8 solo recupera ~2 puntos (65 %) frente a un 60 % adicional de tamano, por lo que int4 se distribuye como el mejor compromiso tamano/calidad para on-device. No hay resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

Rendimiento de inferencia:

| Plataforma | Velocidad de decodificacion | Notas |
|---|---|---|
| iPhone 17 Pro | ~24 tok/s | Carga en 5,2 s, footprint ~1,2 GB |
| Mac M-series (GPU Metal) | ~138 tok/s | Backend GPU de LiteRT-LM |

## Requisitos de hardware

- VRAM/RAM: el archivo pesa ~0,93 GB y el footprint en ejecucion se mide en ~1,2 GB en iPhone 17 Pro; cabe en telefonos con 8 GB de RAM.
- GPU: verificada en GPU Metal de Apple M-series y en el chip de iPhone 17 Pro; el runtime LiteRT-LM ofrece backend CPU como alternativa.
- Consumer GPU: si, en cualquier GPU o sistema con al menos ~1,5 GB de memoria disponible; no se ha verificado en RTX/A100/H100 en la informacion disponible.
- Despliegue: LiteRT-LM (CLI `litert_lm_main`, paquete `litert-lm` de pip, API Kotlin `litertlm-android`, app Google AI Edge Gallery). No consta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~24 tok/s en iPhone 17 Pro (carga 5,2 s) y ~138 tok/s en Mac M-series con GPU.
- Advertencia operativa: el CLI `litert-lm` (0.14.0 a 0.19.2 y nightly 0.20.0.dev20261112) puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/`; si aparece un bus error o un log con `too large for file size`, hay que borrar el archivo cacheado y repetir `import`. Si se importo antes del 2026-08-30 (05:48 UTC), hay que borrar la copia cacheada para obtener la version con el tokenizer corregido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OLMo-2-1B-Instruct-LiteRT (este) | 1B | 4096 | `.litertlm` int4 | Apache-2.0 | GSМ8K 63 % int4, 72 % bf16; ~24 tok/s iPhone, ~138 tok/s Mac |
| allenai/OLMo-2-0425-1B-Instruct (base) | 1B | No disponible en esta ficha | safetensors bf16 | Apache-2.0 | Referencia sin cuantizar, GSM8K 72 % |
| Otras conversiones LiteRT-LM de la coleccion `litert-community/*` | No disponible | No disponible | `.litertlm` | No disponible | Mismo runtime y formato |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de 1B para una comparativa cuantitativa.

## Limitaciones y advertencias

- Alucinacion: modelo de 1B; la model card espera respuestas coherentes pero no garantiza fiabilidad factual. No usar como fuente de verdad sin verificacion.
- Perdida de calidad por cuantizacion: int4 a 1B cuesta ~9 puntos en GSM8K frente a bf16 (63 % vs 72 %); modelos pequenos absorben peor el redondeo int4 que modelos de 3B o mas.
- Contexto limitado a 4096 tokens; no apto para documentos largos sin chunking.
- Idiomas soportados no declarados en esta ficha; no se garantiza cobertura multilingue amplia.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con las condiciones de la licencia; el modelo base es de AllenAI.
- Sin tool calling, agentes, vision ni modo de razonamiento extendido documentados.
- Dependencia de un runtime especifico (LiteRT-LM); no es directamente usable con vLLM, llama.cpp u Ollama.
- Problemas conocidos del tooling: descargas incompletas en cache del CLI `litert-lm` y tokenizer defectuoso en importaciones anteriores al 2026-08-30.
- La model card cita etiquetas think solo como referencia general; la plantilla nativa del bundle es Tulu (`<|user|>` / `<|assistant|>`).

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/OLMo-2-1B-Instruct-LiteRT
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- LiteRT-LM CLI (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- litert-torch: https://github.com/google-ai-edge/litert-torch
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de Google AI Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Guia de importacion de modelos locales (Gallery): https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
