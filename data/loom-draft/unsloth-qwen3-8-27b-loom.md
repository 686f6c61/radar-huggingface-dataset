# loom-draft/unsloth-Qwen3.8-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.8-27B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` y una tarjeta `model.json` generados por la herramienta `loom-port` (commit `c78994a957`) a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.8-27B-GGUF`, en concreto del fichero `Qwen3.8-27B-UD-Q4_K_XL.gguf` (cuantizacion Unsloth Dynamic Q4_K_XL). El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros en la familia Qwen3.

Su relevancia es de nicho pero concreta: permite ejecutar ese GGUF sobre GPU AMD Strix Halo (APU con memoria unificada) mediante el stack HRX/Loom de ROCm, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con resultados cercanos al empate en decodificacion y ventaja en prefill para documentos de 1k a 16k tokens.

Es un artefacto en estado de borrador ("draft runtime"): requiere `loom-serve` compilado desde el mismo commit de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. La licencia declarada es MIT, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B; no se detalla en la informacion disponible) |
| Parametros totales | 27.000 millones (segun el nombre del checkpoint) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion en el preset de Loom; llama.cpp configurado con `-c 65536` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (Unsloth Dynamic 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Tamano del repositorio | 0,0 GB (el peso reside en el repo base `unsloth/Qwen3.8-27B-GGUF`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Descargas / likes | 137 / 0 |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se documentan numero de tokens, composicion del dataset ni fases de RLHF/DPO. Lo que si se describe es el proceso de generacion del artefacto: `loom-port` traduce el GGUF original a programas `.loom` compilados contra ROCm/hrx-system (revision `4804a0259e`) con backports de runtime propios. No hay bucle de LLM en la generacion, es decir, la conversion es puramente mecanica.

La innovacion tecnica del paquete es de runtime, no de modelo: kernels generados para el backend `amdgpu://` de Loom, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica, y espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo pero reduce la latencia de sincronizacion. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Tool calling: estado "no determinado" en la model card; no hay evidencia de que el preset lo exponga.
- Razonamiento / modo thinking: estado "no determinado"; el modelo base lo soporta, pero el preset Loom no documenta su activacion.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la admite.
- Entrada/salida de audio: no aplica.
- Muestreo: no determinado (no se documentan los parametros de sampling expuestos).
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Asistente local en estacion de trabajo con APU Strix Halo: el modelo cabe en memoria unificada a 4 bits y sirve un endpoint OpenAI en `127.0.0.1:8080`, lo que permite conectar editores, CLIs de chat o scripts propios sin salida a la nube.
- Analisis de documentos largos: el preset admite 40.960 tokens por peticion, con throughput de prefill de 347,9 tok/s en documentos de 16k y 304,4 tok/s en 32k, adecuado para resumir contratos, informes o expedientes en una sola pasada.
- Procesamiento por lotes de resumenes y clasificacion: con 12,5 tok/s de decodificacion a 2k de contexto, es viable para trabajos offline nocturnos donde la latencia no es critica pero si lo es no depender de servicios externos.
- Prototipado de agentes en local: la API OpenAI-style permite enchufar frameworks existentes, aunque el tool calling no esta confirmado y la concurrencia es de una sola peticion, por lo que conviene validar antes de disenar flujos multi-herramienta.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia y cifras frente a llama.cpp ROCm `b1410`, util como base reproducible para medir kernels propios o nuevas revisiones de hrx-loom.
- Entornos con requisitos de privacidad: al ejecutarse integramente en GPU local con licencia MIT, encaja en escenarios donde los datos no pueden salir de la maquina, siempre que se asuma el estado de borrador del runtime.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF, mismo runner y mismos prompts. Loom con espera activa; mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,7 | +1 % |
| Decode tok/s, contexto 2k | 12,5 | +1 % |
| Decode tok/s, contexto 32k | 10,5 | -5 % |
| Prefill tok/s, documento 1k | 373,3 | +13 % |
| Prefill tok/s, documento 2k | 391,4 | +14 % |
| Prefill tok/s, documento 8k | 382,0 | +11 % |
| Prefill tok/s, documento 16k | 347,9 | +4 % |
| Prefill tok/s, documento 32k | 304,4 | -1 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1` y sin ajuste fino en ninguno de los dos motores. Medicion del 2026-12-17 en runner X2-LA03-S04-D05. No se calcularon techos de roofline.

Puertas de correccion declaradas por el autor: `kernel_tests` (tests unitarios de los kernels generados), `golden` (referencia llama.cpp sobre el mismo GGUF), `compare` (comparacion token a token con la referencia) y `kl` (divergencia de probabilidades frente a una ejecucion f32 del mismo GGUF). Las tres primeras figuran como "sin evidencia"; la cuarta queda truncada en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 15-17 GB para el GGUF `UD-Q4_K_XL` de 27B, mas overhead de contexto KV para 40.960 tokens; en Strix Halo se usa memoria unificada, no VRAM dedicada.
- GPU objetivo del paquete: AMD Strix Halo (APU Ryzen AI Max) mediante backend `amdgpu://` de Loom. No hay soporte documentado para NVIDIA ni para GPUs AMD discretas en esta ficha.
- GPU de consumo: el modelo a 4 bits entra teoricamente en GPUs de 24 GB (RTX 4090, RX 7900 XTX), pero el artefacto publicado solo sirve sobre el runtime Loom/ROCm; para esas GPUs habria que usar el GGUF base con llama.cpp u otro motor.
- Despliegue: `lemonade pull loom-draft/unsloth-Qwen3.8-27B-loom` o `loom-fetch` + `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`). Alternativa generica: llama.cpp ROCm con el GGUF original.
- Latencia y throughput: 12,7 tok/s de decode en prompt corto y 373-391 tok/s de prefill en documentos de 1k-2k; 10,5 tok/s de decode a 32k de contexto. Con una sola peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (este paquete, Loom) | 27B denso | 40.960 tokens en preset | MIT | GGUF + runtime Loom (borrador) | Solo AMD Strix Halo via `amdgpu://` |
| unsloth/Qwen3.8-27B-GGUF | 27B denso | Configurable en llama.cpp (65.536 en la medicion) | MIT | GGUF estandar | Motor agnostico, funciona en ROCm, CUDA, Vulkan |
| llama.cpp ROCm `b1410` sirviendo el mismo GGUF | 27B denso | 65.536 configurado | MIT | Binario generico | Referencia de rendimiento en la comparativa del autor |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) para el modelo base en la informacion proporcionada, por lo que no es posible comparar rendimiento cognitivo con alternativas.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como "sin evidencia", lo que impide garantizar que la salida coincida con la de llama.cpp token a token.
- Una sola peticion concurrente: no es apto para servicios con varios usuarios simultaneos sin escalado horizontal.
- Tool calling y modo thinking sin determinar: no disenar flujos de agentes que dependan de ellos sin validacion previa.
- Sin soporte de imagen en Loom aunque el modelo base la admite.
- Rendimiento en decodificacion ligeramente inferior a llama.cpp a 32k de contexto (-5 %) y practicamente empatado en el resto de filas de decode.
- Sesgos y alucinaciones: no hay informacion publicada en la ficha; son los heredados del checkpoint Qwen3.8-27B, no evaluados aqui.
- Idiomas: no disponibles en los metadatos; no asumir cobertura multilingue sin verificacion.
- Licencia MIT declarada, pero conviene revisar las condiciones del checkpoint base y de Unsloth antes de uso comercial.
- Dependencia de hardware muy especifica (Strix Halo) y de un stack ROCm con revisiones fijadas; la portabilidad a otras plataformas no esta soportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 49975203880): https://github.com/loom-fun/loom-port/actions/runs/49975203880
- Fichero de metricas: `info.json` dentro del repositorio del paquete
