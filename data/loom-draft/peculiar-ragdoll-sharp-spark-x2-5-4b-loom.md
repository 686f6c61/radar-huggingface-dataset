# loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom

## Resumen

`loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm, familia `hrx-system`) que empaqueta el checkpoint GGUF `Sharp-Spark-X2.5-4B-Q4_K_XL.gguf` del modelo `peculiar-ragdoll/Sharp-Spark-X2.5-4B`, un modelo de 4.000 millones de parametros aproximadamente segun su nomenclatura. No es un modelo entrenado desde cero: es una conversión generada automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el bucle) que traduce el GGUF original a programas `.loom` y una tarjeta `model.json` consumibles por `loom-serve`.

Su relevancia es de infraestructura mas que de investigacion: permite ejecutar un modelo de 4B cuantizado en Q4_K_XL sobre GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, "Strix Halo") mediante una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion aparecen sin re-medir.

Los datos disponibles sobre el modelo subyacente (arquitectura, datos de entrenamiento, idiomas, benchmarks) son muy limitados: la model card solo documenta el empaquetado, la configuracion de servicio y el estado de las pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente de 4B; la card no describe la arquitectura) |
| Parametros totales | 4B (segun el nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tamano maximo de salida | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente `Sharp-Spark-X2.5-4B`: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas de atencion o dimensiones ocultas. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta la card es la capa de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF `Sharp-Spark-X2.5-4B-Q4_K_XL.gguf` (revision `7ffdc99` del repositorio `peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF`), compilados contra `ROCm/hrx-system` en la revision `4804a0259e` con backports de runtime. El paquete incluye `model.json` y `model.json.lock` con hashes sha256 verificados por `loom-fetch`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones.

Las innovaciones tecnicas destacables pertenecen al runtime, no al modelo: espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. En esta publicacion todas las puertas figuran como "not yet re-measured".

## Capacidades

- Generacion de texto por chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Salida de hasta 4.096 tokens por respuesta (limite del preset).
- Tool calling / function calling: estado "not determined" en la card.
- Razonamiento o modo thinking: estado "not determined"; el esfuerzo de razonamiento figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen: "not applicable".
- Entrada o salida de audio: "not applicable".
- Muestreo (temperatura, top_k, semilla): "not determined".
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente de chat local sobre GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes existentes sin adaptadores. Es adecuado para entornos de escritorio o laboratorio con Ryzen AI Max+ 395 donde no se dispone de GPU NVIDIA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos de decenas de miles de palabras en una sola pasada, sin troceado previo.
- Prototipado de aplicaciones de IA en local: al ser un modelo de 4B en cuantizacion Q4_K_XL y con licencia MIT, sirve para validar pipelines de generacion de texto en desarrollo antes de migrar a modelos mayores o a infraestructura en la nube.
- Evaluacion de runtimes alternativos: el paquete incluye puertas de correccion contra llama.cpp (tokens greedy, top-5 log-probs, divergencias en empates cercanos, distribucion de siguiente palabra), lo que lo convierte en un banco de pruebas para comparar el backend Loom frente a llama.cpp sobre el mismo checkpoint.
- Generacion de codigo asistida en editor: un modelo de 4B cuantizado en Q4 puede alimentar autocompletado o generacion de fragmentos cortos en local; la idoneidad concreta depende de las capacidades del modelo subyacente, no documentadas en esta card.
- Integracion en servicios internos con requisitos de privacidad: el despliegue es completamente local sobre `amdgpu://`, con API HTTP en `127.0.0.1:8080`, lo que evita enviar datos a terceros en casos de uso con informacion sensible.
- Experimentacion con cuantizacion Q4_K_XL en hardware de consumo: permite medir el impacto de la cuantizacion en calidad y velocidad sobre una plataforma concreta (gfx1151), aunque las cifras de rendimiento de este paquete aun no estan re-medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 4B en Q4_K_XL ocupa del orden de 2,5 a 3 GB de pesos, pero la card no publica la cifra de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma referenciada en la documentacion del paquete.
- GPU recomendadas: no disponible; el runtime `hrx-system` apunta a `amdgpu://`, por lo que no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que el objetivo declarado es una APU de consumo (Strix Halo); no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom`) y compilacion manual de `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones no se han re-medido.
- Nota de compatibilidad: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde la revision indicada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas. A continuacion se compara unicamente lo verificable a nivel de empaquetado y licencia:

| Aspecto | Sharp-Spark-X2.5-4B-loom | llama.cpp sobre el mismo GGUF | Modelos 4B genericos (referencia) |
|---|---|---|---|
| Parametros | 4B (segun nombre) | 4B (segun nombre) | ~4B |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Backend | Loom / `hrx-system` (AMD gfx1151) | llama.cpp (multiplataforma) | variable |
| Estado de validacion | Puertas sin re-medir | Referencia usada para comparar | no disponible |
| Licencia | MIT | MIT (heredada del checkpoint) | variable |
| Disponibilidad | Borrador de runtime, requiere compilacion | Amplia | Amplia |

## Limitaciones y advertencias

- Paquete en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Cero evidencia de correccion registrada: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento no medido en Strix Halo: no hay cifras de latencia ni throughput para este paquete.
- Capacidades clave sin determinar: tool calling, razonamiento/thinking y comportamiento de muestreo figuran como "not determined".
- Concurrencia limitada a una unica peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Limite de 4.096 tokens de salida por respuesta, insuficiente para tareas de generacion muy extensa en una sola llamada.
- Sin soporte de imagen ni audio; sin decodificacion especulativa.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Sesgos y riesgo de alucinacion: no documentados en la card; al tratarse de un modelo de 4B, el riesgo de alucinacion debe considerarse alto en tareas factuales y requiere verificacion.
- Dependencia de hardware: disenado para `amdgpu://` y gfx1151; no hay evidencia de funcionamiento en otras GPUs.
- Licencia MIT: permisiva para uso comercial, pero el modelo subyacente no documenta su procedencia de datos ni restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom
- Checkpoint base: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
