# loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom

## Resumen

`loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom` es un paquete de ejecucion del tipo `.loom` (programas y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Ministral-3-8B-Instruct-2512-Q4_K_M.gguf` de Mistral AI para su uso en el runtime Loom sobre GPUs AMD (en concreto, Strix Halo). No es un modelo nuevo ni un fine-tuning: es una adaptacion de despliegue generada con la herramienta `loom-port` que traduce el GGUF a programas ejecutables por el stack `hrx-system`/`hrx-loom` de ROCm.

El modelo subyacente es Ministral 3 8B Instruct (diciembre de 2025), un transformer denso de 8.000 millones de parametros con ventana de contexto de 40.960 tokens por peticion, orientado a instrucciones y conversacion. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o de Lemonade, y esta publicado bajo licencia MIT.

Su relevancia es acotada pero practica: permite ejecutar un 8B cuantizado en Q4_K_M sobre hardware AMD integrado (Strix Halo) con un rendimiento en decodificacion comparable o ligeramente superior a llama.cpp ROCm en contextos cortos y medios, aunque con una penalizacion muy fuerte en prefill de documentos largos. Es un artefacto en estado de borrador (draft runtime), no una release estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral 3 8B Instruct); empaquetado como programas `.loom` para el runtime Loom |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el GGUF base soporta hasta 65.536 en llama.cpp segun los argumentos de referencia |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Backend | AMD ROCm / `hrx-loom` (Strix Halo) |

## Arquitectura y entrenamiento

El modelo subyacente, Ministral 3 8B Instruct 2512, es un transformer denso de 8B parametros de Mistral AI. La informacion disponible en este paquete no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Mistral AI, que no se incluye aqui.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, dirigidos al stack `hrx-system` de ROCm. El servidor `loom-serve` acepta opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa disponible: el GGUF no incluye cabeza MTP y no existe un drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional e instrucciones en formato chat (API compatible con OpenAI).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos tecnicos medios y conversaciones multi-turno largas.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling / function calling: estado "no determinado" en la model card del paquete; no hay evidencia de soporte verificado en Loom.
- Razonamiento / modo thinking: no aplicable segun la model card del paquete.
- Entrada de imagen: no soportada por Loom (la model card indica que el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.
- Muestreo (sampling): estado "no determinado".

## Casos de uso

- Asistente conversacional local sobre GPU AMD integrada: el paquete permite levantar un endpoint compatible con OpenAI en un equipo con Strix Halo, util para prototipos de chat sin depender de la nube y con 40.960 tokens de contexto por peticion.
- Resumen y analisis de documentos tecnicos de hasta ~30k tokens: el modelo maneja contexto largo, aunque el prefill en Loom cae drasticamente a partir de 8k tokens (113,2 tok/s a 8k, 57,3 tok/s a 16k, 28,7 tok/s a 32k), por lo que es adecuado para documentos que se procesan una vez y se consultan muchas.
- Generacion de codigo asistida en editor local: un 8B Instruct cuantizado en Q4_K_M es suficiente para autocompletado, explicacion de fragmentos y refactorizaciones pequenas, con latencia de decodificacion de ~41 tok/s en contexto corto.
- Evaluacion de rendimiento de runtimes alternativos: este paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm/Vulkan sobre el mismo GGUF y el mismo hardware, con metodologia documentada (medianas de 3 sesiones, mismas prompts, mismo runner DevLab).
- Integracion en pipelines de agentes de un solo hilo: con 1 peticion concurrente y salida de hasta 4.096 tokens, encaja en flujos secuenciales donde el modelo recibe contexto acumulado y devuelve una accion o respuesta, siempre que no se requiera tool calling verificado.
- Chat de soporte interno con contexto de manuales: se puede precargar documentacion de producto (hasta ~30k tokens) y mantener conversaciones multi-turno con el mismo contexto, aunque el coste de prefill inicial sera alto.
- Despliegue via Lemonade para usuarios finales: `lemonade pull loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom` permite instalar el paquete con un solo comando, util para demos en equipos AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D02), limite de potencia 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y las mismas prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 41,4 | +5 % |
| Decode tok/s, contexto 2k | 38,8 | +4 % |
| Decode tok/s, contexto 32k | 21,2 | -3 % |
| Prefill tok/s, documento 2k | 394,1 | -66 % |
| Prefill tok/s, documento 8k | 113,2 | -89 % |
| Prefill tok/s, documento 16k | 57,3 | -94 % |
| Prefill tok/s, documento 32k | 28,7 | -96 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: un 8B en Q4_K_M ocupa aproximadamente 4,5-5 GB de pesos; con contexto de 40.960 tokens y cache KV, el consumo real sera mayor (no se proporciona cifra exacta en la informacion disponible).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico hardware validado en las mediciones.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090; el runtime Loom esta orientado a ROCm/AMD y el paquete se ha probado exclusivamente en Strix Halo.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo con memoria unificada; no hay evidencia de soporte en GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: decode de 41,4 tok/s en contexto corto y 21,2 tok/s a 32k; prefill de 394,1 tok/s a 2k y 28,7 tok/s a 32k.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512 (GGUF, llama.cpp) | 8B denso | hasta 65.536 | MIT | GGUF / llama.cpp ROCm o Vulkan | Referencia de rendimiento en las mediciones; prefill mucho mas rapido que Loom |
| Ministral-3-8B-Instruct-2512 (Loom, este paquete) | 8B denso | 40.960 | MIT | `.loom` / hrx-loom | Decode similar o mejor; prefill entre 66 % y 96 % mas lento |
| Mistral 7B Instruct v0.3 | 7B denso | 32.768 | Apache 2.0 | GGUF, safetensors | Generacion anterior de Mistral; contexto menor y sin las mejoras de la familia Ministral 3 |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo subyacente frente a alternativas de la misma categoria (Llama 3.1 8B, Qwen 2.5 7B, Gemma 2 9B) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` provienen de un commit concreto de `loom-port` (`c78994a957`) y no son servibles por las releases publicadas de hrx-loom 0.3.0 ni por Lemonade; hay que compilar `loom-serve` manualmente.
- Prefill muy lento en documentos largos: entre 66 % y 96 % por debajo de llama.cpp ROCm segun el tamano del prompt, lo que penaliza cargas de trabajo con prompts largos repetidos.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia"; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Tool calling no verificado: el estado es "no determinado"; no se debe asumir soporte en produccion.
- Sin entrada de imagen en Loom, aunque el modelo upstream la soporte.
- Concurrencia limitada a 1 peticion; no apto para servidores con trafico paralelo.
- Salida maxima de 4.096 tokens por defecto (preset `max_tokens`).
- Contexto efectivo de 40.960 tokens en Loom, inferior a los 65.536 que admite el GGUF en llama.cpp.
- Sin datos de sesgos, idiomas soportados ni calidad de alucinacion en la informacion proporcionada; al ser un 8B cuantizado en Q4_K_M, cabe esperar degradacion respecto al checkpoint original en precision completa.
- Licencia MIT del paquete; la del modelo base es MIT segun la model card, pero conviene verificar los terminos de Mistral AI para uso comercial en la model card original.
- Hardware validado exclusivamente en AMD Strix Halo; no hay evidencia de funcionamiento en otras GPUs.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos se descargan por separado o que el tamano no se ha contabilizado correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom
- Modelo base GGUF: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50177251045

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con este proyecto; se han descartado.
