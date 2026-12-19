# loom-draft/benthecarman-Inkling-2-Mini-uncensored-loom

## Resumen

`loom-draft/benthecarman-Inkling-2-Mini-uncensored-loom` es un paquete de despliegue para AMD Loom (`.loom` programs más una tarjeta `model.json`) generado a partir del checkpoint GGUF `benthecarman/Inkling-2-Mini-uncensored-GGUF`, concretamente la cuantización `Inkling-2-Mini-uncensored-Q4_K_M.gguf`. No se trata de un modelo nuevo ni de un fine-tune propio: el autor, `loom-draft`, empaqueta el checkpoint sin modificar mediante la herramienta `loom-port` (generador automático, sin LLM en el bucle) para que pueda servirse con el runtime Loom sobre GPUs AMD.

Su relevancia es de infraestructura más que de modelado: permite ejecutar un modelo de la familia Inkling-2-Mini en hardware AMD Strix Halo (gfx1151) con una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida. El paquete es un borrador de runtime: requiere una revisión concreta de `hrx-loom` que no está en la versión publicada 0.3.0, por lo que ni Lemonade ni `hrx-loom 0.3.0` pueden servirlo todavía sin compilar `loom-serve` desde el commit indicado.

El modelo base es de tipo Mini y la cuantización publicada es Q4_K_M; el repositorio de este paquete ocupa 0,0 GB (solo contiene los programas generados, la configuración y el tokenizador, no los pesos), y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de la familia Inkling-2-Mini; el paquete no documenta la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única cuantización empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` y `weights.loom` del runtime Loom |
| Tamano del repositorio | 0,0 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Entrada de imagen | no soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | no determinado |
| Decodificación especulativa | no aplicable |
| Reasoning / thinking | no aplicable |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura del modelo base: no se indica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros, capas, cabezas de atención o dimensión de embeddings. Tampoco se detalla el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron fases de RLHF, DPO o similar. El nombre del checkpoint (`Inkling-2-Mini-uncensored`) sugiere una variante "uncensored" de un modelo Mini de la serie Inkling-2, pero no hay datos verificables en la información proporcionada sobre qué ajuste se realizó para retirar los filtros de contenido.

La contribución técnica de este repositorio es el pipeline de portado: `loom-port` (commit `85a695125d`) genera programas Loom (`.loom`) y un `weights.loom` a partir del GGUF original, compilados contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por SHA-256, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de gates, y `REPORT.md` con la metodología de medición. El esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`.

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Hasta 4.096 tokens de salida por respuesta (límite del preset `max_tokens`).
- Soporte de cuantización Q4_K_M, que reduce el espacio de pesos respecto a fp16.
- Entrada de imagen: el modelo upstream la soporta, pero Loom no la implementa en este paquete.
- Tool calling / function calling: estado "no determinado" en la tarjeta; no hay evidencia de que funcione.
- Razonamiento / thinking: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con AMD Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, lo que permite mantener conversaciones largas con historial extenso sin salir del hardware local.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens admite resumir, extraer información o responder preguntas sobre informes de decenas de miles de tokens en una sola petición, con hasta 4.096 tokens de respuesta.
- Prototipado de aplicaciones con cliente compatible con OpenAI: al hablar el mismo protocolo que la API de OpenAI, se puede apuntar un SDK existente a `http://127.0.0.1:8080` cambiando solo la URL base, sin reescribir el cliente.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye gates de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `consistency`) pensados para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, útil para validar el runtime antes de adoptarlo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en GPU local con pesos Q4_K_M, los datos no salen de la máquina, lo que encaja en escenarios con datos sensibles que no pueden enviarse a APIs en la nube.
- Investigación sobre modelos "uncensored": el checkpoint base está orientado a respuestas sin filtros de contenido, por lo que puede usarse en estudios sobre comportamiento de modelos sin rechazo, siempre que se cumplan las obligaciones legales y éticas aplicables.
- Banco de pruebas de cuantización Q4_K_M: permite medir calidad y latencia de una cuantización de 4 bits en hardware AMD con el runtime Loom, comparando con la referencia de llama.cpp en las mismas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- VRAM estimada: no disponible en la información proporcionada; depende del tamaño del modelo base, que no se documenta.
- Cuantización empaquetada: Q4_K_M, la más ligera de las habituales en GGUF, pensada para caber en memoria unificada de APU.
- GPU recomendadas: Strix Halo (gfx1151) es la plataforma de referencia; no se mencionan otras GPUs AMD ni NVIDIA.
- Despliegue con Lemonade: `lemonade pull loom-draft/benthecarman-Inkling-2-Mini-uncensored-loom`, aunque la tarjeta advierte de que la versión publicada de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas.
- Despliegue directo con `loom-serve`: requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el checkpoint GGUF original sí es compatible con llama.cpp por formato.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes de repetir.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elástico.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de modelos comparables de la misma categoría. El único punto de comparación mencionado es el propio checkpoint GGUF `benthecarman/Inkling-2-Mini-uncensored-GGUF` ejecutado con llama.cpp, que se usa como referencia de corrección en los gates, pero sin cifras publicadas.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión de `hrx-system` que no está en `hrx-loom 0.3.0`; sin compilar `loom-serve` desde el commit indicado, el paquete no se puede servir.
- Sin evidencia de corrección: todos los gates figuran como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con la referencia de llama.cpp.
- Tool calling no determinado: no se debe asumir soporte de function calling en producción.
- Sin soporte de visión en Loom: el modelo upstream acepta imágenes, pero este paquete no.
- Concurrencia limitada a 1 petición simultánea, lo que descarta escenarios de alto tráfico.
- Límite de 4.096 tokens de salida por respuesta, que puede truncar respuestas largas.
- Modelo "uncensored": el ajuste del checkpoint base está orientado a eliminar filtros de contenido, con el riesgo de generar respuestas inapropiadas o dañinas; requiere moderación externa en producción.
- Riesgo de alucinación: no hay datos de benchmarks que permitan estimarlo; es esperable en modelos de tamaño Mini.
- Idiomas soportados no documentados: no hay garantía de calidad en castellano ni en otros idiomas.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del checkpoint base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Tamaño del repositorio 0,0 GB: el paquete no incluye los pesos; es necesario descargar el checkpoint GGUF original por separado mediante `loom-fetch`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/benthecarman-Inkling-2-Mini-uncensored-loom
- Checkpoint base: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
