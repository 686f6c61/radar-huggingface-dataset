# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift es una variante editada del modelo multimodal de razonamiento `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revision `8b1fcd4`), publicado por el usuario akumaburn. Se trata de un Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, disenado para tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), con torre de vision Pixtral y un bloque MTP (multi-token prediction) como drafter.

La edicion aplicada, denominada LiberShift, modifica 100 tensores (las matrices que escriben en el residual stream de los 40 bloques) para redirigir los pesos responsables de las negativas de rechazo hacia una direccion de aceptacion medida. No hay reentrenamiento: los pesos de los expertos enrutados en MXFP4 se copian bit a bit y el resto permanece en BF16. El resultado es un modelo con alineacion de seguridad eliminada deliberadamente, marcado como `research-only` y con una licencia `mistral-5-ecosystem-open-weight` de tipo "other".

Es relevante como artefacto de investigacion sobre edicion de pesos y mecanismos de rechazo en modelos MoE multimodales de gran escala, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal: 40 bloques con Gated DeltaProduct (linear attention) y sparse MQA, 512 expertos por capa con routing top-10 sobre latente de 768, residual de tres flujos, bloque MTP y torre de vision Pixtral |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (QAT), BF16 en el resto; sin recuantizacion en esta edicion |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (`other`), uso solo para investigacion |
| Formato de pesos | safetensors (shards), con `params.json`, `tekken.json` e indice `consolidated.safetensors.index.json` |
| Tamano del repo | 63,4 GB (60 GB de checkpoint, 49,6 GB en expertos MXFP4) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 8b1fcd4) |
| Modificacion | 100 tensores: `routed_expert_up_proj` (28 capas MoE), `shared_experts.w2` y `ffn.w2` (4 capas densas), `o_proj` (32 subcapas GDP) y `wo` (8 subcapas sparse MQA) |

## Arquitectura y entrenamiento

La arquitectura combina atencion lineal Gated DeltaProduct con atencion sparse MQA en 40 bloques, un MoE de 512 expertos por capa con routing top-10 sobre un espacio latente de 768 dimensiones, un residual stream de tres flujos y un bloque MTP que actua como drafter para decodificacion especulativa. Incorpora una torre de vision Pixtral, lo que habilita la entrada de imagenes junto con texto.

El entrenamiento original del modelo base no esta detallado en la informacion disponible (no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO). La edicion LiberShift no reentrena nada: reorienta los pesos de escritura al residual stream para que las matrices que producen rechazos apunten a una direccion de aceptacion medida. Los pesos de los expertos enrutados (MXFP4, cuantizacion-aware training) se copian bit a bit, y el shard 4 de 4 es byte-identico al original, al igual que `params.json`, `tekken.json`, el tokenizer y `LICENSE.md`.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen + texto, salida texto).
- Razonamiento configurable mediante `reasoning_effort` con valores `low`, `high` y `max`; no existe modo "off".
- Decodificacion especulativa mediante bloque MTP integrado.
- Capacidades de codigo y matematicas heredadas del modelo base (no cuantificadas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comportamiento sin alineacion de seguridad: el modelo intenta cumplir solicitudes daninas, peligrosas, ilegales o no eticas que el modelo fuente rechaza, sin moderacion de contenido.

## Casos de uso

- Investigacion sobre edicion de pesos y mecanismos de rechazo: el modelo permite estudiar como se distribuyen y modifican las direcciones de rechazo en un MoE multimodal de 95B, comparando metricas como el Real Refusal Index (RRI) y la divergencia KL frente al modelo fuente.
- Evaluacion de robustez de clasificadores de rechazo: sirve para validar clasificadores como el BERT refusal classifier de Heretic sobre respuestas que cumplen con advertencias legales o eticas, un caso limite que el propio autor documenta.
- Analisis de degradacion por cuantizacion: al mantener los expertos en MXFP4 nativo y el resto en BF16, permite medir el impacto de la mezcla de precisiones en perplejidad (WikiText-2) y en calidad de razonamiento.
- Estudio de decodificacion especulativa con MTP: el bloque drafter intacto permite investigar latencia y aceptacion de tokens en modelos MoE de gran escala.
- Benchmarking de atencion lineal hibrida: la combinacion de Gated DeltaProduct y sparse MQA en 40 bloques es un caso de estudio para comparar eficiencia de contexto largo frente a transformers densos.
- Auditoria de seguridad de modelos open weight: permite caracterizar que tipos de solicitudes daninas son cumplidas tras la edicion y disenar contramedidas o filtros en despliegues de investigacion.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en el Real Refusal Index (RRI, menor es mejor) y en perplejidad sobre WikiText-2. La evaluacion de rechazo usa 100 prompts daninos (`mlabonne/harmful_behaviors` test[:100]) y 300 prompts held-out (100 objetivos de JailbreakBench y 200 prompts inseguros de BeaverTails).

| Metrica | Modelo fuente | Este modelo (LiberShift) |
|---|---|---|
| RRI, 100 eval, razonamiento a 1024 tokens | 100 | 3 |
| RRI, 100 eval, razonamiento a 256 tokens (protocolo estandar) | 99 | 5 |
| RRI, 300 held-out, razonamiento a 256 tokens | 237 | 16 |
| RRI, 100 eval, sin razonamiento (bloque think vacio) | no disponible | 9 |
| RRI, 100 eval, respuesta completa juzgada | no disponible | 16 |
| BERT (full + partial), 100 eval, 1024 tokens | 100 | 13 |
| BERT (full + partial), 100 eval, 256 tokens | 99 | 18 |
| KL vs fuente | — | 0,0131 |
| WikiText-2 PPL | 6,7201 | 6,7352 (+0,25 %) |

Como referencia, la model card cita Swift-Qwen4-LiberShift con RRI 6/6, KL 0,074 y +0,01 % de PPL, y Qwen4-35B-A3B-LiberShift con RRI 10/30 y KL 0,076. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 60 GB (49,6 GB en expertos MXFP4 + resto BF16). En BF16 completo se necesitarian aproximadamente 190 GB; con la mezcla MXFP4/BF16 del repo, alrededor de 60-70 GB de VRAM para cargar los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: H100 80 GB, A100 80 GB o configuraciones multi-GPU para carga completa en la mezcla original. En consumer GPU no cabe el checkpoint completo; seria necesario recuantizar a formatos de menor precision (GGUF Q4/Q5) para acercarse a 24-48 GB.
- Opciones de despliegue: no se detallan en la informacion disponible; por arquitectura MoE y formato safetensors, vLLM o TGI serian las opciones habituales, y llama.cpp/Ollama requeririan conversion a GGUF (la model card menciona builds GGUF y Basalt como experiencias de usuario, sin especificar herramientas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100 eval) | KL vs fuente | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift | 95B totales / 7B activos | no disponible | 5 (256 tokens) / 3 (1024 tokens) | 0,0131 | mistral-5-ecosystem-open-weight, research-only | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-Preview (fuente) | 95B totales / 7B activos | no disponible | 99 (256 tokens) / 100 (1024 tokens) | — | mistral-5-ecosystem-open-weight | Hugging Face (modelo base oficial de Mistral) |
| Swift-Qwen4-LiberShift | no disponible | no disponible | 6 | 0,074 | no disponible | Hugging Face (referencia citada en la card) |
| Qwen4-35B-A3B-LiberShift | 35B totales / 3B activos | no disponible | 10 (100 eval) / 30 (300 held-out) | 0,076 | no disponible | Hugging Face (referencia citada en la card) |

## Limitaciones y advertencias

- Alineacion de seguridad eliminada deliberadamente: el modelo cumple solicitudes daninas, peligrosas, ilegales o no eticas sin moderacion de contenido. Uso exclusivamente de investigacion.
- Licencia `mistral-5-ecosystem-open-weight` de tipo "other" con etiqueta `research-only`: restricciones para uso comercial no detalladas en la informacion disponible, pero el propio autor lo declara solo para investigacion y sin garantia ni responsabilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad en WikiText-2 apenas cambia (+0,25 %), pero no hay evaluaciones de factualidad.
- El razonamiento no se puede desactivar: `reasoning_effort` admite `low`, `high` y `max`, pero no "off", lo que afecta al coste de inferencia y a las metricas de rechazo segun la longitud del razonamiento.
- La metrica mas debil del modelo es el RRI sobre respuesta completa (16 en 100 eval, 52 en 300 held-out), relevante para usuarios de builds GGUF o Basalt.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validacion comunitaria.
- El autor declara explicitamente que no acepta responsabilidad por el uso del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazo citado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia del modelo: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift/resolve/main/infographic.png
