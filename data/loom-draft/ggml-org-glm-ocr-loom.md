# loom-draft/ggml-org-GLM-OCR-loom

## Resumen

`loom-draft/ggml-org-GLM-OCR-loom` es un paquete de runtime Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `ggml-org/GLM-OCR-GGUF` (`GLM-OCR-Q8_0.gguf`), un modelo de reconocimiento optico de caracteres (OCR) de GLM. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin intervencion de un LLM en el proceso de generacion.

El objetivo no es entrenar ni afinar un modelo nuevo, sino portar la inferencia de ese GGUF al ecosistema Loom sobre GPUs AMD (ROCm/hrx-system), apuntando especificamente a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Es relevante porque permite ejecutar un modelo OCR de la familia GLM en hardware AMD de consumo mediante una API compatible con OpenAI (`/v1/chat/completions`).

La informacion disponible sobre arquitectura, tamano de parametros y composicion del entrenamiento del modelo subyacente es muy limitada: la model card solo documenta el empaquetado, los comandos de ejecucion y el estado de las pruebas de correctitud. Todos los gates de correctitud y las mediciones de rendimiento aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `ggml-org/GLM-OCR-GGUF`; no se especifica en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (checkpoint `GLM-OCR-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura del modelo subyacente (tipo de transformer, numero de capas, dimensiones, atencion, etc.), ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Lo unico que se indica es que el checkpoint proviene de `ggml-org/GLM-OCR-GGUF` en la revision `65a42de`, y que el modelo upstream soporta entrada de imagen, aunque el runtime Loom no la implementa.

El paquete en si es un artefacto de portabilidad: `loom-port` genera kernels y programas `.loom` a partir de `llm_config.json`, y la tarjeta incluye ficheros de configuracion (`model.json`, `model.json.lock`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`). El runtime expone una API estilo OpenAI con un maximo de 4.096 tokens de salida y 1 peticion concurrente. No hay innovaciones tecnicas documentadas mas alla del propio port (por ejemplo, no se menciona decodificacion especulativa ni atencion lineal).

## Capacidades

- Generacion de texto a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable segun la model card.
- Razonamiento / modo thinking: no aplicable.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado ("not determined").
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Extraccion de texto de documentos escaneados en entornos AMD**: el modelo es un OCR y puede procesarse mediante la API local de Loom en un Ryzen AI Max+ 395, sin depender de servicios en la nube, aprovechando la ventana de 40.960 tokens para documentos largos.
- **Digitalizacion de facturas y formularios**: pese a que el runtime Loom no admite entrada de imagen, el modelo upstream (GLM-OCR) esta orientado a OCR; el paquete seria util solo si se ejecuta el GGUF original con un runtime que si soporte vision (por ejemplo, llama.cpp con el proyector correspondiente).
- **Procesamiento por lotes de PDFs convertidos a texto**: con 40.960 tokens de contexto se pueden encadenar extracciones de documentos extensos y generar salidas estructuradas (JSON, tablas) en una unica peticion.
- **Integracion en pipelines de datos**: la API OpenAI-like permite sustituir llamadas a APIs comerciales por un endpoint local `http://127.0.0.1:8080/v1/chat/completions` en scripts de ingesta documental.
- **Prototipado y evaluacion de runtimes Loom**: el paquete sirve para validar el ecosistema `hrx-loom`/`loom-serve` con un modelo OCR real antes de adoptarlo en produccion.
- **Pruebas de correctitud frente a llama.cpp**: la model card define gates (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, etc.) que permiten comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que, para Strix Halo (gfx1151), "the results for this package are not yet re-measured", y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el checkpoint es Q8_0 pero no se indica el numero de parametros ni el tamano en disco.
- **GPU objetivo documentada**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend ROCm/hrx-system.
- **GPU recomendadas**: no se listan A100, H100 ni RTX 4090; el paquete esta orientado a AMD con ROCm.
- **Compatibilidad con GPU de consumo**: si, en el sentido de que apunta a un SoC AMD de consumo (Strix Halo), pero no hay mediciones publicadas.
- **Opciones de despliegue**:
  - Lemonade: `lemonade pull loom-draft/ggml-org-GLM-OCR-loom`.
  - `loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"`, con `loom-fetch` para descargar el paquete y `loom-serve --model=GLM-OCR '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
  - Nota importante: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade **no pueden servir** estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo cualitativo:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `loom-draft/ggml-org-GLM-OCR-loom` | Paquete Loom de GGUF OCR (Q8_0) | 40.960 tokens | MIT | Hugging Face (borrador, runtime no publicado) |
| `ggml-org/GLM-OCR-GGUF` | GGUF original de GLM-OCR | no disponible | no disponible en la informacion | Hugging Face |
| `zai-org/GLM-OCR` | Modelo upstream (referenciado en el ejemplo de peticion) | no disponible | no disponible en la informacion | No confirmado en la informacion |

## Limitaciones y advertencias

- **Runtime en estado de borrador**: los programas provienen de un commit concreto de `loom-port` (`c78994a957`) y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no los sirven; hay que compilar `loom-serve` manualmente.
- **Sin entrada de imagen en Loom**: aunque el modelo upstream soporta vision, el paquete Loom no la implementa, lo que limita su utilidad para OCR real (que requiere imagenes).
- **Sin mediciones de correctitud**: todos los gates estan sin re-medir; no hay evidencia publicada de que la salida coincida con llama.cpp.
- **Concurrencia limitada a 1 peticion**: no apto para cargas concurrentes sin escalado horizontal.
- **Maximo de 4.096 tokens de salida** por peticion.
- **Muestreo no determinado**: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- **Tool calling y modo thinking no aplicables**: no se pueden construir agentes con este paquete.
- **Idiomas no documentados**: no se especifica el soporte multilingue del modelo.
- **Sesgos y alucinacion**: no hay informacion publicada sobre sesgos ni tasas de alucinacion.
- **Licencia MIT**: permite uso comercial, pero conviene verificar la licencia del modelo base `ggml-org/GLM-OCR-GGUF` y del upstream, que no se detalla en la informacion proporcionada.
- **Cero descargas y cero likes**: el repositorio no tiene adopcion ni validacion comunitaria.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/ggml-org-GLM-OCR-loom
- Modelo base (GGUF): https://huggingface.co/ggml-org/GLM-OCR-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con el runtime Loom para AMD; se han descartado.
