# loom-draft/DavidAU-Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF`, publicado por DavidAU. El paquete lo firma el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (commit `c78994a957`), compilada contra ROCm/hrx-system `4804a0259e`, sin intervención de un LLM en el proceso de generación.

El objetivo es ejecutar ese GGUF cuantizado en Q4_K_M sobre hardware AMD, en concreto APUs Strix Halo (gfx1151), mediante el runtime Loom y su servidor `loom-serve`, que expone una API compatible con `/v1/chat/completions` de OpenAI. El paquete fija un contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una concurrencia de 1 petición simultánea.

Su relevancia es acotada y experimental: es un runtime en estado de borrador (las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo) y las mediciones de rendimiento y las pruebas de corrección frente a llama.cpp en Strix Halo aparecen como "not yet re-measured". El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el nombre del checkpoint base indica Qwen3.5 y el sufijo MTP sugiere multi-token prediction, sin confirmar) |
| Parametros totales | no disponible (el nombre del checkpoint base indica 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`program/*.loom`, `weights.loom`) con `model.json` y `tokenizer.json` |
| Modelo base | DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la soporta) |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable |
| Reasoning effort | no aplicable |
| Entrada/salida de audio | no aplicable |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO u otros) del checkpoint base. Lo unico deducible del nombre del repositorio es que deriva de un modelo Qwen3.5 de 9B afinado por DavidAU con las etiquetas "The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP", lo que apunta a un fine-tune orientado a eliminar filtros de contenido y a un posible mecanismo de multi-token prediction (MTP), sin que ninguno de esos extremos este documentado en la informacion disponible.

La innovacion tecnica de este paquete concreto no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` con kernels generados para AMD, y `loom-serve` los ejecuta con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) pensadas para comparar la salida token a token con llama.cpp sobre el mismo GGUF, pero ninguna tiene medicion registrada en Strix Halo.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling: estado "not determined" en la model card; no hay evidencia de que funcione en este paquete.
- Razonamiento / modo thinking: estado "not determined"; el paquete no declara soporte de etiquetas think.
- Decodificacion especulativa: no aplicable en este runtime.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Audio: no aplicable.
- Sampling: estado "not determined" (temperatura, top_k, semilla y penalizaciones sin verificar).
- Multilingue: no disponible; no se declaran idiomas soportados.
- Concurrencia: 1 peticion simultanea, lo que descarta cargas de servidor con paralelismo real.

## Casos de uso

- Pruebas de integracion de Loom en Strix Halo: el paquete sirve para validar el pipeline `loom-fetch` + `loom-serve` sobre una APU AMD Ryzen AI Max+ 395 con gfx1151, comprobando que el modelo carga, responde y respeta el limite de 40.960 tokens antes de adoptar el runtime en produccion.
- Evaluacion comparativa de kernels generados: al incluir puertas de correccion contra llama.cpp (`golden`, `compare`, `kl`), es util para medir la fidelidad numerica de los kernels `.loom` frente a la implementacion de referencia sobre el mismo GGUF Q4_K_M.
- Asistente local de un solo usuario: con concurrencia 1 y contexto de 40.960 tokens, encaja en un escritorio o estacion de trabajo con APU AMD para tareas de redaccion, resumen de documentos largos y chat tecnico sin dependencia de la nube.
- Experimentacion con modelos sin censura: el checkpoint base esta afinado para reducir rechazos, por lo que el paquete interesa a investigadores que estudian comportamiento de modelos "uncensored" y su estabilidad bajo cuantizacion Q4_K_M.
- Banco de pruebas de cuantizacion: permite comparar la calidad de Q4_K_M frente a otras cuantizaciones del mismo checkpoint base usando la misma API y el mismo tokenizador.
- Prototipado de agentes en un solo hilo: aunque el tool calling no esta determinado, la API OpenAI permite conectar clientes que esperan ese contrato y comprobar empiricamente si el modelo emite llamadas validas en un bucle de un solo turno concurrente.
- Docencia y demostraciones: al instalarse con `pipx install "hrx-loom[hf]==0.3.0"` y arrancarse con un solo comando, sirve para mostrar inferencia local en GPU AMD en talleres y laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada. Tampoco hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del checkpoint base (9B) y la cuantizacion Q4_K_M, el peso ronda los 5-6 GB, a lo que hay que sumar el pool de memoria fijado con `--pool_backing=fixed` y la cache KV para 40.960 tokens; la cifra exacta no aparece en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo seleccionado mediante `--device=amdgpu://`.
- Otras GPU: no disponible; el paquete esta generado contra ROCm/hrx-system y no se documenta soporte para NVIDIA ni para GPUs consumer AMD de escritorio.
- Cabe en GPU consumer: no disponible; el unico hardware mencionado es una APU con memoria unificada.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade mediante `lemonade pull`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; el GGUF original si podria usarse con llama.cpp, pero no es lo que distribuye este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 9B (segun nombre del base) | 40.960 tokens | Loom (`.loom`) | MIT | Borrador, sin mediciones |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF | 9B (segun nombre) | no disponible | GGUF | MIT (segun este repo) | Publicado por el autor del fine-tune |
| llama.cpp sobre el mismo GGUF | 9B (segun nombre) | no disponible | GGUF | MIT | Runtime de referencia usado en las puertas de correccion |

No se dispone de datos de rendimiento de ninguno de los tres, por lo que la comparativa se limita a formato, licencia y estado de disponibilidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con un commit concreto de loom-port y no los sirven las versiones publicadas de hrx-loom 0.3.0 ni Lemonade; requiere compilacion manual.
- Sin evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) tiene medicion registrada en Strix Halo, por lo que no hay garantia de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para este paquete.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y sampling figuran como "not determined".
- Sin soporte de imagen: Loom no admite entrada de imagen aunque el modelo upstream si la soporta.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, lo que restringe su uso en servidores con carga concurrente.
- Modelo base "uncensored": el checkpoint de origen esta afinado para reducir rechazos, con el riesgo asociado de generar contenido inapropiado o no fiable; no se documentan sesgos concretos.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados para este paquete ni para el checkpoint base en la informacion disponible.
- Idiomas: no se declaran idiomas soportados.
- Licencia MIT declarada en este repositorio, pero la licencia y las condiciones del checkpoint base no se detallan aqui; conviene verificarlas antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes y tamano de 0,0 GB en la consulta: puede tratarse de un paquete incompleto o de un borrador no verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
