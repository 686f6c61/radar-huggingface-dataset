# Aigeus/apertus-1.5-70b-loom

## Resumen

Aigeus/apertus-1.5-70b-loom es un paquete de despliegue (programa Loom) para el modelo de texto Apertus 1.5 70B, publicado en Hugging Face como espejo del paquete upstream `EgolOS/apertus-1-5-70b` (PR de Textiles). No contiene los pesos: el repositorio aporta la configuración de ejecución (`model.json` y ajustes de preset) y los pesos se descargan del repositorio fuente `katya228/Apertus-v1.5-70B-text-GGUF`, en cuantización Q4_K_M (43.721.600.512 bytes, 40,7 GiB).

El modelo base es un transformer de 70.000 millones de parámetros entrenado para hasta 262.144 tokens de contexto, con soporte nativo de tool calling en formato Apertus y sin modo de deliberación (Deliberation desactivado). El paquete está orientado a máquinas de memoria unificada de 128 GB (Strix Halo, gfx1151) o GPU con al menos 53 GiB libres, y se ejecuta con Loom (`loom-serve`) o `halogen-flash-server` 0.25.0.

Su relevancia radica en que demuestra un preset ajustado para hardware AMD/ROCm de gama consumer con memoria unificada: 4 sesiones concurrentes, 8.192 tokens de contexto por sesión, caché de prefijos y arranque en frío de 2,7 s, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), según modelo base; detalles internos no disponibles |
| Parametros totales | 70B (según nombre del modelo; 43.721.600.512 bytes en Q4_K_M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens en entrenamiento; preset Loom limita a 8.192 por sesión (pool KV de 12.288 posiciones) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este paquete) |

## Arquitectura y entrenamiento

El modelo base es Apertus 1.5 70B Text, un transformer de texto de 70B parámetros portado a Loom a partir de la cuantización pública Q4_K_M. La model card no documenta los detalles de arquitectura interna (número de capas, atención, tipo de cabezales), ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO.

Sí consta que el entrenamiento cubre ventanas de hasta 262.144 tokens, aunque el preset de Loom mantiene 8.192 por sesión porque un pool KV de 262k en un modelo de 70B requeriría unos 80 GiB adicionales de memoria. El paquete emplea un runtime propio (Loom/halogen-flash-server) con compilación nativa para gfx1151, caché de prefijos, pool KV compartido de 12.288 posiciones y un límite de hasta 4 filas simultáneas. Destaca el soporte nativo de tool calling con el formato propietario de Apertus (`<|tools_prefix|>…<|tools_suffix|>` y envoltorio `<|tool_output_start|>…<|tool_output_end|>`), que renderiza declaraciones TypeScript del bloque developer siguiendo las reglas de la plantilla de chat oficial (campos anulables, enums, listas, objetos anidados, uniones `oneOf` y valores por defecto escalares). No se documenta decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional de alta calidad (chat multi-turno).
- Tool calling / function calling nativo en formato Apertus: declaraciones TypeScript, llamadas `{"name": arguments}` y resultados de herramienta mediante etiquetas propias.
- Soporte de tipos JSON Schema parcial: `nullable`, `enum`, arrays de strings y objetos, objetos anidados, `oneOf` y valores por defecto escalares; se ignoran `allOf`, `anyOf`, `$ref` y `additionalProperties`.
- `tool_choice` en modo `auto` (u omitido) y `none`; el forzado de herramienta devuelve HTTP 400.
- Razonamiento por pasos encadenado a través de llamadas a herramientas (no hay modo de razonamiento interno).
- Capacidades multilingües: no disponibles (no documentadas).
- Vision y audio: no soportados (checkpoint de solo texto).
- Modo de deliberación (etiquetas think): desactivado en este preset; el servidor informa `thinking: never`.

## Casos de uso

- Asistentes conversacionales en local con hardware AMD Strix Halo: el paquete está calibrado para un Ryzen AI Max+ 395 con 128 GB y permite 4 sesiones simultáneas con 8.192 tokens cada una, suficiente para chats de soporte multi-turno sin salir de la máquina.
- Orquestación de agentes con herramientas: el formato nativo de Apertus (`call_format: apertus`) permite que el modelo declare y llame funciones en una conversación de varias etapas; por ejemplo, un agente que consulta una API de clima y luego resume el resultado, como el caso probado de 27,01 s para la llamada y 9,17 s para el seguimiento.
- Enrutado de tareas con salida estructurada: el renderizado de declaraciones TypeScript con `enum`, `oneOf` y anulables hace que el modelo sea útil para clasificadores y extracción de datos con esquemas validados, integrándolo detrás de una API HTTP de `halogen-flash-server`.
- Procesamiento de documentos largos en batch: aunque el preset limita a 8.192 tokens, la caché de prefijos compartida acelera consultas repetidas sobre el mismo prompt base (prompt codificado una vez y reutilizado en varias sesiones).
- Generación de código y asistencias de programación en entornos con requisitos de privacidad: un 70B con Q4_K_M se ejecuta localmente en una máquina de 128 GB, lo que evita enviar código propietario a servicios externos.
- Prototipado de pipelines de IA sobre ROCm: este repositorio sirve como referencia reproducible de despliegue en gfx1151 con Podman (options de `seccomp`, `--device /dev/kfd` y `--group-add keep-groups`), útil para validar el stack Loom antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí constan mediciones de rendimiento del servidor `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` en un GMKtec EVO-X2 (Ryzen AI Max+ 395, 128 GB) con el preset por defecto (4 filas, contexto 8.192):

| Prueba | Resultado |
|---|---|
| Arranque en frío nativo | 2,7 s |
| 4 peticiones concurrentes greedy | 2,53 s de tiempo total |
| 8 peticiones concurrentes greedy | 5,24 s (dos lotes de 4) |
| Prompt greedy de 8.140 tokens + respuesta de 2 tokens | 44,94 s |
| Llamada a herramienta "weather" (102 tokens) | 27,01 s |
| Seguimiento de 142 tokens tras la herramienta | 9,17 s |

## Requisitos de hardware

- Memoria GPU: unos 53 GiB (40,7 GiB de pesos Q4_K_M + 3,8 GiB de pool KV para 12.288 posiciones + ~4,0 GiB de workspace).
- Máquinas recomendadas: equipos de memoria unificada de 128 GB como GMKtec EVO-X2 con Ryzen AI Max+ 395 (Strix Halo, gfx1151); GPT con al menos 53 GiB libres no disponible en la información (no se indican modelos de GPU compatibles).
- GPU de gama consumer (RTX 4090, 24 GB): no cabe en una sola unidad con Q4_K_M; el autor recomienda el programa menor `EgolOS/apertus-1-5-8b` para máquinas de 11–16 GiB.
- Opciones de despliegue: `loom-serve` (Loom 0.3.0), `HALOGEN_CHECKPOINT=<ruta> halogen-flash-server 0.25.0` (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`), modo `native`, con Podman/Fedora y opciones `--security-opt label=disable`, `--security-opt seccomp=unconfined`, `--device /dev/kfd`, `--device /dev/dri`, `--group-add keep-groups`. vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Throughput y latencia: ver tabla de benchmarks; el motor limita a 4 filas compiladas (`HALOGEN_KV_SLOTS` no debe superar 4).
- Ajuste crítico: hay que enviar `max_tokens` explícito en cada petición (el valor por defecto de 8.192 no cabe en el contexto de 8.192) o arrancar con `HALOGEN_MAX_TOKENS_DEFAULT=4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Augeus/apertus-1.5-70b-loom (este) | 70B (Q4_K_M) | 8.192 en preset (262k entrenado) | Arranque 2,7 s; 4 concurrentes en 2,53 s (Strix Halo) | Apache-2.0 | Hugging Face + Loom/halogen |
| katya228/Apertus-v1.5-70B-text-GGUF (fuente de pesos) | 70B | igual que base (262k) | no disponible | Apache-2.0 | Hugging Face |
| EgolOS/apertus-1-5-8b | ~8B | no disponible | no disponible | no disponible | Loom, para 11–16 GiB |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: requiere descargar el GGUF desde `katya228/Apertus-v1.5-70B-text-GGUF` y verificarlo con SHA-256 (`8507a6c4ef21a41848db84cdc8cd687b10a90fb9e7edbe94d08e05b228265de2`); el archivo debe colocarse en la raíz del paquete, no en `parameter/`.
- El preset recorta el contexto a 8.192 tokens por sesión frente a los 262.144 de entrenamiento; el pool KV de 12.288 posiciones es compartido por las 4 sesiones y la caché de prefijos, por lo que las cuatro sesiones no pueden sostener a la vez historiales completos de 8.192 tokens.
- Peticiones más allá del límite esperan en cola, y un `max_tokens` por defecto produce HTTP 400; es obligatorio enviar `max_tokens` o ajustar `HALOGEN_MAX_TOKENS_DEFAULT`.
- El motor devuelve HTTP 400 ante `tool_choice` con herramienta forzada o nombrada.
- Sin deliberación/thinking, sin visión, sin audio, sin soporte de `logprobs`/`top_logprobs`, sin drafting y sin mensajes `developer`.
- El límite de 4 filas es una restricción de compilación del kernel (`HALOGEN_KV_SLOTS` > 4 no está soportado).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo está orientado a chat y uso de herramientas, y no se ha publicado evaluación de calidad en benchmarks.
- En entornos Fedora con Podman son necesarias opciones de seguridad relajadas (`label=disable`, `seccomp=unconfined`) y acceso a `/dev/kfd` y `/dev/dri`; revisar el impacto en el aislamiento antes de desplegar en producción.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no documenta idiomas, datos de entrenamiento ni métricas de calidad que permitan garantizar su comportamiento en dominios regulados.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Aigeus/apertus-1.5-70b-loom
- Pesos GGUF fuente: https://huggingface.co/katya228/Apertus-v1.5-70B-text-GGUF
- Revisión concreta de los pesos: https://huggingface.co/katya228/Apertus-v1.5-70B-text-GGUF/resolve/602f2f01c1e3ed4f8e3da4c56fb52c7b593f43ab/apertus-70b-Q4_K_M.gguf
- PR upstream del paquete Textiles: https://github.com/peonist-ai/textiles/pull/42
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:0.25.0
