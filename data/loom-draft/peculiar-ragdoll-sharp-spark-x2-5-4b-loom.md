# loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom

## Resumen

Sharp-Spark-X2.5-4B-loom es un paquete de ejecucion en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF` (concretamente la cuantizacion `Q4_K_XL.gguf`). El autor del paquete es `loom-draft`, que lo publica bajo licencia MIT. No es un modelo entrenado de nuevo: es un artefacto de portabilidad que traduce el grafo del modelo a programas ejecutables por el runtime Loom de ROCm (proyecto `hrx-system`), orientado a aceleradores AMD, en concreto Strix Halo.

El modelo subyacente tiene 4B de parametros y esta pensado para inferencia local en hardware AMD de gama integrada o de escritorio con memoria unificada. Su relevancia es de infraestructura mas que de investigacion: permite servir un GGUF de 4B con API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`, sin depender de llama.cpp, con ventajas medidas en prefill (procesado de prompt) y desventajas en decode (generacion token a token).

El paquete se publica como borrador de runtime: requiere un `loom-serve` compilado desde un commit concreto de `loom-port`, y la version publicada de `hrx-loom` 0.3.0 no puede servirlo todavia. Ademas, las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del checkpoint base; no detallada en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Vision / audio | no aplicable |
| Decodificacion especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF` mas alla de su nombre, tamano (4B) y cuantizacion GGUF Q4_K_XL. No hay datos sobre numero de capas, dimensiones de atencion, tipo de atencion, composicion del dataset de entrenamiento, numero de tokens vistos ni si se aplico RLHF, DPO o alguna fase de ajuste por preferencias.

Lo que si esta documentado es la capa de ejecucion: `loom-port` (generador sin LLM en el bucle) compila el grafo del GGUF a programas `.loom` para el runtime `hrx-loom` de ROCm. El paquete expone un preset con `max_tokens` de 4.096, contexto de 40.960 tokens y un unico slot de concurrencia. El autor recomienda dos opciones de arranque: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). Las mediciones de rendimiento se hicieron con la espera activa.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, lo que permite documentos largos y conversaciones multi-turno extensas.
- Capacidad de prefill sobre documentos de hasta 32k tokens, con rendimiento medido de 1.907,5 tok/s a 32k y 2.505,3 tok/s a 8k en Strix Halo.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; reasoning effort no aplicable.
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingues: no disponibles.
- Vision y audio: no aplicables.
- Decodificacion especulativa: no aplicable para este checkpoint.

## Casos de uso

- Servicio local de chat en equipos con APU AMD Strix Halo: el paquete se despliega con `loom-serve` o con Lemonade (`lemonade pull loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom`) y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin reescribir integraciones.
- Procesado de documentos largos: con 40.960 tokens de contexto y un prefill de 1.907,5 tok/s a 32k, el modelo es adecuado para resumir, extraer y responder preguntas sobre contratos, informes o expedientes que caben en una sola ventana.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye mediciones frente a llama.cpp ROCm b1411 con el mismo GGUF, mismo runner y mismos prompts, por lo que sirve como banco de pruebas reproducible para medir el impacto de Loom en prefill (+29 % a +42 %) y decode (-22 % a -33 %).
- Prototipado de asistentes de codigo en local: un modelo de 4B cuantizado a Q4_K_XL cabe en memoria unificada de APU y permite autocompletado y explicacion de fragmentos sin salida a la nube; conviene validar antes la calidad en codigo, no documentada.
- Backend de pruebas para pipelines que consumen la API OpenAI: al respetar `/v1/chat/completions`, se puede sustituir el endpoint en tests de integracion y CI sin cambiar el codigo cliente.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su inclusion en productos internos y distribuciones, siempre que se respete la licencia del checkpoint base.
- Investigacion sobre portabilidad de grafos GGUF a runtimes alternativos: el artefacto documenta el flujo `loom-port` y permite estudiar la fidelidad numerica frente a llama.cpp, aunque las puertas de correccion aun no tienen evidencia publicada.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D04), limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 45,4 | -33 % |
| Decode tok/s, contexto 2k | 44,2 | -29 % |
| Decode tok/s, contexto 32k | 35,6 | -22 % |
| Prefill tok/s, documento 1k | 2.414,5 | +42 % |
| Prefill tok/s, documento 2k | 2.463,4 | +36 % |
| Prefill tok/s, documento 8k | 2.505,3 | +36 % |
| Prefill tok/s, documento 16k | 2.170,1 | +29 % |
| Prefill tok/s, documento 32k | 1.907,5 | +34 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: valores medianos de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion del 2026-12-18. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un checkpoint de 4B en Q4_K_XL ocupa del orden de 2,5-3 GB de pesos, mas la memoria del pool de ejecucion, que con `--pool_backing=fixed` se reserva por adelantado.
- GPU objetivo: AMD Strix Halo (memoria unificada), validado en runners AMD DevLab Dispatch con limite de 85 W. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay validacion publicada en GPUs consumer NVIDIA o AMD discretas; el paquete esta orientado a `amdgpu://` con el runtime ROCm.
- Despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull ...`). La version publicada `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia.
- Latencia y throughput: decode de 45,4 tok/s con prompt corto y 35,6 tok/s a 32k de contexto; prefill entre 1.907,5 y 2.505,3 tok/s segun longitud del documento. Concurrencia limitada a 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sharp-Spark-X2.5-4B-loom (Loom) | 4B | 40.960 | Prefill 1.907-2.505 tok/s; decode 35,6-45,4 tok/s en Strix Halo | MIT | Paquete `.loom` en Hugging Face; runtime en borrador |
| Sharp-Spark-X2.5-4B-GGUF (llama.cpp) | 4B | 65.536 en la configuracion medida (`-c 65536`) | Referencia del benchmark; supera a Loom en decode entre un 22 % y un 33 % | no disponible en la informacion | GGUF publico en Hugging Face |
| Otros modelos de 4B cuantizados en GGUF | 4B | variable | no disponible | variable | amplia disponibilidad en llama.cpp, Ollama y vLLM |

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo base con alternativas de su misma categoria.

## Limitaciones y advertencias

- Paquete en estado de borrador de runtime: `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit indicado.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp ni de fidelidad numerica frente a la matematica exacta del modelo.
- Decode mas lento que llama.cpp entre un 22 % y un 33 %; la ventaja de Loom se concentra en prefill.
- Concurrencia de una sola peticion y limite de 4.096 tokens de salida por defecto.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinados": no deben asumirse en produccion sin validacion propia.
- Sin soporte de vision ni audio.
- Idiomas soportados no documentados; no hay evaluacion multilingue publicada.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- La licencia MIT cubre el paquete Loom; la licencia del checkpoint base figura como MIT en los metadatos, pero no se detallan restricciones adicionales.
- Mediciones realizadas en runners Strix Halo que varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- La busqueda web no devolvio informacion relevante sobre este modelo: los resultados corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, sin relacion con el proyecto.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/peculiar-ragdoll-Sharp-Spark-X2.5-4B-loom
- Checkpoint base: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.5-4B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50222819388
