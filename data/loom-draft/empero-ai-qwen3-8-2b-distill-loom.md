# loom-draft/empero-ai-Qwen3.8-2B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-2B-Distill-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Qwen3.8-2B-Q4_K_M.gguf` de `empero-ai/Qwen3.8-2B-Distill-GGUF` (cuantizacion Q4_K_M, 2.000 millones de parametros nominales) en forma de programas `.loom` y una tarjeta `model.json` generados con la herramienta `loom-port` (commit `40c6eb6cf9`, sin LLM en el bucle de generacion) contra `ROCm/hrx-system` `4804a0259e`.

El objetivo es ejecutar el modelo sobre GPUs AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151), sirviendo una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. El paquete es un borrador de runtime: la version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo, y hace falta compilar `loom-serve` desde el mismo commit de `loom-port`.

Su relevancia es acotada pero concreta: documenta el estado experimental del ecosistema Loom para inferencia local en hardware AMD con grafica integrada, con limites declarados de contexto (40.960 tokens por peticion), concurrencia (1 peticion simultanea) y salida maxima (4.096 tokens). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base Qwen3.8-2B-Distill; no se detalla en la model card) |
| Parametros totales | 2B nominales (según el nombre del checkpoint base; no confirmado en la card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Backend | Loom sobre `ROCm/hrx-system` (AMD gfx1151 / Strix Halo) |
| Version de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos de numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del checkpoint. Toda la informacion tecnica disponible se refiere al empaquetado para el runtime Loom.

El paquete se genera con `loom-port` a partir del GGUF `Qwen3.8-2B-Q4_K_M.gguf` (revision `f4f7358` del repositorio base), produciendo kernels y programas `.loom` junto con `tokenizer.json`, `llm_config.json` e `info.json`. El runtime `loom-serve` expone un servidor HTTP con API estilo OpenAI; se recomienda `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa ni "reasoning effort" (marcados como no aplicables en la tabla de caracteristicas).

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con mensajes en formato chat.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no hay control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta generado especificamente para gfx1151 y permite servir el modelo en un SoC con grafica integrada, sin GPU discreta, usando `loom-serve` o Lemonade una vez disponible el runtime compatible.
- Evaluacion del runtime Loom frente a llama.cpp: la tarjeta define gates de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`) que permiten comparar token a token y distribuciones de probabilidad contra la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o consultar documentos de 1k a 32k tokens, el rango que cubren los gates `golden` y `kl`.
- Prototipos de asistentes conversacionales con API compatible con OpenAI: al exponer `/v1/chat/completions`, los clientes existentes (SDKs de OpenAI, frameworks de agentes) pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Banco de pruebas de cuantizacion Q4_K_M en AMD: util para medir el impacto de la cuantizacion de 4 bits en calidad y rendimiento sobre hardware AMD frente a otras plataformas.
- Integracion en pipelines de desarrollo con Lemonade: una vez publicada una version de `hrx-loom` que incluya la revision necesaria, `lemonade pull` permite desplegar el modelo como servicio local gestionado.
- Validacion de agentes multi-turno con tool calling: el gate `agent` y `agent_think_off` estan disenados para comprobar el renderizado exacto de prompts, la reutilizacion de historial y la validez de las llamadas a herramientas, aunque en esta tarjeta aun no hay medidas registradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las medidas de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todos los gates de correccion aparecen como "not yet re-measured".

| Gate | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | no medido |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs, prompts cortos y documentos de 1k-32k | no medido |
| `compare` | Salida greedy frente a llama.cpp token a token | no medido |
| `kl` | Distancia de las probabilidades de siguiente palabra respecto a la matematica exacta del modelo (ejecucion f32) | no medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no medido |
| `consistency` | Peticiones concurrentes frente a ejecuciones individuales | no medido |
| `spec` | Decodificacion especulativa activada frente a desactivada | no medido |
| `agent` | Bucle multi-turno de tool calling frente a llama.cpp | no medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no medido |
| `sampling` | Comportamiento de temperature, top_k, seed y penalizaciones | no medido |
| `logits` | Lectura de logits en host (`llm.logits`) | no medido |
| `decision` | Respuestas de decision (choice, score, probabilidades) frente a llama.cpp | no medido |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 2B en Q4_K_M ocupa del orden de 1,5-2 GB de pesos, pero la card no publica el consumo de memoria del pool de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU compatibles.
- GPU consumer: el paquete esta pensado para grafica integrada AMD (Strix Halo); no hay datos para RTX 4090, A100 ni H100, y el backend es ROCm/hrx-system, no CUDA.
- Despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade mediante `lemonade pull loom-draft/empero-ai-Qwen3.8-2B-Distill-loom`. La version publicada `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia.
- Descarga de pesos: `loom-fetch huggingface:loom-draft/empero-ai-Qwen3.8-2B-Distill-loom:chat --output=Qwen3.8-2B`.
- Latencia y throughput: no disponibles (las medidas de rendimiento no se han vuelto a medir).
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. La unica referencia directa es el propio checkpoint base y la implementacion de llama.cpp sobre el mismo GGUF, que la tarjeta usa como referencia de correccion pero sin valores numericos registrados.

| Modelo / runtime | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-2B-Distill-loom` | 2B nominales | 40.960 tokens | MIT | Borrador de runtime, sin medidas |
| `empero-ai/Qwen3.8-2B-Distill-GGUF` (base) | 2B nominales | no disponible | no disponible en la informacion | Publicado en Hugging Face |
| llama.cpp sobre el mismo GGUF | 2B nominales | no disponible | MIT (del paquete) | Referencia de correccion de los gates |

## Limitaciones y advertencias

- Es un borrador de runtime: los programas provienen de un commit concreto de `loom-port` y no funcionan con `hrx-loom 0.3.0` ni con Lemonade en su version publicada; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todos los gates aparecen como no medidos, por lo que no hay garantia publicada de que la salida coincida con llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con multiples usuarios.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para generaciones muy largas.
- Sin vision en Loom: el modelo upstream soporta entrada de imagen, pero el runtime no.
- Tool calling, modo thinking y muestreo sin determinar: no se puede asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles: no hay confirmacion de cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo de 2B destilado, cabe esperar menor fiabilidad en tareas de razonamiento complejo, pero no hay datos que lo respalden.
- Licencia MIT declarada en la tarjeta, pero la licencia del checkpoint base no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El repositorio no registra descargas ni likes y ocupa 0,0 GB, lo que sugiere que los artefactos pueden no estar completos o ser recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-2B-Distill-loom
- Checkpoint base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
