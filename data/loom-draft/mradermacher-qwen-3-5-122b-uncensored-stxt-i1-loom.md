# loom-draft/mradermacher-qwen-3.5-122B-uncensored-stxt-i1-loom

## Resumen

Este repositorio no contiene un modelo de pesos en el sentido habitual, sino un paquete de despliegue para el runtime AMD Loom (proyecto hrx-system de ROCm) generado a partir del checkpoint GGUF `qwen-3.5-122B-uncensored-stxt.i1-IQ2_S.gguf` de mradermacher. El paquete lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port` (commit `2f95d7bbcc`), que genera programas `.loom` y un `model.json` sin intervención de un LLM en el bucle. El modelo subyacente es una variante "uncensored" de Qwen 3.5 de 122B de parámetros, cuantizada en IQ2_S, orientada a ejecutarse en hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395).

La relevancia es limitada y muy específica: se trata de un borrador de runtime ("draft runtime") que no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade, y cuyas mediciones de rendimiento y puertas de corrección aún no se han vuelto a medir. El repositorio ocupa 0,0 GB, no tiene descargas ni likes y fue creado el 19 de diciembre de 2026. La licencia declarada es MIT.

Para desarrolladores e investigadores, este paquete solo es útil si trabajan con el ecosistema Loom sobre Strix Halo y están dispuestos a compilar `loom-serve` desde el commit exacto de loom-port. Para cualquier otro caso, conviene acudir directamente al GGUF original de mradermacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen 3.5 de 122B; arquitectura interna no detallada en la informacion) |
| Parametros totales | 122B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | IQ2_S (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` generados a partir de GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` e `info.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre del checkpoint (`qwen-3.5-122B-uncensored-stxt-i1`) indica que deriva de Qwen 3.5 con 122.000 millones de parametros, afinado para eliminar restricciones de contenido ("uncensored") y cuantizado en IQ2_S por mradermacher. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO.

Lo que si describe el paquete es la capa de ejecucion: `loom-port` genera kernels y programas Loom a partir del GGUF sin modificar el checkpoint. El paquete incluye un `REPORT.md` con la metodologia de medicion, un `model.json.lock` con los ficheros fuente fijados por sha256 y un `info.json` con versiones y evidencias de las puertas de correccion. La generacion se hizo contra ROCm/hrx-system en el commit `4804a0259e` con backports de runtime propios de loom-port.

## Capacidades

- API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tabla de features.
- Razonamiento / thinking: estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible.

## Casos de uso

- Experimentacion con el runtime Loom en Strix Halo: el paquete sirve para probar la pila `loom-fetch` + `loom-serve` sobre una APU Ryzen AI Max+ 395 con un modelo de 122B cuantizado en IQ2_S, validando que los programas generados cargan y responden por la API OpenAI.
- Desarrollo de kernels y backends para ROCm: al incluir `program/*.loom`, `weights.loom` y un `REPORT.md` con la metodologia, es material de referencia para quien itera sobre hrx-system o sobre el generador loom-port.
- Pruebas de regresion de runtime: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) definen un conjunto de pruebas reproducible contra la referencia de llama.cpp sobre el mismo GGUF.
- Evaluacion de cuantizacion IQ2_S en un modelo de 122B: permite medir la degradacion de calidad frente a cuantizaciones mayores en un entorno de inferencia local con memoria unificada.
- Servicio local de chat para un unico usuario: con 40.960 tokens de contexto y 4.096 de salida, puede atender conversaciones largas en local si se compila `loom-serve` desde el commit indicado.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/...` esta documentado, aunque el propio autor advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 todavia no pueden servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es de 122B en IQ2_S y esta orientado a Strix Halo, que emplea memoria unificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la documentacion del paquete.
- GPU consumer: no hay datos para RTX 4090 ni otras; el paquete esta construido para el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde el commit `2f95d7bbcc` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/mradermacher-qwen-3.5-122B-uncensored-stxt-i1-loom | 122B | 40.960 tokens | Paquete Loom (.loom) | MIT | Borrador, sin mediciones |
| mradermacher/qwen-3.5-122B-uncensored-stxt-i1-GGUF | 122B | no disponible | GGUF (IQ2_S y otras) | MIT | Checkpoint fuente |
| Qwen 3.5 122B (modelo original) | 122B | no disponible | safetensors | no disponible | Modelo base upstream |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Ninguna puerta de correccion tiene evidencia registrada en Strix Halo; no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- El rendimiento frente a llama.cpp no se ha vuelto a medir.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no conviene asumir su funcionamiento en produccion.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.
- Concurrencia limitada a una peticion simultanea.
- El modelo base es una variante "uncensored": puede producir contenido que otros modelos rechazan, con los riesgos asociados en despliegues publicos.
- La cuantizacion IQ2_S es muy agresiva para un modelo de 122B y puede degradar la calidad respecto a cuantizaciones mayores.
- El repositorio tiene 0,0 GB y 0 descargas, lo que sugiere que los artefactos pueden no estar completos o no haberse publicado.
- La licencia MIT aplica al paquete; las condiciones del modelo base upstream no se detallan en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-qwen-3.5-122B-uncensored-stxt-i1-loom
- Checkpoint GGUF fuente: https://huggingface.co/mradermacher/qwen-3.5-122B-uncensored-stxt-i1-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
