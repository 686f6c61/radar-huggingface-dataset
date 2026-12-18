# loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.Q4_K_M.gguf`, publicado por `mradermacher`. El modelo subyacente es una variante "abliterated" (sin rechazo) de Qwen3-Coder-30B-A3B-Instruct, un modelo de mezcla de expertos (MoE) con 30.000 millones de parametros totales y unos 3.000 millones activos por token, orientado a generacion de codigo y tareas agenticas.

El paquete esta generado con la herramienta `loom-port` (sin LLM en el bucle) y apunta al stack de inferencia Loom de ROCm (`hrx-system`), disenado para ejecutarse en GPUs AMD Strix Halo. Su relevancia radica en que ofrece una via de despliegue alternativa a llama.cpp en hardware AMD integrado, con mediciones de rendimiento comparativas publicadas por el autor.

La ficha se centra en lo verificable: el paquete Loom, sus requisitos de ejecucion y los datos de rendimiento medidos. Los detalles de entrenamiento del modelo base no estan documentados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun el nombre del modelo base (Qwen3-Coder-30B-A3B) |
| Parametros totales | 30.000 millones (30B), segun el nombre del modelo base |
| Parametros activos | 3.000 millones (3B), segun el nombre del modelo base |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete Loom no modifica el checkpoint GGUF: segun la model card, se trata del archivo `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.Q4_K_M.gguf` "sin modificar", envuelto en programas `.loom` y una tarjeta `model.json` generados por `loom-port`. La arquitectura subyacente corresponde al modelo Qwen3-Coder-30B-A3B-Instruct en su variante abliterated, es decir, una mezcla de expertos con 30B totales y 3B activos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica del repositorio es de despliegue, no de modelado: `loom-port` traduce el GGUF a un formato nativo de Loom que `loom-serve` ejecuta sobre ROCm. El paquete se marca explicitamente como "draft runtime": requiere una revision concreta de `hrx-system` (`4804a0259e`) y no funciona con `hrx-loom` 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde el commit `c78994a957` de `loom-port`. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento y tareas de codigo en contexto largo: el preset admite hasta 40.960 tokens por peticion.
- API compatible con OpenAI (`/v1/chat/completions`).
- Concurrencia: 1 peticion simultanea en el preset.
- Limite de salida: 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la model card.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen y audio: no aplicable.
- Modo de razonamiento / thinking: no aplicable segun la model card.
- Multilingue: no disponible.

## Casos de uso

- Asistente de codigo en local sobre GPU AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` y consumirlo via API OpenAI, evitando depender de llama.cpp para este hardware.
- Autocompletado y generacion de codigo en IDE: con 40.960 tokens de contexto por peticion, el modelo puede recibir archivos completos y contexto de repositorio en una sola llamada.
- Procesamiento de documentos largos de codigo: los datos de prefill muestran 623,7 tok/s con prompts de 32k tokens, lo que hace viable analizar modulos extensos en una sola peticion.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye metodologia y resultados frente a llama.cpp ROCm, util para equipos que deciden entre motores en AMD.
- Prototipado de agentes de codigo de un solo hilo: el preset limita a 1 peticion concurrente, adecuado para flujos secuenciales de edicion y verificacion.
- Reproduccion de benchmarks en infraestructura DevLab Dispatch: los datos de rendimiento estan ligados a runners concretos y commits especificos, lo que facilita replicar las mediciones.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre AMD Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Los valores son la mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 85,0 | +8 % |
| Decode tok/s, contexto 2k | 74,8 | +4 % |
| Decode tok/s, contexto 32k | 26,0 | -29 % |
| Prefill tok/s, documento 1k | 1465,5 | -14 % |
| Prefill tok/s, documento 2k | 1497,8 | -9 % |
| Prefill tok/s, documento 8k | 1344,6 | -7 % |
| Prefill tok/s, documento 16k | 938,9 | -17 % |
| Prefill tok/s, documento 32k | 623,7 | -23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un MoE de 30B totales suele requerir del orden de 18-20 GB, pero este dato no figura en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (mediciones en runners AMD DevLab Dispatch, dispositivo X2-LA03-S03-D01).
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado al stack ROCm/Loom y no se documenta soporte en RTX 4090 ni similares.
- Despliegue: `loom-serve` (con `hrx-loom` 0.3.0 o compilado desde el commit `c78994a957` de `loom-port`), o Lemonade mediante `lemonade pull`. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 85,0 tok/s de decode en prompt corto y 74,8 tok/s a 2k de contexto; prefill de 1465,5 tok/s con 1k y 623,7 tok/s con 32k, medidos a 85 W.
- Nota de runtime: el paquete es "draft" y no funciona con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3-Coder-30B-A3B abliterated, Loom) | 30B totales / 3B activos | 40.960 tokens (preset) | MIT | Hugging Face, runtime Loom draft |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30B totales / 3B activos | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF | 30B totales / 3B activos | no disponible en esta ficha | MIT (segun este repo) | Hugging Face, GGUF para llama.cpp |

No se dispone de datos de rendimiento de calidad para comparar variantes; la unica comparativa publicada es de throughput frente a llama.cpp en el mismo hardware.

## Limitaciones y advertencias

- La variante "abliterated" elimina los mecanismos de rechazo del modelo original; puede producir contenido que el modelo base rechazaria. Requiere filtros y politicas de uso propias en produccion.
- El paquete es un runtime en borrador: no funciona con `hrx-loom` 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde un commit concreto.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`) no tienen evidencia; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Tool calling y muestreo figuran como "no determinado".
- El rendimiento cae notablemente en contexto largo: 26,0 tok/s de decode a 32k frente a 85,0 en prompt corto, y el margen frente a llama.cpp es negativo (-29 %) en esa franja.
- Los datos de rendimiento provienen de runners concretos de AMD DevLab Dispatch; los runners varian entre sesiones, por lo que las cifras no son directamente extrapolables.
- No hay informacion sobre idiomas soportados ni sobre sesgos del modelo base.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos no estan incluidos o no se han medido correctamente; conviene verificar antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Stack ROCm hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50191586996
