# loom-draft/bartowski-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `Qwen2.5-7B-Instruct-Q4_K_M.gguf` de bartowski, sin modificaciones en los pesos. El paquete contiene programas `.loom` y una tarjeta `model.json` generados con la herramienta `loom-port` (commit `85a695125d`), construida contra ROCm/hrx-system `cffb8e5e85`. No es un modelo nuevo: es una distribucion optimizada del Qwen2.5-7B-Instruct cuantizado en Q4_K_M para GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

La relevancia de este paquete es de infraestructura: ofrece un servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`) sobre GPUs AMD de consumo, con mediciones publicadas frente a llama.cpp ROCm. En Strix Halo a 85 W, Loom reporta 48,0 tok/s en decodificacion con prompt corto, 45,9 tok/s con 2k de contexto y 28,1 tok/s con 32k, con margenes de entre +3 % y +29 % frente al mejor llama.cpp. El modelo subyacente es el Qwen2.5-7B-Instruct de Alibaba, un transformer denso de 7,6 mil millones de parametros con 131 072 tokens de contexto nativo y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct), empaquetado como runtime Loom (`.loom` + `model.json`) |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131 072 tokens nativos en el modelo base; el paquete se ha medido hasta 32k |
| Tipos de cuantizacion | Q4_K_M (GGUF), unica variante incluida en el paquete |
| Idiomas soportados | no disponible en la informacion del paquete (el modelo base Qwen2.5-7B-Instruct soporta mas de 29 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen2.5-7B-Instruct-Q4_K_M.gguf`) empaquetado como programas `.loom` |
| Modelo base | `bartowski/Qwen2.5-7B-Instruct-GGUF` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Runtime requerido | hrx-loom 0.3.0 con backports de loom-port `85a695125d` (build propio de `loom-serve`) |
| Descargas / likes | 88 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-19 |

## Arquitectura y entrenamiento

El paquete no introduce cambios en la arquitectura del modelo: los pesos son el GGUF Q4_K_M sin modificar de `bartowski/Qwen2.5-7B-Instruct-GGUF`, que a su vez deriva del Qwen2.5-7B-Instruct de Alibaba. Se trata de un transformer denso de 7,6 mil millones de parametros, con atencion de contexto largo (131 072 tokens nativos) y entrenamiento post-ajuste orientado a instrucciones. La informacion proporcionada no detalla el dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan en la model card del paquete.

La innovacion tecnica esta en la capa de ejecucion: `loom-port` (generador sin LLM en el bucle) compila el checkpoint GGUF a programas `.loom` y una tarjeta `model.json` para el runtime Loom de AMD. El servidor `loom-serve` expone un endpoint compatible con OpenAI y admite parametros de ajuste como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo), `--pool_backing=fixed` (reserva fija del pool de memoria), `--memory_bytes=15000000000` (presupuesto de memoria para gfx1201 de 16 GB), `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`. El paquete incluye dos presets: `chat` para Strix Halo y `chat-16gb` para Radeon gfx1201.

## Capacidades

- Generacion de texto conversacional multi-turno mediante la API `/v1/chat/completions`, con el formato de mensajes `role`/`content`.
- Razonamiento, codigo y matematicas heredados del Qwen2.5-7B-Instruct base (no se documentan capacidades adicionales en el paquete).
- Contexto largo: el modelo base soporta 131 072 tokens; las mediciones del paquete cubren hasta 32k de contexto.
- Servidor HTTP local en `127.0.0.1:8080` compatible con clientes OpenAI.
- Ejecucion en GPUs AMD de consumo (Strix Halo y Radeon gfx1201 de 16 GB) sin CUDA.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito en la informacion del paquete; estas capacidades dependen del modelo base y no estan verificadas aqui.

## Casos de uso

- Asistente conversacional local en un mini-PC con Ryzen AI Max+ 395: el preset `chat` sirve el modelo a 48 tok/s con prompt corto y 45,9 tok/s con 2k de contexto, suficiente para un chatbot interactivo sin GPU dedicada.
- Procesamiento de documentos largos en local: con 32k de contexto medido a 28,1 tok/s de decodificacion y 1158,8 tok/s de prefill, el modelo puede resumir o extraer informacion de documentos extensos en una maquina de escritorio.
- Sustitucion de llama.cpp en pipelines existentes: el endpoint compatible con OpenAI permite cambiar el backend de `llamacpp-rocm/b1412` a Loom sin reescribir clientes, con margenes de +19 % a +29 % en prefill segun el documento.
- Despliegue en estaciones de trabajo con RX 9070 XT o RX 9070: el preset `chat-16gb` con presupuesto de 15 GB de memoria permite servir el modelo Q4_K_M en GPUs de 16 GB de la clase gfx1201.
- Evaluacion de runtimes AMD: el paquete incluye metodologia reproducible (mediana de 3 sesiones, mismos prompts, mismos runners) util para comparar Loom frente a llama.cpp ROCm y Vulkan en el mismo hardware.
- Prototipado de aplicaciones de IA en entornos sin NVIDIA: desarrolladores con hardware AMD pueden validar prompts y flujos de chat con un modelo de 7B cuantizado antes de migrar a infraestructura mayor.
- Servicio multiusuario ligero: la fila de 4 streams agregados aparece como no medida en la tabla publicada, por lo que no hay datos que respalden concurrencia alta; el caso queda limitado a uso de un solo usuario o baja concurrencia.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para Strix Halo (gfx1151), AMD DevLab Dispatch a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (`-ngl 99 -cram 0 -c 65536 -np 1`):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 48,0 | +3 % |
| Decode tok/s, contexto 2k | 45,9 | +4 % |
| Decode tok/s, contexto 32k | 28,1 | +29 % |
| Prefill tok/s, documento 1k | 1735,8 | +23 % |
| Prefill tok/s, documento 2k | 1738,2 | +23 % |
| Prefill tok/s, documento 8k | 1532,8 | +19 % |
| Prefill tok/s, documento 16k | 1398,2 | +21 % |
| Prefill tok/s, documento 32k | 1158,8 | +24 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto), sin barrido de ajuste en ningun motor, sin drafting en ambos motores (el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo exacto). Medicion del 2026-12-19 en runner X2-LA03-S02-D04. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. La tabla de Radeon gfx1201 de 16 GB aparece truncada en la informacion proporcionada y no contiene valores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset `chat-16gb` fija `--memory_bytes=15000000000` (15 GB) para GPUs de 16 GB; el preset `chat` esta pensado para Strix Halo, con memoria unificada del Ryzen AI Max+ 395.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en las dos clases AMD citadas; no se menciona soporte para GPUs NVIDIA ni para Radeon de menos de 16 GB.
- Despliegue: `loom-serve` (con `loom-fetch` para descargar el paquete) o Lemonade con `lemonade pull loom-draft/bartowski-Qwen2.5-7B-Instruct-loom`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Runtime: requiere hrx-loom 0.3.0 con los backports de loom-port `85a695125d`; la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, por lo que hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 48,0 tok/s de decode con prompt corto y 1738,2 tok/s de prefill con documento de 2k en Strix Halo a 85 W (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen2.5-7B-Instruct-loom` | 7,6B (Q4_K_M) | 131 072 nativos; medido hasta 32k | 48,0 tok/s decode y 1738,2 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom para AMD Strix Halo y gfx1201 16 GB |
| `bartowski/Qwen2.5-7B-Instruct-GGUF` | 7,6B (multiples cuantizaciones GGUF) | 131 072 | Depende del runtime; es el mismo checkpoint | MIT | GGUF generico para llama.cpp y similares |
| Qwen2.5-7B-Instruct (original) | 7,6B | 131 072 | No disponible en esta informacion | MIT | Pesos originales en safetensors |

El paquete Loom no cambia el modelo, solo el runtime: frente al GGUF de bartowski la diferencia es el motor de ejecucion (Loom frente a llama.cpp ROCm, con los margenes de la tabla de benchmarks) y la restriccion a hardware AMD concreto. Frente al Qwen2.5-7B-Instruct original, el paquete esta cuantizado a Q4_K_M, lo que reduce precision y huella de memoria a cambio de velocidad en GPUs de consumo.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Hardware muy restringido: solo Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte documentado para otras GPUs.
- Cuantizacion Q4_K_M: perdida de precision respecto al modelo original en tareas sensibles (matematicas, codigo complejo), no cuantificada en la informacion disponible.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval ni GSM8K para este paquete; solo se publican metricas de throughput.
- Concurrencia no medida: la fila de 4 streams agregados aparece sin valor, por lo que no hay evidencia de rendimiento multiusuario.
- Sin decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.
- Riesgo de alucinacion y sesgos: inherentes al Qwen2.5-7B-Instruct base; no se documentan analisis especificos en el paquete.
- Idiomas: no disponibles en la informacion del paquete; hay que consultar la model card del modelo base.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes ROCm/hrx-system y loom-port cuyas condiciones deben verificarse por separado.
- La model card de Radeon gfx1201 aparece truncada en la informacion proporcionada; no se pueden confirmar sus mediciones.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50535266882
