# loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom

## Resumen

AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom es un paquete de distribucion en formato Loom (`.loom` y un `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF `AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF`, en su variante de cuantizacion `AD-Q6_K`. No es un modelo entrenado desde cero: es un artefacto de portabilidad que empaqueta un modelo MiniCPM-V 4.7 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE) para su ejecucion en el runtime Loom sobre GPUs AMD, en concreto el acelerador Strix Halo.

El paquete esta pensado para el ecosistema Loom de ROCm (`hrx-system`), generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle. La model card advierte de que se trata de un runtime en estado de borrador: los programas se construyeron contra una revision concreta de `hrx-system` y no pueden servirse con la version publicada `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve` desde el mismo commit de `loom-port`.

Su relevancia es acotada pero concreta: ofrece una via de despliegue del modelo MiniCPM-V 4.7 en hardware AMD de consumo o workstation (Strix Halo) con una API compatible con OpenAI, y publica mediciones de rendimiento frente a llama.cpp ROCm en el mismo GGUF y el mismo equipo. El repo tiene 153 descargas y 0 likes, y un tamano declarado de 0,0 GB, lo que sugiere que los pesos no estan alojados en el propio repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el nombre indica un modelo MoE de la familia MiniCPM-V; el detalle de capas y atencion no se especifica) |
| Parametros totales | 35B (segun el identificador del modelo, 35B-A3B) |
| Parametros activos | 3B (segun el identificador del modelo, 35B-A3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q6_K (variante `AD-Q6_K.gguf` del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el modelo base; el paquete Loom distribuye programas `.loom` y `model.json` que referencian el GGUF sin modificar |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original ni su proceso de entrenamiento. El identificador `MiniCPM-V-4.7-35B-A3B` indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, y el sufijo `V` sugiere capacidad de vision en el modelo upstream, aunque la model card del paquete Loom indica explicitamente que la entrada de imagen no esta soportada por Loom.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo `Uncensored` del checkpoint base indica que se trata de una variante con ajuste de alineacion reducido o eliminado, pero no se detalla el metodo empleado para ello. El paquete Loom en si no anade entrenamiento: es una conversion de formato y un preset de ejecucion generado por `loom-port` (commit `85a695125d`) contra `hrx-system` (commit `cffb8e5e85`), con backports de runtime.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, segun la model card del paquete.
- Salida maxima de 4.096 tokens, fijada por el preset `max_tokens`.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento o modo thinking: estado "no determinado" en la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: estado "no determinado" en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en workstation AMD: el modelo se sirve con `loom-serve` sobre una GPU Strix Halo y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo. Es adecuado porque el paquete incluye el preset de ejecucion y las mediciones de rendimiento en ese hardware concreto.
- Procesamiento de documentos largos de hasta 40.960 tokens: la ventana de contexto permite pasar articulos, informes o expedientes completos en una sola peticion. El rendimiento de prefill medido (1.135 a 1.521 tokens/s entre 8k y 32k tokens de documento) marca el coste de ingesta.
- Generacion de codigo asistida en entornos con GPU AMD: con 3.000 millones de parametros activos, el coste por token es bajo frente a un modelo denso de 35B, lo que lo hace viable para autocompletado y explicacion de codigo en local. No obstante, el soporte de tool calling no esta determinado, por lo que la integracion con pipelines de CI/CD requeriria validacion previa.
- Prototipado de aplicaciones sobre el runtime Loom: el paquete sirve como referencia para desarrolladores que quieran evaluar la API de Loom, el formato `.loom` y el flujo `loom-fetch` / `loom-serve` antes de portar otros modelos.
- Evaluacion comparativa de motores de inferencia: al publicar mediciones frente a llama.cpp ROCm con el mismo GGUF y el mismo equipo, el paquete es util como caso de prueba reproducible para comparar backends en Strix Halo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Experimentacion con modelos sin censura en tareas de analisis de texto: el checkpoint base es una variante `Uncensored`, adecuada para investigacion sobre sesgos y comportamiento de modelos con alineacion reducida, con las cautelas habituales.

## Benchmarks y rendimiento

La model card del paquete publica mediciones de throughput del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, con el mismo GGUF, el mismo equipo (AMD DevLab Dispatch Strix Halo, limite de 85 W) y los mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 56,4 | +5 % |
| Decode tok/s, contexto de 2k | 54,9 | +2 % |
| Decode tok/s, contexto de 32k | 42,9 | -8 % |
| Prefill tok/s, documento de 1k | 1.225,2 | -4 % |
| Prefill tok/s, documento de 2k | 1.501,5 | +15 % |
| Prefill tok/s, documento de 8k | 1.521,0 | +12 % |
| Prefill tok/s, documento de 16k | 1.365,1 | +10 % |
| Prefill tok/s, documento de 32k | 1.135,4 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas metodologicas relevantes: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; un margen dentro de +-3 % se considera empate por ruido del mismo runner. Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp se ejecuta con `-ngl 99 -cram 0 -c 65536 -np 1`. No se hizo barrido de ajuste en ninguno de los dos motores. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B parametros totales en cuantizacion Q6_K, el peso del modelo ronda los 26-28 GB, por lo que se necesita un acelerador con al menos esa capacidad de memoria unificada o dedicada.
- GPU recomendadas: AMD Strix Halo, que es el hardware sobre el que se publican las mediciones (runners AMD DevLab Dispatch, limite de 85 W).
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA de consumo. El paquete esta orientado a AMD y al runtime Loom sobre ROCm; no se menciona soporte para RTX 4090 ni similares.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom`) y, para el modelo base, llama.cpp ROCm `b1412`. La model card advierte de que la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia, y que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: decode de 42,9 a 56,4 tokens/s segun longitud de contexto; prefill de 1.135 a 1.521 tokens/s segun tamano del documento, medidos en Strix Halo a 85 W.
- Ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` reserva el pool de memoria del preset por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom (este paquete) | 35B totales / 3B activos | 40.960 tokens | 56,4 tok/s decode corto, 1.521 tok/s prefill 8k en Strix Halo | MIT | Hugging Face, runtime Loom en borrador |
| AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, GGUF para llama.cpp |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados en el benchmark (`-c 65536`) | Referencia del benchmark: margen de Loom entre -8 % y +15 % | MIT (paquete) | Disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` se generaron contra una revision concreta de `hrx-system` y no funcionan con `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve` desde el commit indicado.
- Correctitud no verificada: las puertas de calidad `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card. No hay comparacion token a token frente a la referencia de llama.cpp.
- Entrada de imagen no soportada en Loom, pese a que el modelo upstream la tiene; esto invalida los casos de uso multimodales en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion con trafico paralelo.
- Salida maxima de 4.096 tokens fijada por el preset, insuficiente para tareas de generacion muy larga.
- Tool calling, modo thinking y muestreo figuran como "no determinado": no hay garantia de que funcionen sin validacion previa.
- Decodificacion especulativa no disponible (sin cabecera MTP en el GGUF ni drafter publicado para este modelo).
- El checkpoint base es una variante `Uncensored`: cabe esperar menor adherencia a politicas de seguridad y mayor probabilidad de contenido inapropiado, con el riesgo asociado de alucinacion y sesgos no documentados.
- No hay datos sobre sesgos, idiomas soportados ni calidad en tareas concretas.
- El repo declara un tamano de 0,0 GB, por lo que los pesos deben obtenerse del modelo base o mediante `loom-fetch`.
- La licencia MIT del paquete no sustituye a las condiciones del modelo base, que no se detallan en la informacion disponible.
- Las mediciones de rendimiento corresponden a un hardware concreto (Strix Halo a 85 W) y a un backend concreto (ROCm); no son extrapolables a otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-MiniCPM-V-4.7-35B-A3B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/MiniCPM-V-4.7-35B-A3B-Uncensored-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50516763281
