# loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y un `model.json` de tarjeta) para el checkpoint GGUF `slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en su variante `RVN-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), a partir de ROCm/hrx-system. El modelo base es un Qwen3.8 de 27.000 millones de parametros, ajustado y "abliterado" (sin censura) por el autor `slevinw`.

El paquete no contiene pesos en si: el repositorio ocupa 0,0 GB y solo incluye los programas Loom generados, el tokenizador, la configuracion y los metadatos de evaluacion. Su proposito es servir el GGUF Q4_K_M en hardware AMD, en concreto en la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante `loom-serve` o Lemonade. Es relevante porque documenta un runtime alternativo a llama.cpp para GPUs AMD con API compatible con OpenAI, aunque el propio autor advierte de que es un "draft runtime" y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

La licencia declarada es MIT. El pipeline, los idiomas soportados y la mayoria de las capacidades del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; detalles no disponibles) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (variante `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); el paquete Loom usa `weights.loom` y `program/*.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3` (generador `7742274`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.8 de 27B en formato GGUF, cuantizado a Q4_K_M y modificado por `slevinw` con tecnicas de "abliteration" y ajuste "uncensored", que eliminan o reducen los rechazos del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el ajuste.

El paquete Loom en si no es un modelo nuevo: `loom-port` traduce el grafo del GGUF a programas `.loom` y `weights.loom` que ejecuta `loom-serve` sobre ROCm/hrx-system. La tarjeta menciona una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida con llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo. La decodificacion especulativa figura como "not applicable".

## Capacidades

- Generacion de texto y chat multi-turno a traves de la API `/v1/chat/completions` compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tarjeta; existe una puerta `agent` para bucles multi-turno de llamadas a herramientas, pero sin medicion registrada.
- Razonamiento / thinking: estado "not determined"; hay una puerta `agent_think_off` para el modo sin razonamiento, sin medicion registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la tiene (la puerta `vision` no se ha vuelto a medir).
- Entrada/salida de audio: no aplicable.
- Ajuste de muestreo (`temperature`, `top_k`, `seed`): estado "not determined", con puerta `sampling` sin medicion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en AMD Strix Halo: desplegar el modelo en un Ryzen AI Max+ 395 con `loom-serve` o Lemonade para tener un chat privado de 27B en Q4_K_M sin GPU discreta. Es adecuado porque el paquete esta generado especificamente para gfx1151 y ROCm.
- Prototipado de API compatible con OpenAI: usar el endpoint `/v1/chat/completions` para integrar el modelo en aplicaciones existentes que ya hablan con OpenAI, cambiando solo la URL base y el nombre del modelo.
- Evaluacion de runtime alternativo: comparar `loom-serve` frente a llama.cpp en el mismo GGUF usando las puertas `golden`, `compare` y `kl`, que estan disenadas para medir divergencias token a token.
- Generacion de texto en entornos con requisitos de contenido permisivo: el ajuste "uncensored" y "abliterated" reduce los rechazos, lo que puede interesar en investigacion sobre seguridad de modelos o en dominios creativos con contenido sensible.
- Procesamiento de documentos largos de hasta 40.960 tokens: resumen o extraccion sobre documentos extensos en una sola peticion, siempre que la concurrencia de 1 peticion sea suficiente.
- Pruebas de integracion en CI: levantar `loom-serve` con `--pool_backing=fixed` y `completion_spin_ns=4294967295` para validar respuestas deterministas con `temperature=0` en pipelines de evaluacion.
- Investigacion sobre "abliteration": estudiar como los ajustes sin censura afectan a la calidad y a las tasas de rechazo frente al Qwen3.8 original, usando el mismo GGUF como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que el rendimiento frente a llama.cpp en Strix Halo "not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un modelo de 27B en Q4_K_M suele requerir del orden de 16-18 GB de memoria, pero no hay dato confirmado en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU discreta recomendada: no disponible; el paquete esta orientado a AMD/ROCm.
- Compatibilidad con GPU de consumo: no confirmada; el runtime `loom-serve` se ejecuta sobre `amdgpu://` con ROCm.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, con build desde el commit de `loom-port` `40c6eb6cf9`) y Lemonade (`lemonade pull loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`). llama.cpp no sirve este paquete, aunque se usa como referencia de correccion.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Nota de runtime: la tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` | 27B | 40.960 tokens (preset Loom) | Loom (`.loom`, `weights.loom`) sobre ROCm | MIT | Publicado, draft runtime |
| `slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` | 27B | no disponible | GGUF (Q4_K_M) | MIT | Publicado |
| Qwen3.8-27B original | 27B | no disponible | safetensors / GGUF | no disponible | no disponible |
| llama.cpp como runtime de referencia | n/a | n/a | GGUF | MIT | Publicado |

No hay datos de rendimiento comparativo publicados para el paquete Loom. La unica comparacion documentada es metodologica: las puertas de correccion comparan la salida de Loom con llama.cpp sobre el mismo GGUF.

## Limitaciones y advertencias

- El paquete es un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- No se ha vuelto a medir ninguna puerta de correccion en Strix Halo: no hay evidencia registrada de que la salida coincida con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- El modelo base es un ajuste "uncensored" y "abliterated": puede producir contenido sensible o inapropiado y tiene mayor riesgo de alucinacion y de deriva fuera de dominio.
- La entrada de imagen del modelo base no esta soportada por Loom.
- Tool calling, razonamiento y muestreo figuran como "not determined": no se debe asumir su funcionamiento en produccion.
- Los idiomas soportados no estan documentados.
- La licencia MIT se declara en la tarjeta, pero conviene verificar la licencia del checkpoint base antes de uso comercial.
- El repositorio ocupa 0,0 GB: no contiene los pesos, solo los programas y metadatos; `loom-fetch` descarga el checkpoint desde su repositorio de origen con verificacion sha256.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base: https://huggingface.co/slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
