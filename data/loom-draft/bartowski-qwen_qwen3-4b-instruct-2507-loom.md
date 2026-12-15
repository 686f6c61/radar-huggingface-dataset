# loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente a partir del checkpoint GGUF `Qwen_Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de bartowski, que a su vez es una cuantizacion Q4_K_M del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen. El paquete lo publica el usuario `loom-draft` y se dirige al runtime Loom sobre GPUs AMD (en concreto, el APU Strix Halo / gfx1151), con el objetivo de servir el modelo mediante una API compatible con OpenAI.

No es un modelo entrenado ni afinado: es un artefacto de portabilidad que traduce el GGUF original a programas Loom generados con `loom-port` (sin intervencion de un LLM en el bucle) y lo empaqueta con su tokenizador y su configuracion. Su relevancia es de infraestructura: permite ejecutar un modelo de 4B cuantizado en hardware AMD con un runtime nativo distinto de llama.cpp, exponiendo `/v1/chat/completions` con 40.960 tokens de contexto por peticion.

El estado del paquete es de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y de que las mediciones de rendimiento y las puertas de correccion en Strix Halo no se han vuelto a medir. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-4B-Instruct-2507; artefacto de despliegue Loom sobre GGUF) |
| Parametros totales | no disponible (el nombre del checkpoint indica 4B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Checkpoint de origen | `bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF` @ `ae44f08` |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: hereda la del checkpoint Qwen3-4B-Instruct-2507 en cuantizacion Q4_K_M y la traduce a programas Loom generados por `loom-port`. La informacion disponible no detalla el numero de capas, dimensiones, cabezas de atencion ni el esquema de atencion del modelo base, por lo que esos datos figuran como no disponibles. Tampoco se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO: corresponden al modelo Qwen original, no a este artefacto.

La innovacion tecnica relevante es el propio pipeline de portabilidad: `loom-port` genera kernels y programas `.loom` a partir del GGUF y de `llm_config.json`, y el runtime `loom-serve` los ejecuta sobre `amdgpu://` con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La tarjeta incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, `decision`) pensadas para verificar equivalencia frente a llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y prompts extensos.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling / function calling: estado "not determined" en la tarjeta; existe una puerta de correccion `agent` para bucles multi-turno con llamadas a herramientas, pero sin medicion registrada.
- Razonamiento / modo thinking: estado "not determined"; el paquete no expone "effort" de razonamiento (marcado como no aplicable).
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos de decenas de miles de tokens sin trocear el texto.
- Prototipado de aplicaciones de chat sobre hardware AMD: util para equipos que quieren validar flujos de inferencia en GPU AMD con un runtime distinto de llama.cpp antes de pasar a produccion.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenadas para medir la fidelidad de Loom frente a llama.cpp token a token, por lo que el paquete sirve como banco de pruebas de la calidad numerica del port.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom` esta previsto para gestores de modelos locales, aunque el autor advierte de que la version publicada de Lemonade aun no puede servir este paquete.
- Inferencia de un solo usuario en estacion de trabajo: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, encaja en escenarios de asistente personal o automatizacion por lotes secuencial, no en servicios multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint de origen es Q4_K_M de un modelo de 4B, y el runtime admite `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las etiquetas y la seccion de rendimiento de la tarjeta.
- Cabe en GPU de consumo: si, en APUs AMD con memoria unificada como Strix Halo; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como gestor. El autor indica que, hasta que una release de `hrx-loom` incluya la revision `4804a0259e`, hay que compilar `loom-serve` desde el commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de repetir.
- Concurrencia efectiva: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom` | 4B (segun nombre del checkpoint) | 40.960 tokens por peticion | Loom (`.loom`, `weights.loom`) sobre GGUF Q4_K_M | MIT | Borrador; runtime Loom sobre AMD; sin mediciones |
| `bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF` | 4B | no disponible | GGUF | MIT (heredada) | Checkpoint de origen, ejecutable con llama.cpp |
| Qwen3-4B-Instruct-2507 (modelo original) | 4B | no disponible | safetensors | no disponible en la informacion proporcionada | Modelo base del que deriva la cuantizacion |

La comparativa se limita a estos tres artefactos porque la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes ni cifras de rendimiento que permitan contrastar calidad.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; una puerta sin ejecucion registrada no aporta evidencia.
- Rendimiento no medido en Strix Halo: no hay cifras de latencia ni throughput para este paquete.
- Tool calling y modo thinking sin determinar: la tarjeta marca ambos como "not determined", por lo que no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion: no es adecuado para servicios multiusuario sin escalado horizontal.
- Salida maxima de 4.096 tokens: puede resultar insuficiente para generaciones largas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para este paquete; son los inherentes al modelo Qwen3-4B-Instruct-2507 cuantizado en Q4_K_M, y la cuantizacion puede degradar la precision numerica.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT declarada en la tarjeta, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 antes de uso comercial.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB en el momento de la consulta: senal de que el artefacto no esta validado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
