# loom-draft/MaziyarPanahi-Qwen3-4B-loom

## Resumen

MaziyarPanahi-Qwen3-4B-loom es un paquete de inferencia para el runtime AMD Loom, publicado por el usuario loom-draft, que empaqueta el checkpoint GGUF Qwen3-4B en cuantizacion Q4_K_M (procedente de MaziyarPanahi/Qwen3-4B-GGUF) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tuning: es una portabilidad del GGUF original de Qwen3-4B al formato de ejecucion de Loom, generada con la herramienta loom-port (sin LLM en el bucle) contra ROCm/hrx-system.

El interes practico es la ejecucion de Qwen3-4B sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante un servidor compatible con la API OpenAI (`/v1/chat/completions`). El modelo subyacente es un transformer de 4B parametros de la familia Qwen3, cuantizado a Q4_K_M, con una ventana de contexto anunciada de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida por preset.

La relevancia es acotada: se trata de un paquete en estado draft, con 29 descargas y 0 likes, cuyos programas requieren una revision concreta de hrx-loom (commit `4804a0259e`) que ni la version publicada 0.3.0 ni Lemonade pueden servir todavia. Las mediciones de rendimiento y las puertas de correccion del paquete no estan re-medidas, por lo que debe tratarse como material experimental para evaluar el stack Loom sobre Strix Halo, no como un despliegue listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de atencion y capas no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (heredados del checkpoint base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible (la model card del paquete no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` generados desde GGUF Q4_K_M; incluye `tokenizer.json` y `llm_config.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom (commit `4804a0259e`), backend `amdgpu://` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento propio: reutiliza el checkpoint `Qwen3-4B.Q4_K_M.gguf` de MaziyarPanahi/Qwen3-4B-GGUF (revision `b507d8f`) y lo traduce a programas `.loom` mediante loom-port, un generador que produce kernels y artefactos de ejecucion a partir de la configuracion del modelo (`llm_config.json`) sin intervencion de un LLM. El modelo subyacente es un transformer denso de 4.000 millones de parametros de la familia Qwen3, cuantizado en Q4_K_M, lo que reduce el peso en memoria a aproximadamente 2,5-3 GB frente a los ~8 GB en fp16.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de decodificacion especulativa: la tabla de caracteristicas del paquete marca "speculative decoding" como no aplicable, y "reasoning / thinking" y "tool calling" como no determinados. El paquete si documenta un conjunto de puertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) frente a referencias de llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset `max_tokens`.
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado no determinado en la model card del paquete.
- Razonamiento / modo thinking: estado no determinado en la model card del paquete.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion del stack Loom sobre Strix Halo: el paquete sirve para medir latencia, throughput y correccion de los kernels generados por loom-port en gfx1151 frente a llama.cpp, usando las puertas de `loom-benchmark` (golden, compare, kl, sampling) una vez re-medidas.
- Asistente local de un solo usuario: con 1 peticion concurrente y 40.960 tokens de contexto, encaja en un escritorio con Ryzen AI Max+ 395 para resumir documentos largos o mantener conversaciones extensas sin salir del equipo.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, permite apuntar clientes existentes (SDKs de OpenAI, frameworks de agentes) al runtime local sin cambiar el codigo de cliente, cambiando solo la URL base.
- Generacion de codigo y texto en local: Qwen3-4B es un modelo denso de 4B con cuantizacion Q4_K_M, adecuado para autocompletado y generacion de fragmentos en un entorno de desarrollo sin GPU NVIDIA, siempre que se acepte la falta de garantias de tool calling.
- Analisis de documentos de hasta 40k tokens: la ventana configurada permite cargar contratos, informes o articulos completos en una sola peticion para extraccion de informacion y resumen, con la limitacion de 4.096 tokens de salida.
- Banco de pruebas para desarrolladores de hrx-loom: el paquete es un caso de uso real de los programas generados por loom-port (`c78994a957`) y permite validar la compatibilidad de `loom-serve` construido desde ese commit frente a Lemonade y hrx-loom 0.3.0.
- Comparativa de cuantizaciones Q4_K_M en AMD: sirve para contrastar la calidad de Q4_K_M ejecutado en Loom frente a llama.cpp con el mismo GGUF, usando la puerta `kl` para medir la divergencia de probabilidades del siguiente token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para los pesos en Q4_K_M, mas la memoria del pool de ejecucion; el paquete usa `--pool_backing=fixed`, que reserva el pool por adelantado en lugar de crecer de forma elastica.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://`.
- GPU NVIDIA: no aplicable; el paquete esta generado contra ROCm/hrx-system y su dispositivo es `amdgpu://`.
- Cabe en GPU de consumo: si, en el iGPU Strix Halo; no hay datos para GPUs NVIDIA consumer en este paquete.
- Despliegue: `loom-serve` de hrx-loom (version 0.3.0 o build desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/MaziyarPanahi-Qwen3-4B-loom` (con la salvedad de que Lemonade todavia no puede servir estos programas).
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| MaziyarPanahi-Qwen3-4B-loom | 4B | 40.960 tokens | `.loom` sobre hrx-loom (AMD) | MIT | Draft, 29 descargas, sin mediciones |
| MaziyarPanahi/Qwen3-4B-GGUF | 4B | no disponible en la informacion | GGUF (llama.cpp y derivados) | MIT (heredada) | Checkpoint de origen, ampliamente usado |
| Qwen3-4B (original) | 4B | no disponible en la informacion | safetensors / Transformers | no disponible en la informacion | Modelo base de la familia Qwen3 |

La comparativa se limita a estos tres porque la informacion proporcionada solo cubre el paquete Loom y su checkpoint de origen. Frente al GGUF de MaziyarPanahi, la diferencia no esta en el modelo sino en el runtime: Loom ofrece una API OpenAI y kernels generados para gfx1151, mientras que el GGUF se ejecuta en llama.cpp con soporte mas amplio de hardware y de caracteristicas (tool calling, sampling, decodificacion especulativa) ya validadas. Frente al Qwen3-4B original en safetensors, el paquete Loom sacrifica flexibilidad de entrenamiento y fine-tuning a cambio de un binario de inferencia especifico para AMD.

## Limitaciones y advertencias

- Estado draft: los programas provienen de loom-port `c78994a957` y requieren una revision de hrx-loom (`4804a0259e`) que ni hrx-loom 0.3.0 ni Lemonade pueden servir todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones: todas las puertas de correccion y los resultados de rendimiento en Strix Halo aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Tool calling y modo thinking no determinados: no se debe asumir soporte de function calling ni de razonamiento extendido en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para generaciones muy largas aunque el contexto de entrada sea de 40.960 tokens.
- Sin soporte de imagen ni audio; sin decodificacion especulativa.
- Idiomas soportados no documentados en la model card del paquete; la cobertura linguistica depende del modelo base Qwen3-4B y no esta verificada aqui.
- Riesgo de alucinacion: inherente a un modelo de 4B cuantizado a Q4_K_M; la cuantizacion introduce ademas una divergencia adicional respecto al modelo en fp16 o f32.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base Qwen3-4B no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El paquete incluye `model.json.lock` con hashes sha256 de los ficheros fuente, pero el tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos no estan incluidos en el repo y se obtienen via `loom-fetch`.
- Los resultados de busqueda web devueltos corresponden a productos no relacionados (Loom la herramienta de grabacion de pantalla, Loom la marca de ropa); no aportan informacion tecnica sobre este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-4B-loom
- Checkpoint base: https://huggingface.co/MaziyarPanahi/Qwen3-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
