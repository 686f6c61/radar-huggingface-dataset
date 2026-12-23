# loom-draft/unsloth-Qwen3.5-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-35B-A3B-GGUF`, en su variante `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se apoya en el runtime Loom de ROCm (`hrx-system`) y en la herramienta generadora `loom-port`, que produce los programas sin intervencion de un LLM en el bucle de generacion.

El modelo subyacente es Qwen3.5-35B-A3B, un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El paquete esta orientado a ejecucion local sobre hardware AMD Strix Halo (APU con memoria unificada) y expone una API compatible con OpenAI en `/v1/chat/completions`, con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida en el preset.

La relevancia actual es de nicho pero tecnica: demuestra la portabilidad de un GGUF cuantizado en Q4_K_XL a un runtime alternativo a llama.cpp sobre GPU AMD integrada, con mediciones de rendimiento publicadas frente a llama.cpp ROCm. Es un paquete en estado de borrador (draft runtime): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun la nomenclatura del modelo base (detalle interno no disponible) |
| Parametros totales | 35.000 millones (segun identificador Qwen3.5-35B-A3B) |
| Parametros activos | 3.000 millones (segun identificador A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth); no se listan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); el GGUF de origen es `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` |
| Tamano del repositorio | 0,0 GB reportado por Hugging Face (los pesos no se alojan en el repo) |
| Pipeline declarado | image-text-to-text (heredado del modelo base; Loom no soporta entrada de imagen) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI: `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es Mixture-of-Experts: el identificador `35B-A3B` indica 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, el mecanismo de enrutamiento, la longitud de contexto nativa del modelo original ni la composicion del dataset de entrenamiento. Tampoco hay datos sobre si el entrenamiento incluyo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en el runtime: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`) y se ejecutan con `loom-serve` sobre `amdgpu://`. El paquete usa el GGUF sin modificar, con cuantizacion Q4_K_XL de Unsloth, y el preset aplica `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU). No se emplea decodificacion especulativa en este paquete: la model card indica que el drafter `dflash` clasificado aun no se usa.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: hasta 40.960 tokens de contexto por peticion, con prefill medido hasta 32.000 tokens de documento.
- Generacion de hasta 4.096 tokens de salida por peticion (limite del preset).
- Tool calling / function calling: estado "no determinado" en la model card; no hay evidencia de que funcione en este runtime.
- Razonamiento / modo thinking: estado "no determinado"; el paquete no confirma soporte de etiquetas think.
- Razonamiento multi-paso y uso como agente: no determinado; la concurrencia esta limitada a 1 peticion simultanea.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Entrada de imagen: no soportada por Loom, aunque el modelo base la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable en este paquete.
- Correccion: las puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) figuren como "sin evidencia" en la model card.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta construido especificamente para `amdgpu://` sobre Strix Halo con 85 W de limite de potencia; es adecuado para desarrolladores que quieran ejecutar un MoE de 35B cuantizado en Q4_K_XL en memoria unificada sin GPU discreta.
- Servicio de chat compatible con OpenAI en local: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que hablan el protocolo OpenAI sin adaptadores, util para entornos de desarrollo aislados o sin conexion.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y prefill medido de 1.205,9 tok/s a 32k, sirve para resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola peticion.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y las mismas prompts, por lo que es util como banco de pruebas para comparar motores de inferencia sobre hardware AMD.
- Prototipado de pipelines de generacion de codigo o texto en un unico flujo: con 62 tok/s de decodificacion en prompt corto y 1 peticion concurrente, encaja en tareas interactivas de un solo usuario mas que en servicios con carga concurrente.
- Integracion mediante Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-Qwen3.5-35B-A3B-loom`, pensado para flujos de gestion de modelos locales; util para equipos que ya usan Lemonade como gestor de modelos.
- Experimentacion con el ecosistema Loom: para investigadores interesados en `loom-port` y `hrx-system`, este paquete sirve como ejemplo reproducible de portado de un GGUF MoE a un runtime alternativo, con comandos de compilacion y ejecucion documentados.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D08), Linux, limite de 85 W, con `hrx-loom` `loom-serve` del commit `85a695125d` de `loom-port`, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y las mismas prompts. Valores medianos de 3 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,0 | +8 % |
| Decode tok/s, contexto 2k | 59,9 | +6 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.404,1 | -2 % |
| Prefill tok/s, documento 2k | 1.647,1 | +15 % |
| Prefill tok/s, documento 8k | 1.686,4 | +13 % |
| Prefill tok/s, documento 16k | 1.464,4 | +8 % |
| Prefill tok/s, documento 32k | 1.205,9 | +2 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: sin decodificacion especulativa en ninguna de las filas de un solo flujo; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa; margenes dentro de +-3 % se consideran empate; el techo roofline no se calculo. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica una cifra explicita en la informacion proporcionada. El modelo tiene 35.000 millones de parametros en Q4_K_XL; en memoria unificada de Strix Halo el paquete se sirve con `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), ejecutado mediante `amdgpu://` en `loom-serve`. Las mediciones se tomaron en runners AMD DevLab Dispatch Strix Halo con limite de 85 W.
- GPU discreta: no hay datos de ejecucion en A100, H100 ni RTX 4090 en la informacion proporcionada.
- Consumer GPU: no disponible; el paquete esta orientado a Strix Halo, no a GPUs de consumo convencionales.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` mientras no haya una release de `hrx-loom` con esa revision) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-35B-A3B-loom`). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 62,0 tok/s en prompt corto y 59,9 tok/s a 2k de contexto; prefill entre 1.205,9 y 1.686,4 tok/s segun longitud del documento (1k a 32k).
- Concurrencia: 1 peticion concurrente; no hay medicion de 4 streams.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion publicada es de runtime, no de modelo: el mismo GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` ejecutado con Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` en el mismo runner Strix Halo.

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 |
|---|---|---|
| Modelo | Qwen3.5-35B-A3B UD-Q4_K_XL | Qwen3.5-35B-A3B UD-Q4_K_XL |
| Decode, prompt corto | 62,0 tok/s | referencia (Loom +8 %) |
| Prefill, documento 2k | 1.647,1 tok/s | referencia (Loom +15 %) |
| Prefill, documento 32k | 1.205,9 tok/s | referencia (Loom +2 %) |
| Contexto servido | 40.960 tokens por peticion | 65.536 tokens (`-c 65536`) |
| Concurrencia | 1 peticion | 1 slot (`-np 1`) |
| Estado | Borrador (draft runtime) | Release estable |
| Licencia | MIT | MIT (del modelo) |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` (`cffb8e5e85`) y `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la model card; no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "no determinado"; no se deben asumir en produccion.
- Entrada de imagen no soportada por Loom, aunque el modelo base la tiene y el pipeline del repo declara `image-text-to-text`.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion; no apto para servicios con carga concurrente alta.
- Contexto efectivo de 40.960 tokens en el preset, inferior a los 65.536 configurados en la comparacion con llama.cpp.
- Idiomas no declarados en el repositorio; no hay garantia documentada de cobertura multilingue.
- Hardware restringido: las mediciones y el soporte se limitan a AMD Strix Halo con `amdgpu://`; no hay datos de funcionamiento en otras GPUs.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion del modelo base.
- Licencia MIT del paquete; el modelo base es de Qwen y su licencia concreta no se detalla en la informacion proporcionada, por lo que conviene verificarla antes de uso comercial.
- Repositorio con 61 descargas y 0 likes, creado y actualizado en diciembre de 2026; es un paquete de nicho sin comunidad establecida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50675668372): https://github.com/loom-fun/loom-port/actions/runs/50675668372
