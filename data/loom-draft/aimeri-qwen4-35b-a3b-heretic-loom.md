# loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom

## Resumen

`loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom` es un paquete de despliegue para la plataforma Loom (runtime de inferencia sobre ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen4-35B-A3B-heretic-Q4_K_M.gguf` publicado por el usuario `aimeri`. No es un modelo entrenado desde cero: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada de forma automática con la herramienta `loom-port` (sin intervención de un LLM en el proceso).

El modelo subyacente, segun su nomenclatura, corresponde a la familia Qwen4 con arquitectura MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (sufijo `A3B`), en una variante denominada "heretic" (habitualmente asociada a ajustes que reducen el rechazo del modelo). El paquete esta orientado especificamente a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) y expone una API compatible con OpenAI.

Su relevancia es acotada pero tecnica: demuestra el flujo de portado de un GGUF cuantizado en Q4_K_M a un runtime alternativo a llama.cpp sobre GPUs AMD integradas, con verificacion por gates de correctitud (aunque en esta publicacion los gates aun no se han re-medido). Es una publicacion en estado de borrador ("draft runtime") con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun nomenclatura del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B, segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom incluye `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (formato del runtime Loom) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), con 35B parametros totales y unos 3B activos por token, lo que en teoria permite un coste de inferencia cercano a un modelo denso de 3B manteniendo la capacidad de uno de 35B. La variante "heretic" del autor `aimeri` sugiere un ajuste fino orientado a reducir el comportamiento de rechazo (alignment relajado), aunque no se dispone de detalles sobre el dataset, el numero de tokens de entrenamiento, ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

El paquete Loom en si no modifica los pesos: la model card indica explicitamente "unmodified GGUF checkpoint". Lo que anade es la traduccion del grafo de computo a programas `.loom` mediante `loom-port` (commit `2f95d7bbcc`), compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports del runtime. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y `model.json` con hashes sha256 de los ficheros fuente. No se mencionan innovaciones como decodificacion especulativa (marcada como "not applicable") ni atencion lineal.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card del paquete.
- Modo de razonamiento / thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta disenado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, ofreciendo una alternativa a llama.cpp en ese hardware concreto mediante una API OpenAI-compatible.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom` permite desplegar el modelo desde el gestor de modelos de Lemonade, util para entornos de desarrollo que ya usan esa herramienta.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens de ventana permiten mantener conversaciones multi-turno extensas o procesar documentos de decenas de miles de tokens en una sola peticion.
- Evaluacion de runtimes alternativos: util para investigadores que comparan el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF, usando los gates de correctitud (`kl`, `compare`, `golden`, `agent`, `sampling`, etc.) como marco de validacion.
- Pruebas de tool calling y agentes multi-turno: aunque el estado es "not determined", el paquete incluye gates especificos (`agent`, `agent_think_off`) para validar bucles de llamadas a herramientas cuando se ejecuten las mediciones.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, siempre que se respete la licencia del modelo base (no verificada en esta ficha).
- Experimentacion con modelos MoE de bajo coste activo: con ~3B parametros activos, es adecuado para escenarios donde el throughput importa mas que la capacidad bruta, como generacion de borradores o clasificacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "not yet re-measured", y todos los gates de correctitud aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso ronda los 19-20 GB, mas overhead de contexto y KV cache para 40.960 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU consumer: el paquete esta orientado a Strix Halo con memoria unificada; no se documenta soporte para RTX 4090, A100, H100 ni otras GPUs.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, aunque la model card advierte que la version publicada no sirve estos programas y hay que compilar desde el commit `2f95d7bbcc`) y Lemonade (`lemonade pull`).
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions GPU) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni comparativas con alternativas como otros modelos MoE de ~35B (por ejemplo, variantes de Qwen3-MoE o Mixtral) en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas se generaron con `loom-port` commit `2f95d7bbcc` y no son servibles por hrx-loom 0.3.0 ni por Lemonade en su version publicada; es necesario compilar `loom-serve` desde ese commit.
- Todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured": no hay evidencia de correccion numerica frente a llama.cpp.
- Tool calling, razonamiento y muestreo tienen estado "not determined": no se garantiza su funcionamiento.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- La variante "heretic" implica un ajuste de alineamiento relajado; puede aumentar la probabilidad de respuestas no filtradas o inapropiadas en produccion.
- Licencia MIT del paquete, pero la licencia del modelo base `aimeri/Qwen4-35B-A3B-heretic-GGUF` no se ha verificado en esta ficha; conviene comprobarla antes de uso comercial.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Riesgo de alucinacion no evaluado (sin benchmarks ni gates de calidad ejecutados).
- Publicacion con 0 descargas y 0 likes; no hay evidencia de uso en comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/aimeri-Qwen4-35B-A3B-heretic-loom
- Modelo base GGUF: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
