# loom-draft/AtomicChat-Qwen4-35B-A3B-loom

## Resumen

AtomicChat-Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `AtomicChat/Qwen4-35B-A3B-GGUF` (fichero `Qwen4-35B-A3B-AD-Q4_K_M-v2.gguf`), una cuantizacion Q4_K_M de un modelo Qwen de 35.000 millones de parametros totales y 3.000 millones activos, con arquitectura Mixture of Experts (MoE). El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin ningun LLM en el bucle de generacion.

Su relevancia radica en que traslada un modelo MoE de gran tamano a la pila de runtime Loom sobre ROCm/hrx-system, orientada a GPUs AMD y, segun las etiquetas, a la plataforma Strix Halo (gfx1151, Ryzen AI Max+ 395). No obstante, la propia tarjeta lo marca como "draft runtime": los programas se generaron contra una revision concreta de `hrx-system` con backports, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde ese mismo commit.

El modelo expone una API compatible con OpenAI (`/v1/chat/completions`), admite 40.960 tokens de contexto por peticion y 4.096 tokens de salida maxima, con concurrencia de una sola peticion. No hay resultados de rendimiento ni de correctitud registrados aun para Strix Halo en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; inferida del nombre del checkpoint (35B-A3B) y no detallada en la tarjeta |
| Parametros totales | 35.000 millones (segun nombre del checkpoint) |
| Parametros activos | 3.000 millones (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (fichero `Qwen4-35B-A3B-AD-Q4_K_M-v2.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` para el runtime Loom |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI: `/v1/chat/completions` en `127.0.0.1:8080` |
| Backend | ROCm/hrx-system, dispositivo `amdgpu://` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura `35B-A3B` del checkpoint. La tarjeta del paquete Loom no aporta detalles adicionales sobre el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa del modelo original ni la composicion del dataset de entrenamiento; tampoco indica si hubo RLHF, DPO u otras fases de alineamiento. No se dispone de informacion sobre innovaciones tecnicas del modelo base (atencion lineal, decodificacion especulativa, etc.): en el paquete Loom la decodificacion especulativa figura como "no aplicable".

La innovacion tecnica relevante de este artefacto no esta en el modelo sino en el empaquetado: `loom-port` (commit `c78994a957`) traduce el GGUF a programas `.loom` y `weights.loom` generados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el metodo de medida. El checkpoint fuente esta fijado al commit `91379ee` de `AtomicChat/Qwen4-35B-A3B-GGUF`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la tarjeta; existe una puerta de correctitud (`agent`) para bucles multi-turno de tool calling, pero sin ejecucion registrada.
- Razonamiento / modo thinking: estado "no determinado"; existen puertas `agent_think_off` y de esfuerzo de razonamiento, sin evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; puerta `sampling` sin ejecucion registrada.
- Multilingue: no disponible (idiomas no declarados en la tarjeta).
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete se sirve con `loom-serve` o Lemonade en `amdgpu://` y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes existentes sin adaptadores. Es adecuado para entornos donde no se quiere depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de hasta decenas de miles de tokens en una sola llamada.
- Prototipado en Strix Halo: orientado a equipos con Ryzen AI Max+ 395 (gfx1151) que quieran ejecutar un MoE de 35B en cuantizacion Q4_K_M sin GPU discreta; el preset usa `--pool_backing=fixed` para reservar memoria por adelantado.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete define puertas de correctitud (`golden`, `compare`, `kl`, `sampling`, `logits`, `agent`, `consistency`) que permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; util para ingenieros de runtime que validen kernels.
- Integracion en pipelines de CI para regresiones de inferencia: las puertas de correctitud y el `REPORT.md` con comandos y valores permiten automatizar comprobaciones de que una nueva revision de `hrx-loom` no degrada la salida.
- Chat de proposito general con coste de computo reducido por token: al activar solo 3.000 millones de parametros por token, el modelo ofrece la calidad de un MoE grande con el coste de inferencia de un modelo mucho menor, adecuado para servidores de un solo usuario (la concurrencia esta limitada a 1).
- Base para fine-tuning o cuantizaciones posteriores: al estar bajo licencia MIT y en formato GGUF, el checkpoint fuente puede reutilizarse en otros runtimes (llama.cpp, Ollama) ademas de Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia aritmetica, 35.000 millones de parametros en Q4_K_M ocupan del orden de 20 GB de pesos, mas overhead de contexto y pool de memoria; el preset `--pool_backing=fixed` reserva el pool completo por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las etiquetas `strix-halo` y la seccion de rendimiento de la tarjeta.
- Backend: ROCm/hrx-system con dispositivo `amdgpu://`; no se menciona soporte CUDA.
- Cabe en GPU consumer: si, en el caso de Strix Halo con memoria unificada; no hay datos para GPUs discretas consumer (RTX 4090, etc.).
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/AtomicChat-Qwen4-35B-A3B-loom`) y `loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"` mas `loom-fetch`. Advertencia: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de rendimiento: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); es el ajuste usado en las mediciones de la tarjeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-loom | 35B totales / 3B activos (MoE) | 40.960 tokens | Loom (`.loom`, GGUF de origen) sobre ROCm | MIT | Draft runtime; sin mediciones |
| AtomicChat/Qwen4-35B-A3B-GGUF (checkpoint fuente) | 35B totales / 3B activos (MoE) | no disponible | GGUF Q4_K_M; llama.cpp y derivados | MIT (segun este paquete) | Publicado, commit `91379ee` |
| Modelos Qwen de ~30B densos (familia Qwen) | ~30B densos | no disponible | GGUF, safetensors | variable segun variante | No verificado en la informacion disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada: no hay datos de benchmarks ni de contexto de otros modelos. La unica comparacion directa posible es con el checkpoint GGUF del que deriva, que comparte pesos y cuantizacion pero se ejecuta en llama.cpp en lugar de Loom.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` con backports; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit indicado. No es apto para produccion sin validar esa compilacion.
- Sin evidencia de correctitud: ninguna de las puertas de correctitud tiene ejecucion registrada en Strix Halo; no hay prueba de que la salida coincida con llama.cpp en este hardware.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Vision no soportada: el modelo upstream admite entrada de imagen, pero Loom no.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de servidor multiusuario.
- Idiomas no declarados: no se puede asumir soporte multilingue sin verificacion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; al ser un modelo de proposito general, aplican los riesgos habituales de generacion de texto.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint fuente `AtomicChat/Qwen4-35B-A3B-GGUF` y del modelo Qwen original, ya que la tarjeta solo declara MIT para este paquete.
- Dependencia de hardware: orientado a AMD Strix Halo (gfx1151) con ROCm; no hay soporte documentado para CUDA ni para otras GPUs AMD.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recien creado (17 de diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-loom
- Checkpoint fuente: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: las busquedas web devolvieron unicamente resultados sobre Loom (la herramienta de grabacion de video) y la marca de ropa Loom, sin relacion con este modelo; no se han encontrado papers, blogs ni demos adicionales.
