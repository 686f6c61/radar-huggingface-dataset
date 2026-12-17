# loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `ukisai_Swift-Qwen4-35B-A3B-Q4_K_M.gguf` de `bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF`. No es un modelo nuevo ni un fine-tune: es una reempaquetado del GGUF original para ejecutarse sobre el runtime AMD Loom (proyecto `ROCm/hrx-system`), orientado a GPUs AMD y, en particular, al APU Ryzen AI Max+ 395 «Strix Halo» (gfx1151). Lo genera la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El modelo subyacente es un mixto de expertos (MoE) de la familia Qwen4 con 35B de parametros totales y 3B activos, segun se deduce del nombre del checkpoint. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade, con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B en hardware AMD de consumo/estacion de trabajo mediante un runtime alternativo a llama.cpp, aunque el propio autor advierte de que se trata de un runtime en estado de borrador y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4; detalles de capas no disponibles) |
| Parametros totales | 35B (segun nombre del checkpoint) |
| Parametros activos | 3B (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom (ROCm/hrx-system), build de borrador `c78994a957` |
| Backend GPU | AMD (amdgpu), probado para gfx1151 (Strix Halo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo que indica su nombre: un transformer de mezcla de expertos con 35B de parametros totales y 3B activos, de la familia Qwen4. Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` compila el GGUF a programas `.loom` especificos para el backend AMD Loom, con kernels generados y verificados mediante puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`). El paquete incluye `model.json` con los hashes SHA-256 de los ficheros de origen, `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y versiones. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado «no determinado» en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado «no determinado»; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): «no determinado».
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): «no determinado» en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI, por lo que puede conectarse a clientes existentes (chat UIs, SDKs de OpenAI) sin cambios de codigo, aprovechando el APU Strix Halo como acelerador unico.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o expedientes que no caben en ventanas de 8k-16k.
- Prototipado de pipelines de IA generativa en entornos ROCm: al ser un runtime alternativo a llama.cpp sobre AMD, sirve para evaluar el ecosistema Loom frente a llama.cpp en el mismo GGUF y comparar latencias y fidelidad de logits.
- Analisis de codigo y documentacion tecnica: un MoE de 35B con 3B activos ofrece un equilibrio entre calidad y coste computacional para tareas de explicacion, resumen y generacion de fragmentos de codigo, siempre que se valide el comportamiento de tool calling antes de integrarlo en flujos automatizados.
- Evaluacion de fidelidad numerica de kernels: las puertas `kl`, `logits` y `compare` del paquete permiten a desarrolladores de runtime verificar que la implementacion Loom reproduce las probabilidades del modelo frente a la referencia en f32.
- Servicio de inferencia de un solo usuario en escritorio: con concurrencia de 1 peticion y un preset de 4.096 tokens de salida, encaja en escenarios de asistente personal o estacion de desarrollo, no en servidores multiusuario.
- Base para fine-tuning o destilacion posteriores: al estar bajo licencia MIT y en formato GGUF, el checkpoint puede reutilizarse como punto de partida en pipelines propios, aunque la conversion a otros formatos requeriria volver al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp para este paquete «aun no se han vuelto a medir» en Strix Halo (gfx1151), y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como «not yet re-measured». No hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 35B parametros ocupa del orden de 20 GB en pesos; a ello hay que sumar la cache KV para 40.960 tokens de contexto, que no se cuantifica en la model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con memoria unificada; el paquete esta generado para el backend `amdgpu` de Loom.
- Otras GPU AMD: no se documentan pruebas en la informacion proporcionada.
- GPU NVIDIA: no aplica; el runtime Loom es especifico de ROCm/AMD.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un APU de consumo/estacion de trabajo con memoria unificada; no hay datos para tarjetas graficas discretas de consumo.
- Opciones de despliegue: `lemonade pull loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom`; o bien `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Nota de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles; no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens | Loom (AMD, borrador) | MIT | Paquete de borrador, sin mediciones |
| `bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF` | 35B totales / 3B activos | no disponible | llama.cpp y derivados | MIT (heredada) | Checkpoint GGUF de origen |
| Modelos Qwen de la misma familia en GGUF | no disponible | no disponible | llama.cpp, Ollama, vLLM | variable | no disponible |

La comparativa se limita al propio checkpoint de origen porque no se han proporcionado datos de modelos alternativos de la misma categoria. La diferencia practica entre ambos es el runtime: el GGUF de `bartowski` se ejecuta en llama.cpp, mientras que este paquete lo hace en Loom sobre AMD.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Sin evidencia de correccion: ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada para este paquete.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en produccion sin validacion previa.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion; no apto para servidores multiusuario.
- Salida maxima de 4.096 tokens por respuesta, lo que puede truncar respuestas largas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Riesgo de alucinacion: no hay evaluaciones publicadas para este checkpoint en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen y del runtime Loom.
- Dependencia de hardware AMD: no hay soporte documentado para NVIDIA ni para otras GPU AMD distintas de gfx1151.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-ukisai_Swift-Qwen4-35B-A3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system (runtime Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
