# FoxlightAI/qwen3-8-27b-mtp

## Resumen

FoxlightAI/qwen3-8-27b-mtp es un sidecar de decodificacion especulativa por prediccion multi-token (MTP) extraido del modelo Qwen/Qwen3.8-27B y publicado por FoxlightAI. No es un modelo autonomo: contiene unicamente las cabezas MTP que el runtime Skulk carga junto al modelo objetivo para acelerar la generacion mediante decodificacion especulativa. El repositorio ocupa 0,8 GB y se distribuye en precision completa bf16 sin cuantizar, ya que la precision del borrador determina la tasa de aceptacion.

El artefacto se extrajo con skulk-weights-publisher 0.1.0 a partir de la revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0 de Qwen/Qwen3.8-27B y se publica bajo licencia Apache 2.0, heredada sin cambios del modelo fuente. Su relevancia practica es que existe un unico sidecar por modelo base y sirve para todas las cuantizaciones del objetivo (GGUF, AWQ, GPTQ, etc.), lo que simplifica el despliegue de decodificacion especulativa en cualquier variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion multi-token (MTP) para decodificacion especulativa sobre Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (el repo ocupa 0,8 GB en bf16; el desglose de parametros de las cabezas no se publica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo Qwen/Qwen3.8-27B) |
| Tipos de cuantizacion | Solo bf16 sin cuantizar; sirve para todas las cuantizaciones del modelo objetivo |
| Idiomas soportados | No disponibles (heredados del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un sidecar MTP, es decir, un conjunto de cabezas de prediccion multi-token que actuan como modelo borrador (drafter) en un esquema de decodificacion especulativa. El runtime Skulk carga `mtp.safetensors` junto con Qwen/Qwen3.8-27B y propone tokens que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos secuenciales de decodificacion. Las cabezas se extraen del propio modelo base, por lo que comparten su representacion interna y su vocabulario.

No se dispone de informacion sobre el entrenamiento del modelo base Qwen/Qwen3.8-27B en la informacion proporcionada (composicion del dataset, numero de tokens, RLHF/DPO), ni sobre si las cabezas MTP recibieron un entrenamiento especifico adicional. El sidecar se genero mediante la herramienta skulk-weights-publisher 0.1.0 a partir de una revision concreta del modelo fuente.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa sobre Qwen/Qwen3.8-27B.
- Aceleracion de la inferencia del modelo objetivo sin modificar sus pesos ni su calidad de salida.
- Compatible con todas las cuantizaciones del modelo objetivo, al mantener las cabezas en bf16.
- Integracion automatica con el runtime Skulk y su descargador de shards.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, agentes, vision ni capacidades multilingues propias.

## Casos de uso

- Servicio de inferencia de alto rendimiento con Qwen/Qwen3.8-27B: Skulk carga el sidecar junto al modelo objetivo para reducir la latencia por token en decodificacion autoregresiva.
- Despliegue de variantes cuantizadas (GGUF, AWQ, GPTQ): un mismo sidecar en bf16 sirve para todas las cuantizaciones, evitando mantener un borrador distinto por formato.
- Generacion de codigo interactiva en IDE: la decodificacion especulativa reduce el tiempo hasta el primer token util en completaciones largas.
- Chat multi-turno de baja latencia: acelera respuestas largas en atencion al cliente o asistentes conversacionales donde el modelo objetivo ya es capaz.
- Pipelines de generacion por lotes en produccion: mejora el throughput al verificar varios tokens borrador por paso del modelo objetivo.
- Evaluacion comparativa de runtimes: permite medir la tasa de aceptacion de los borradores MTP frente a otros esquemas de speculative decoding sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se publican tasas de aceptacion ni metricas de aceleracion del sidecar.

## Requisitos de hardware

- El sidecar ocupa 0,8 GB en bf16 y debe residir junto al modelo objetivo; la VRAM total depende de Qwen/Qwen3.8-27B y de su cuantizacion (no disponible en la informacion proporcionada).
- Al ser cabezas MTP ligeras, la sobrecarga de memoria del sidecar es de aproximadamente 0,8 GB sobre el presupuesto del modelo objetivo.
- GPU recomendadas: no disponibles para el sidecar en concreto; dependen del modelo objetivo.
- Opciones de despliegue: runtime Skulk (carga `mtp.safetensors` y lo obtiene desde el catalogo de Skulk Weights Publisher). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/qwen3-8-27b-mtp | Sidecar MTP (bf16) | No disponible | Depende del objetivo | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B | Modelo base completo | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros borradores de decodificacion especulativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre este sidecar y alternativas como borradores independientes (draft models) o medusas de decodificacion especulativa.

## Limitaciones y advertencias

- No es un modelo autonomo: cargarlo sin el runtime Skulk y sin Qwen/Qwen3.8-27B no produce generacion de texto.
- Vinculado a una revision concreta del modelo fuente (37561816e66b5b9153b1b64c10968c18c1e6f4a0); cambios en el modelo objetivo pueden invalidar la compatibilidad de las cabezas.
- No se publican tasas de aceptacion ni garantias de aceleracion; el beneficio real depende de la carga de trabajo y de la precision del modelo objetivo.
- Sin datos de sesgos, alucinacion, idiomas o limitaciones de contexto propios; todas esas propiedades dependen del modelo base.
- Licencia Apache 2.0 heredada del modelo fuente; se recomienda revisar la model card de Qwen/Qwen3.8-27B para los terminos completos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/qwen3-8-27b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Skulk: https://github.com/Foxlight-Foundation/Skulk
