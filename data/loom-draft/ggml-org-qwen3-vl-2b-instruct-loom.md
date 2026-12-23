# loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-VL-2B-Instruct-Q8_0.gguf` publicado por `ggml-org`, que a su vez deriva del modelo Qwen3-VL-2B-Instruct de Alibaba Qwen. No es un modelo nuevo ni un fine-tune: es un port del checkpoint original a un runtime de AMD (ROCm/hrx-system) orientado a aceleradores como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el bucle. Su relevancia es acotada pero concreta: permite ejecutar un modelo multimodal de 2B parámetros sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), como alternativa a llama.cpp en ese ecosistema.

Es importante señalar que se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía, y las mediciones de rendimiento y las puertas de corrección no están re-medidas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-2B-Instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q8_0 (unico checkpoint referenciado: `Qwen3-VL-2B-Instruct-Q8_0.gguf`) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su identificacion como Qwen3-VL-2B-Instruct, un modelo de vision-lenguaje de 2.000 millones de parametros. Tampoco se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta la model card es la capa de empaquetado: `loom-port` traduce el checkpoint GGUF a programas `.loom` y genera un `model.json` con los ficheros fuente fijados por hash SHA-256. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` (mediciones y evidencia de puertas) y `REPORT.md` (metodologia de medicion). El checkpoint de origen esta fijado en el commit `ea6a110` de `ggml-org/Qwen3-VL-2B-Instruct-GGUF`.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API estilo OpenAI.
- Capacidad de vision heredada del modelo base, pero **deshabilitada en este paquete**: la model card indica explicitamente que la entrada de imagen no esta soportada por Loom, aunque el modelo upstream si la tiene.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, suficiente para sesiones de chat largas con historial extenso en un portatil o mini-PC con Strix Halo.
- Prototipado de aplicaciones compatibles con OpenAI sin cambiar codigo: al respetar el esquema de la API de OpenAI, se puede apuntar un cliente existente a `http://127.0.0.1:8080` y validar flujos antes de migrar a un endpoint en la nube.
- Evaluacion de runtimes alternativos a llama.cpp en hardware ROCm: util para equipos que quieren medir el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF Q8_0 y decidir cual adoptar.
- Generacion de texto en entornos sin conexion: al ejecutarse en local con un modelo de 2B en Q8_0, encaja en escenarios con requisitos de privacidad donde no se pueden enviar datos a servicios externos.
- Educacion e investigacion sobre runtimes de inferencia: el paquete incluye `REPORT.md` con el procedimiento de medicion y un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que sirve como material de estudio de como se valida un port.
- Base para pruebas de regresion de kernels: los programas `.loom` generados permiten comparar la salida token a token frente a la referencia de llama.cpp una vez que las puertas esten re-medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones para Strix Halo (gfx1151) "no estan re-medidas todavia" y que todas las puertas de correccion aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un checkpoint Q8_0 de 2B parametros ocupa del orden de 2 GB de pesos, pero la model card no publica la huella real del paquete Loom.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con `--device=amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta orientado a ROCm/hrx-system.
- Opciones de despliegue:
  - `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), pero la model card advierte que la version 0.3.0 publicada no puede servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom`), aunque la model card indica que tampoco puede servirlos todavia.
  - Descarga de pesos con `loom-fetch huggingface:loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom:chat --output=Qwen3-VL-2B-Instruct`.
- Ajustes recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han re-medido para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom` | 2B | 40.960 tokens | Loom (`.loom` + GGUF de origen) | MIT | Runtime en borrador; vision deshabilitada; puertas sin re-medir |
| `ggml-org/Qwen3-VL-2B-Instruct-GGUF` | 2B | no disponible en la informacion proporcionada | GGUF | MIT (heredada) | Checkpoint de origen, sin empaquetado Loom; ejecutable con llama.cpp |
| Qwen3-VL-2B-Instruct (upstream) | 2B | no disponible en la informacion proporcionada | safetensors (presumible) | MIT (heredada) | Modelo original con vision activa |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte que `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Vision deshabilitada: aunque el modelo base es multimodal, Loom no soporta entrada de imagen en este paquete.
- Tool calling no determinado: no hay evidencia de que funcione, por lo que no es apto para flujos de agentes en produccion sin validacion previa.
- Concurrencia limitada a 1 peticion: no sirve para cargas con multiples usuarios simultaneos.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "no re-medidas", por lo que no hay garantia publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para Strix Halo.
- Idiomas no disponibles: no se especifica que idiomas soporta el modelo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un modelo de 2B, la precision factica y el razonamiento complejo son limitados por tamano.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen y del runtime.
- Cero descargas y cero likes en el momento de la consulta: senal de que el paquete no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom
- Checkpoint de origen: https://huggingface.co/ggml-org/Qwen3-VL-2B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, no al runtime de inferencia tratado en esta ficha, por lo que se han descartado.
