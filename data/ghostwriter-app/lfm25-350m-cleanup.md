# ghostwriter-app/lfm25-350m-cleanup

## Resumen

El modelo `ghostwriter-app/lfm25-350m-cleanup` es un ajuste fino especializado del modelo base `LiquidAI/LFM2.5-350M`, publicado por el usuario ghostwriter-app. Su proposito no es actuar como asistente general, sino como un limpiador de dictado: recibe una transcripcion de voz en bruto y devuelve exactamente las mismas palabras con las muletillas eliminadas, la puntuacion y las mayusculas restauradas y las autocorrecciones resueltas, sin responder, resumir ni parafrasear el contenido. Se distribuye como un unico fichero GGUF con la LoRA de limpieza ya fusionada en los pesos base, de modo que no requiere adaptadores en tiempo de ejecucion.

El modelo es relevante por su enfoque de despliegue en dispositivo (on-device) para una tarea muy concreta y de bajo coste computacional: con 354 millones de parametros y un fichero de aproximadamente 229 MB en cuantizacion Q4_K_M, puede ejecutarse en hardware modesto mediante llama.cpp. La arquitectura subyacente es `lfm2`, propia de LiquidAI, y el contexto declarado como suficiente para la tarea es de 4096 tokens.

La licencia aplicable es la LFM Open License v1.0 del modelo base, por lo que las condiciones de uso comercial heredan las de LiquidAI. El modelo solo declara soporte para ingles y esta pensado para integraciones de dictado privado, no para generacion factual ni tareas de asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (LFM2ForCausalLM) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (declarado suficiente para dictado) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | GGUF (fichero unico fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M` en la revision `9e6c6ccf47cd318696e137d381a7ded8fe4df09f`, con arquitectura `lfm2` y pesos compatibles con `Lfm2ForCausalLM`. Sobre esa base se entreno una LoRA de limpieza de rango 16 aplicada a las proyecciones `self_attn.q_proj` y `self_attn.v_proj`, con escala 2.0. El entrenamiento se realizo en dos etapas sobre pares internos de transcripcion y texto limpio: un preentrenamiento sintetico seguido de un ajuste fino curado.

La fusion se calculo en float32 mediante `W_hf += (rank_scale) * (A @ B).T` y despues se convirtio al dtype base; todos los tensores no pertenecientes a la LoRA se copiaron literalmente del modelo base. La conversion a GGUF se hizo con `convert_hf_to_gguf.py` a F16 y posteriormente con `llama-quantize` a Q4_K_M, sin recuantizar tras la fusion. La integridad se verifico comparando formas y tipos de tensor con el build oficial `LiquidAI/LFM2.5-350M-GGUF` Q4_K_M: 0 diferencias en 148 tensores salvo los pesos fusionados. El modelo incluye su propia `tokenizer.chat_template` y exige aplicar el token BOS inicial (`tokenizer.ggml.add_bos_token = 1`), cuya omision degrada notablemente la calidad.

## Capacidades

- Limpieza de dictado: elimina muletillas y arranques en falso, restaura puntuacion y mayusculas y resuelve autocorrecciones habladas.
- Fidelidad literal: mantiene las mismas palabras sin responder, resumir, parafrasear ni anadir contenido.
- Conversacional segun metadatos del repositorio, aunque su uso previsto es la limpieza, no el dialogo abierto.
- Ejecucion en dispositivo mediante llama.cpp con soporte para la arquitectura `lfm2`.
- Sin soporte declarado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles.

## Casos de uso

- Dictado en aplicaciones de notas: el modelo recibe la transcripcion bruta de un motor de reconocimiento de voz y devuelve el texto limpio con puntuacion y mayusculas, integrandose en el flujo de Echo Flow.
- Procesamiento local y privado: al ejecutarse en dispositivo con un fichero de 229 MB, permite limpiar dictados sin enviar audio ni transcripciones a servidores externos.
- Integracion en editores de texto y correo: puede conectarse a un atajo de teclado que limpie el dictado antes de insertarlo, aprovechando el contexto de 4096 tokens para parrafos largos.
- Preprocesado de transcripciones para pipelines posteriores: normaliza el texto antes de enviarlo a resumidores o clasificadores, reduciendo ruido de muletillas y errores de puntuacion.
- Herramientas de accesibilidad: asistencia a usuarios que dictan en lugar de teclear, con limpieza automatica del texto resultante en aplicaciones de escritorio.
- Despliegue en hardware de gama baja: al caber en cuantizacion Q4_K_M en equipos sin GPU dedicada, sirve para prototipos y aplicaciones de escritorio con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en Q4_K_M, incluyendo overhead del runtime; el fichero pesa 229.314.496 bytes.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2, ya que los pesos de short-conv son matrices 2D); no se documentan otros runtimes en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ghostwriter-app/lfm25-350m-cleanup | 354 M | 4096 | LFM Open License v1.0 | GGUF Q4_K_M | Especializado en limpieza de dictado |
| LiquidAI/LFM2.5-350M | 350 M (aprox.) | no disponible | LFM Open License v1.0 | safetensors y GGUF oficial | Modelo base sin ajuste de limpieza |
| Alternativas de limpieza de dictado | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo pequeno (350 M): puede alterar ocasionalmente una palabra literal, omitir una clausula o corromper un identificador en entradas poco habituales.
- No es un asistente general: no debe usarse para tareas que requieran generacion factual.
- Solo soporta ingles; el uso en otros idiomas no esta garantizado.
- Requiere aplicar el token BOS inicial; omitirlo degrada gravemente la calidad.
- Requiere un build de llama.cpp con soporte para la arquitectura `lfm2`.
- La licencia LFM Open License v1.0 impone condiciones que deben revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostwriter-app/lfm25-350m-cleanup
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Build GGUF oficial del base: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
