# loom-draft/prithivMLmods-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/prithivMLmods-Qwen4-35B-A3B-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `prithivMLmods/Qwen4-35B-A3B-GGUF`, en concreto la cuantizacion `Qwen4-35B-A3B.Q5_K_S.gguf`. Lo publica el usuario `loom-draft` y esta orientado a la ejecucion del modelo sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves del runtime `hrx-loom`/`loom-serve` y del ecosistema Loom.

El modelo subyacente es un Qwen4 de 35B parametros totales con 3B activos (arquitectura Mixture of Experts, segun la nomenclatura A3B), cuantizado en Q5_K_S. El paquete no es un fine-tune del modelo: es una traduccion del GGUF a programas Loom generada por `loom-port` sin bucle de LLM. Su interes es que permite servir el checkpoint en hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con un limite de 40.960 tokens de contexto por peticion y 4.096 tokens de salida maxima.

La relevancia es acotada y experimental: la propia tarjeta advierte de que se trata de un runtime en borrador, que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que las mediciones de rendimiento y las compuertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun la nomenclatura del modelo base Qwen4-35B-A3B; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q5_K_S (GGUF); el paquete Loom solo incluye esta cuantizacion |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen4-35B-A3B.Q5_K_S.gguf`) convertido a programas `.loom` (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Version de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en el que se activan unos 3.000 millones de parametros por token de los 35.000 millones totales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF, DPO) ni innovaciones tecnicas concretas del modelo base, porque la tarjeta del paquete Loom no las detalla.

El paquete Loom en si no entrena nada: `loom-port` (commit `c78994a957`) traduce el GGUF `Q5_K_S` a programas `.loom` compilados contra `ROCm/hrx-system` (`4804a0259e`) con backports del runtime. La generacion se hizo solo con el generador, sin LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros origen, `info.json` con mediciones y evidencia de compuertas, y `REPORT.md` con el metodo de medida. Las compuertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Tool calling / function calling: estado "not determined"; la compuerta `agent` de bucle multi-turno con herramientas no se ha vuelto a medir.
- Razonamiento multi-paso y agentes: no verificado en este paquete.
- Capacidades multilingues: no disponibles; el modelo base no declara idiomas en esta tarjeta.
- Vision: no soportada por Loom en este paquete, aunque el modelo upstream si la tiene. La compuerta `vision` no se ha vuelto a medir.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "not determined".
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin adaptadores. Es adecuado porque evita depender de CUDA y aprovecha la GPU integrada AMD.
- Prototipado de aplicaciones de chat con contexto largo: los 40.960 tokens por peticion permiten pegar documentos extensos o historiales largos en una sola llamada, util para resumenes y preguntas sobre documentos en un entorno de desarrollo local.
- Evaluacion comparativa de runtimes AMD: el paquete esta pensado para medir Loom frente a llama.cpp sobre el mismo GGUF; sirve para equipos que quieran validar rendimiento y correccion de `hrx-loom` en gfx1151 antes de adoptarlo.
- Integracion en Lemonade: la tarjeta indica `lemonade pull loom-draft/prithivMLmods-Qwen4-35B-A3B-loom`, por lo que encaja en flujos de trabajo que ya usan Lemonade como gestor de modelos locales, aunque con la advertencia de que la version publicada aun no puede servirlo.
- Generacion de codigo y texto en entornos sin GPU NVIDIA: al ser un MoE de 3B activos cuantizado en Q5_K_S, el coste por token es bajo frente a un denso de 35B; es util para autocompletado y generacion de texto en una maquina de escritorio con GPU AMD.
- Servicio de inferencia experimental en un pipeline de CI: con `loom-fetch` y `loom-serve` se puede levantar un endpoint efimero para pruebas de integracion de clientes que consumen la API de chat completions, siempre que se acepte la falta de evidencia en las compuertas de correccion.
- Analisis de documentos de hasta 32k tokens: las compuertas `golden` y `kl` del proyecto se definen sobre documentos de 1k-32k tokens, lo que indica que ese rango es el objetivo de validacion del runtime para tareas de lectura y respuesta sobre textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las compuertas de correccion aparecen sin medicion registrada. Tampoco hay datos de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un GGUF Q5_K_S de un modelo de 35B parametros ocupa del orden de 24-26 GB en pesos; el paquete no publica la cifra exacta ni el consumo del pool de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete esta generado contra `ROCm/hrx-system` y usa `--device=amdgpu://`.
- GPU NVIDIA: no soportada por este paquete, que es especifico de AMD.
- Cabe en GPU de consumo: si, en el caso de Strix Halo con memoria unificada; no hay datos para otras GPU de consumo.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` o compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar, y Lemonade mediante `lemonade pull`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Ajustes recomendados por la tarjeta: `--pool_backing=fixed` para reservar el pool de memoria por adelantado y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/prithivMLmods-Qwen4-35B-A3B-loom | 35B totales, 3B activos | 40.960 tokens por peticion | Loom (`.loom`), `loom-serve` / Lemonade | MIT | Publicado en HF, runtime en borrador |
| prithivMLmods/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | No disponible en esta ficha | GGUF (Q5_K_S y otras) | MIT (heredada) | Publicado en HF |
| Qwen4-35B-A3B (modelo upstream) | 35B totales, 3B activos | No disponible en esta ficha | Pesos originales | No disponible en esta ficha | No disponible en esta ficha |

La comparativa se limita al propio linaje del modelo porque la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes. Frente al GGUF de origen, el paquete Loom anade un runtime especifico para AMD y una API compatible con OpenAI, pero pierde la vision y no tiene mediciones de rendimiento ni de correccion.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `c78994a957` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: todas las compuertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay garantia registrada de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Vision no soportada por Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento y modo thinking sin determinar; no se recomienda su uso en produccion para flujos de agentes hasta que se midan las compuertas correspondientes.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Limite de 4.096 tokens de salida por peticion y 40.960 tokens de contexto, fijados por el preset.
- Idiomas soportados no disponibles; no hay evidencia de calidad multilingue en este paquete.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo de 35B con 3B activos, cabe esperar el comportamiento tipico de un MoE de ese tamano, pero no hay datos que lo respalden aqui.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base antes de uso comercial, ya que no se detalla en la informacion proporcionada.
- Dependencia de hardware AMD: no funciona en GPU NVIDIA ni en CPU segun la documentacion del paquete.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con pocos nucleos puede afectar al resto de procesos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/prithivMLmods-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
