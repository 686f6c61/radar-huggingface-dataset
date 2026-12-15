# loom-draft/bartowski-Qwen_Qwen3-1.7B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/Qwen_Qwen3-1.7B-GGUF`, concretamente la cuantizacion `Qwen_Qwen3-1.7B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el modelo Qwen3-1.7B de 1.700 millones de parametros al runtime Loom, orientado a GPUs AMD (en concreto Strix Halo, arquitectura gfx1151) bajo el ecosistema ROCm/hrx-system.

El paquete se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin bucle de LLM en el proceso, y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`. Es relevante ahora porque demuestra la portabilidad de checkpoints GGUF populares a runtimes alternativos de AMD, aunque se trata de un runtime en estado de borrador (draft): la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve` desde el commit indicado.

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3 con soporte declarado de 32.768 tokens de contexto por peticion y una unica peticion concurrente en esta configuracion. El repositorio ocupa 0,0 GB en el momento de la consulta y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B, checkpoint GGUF Q4_K_M) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros distribuido originalmente en formato GGUF por `bartowski`. La cuantizacion empleada es Q4_K_M, una cuantizacion de 4 bits con mezcla de precisiones que reduce el peso en memoria manteniendo una calidad cercana al modelo en f32. El paquete Loom no modifica los pesos: genera kernels y programas `.loom` a partir del GGUF original mediante `loom-port`, que produce el codigo de ejecucion y un `model.json` con los metadatos y hashes SHA-256 de los ficheros fuente.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si Qwen3-1.7B uso RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del modelo base en esta ficha. La innovacion del paquete es de infraestructura: la generacion automatica de kernels Loom para ejecutar el GGUF en GPUs AMD, con verificacion de correctitud mediante gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), aunque ninguno de esos gates tiene mediciones registradas todavia en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos largos y conversaciones extensas.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado no determinado en la informacion disponible.
- Razonamiento / thinking: estado no determinado; no se confirma soporte de etiquetas think.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en GPU AMD: el modelo puede servir un endpoint compatible con OpenAI en una maquina con Strix Halo, gestionando conversaciones multi-turno con hasta 32.768 tokens de contexto y 4.096 tokens de respuesta, sin depender de la nube.
- Procesamiento de documentos largos en local: con 32.768 tokens de ventana se pueden resumir, extraer informacion o responder preguntas sobre documentos tecnicos de decenas de paginas en una unica peticion, util en entornos con requisitos de privacidad.
- Prototipado de aplicaciones sobre runtime Loom: desarrolladores que quieran evaluar el stack `loom-serve` y la API OpenAI-style pueden usar este paquete como caso de prueba con un modelo pequeno y bien conocido, comparando salidas frente a llama.cpp mediante los gates de correctitud.
- Evaluacion de portabilidad GGUF a AMD: el paquete sirve para medir el rendimiento de kernels generados por `loom-port` frente a llama.cpp en gfx1151, aunque las mediciones de rendimiento aun no se han vuelto a registrar.
- Generacion de texto en entornos de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, es adecuado para herramientas de escritorio o scripts personales que no requieren paralelismo.
- Integracion en pipelines de prueba con Lemonade: el comando `lemonade pull loom-draft/bartowski-Qwen_Qwen3-1.7B-loom` permite incorporar el modelo a flujos de evaluacion, siempre que se tenga en cuenta la advertencia sobre el runtime en borrador.
- Experimentacion academica con runtimes alternativos: investigadores que estudien la generacion automatica de kernels pueden reproducir la cadena `loom-port` y analizar los ficheros `REPORT.md`, `info.json` y `llm_config.json` incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud aparecen como "not yet re-measured". Tampoco se incluyen metricas de MMLU, HumanEval, GSM8K ni similares para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1.7B en Q4_K_M se situa tipicamente en el rango de 1,5 a 2,5 GB, pero este dato no aparece en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Otras GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a `amdgpu://` y no se documenta soporte para GPUs NVIDIA o Intel.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`), `loom-fetch` para descarga, y Lemonade mediante `lemonade pull`. La version publicada de `hrx-loom` 0.3.0 no puede servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-1.7B-loom | 1.7B | 32.768 tokens | MIT | Loom (`.loom`, `weights.loom`) | Runtime en borrador para AMD Strix Halo; gates sin medir |
| bartowski/Qwen_Qwen3-1.7B-GGUF | 1.7B | no disponible en esta ficha | MIT | GGUF | Checkpoint fuente, ejecutable con llama.cpp |
| Qwen/Qwen3-1.7B (original) | 1.7B | no disponible en esta ficha | MIT (segun el paquete) | safetensors | Modelo base de la familia Qwen3 |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento que permitan comparar con alternativas de otros fabricantes. No disponible informacion sobre modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Correctitud sin verificar: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo; no hay evidencia registrada de que las salidas coincidan con llama.cpp.
- Rendimiento sin medir: las mediciones de rendimiento frente a llama.cpp para Strix Halo no se han vuelto a registrar.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined" o "not applicable" en la tabla de features.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios multiusuario.
- Salida maxima de 4.096 tokens por peticion, insuficiente para tareas que requieran respuestas muy largas.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; al tratarse de un modelo de 1.7B, es esperable una tasa mayor que en modelos de mayor tamano, pero no hay datos que lo cuantifiquen.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se confirma el comportamiento multilingue.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3-1.7B y del checkpoint GGUF de bartowski.
- Dependencia de hardware AMD: el paquete esta orientado a `amdgpu://` y Strix Halo; no se documenta funcionamiento en otras plataformas.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-1.7B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-1.7B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
