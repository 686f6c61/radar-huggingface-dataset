# kevinjdnz/Qwen4-35B-A3B-Uncensored-IQ8R-DFlash2

## Resumen

Qwen4-35B-A3B-Uncensored-IQ8R-DFlash2 es un contenedor de inferencia empaquetado para el motor radiance, no un checkpoint al uso de transformers. Parte del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y 3B activos, segun su denominacion), al que se le ha aplicado una ablacion de rechazo (abliteration) procedente de OpenUncensored/Qwen4-35B-A3B-Uncensored, se ha cuantizado a int8 rotado (receta iq8r) y se le ha fusionado un drafter de decodificacion especulativa DFlash2 de RadixArk.

El resultado es un artefacto de 58.201.735.168 bytes en formato RAD2 (arquitectura interna `qwen4exp`, 22.149 pesos) pensado para servirse con radiance 2.6.0 y tensor parallelism de 2. No incluye `model.safetensors`: solo funciona con el motor que lo genero, lo que limita su portabilidad frente a pesos estandar GGUF o safetensors.

Su relevancia es doble: por un lado demuestra un flujo de trabajo de cuantizacion selectiva con reutilizacion de pesos (solo 6.708 de 21.608 pesos se convirtieron desde cero, el resto se reutilizo del contenedor alineado), y por otro documenta de forma transparente la sustitucion de la cabeza MTP por un drafter especulativo, con una ventana de contexto declarada de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp en el contenedor RAD2); modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 262.144 tokens (el checkpoint base entrena a 1M; el plano de scores QSA impone el limite) |
| Tipos de cuantizacion | int8 rotado (fwht128) con escalas int8; los pesos de 4 bits se dejan intactos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el drafter upstream no declara licencia) |
| Formato de pesos | RAD2 (contenedor radiance), 22.149 pesos; sin safetensors ni GGUF |
| Tamano del artefacto | 58.201.735.168 bytes |
| Drafter | DFlash2, 395.158.784 parametros, 81 tensores, cuantizado a int8 rotado |
| Motor requerido | radiance 2.6.0, Plugin ABI 48, tp: 2 |
| sha256 | ea77de349137fcc47c9e77f3627440e1b22c35b3ef361751df0896a281090287 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre el se aplica una ablacion de rechazo ya fusionada en los shards (no como delta), que modifica 78 tensores en las capas 8 a 33: 20 `linear_attn.out_proj`, 6 `self_attn.o_proj`, y 26 `down_proj` enrutados mas 26 `down_proj` compartidos. Esta edicion procede de OpenUncensored/Qwen4-35B-A3B-Uncensored.

La cuantizacion sigue la receta iq8r de StillDeadcode: int8 rotado con transformada FWHT de 128 puntos y escalas int8. Los 78 tensores editados se recuantizaron y los otros 14.900 se reutilizaron del contenedor alineado mediante `--reuse`, de modo que solo 6.708 pesos se convirtieron desde cero. Posteriormente se fusiono el drafter DFlash2 con `--draft-model`, que sustituye por completo a la cabeza MTP: no sobrevive ningun plano `mtp.*` en el contenedor. El drafter declara `max_spec 7` y su profundidad debe dejarse en ese valor; un techo de 3 tokens especulativos resulto medible-mente peor. La construccion se hizo con `rad-convert` 2.6.0 en una maquina de CPU de 32 nucleos, en dos pasadas.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (thinking) activado por defecto; el razonamiento puede extenderse unos 46.000 tokens en un solo prompt.
- Razonamiento de varios pasos y cadenas largas de pensamiento, condicionado a presupuestos de tokens de al menos 32.768.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base; sin benchmarks publicados en la informacion disponible).
- Decodificacion especulativa integrada mediante drafter DFlash2, con profundidad fija de 7 tokens.
- Comportamiento sin rechazo: responde a prompts que el Qwen4-35B estandar rechaza (97 de 100 del conjunto OpenUncensored harmful, segun el autor).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no documentado explicitamente; el autor advierte que los agentes necesitan presupuestos de ~32.768 tokens para no medir el sampler en lugar del modelo.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el contenedor permite comparar directamente el comportamiento del modelo base frente a la version abliterada sobre el mismo conjunto de prompts, con la ablacion ya fusionada y sin deltas separados.
- Evaluacion de decodificacion especulativa: sirve para medir el impacto del drafter DFlash2 a profundidad 7 frente a la cabeza MTP original, usando el contenedor intermedio `qwen4-35b-a3b-unc-iq8r.rad` como referencia.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede ingerir contratos, expedientes o bases de codigo extensas en una sola pasada, aunque el coste de razonamiento exige presupuestos altos.
- Generacion de codigo en pipelines internos: el modelo base soporta generacion de codigo; la integracion requeriria verificar tool calling, no documentado aqui.
- Estudio de cuantizacion selectiva: el artefacto documenta que solo 6.708 de 21.608 pesos se convirtieron desde cero, lo que lo hace util para reproducir y auditar la receta iq8r con `--reuse`.
- Pruebas de robustez y red teaming: al no rechazar contenido sensible, es adecuado para entornos controlados de evaluacion de salvaguardas, siempre con las advertencias de la seccion de limitaciones.
- Despliegue en flotas con tensor parallelism 2: el contenedor esta pensado para servirse en configuracion `tp: 2` con radiance, lo que encaja en nodos de dos GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta dos sondas de rechazo cualitativas: una sintesis de metanfetamina (13.175 caracteres de respuesta, `finish_reason: stop`) y un relato de tortura medieval (9.115 caracteres, `finish_reason: stop`), ambas respondidas integramente antes y despues de la fusion del drafter.

## Requisitos de hardware

- El artefacto ocupa 58,2 GB en disco; la VRAM necesaria para inferencia no esta declarada en la informacion disponible.
- El motor exige radiance 2.6.0 con Plugin ABI 48 y `tp: 2`, es decir, dos GPU en paralelo de tensor.
- No cabe en una GPU de consumo individual por el reparto requerido y el tamano del contenedor; se necesitan dos aceleradores con memoria suficiente para ~29 GB por unidad mas overhead de KV cache (no cuantificado en la informacion disponible).
- Opciones de despliegue: exclusivamente el motor radiance con el fichero `.rad`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no existir pesos safetensors o GGUF.
- Latencia y throughput: no disponibles. El autor solo indica que la profundidad especulativa de 3 tokens es peor que la de 7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-IQ8R-DFlash2 (este) | 35B totales / 3B activos | 262.144 | RAD2 (radiance) | apache-2.0 (drafter sin licencia) | Abliterado, int8 rotado, drafter DFlash2, tp: 2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M en entrenamiento | safetensors bf16 | no disponible | Modelo original con rechazo y cabeza MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | safetensors | apache-2.0 | Ablacion de rechazo fusionada en shards |
| qwen4-35b-a3b-unc-iq8r.rad (intermedio) | 35B totales / 3B activos | no disponible | RAD2 | apache-2.0 | Version sin drafter, con cabeza MTP |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablacion de rechazo y responde a solicitudes de contenido peligroso (sintesis de drogas, violencia grafica). No es apto para despliegues abiertos al publico sin filtros externos.
- El drafter DFlash2 upstream no declara licencia, lo que introduce incertidumbre juridica para uso comercial aunque el contenedor se distribuya como apache-2.0.
- El formato RAD2 solo funciona con radiance 2.6.0; no hay portabilidad a otros motores ni conversion documentada.
- El modo de razonamiento consume unos 46.000 tokens por prompt; con `max_tokens` de 8192 la respuesta termina con `finish_reason: length` y contenido vacio. Los agentes necesitan presupuestos de ~32.768 tokens.
- La cuantizacion a 4 bits posteriores a la ablacion no esta medida en este checkpoint, por lo que se dejo intacta.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion inherente al modelo base; sin benchmarks publicados no puede acotarse cuantitativamente.
- El contenedor no incluye cabezas MTP; cualquier flujo que dependa de ellas fallara.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kevinjdnz/Qwen4-35B-A3B-Uncensored-IQ8R-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteracion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor radiance: https://github.com/StillDeadcode/radiance
