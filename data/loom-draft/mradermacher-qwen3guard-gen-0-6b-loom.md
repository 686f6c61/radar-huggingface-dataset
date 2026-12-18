# loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom

## Resumen

`loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom` es un paquete de ejecucion para la plataforma Loom (runtime de inferencia sobre GPUs AMD, parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3Guard-Gen-0.6B.Q4_K_M.gguf` de mradermacher, a su vez una cuantizacion Q4_K_M del modelo Qwen3Guard-Gen-0.6B de Qwen (Alibaba). No es un modelo entrenado desde cero, sino una conversion del checkpoint GGUF a programas `.loom` y una tarjeta `model.json` generados con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso.

El modelo subyacente, Qwen3Guard-Gen-0.6B, es un modelo de ~0,6 mil millones de parametros orientado a la moderacion y clasificacion de contenido (guardrail), con una ventana de contexto de 32.768 tokens por peticion y un limite de salida de 4.096 tokens. Su relevancia practica radica en que permite desplegar un filtro de seguridad local y ligero sobre hardware AMD (especificamente el Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante una API compatible con OpenAI (`/v1/chat/completions`).

Es importante senalar que se trata de un paquete en estado de borrador: el runtime publicado `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3Guard-Gen, modelo generativo de guardrail; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 0,6B (segun nombre del checkpoint `Qwen3Guard-Gen-0.6B`) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF), empaquetado en formato Loom |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) convertido a programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Tool calling | no aplicable |
| Razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no aplicable |
| Entrada/salida de audio | no aplicable |
| Muestreo | no determinado |
| Hardware objetivo | AMD Strix Halo (gfx1151) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3Guard-Gen-0.6B mas alla de su naturaleza de transformer generativo de ~0,6B parametros. Tampoco se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se indica que el checkpoint GGUF de origen es `mradermacher/Qwen3Guard-Gen-0.6B-GGUF` (revision `2a59799`), cuantizado en Q4_K_M.

La innovacion tecnica de este paquete concreto no reside en el modelo, sino en el runtime: `loom-port` genera programas `.loom` y pesos `weights.loom` a partir del GGUF sin modificar, junto con `model.json`, `tokenizer.json` y `llm_config.json`. El paquete expone una API compatible con OpenAI y permite configurar el modo de espera activa de la GPU (`completion_spin_ns=4294967295`) y el respaldo de memoria fijo (`--pool_backing=fixed`). Las puertas de correccion previstas (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) estan definidas pero sin mediciones registradas sobre Strix Halo.

## Capacidades

- Generacion de texto y clasificacion de contenido orientada a moderacion (guardrail), segun la naturaleza de Qwen3Guard-Gen.
- API compatible con OpenAI (`/v1/chat/completions`) con un maximo de 4.096 tokens de salida por peticion.
- Ventana de contexto de 32.768 tokens por peticion.
- Tool calling: no aplicable segun la model card.
- Agentes y razonamiento multi-paso: no determinado (la capacidad de thinking figura como "not determined").
- Capacidades multilingues: no disponible.
- Vision, audio y decodificacion especulativa: no aplicables.
- Concurrencia limitada a 1 peticion simultanea.
- Muestreo (temperatura, top_k, semilla, penalizaciones): no determinado.

## Casos de uso

- Moderacion de contenido en linea: el modelo puede actuar como filtro local de entradas y salidas de usuario en un servicio de chat, aprovechando su ventana de 32.768 tokens para evaluar conversaciones completas o documentos largos sin enviar datos a la nube.
- Filtrado previo a un LLM generativo: situado delante de un modelo mayor, Qwen3Guard-Gen-0.6B clasifica la peticion entrante y evita invocar al modelo principal cuando el contenido es inapropiado, reduciendo coste y exposicion.
- Despliegue en hardware AMD de sobremesa: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante `loom-serve` o Lemonade, lo que permite montar un guardrail de bajo consumo en una estacion de trabajo sin GPU NVIDIA.
- Evaluacion de pipelines de seguridad en entornos de desarrollo: al exponer una API estilo OpenAI, puede integrarse en pruebas automatizadas de moderacion (por ejemplo, suites de prompts adversarios) ejecutadas localmente.
- Prototipado de guardrails en investigacion: investigadores que necesiten un clasificador de seguridad pequeno y reproducible sobre ROCm pueden usar el paquete como referencia de ejecucion de GGUF en Loom.
- Filtrado de documentos largos: con 32.768 tokens de contexto, puede revisar informes o hilos de conversacion extensos en una sola peticion, algo relevante para auditoria de contenido.
- Banco de pruebas de runtime: sirve como caso de prueba para validar la fidelidad numerica de Loom frente a llama.cpp (puertas `golden`, `compare`, `kl`) una vez se publiquen las mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp sobre Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (0,6B parametros en Q4_K_M, aproximadamente 0,4-0,5 GB de pesos) mas la cache KV para 32.768 tokens, el consumo deberia ser de pocos GB, pero no se ha publicado una cifra medida.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a ROCm/hrx-system y no se menciona soporte para NVIDIA ni para GPUs AMD de escritorio convencionales.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom`). Se advierte que `hrx-loom 0.3.0` y Lemonade publicados todavia no pueden servir estos programas y que es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput estimados: no disponibles (sin mediciones registradas).
- Concurrencia: 1 peticion concurrente.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo empaquetado, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-0.6B (Loom, este paquete) | 0,6B | 32.768 tokens | MIT | `.loom` sobre ROCm/hrx-system | Borrador; sin mediciones sobre Strix Halo |
| Qwen3Guard-Gen-0.6B GGUF (mradermacher) | 0,6B | 32.768 tokens | MIT | GGUF (Q4_K_M) | Checkpoint de origen; ejecutable con llama.cpp |
| Modelos de guardrail de otros proveedores | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparables |

En la informacion disponible no se identifican alternativas concretas de la misma categoria con datos verificables; cualquier comparacion de rendimiento frente a otros modelos de moderacion requeriria mediciones que no se han publicado.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` commit `c78994a957` y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones de correccion: ninguna de las puertas (fidelidad frente a llama.cpp, consistencia, muestreo, logits, etc.) tiene ejecucion registrada sobre Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la referencia.
- Sin datos de rendimiento: no hay cifras de latencia ni throughput frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Tool calling, vision, audio y decodificacion especulativa no son aplicables; el modo de razonamiento y el muestreo figuran como "no determinados".
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificar.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion proporcionada; al tratarse de un modelo de guardrail, conviene validar falsos positivos y negativos en el dominio de despliegue.
- Licencia MIT declarada en la model card, pero el modelo base y el checkpoint de origen deben verificarse por separado antes de uso comercial en produccion.
- Hardware: solo se menciona Strix Halo (gfx1151); no hay soporte documentado para otras GPU.
- El repo ocupa 0,0 GB segun los metadatos de Hugging Face y tiene 53 descargas y 0 likes, lo que indica un uso muy incipiente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3Guard-Gen-0.6B-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
