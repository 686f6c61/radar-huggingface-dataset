# fdkevin/Qwen4-35B-A3B-W3GuW4Dn-AutoRound

## Resumen

Qwen4-35B-A3B-W3GuW4Dn-AutoRound es una cuantizacion del modelo multimodal Qwen4-35B-A3B, publicado por el usuario fdkevin mediante la herramienta Intel AutoRound. Se trata de una version comprimida del modelo base de Qwen, una arquitectura MoE (mixture of experts) con vision integrada y aproximadamente 35.000 millones de parametros nominales, de los que el safetensors real reporta 27.569.198.995 tensores almacenados. El problema que resuelve es permitir ejecutar un modelo de esta envergadura en hardware de consumo con VRAM limitada, en concreto en una GPU Intel Arc A770 de 16 GB.

La receta de cuantizacion es mixta: los expertos enrutados del MoE se comprimen a W3A16-G64 (gate y up) y W4A16-G128 (down), mientras que las capas criticas (embedding, lm_head, torre de vision, routers del MoE, atencion y capas densas) se mantienen en BF16. El resultado se empaqueta en formato `auto_round:auto_gptq` simetrico y es compatible tanto con cargadores estandar de AutoRound como con XeDeek, que hace un reempaquetado de bits sin perdida hacia el formato W3GuW4Dn.

Es relevante ahora porque demuestra la viabilidad de servir modelos MoE multimodales de gran tamano en GPUs de consumo Intel mediante cuantizacion agresiva de los expertos y preservacion en precision completa de las rutas criticas. El repositorio ocupa 65,4 GB y tiene un uso muy bajo (49 descargas), lo que sugiere que es un artefacto experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision integrada (qwen4_moe) |
| Parametros totales | 27.569.198.995 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A16-G64, W4A16-G128, BF16 (capas protegidas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (packing `auto_round:auto_gptq`, simetrico, scale_dtype float16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con capacidad multimodal (pipeline image-text-to-text). La model card menciona componentes especificos: torre de vision (`model.visual.*`), MTP nativo (`mtp.*`), Hyper-Connections, PLE/Engram, routers de MoE, atencion lineal `linear_attn` (GDN), `self_attn` (QSA) y `mlp.shared_expert`. Estos nombres indican una arquitectura hibrida con atencion lineal y atencion completa conviviendo, mas expertos compartidos y enrutados.

El proceso de cuantizacion aplica Intel AutoRound con ajuste SignSGD de 200 iteraciones, 128 muestras, longitud de secuencia 2048 y batch de 4. Se clasifican 1237 modulos: 40 en W4A16-G128, 40 en W3A16-G64 y 1157 protegidos en BF16. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, numero de tokens, ni si hubo RLHF o DPO. La model card indica que los pesos MTP se actualizaron el 2026-12-07 a la revision upstream `e45bb9529f2e`.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de proposito general y las capas de razonamiento se preservan en BF16.
- Generacion de codigo: las capas `self_attn` y `mlp.shared_expert` se mantienen sin cuantizar para conservar precision.
- Procesamiento de imagen y texto: pipeline image-text-to-text con torre de vision intacta en BF16.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking y decodificacion especulativa: la presencia de pesos MTP (`mtp.*`) sugiere soporte de decodificacion especulativa, aunque no se detalla su uso.

## Casos de uso

- Inferencia local en GPU Intel Arc A770: la receta esta disenada explicitamente para caber en 16 GB de VRAM con los 10.240 expertos empaquetados, lo que permite ejecutar un MoE de 27.000 millones de parametros en hardware de consumo.
- Prototipado de aplicaciones multimodales: al conservar la torre de vision en BF16, se puede usar para tareas de image-text-to-text en entornos de desarrollo con recursos limitados.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar W3A16-G64 frente a W4A16-G128 en modelos MoE con rutas densas protegidas.
- Despliegue con cargadores AutoRound estandar: compatible con `auto_round:auto_gptq`, lo que facilita integrarlo en pipelines existentes de transformers sin herramientas propietarias.
- Investigacion sobre preservacion de capas criticas: el esquema de 1157 modulos BF16 protegidos permite estudiar el impacto de no cuantizar routers, atencion y expertos compartidos.
- Reproducibilidad de recetas: la model card referencia `tools/quantize_autoround.py` con parametros concretos (200 iteraciones, 128 muestras), lo que permite replicar el proceso sobre otros modelos Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB para el formato W3GuW4Dn empaquetado en XeDeek (cabe en Intel Arc A770).
- GPU recomendadas: Intel Arc A770 (objetivo declarado); para cargadores AutoRound estandar se requiere VRAM suficiente para el repositorio de 65,4 GB o su version empaquetada.
- Cabe en GPU de consumo: si, en Intel Arc A770 de 16 GB mediante el reempaquetado XeDeek; en GPUs NVIDIA consumer no se confirma compatibilidad con el formato empaquetado.
- Opciones de despliegue: transformers con cargadores AutoRound (`auto_round:auto_gptq`), XeDeek (`xedeek convert --from-autoround`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W3GuW4Dn-AutoRound (este) | 27,57 B (safetensors) | no disponible | W3A16-G64 + W4A16-G128 + BF16 | Apache-2.0 | Hugging Face, 49 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35 B nominales | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| Otras cuantizaciones AutoRound de Qwen4 | no disponible | no disponible | W4A16, W8A16 tipicas | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: 49 descargas y 0 likes indican poca validacion por parte de la comunidad; no hay evidencia de pruebas extensas.
- Compatibilidad limitada: el formato empaquetado W3GuW4Dn esta disenado para XeDeek e Intel Arc; fuera de ese ecosistema solo funciona con cargadores AutoRound estandar.
- Cuantizacion agresiva en expertos: W3A16 en gate/up puede degradar la calidad en tareas que dependan de expertos enrutados concretos, aunque las rutas densas se preservan.
- Idiomas no declarados: no se puede confirmar el soporte multilingue ni el comportamiento en castellano.
- Contexto desconocido: no se especifica la longitud de contexto del modelo base ni como afecta la cuantizacion.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias y la atribucion debe mantenerse hacia Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdkevin/Qwen4-35B-A3B-W3GuW4Dn-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision upstream de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e
- Paper o blog de Intel AutoRound: no disponible en la informacion proporcionada
- Repositorio de XeDeek: no disponible en la informacion proporcionada
