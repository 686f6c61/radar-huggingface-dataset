# 1bit-MONSTER/qwen2.5-omni-7b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-7b-loom` es un paquete de despliegue para el runtime Loom de AMD que empaqueta el checkpoint GGUF `Qwen2.5-Omni-7B-Q4_K_M.gguf` de `ggml-org/Qwen2.5-Omni-7B-GGUF`, sin modificar los pesos. No es un modelo nuevo ni un fine-tuning: es una distribucion de artefactos (programas `.loom` y una tarjeta `model.json`) generada con el flujo `loom-skills` sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (GPU Radeon 8060S, gfx1151), pensada para servir el modelo con `loom-serve` mediante una API compatible con OpenAI (`/v1/chat/completions`).

El interes practico esta en el rendimiento del runtime, no en el modelo en si. Segun las mediciones del autor frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina, Loom obtiene +61 % de decode a 32k de contexto (33,6 frente a 20,9 tok/s), +73 % a +115 % en prefill entre 1k y 16k de documento, y +26 % en agregado con 4 streams concurrentes. El paquete limita el contexto a 32.768 tokens por peticion, 4 peticiones concurrentes y 4.096 tokens maximos de salida, y desactiva las entradas de imagen y audio que si soporta el modelo upstream.

El modelo base es Qwen2.5-Omni-7B, un modelo multimodal de ~7.000 millones de parametros de Qwen (Alibaba), aqui ejecutado en cuantizacion Q4_K_M y en modo solo texto por las limitaciones del runtime. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen2.5-Omni-7B; runtime Loom sobre GGUF) |
| Parametros totales | No disponible (la nomenclatura del modelo base indica 7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint `Qwen2.5-Omni-7B-Q4_K_M.gguf`) empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base: no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. Lo unico relevante a nivel de arquitectura es que el paquete es una capa de ejecucion sobre el GGUF original de `ggml-org/Qwen2.5-Omni-7B-GGUF`, sin reentrenamiento ni modificacion de pesos.

La innovacion tecnica del paquete es el runtime Loom: genera kernels especificos para la GPU objetivo (gfx1151 de Strix Halo) y expone un servidor HTTP compatible con OpenAI. El autor documenta el uso de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y de un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. La decodificacion especulativa no esta disponible: el GGUF no tiene cabecera MTP y no hay drafter para este modelo exacto.

## Capacidades

- Generacion de texto conversacional en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 32.768 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Limite de 4.096 tokens de salida por peticion (parametro `max_tokens` del preset).
- Tool calling: no aplicable segun la tabla de caracteristicas del autor.
- Modo razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las tiene).
- Muestreo: estado no determinado en la documentacion.

## Casos de uso

- Servicio de chat de solo texto en local sobre hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con dos comandos (`loom-fetch` y `loom-serve`) y consumirlo desde cualquier cliente que hable el formato de chat completions, sin necesidad de compilar llama.cpp ni configurar ROCm manualmente.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido en Loom (1.927 tok/s con 1k de documento y 1.128 tok/s con 32k) es entre 73 % y 115 % superior al de llama.cpp ROCm, lo que hace viable resumir o extraer informacion de documentos extensos en una unica pasada.
- Atencion al cliente automatizada en entornos con 4 sesiones simultaneas: el preset admite 4 peticiones concurrentes con un agregado de 178,9 tok/s, suficiente para varios usuarios interactuando a la vez en un mismo equipo.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia de medicion y cifras de roofline (228 GB/s y 44 TFLOP/s sostenidos a 85 W), por lo que sirve como referencia reproducible para comparar Loom frente a llama.cpp sobre el mismo GGUF y la misma maquina.
- Prototipado de asistentes de texto en estaciones de trabajo con GPU integrada AMD: al caber en la memoria unificada de un Ryzen AI Max+ 395 con cuantizacion Q4_K_M, permite desarrollo y pruebas sin GPU dedicada.
- Integracion en pipelines internos que requieran un endpoint local con formato OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar cualquier SDK compatible sin adaptadores propios.
- No es adecuado para casos que requieran vision o audio, pese a que el modelo base Qwen2.5-Omni-7B los soporta, porque Loom no implementa esas entradas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime (no benchmarks de calidad del modelo) frente a llama.cpp ROCm, con el mismo GGUF, la misma maquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04), las mismas prompts y sin ajuste fino de parametros en ninguno de los dos motores. Valores medianos de una sesion.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,3 | 47,8 | +3 % | 52,2 | 92 % |
| Decode tok/s, contexto 2k | 36,4 | no medido | no medido | 50,8 | no medido |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1117,5 | 1928,1 | +73 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1052,4 | 1997,0 | +90 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 960,1 | 1816,2 | +89 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 752,4 | 1614,2 | +115 % | 2693,4 | 60 % |
| Prefill tok/s, documento 32k | 555,1 | 1127,7 | +103 % | 2249,3 | 50 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia aportadas por el autor: los argumentos de servidor de llama.cpp ROCm no se registraron; la carga de la maquina era de 2,19 al inicio y 3,62 al final de la sesion sobre 32 nucleos; el margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %; las mediciones se realizaron el 2026-12-03. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 7B, ejecutado sobre memoria unificada de un Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151).
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics, sobre la que se generaron los kernels y se midieron las cifras. No se documenta soporte para otras GPU.
- GPU consumer: el paquete esta orientado a APU AMD Strix Halo con memoria unificada; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"`, con `loom-fetch` para descargar el paquete desde Hugging Face. Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) no se documentan para este paquete, aunque el GGUF subyacente puede usarse con llama.cpp segun la comparativa del autor.
- Latencia y throughput: 47,8 tok/s en decode con prompt corto, 33,6 tok/s en decode tras 32k de contexto, 1.928 tok/s de prefill con 1k de documento y 178,9 tok/s agregados con 4 streams, todo sobre Ryzen AI Max+ 395 con espera activa habilitada.
- Memoria: el preset permite `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Aspecto | qwen2.5-omni-7b-loom (Loom) | Qwen2.5-Omni-7B-GGUF (llama.cpp ROCm) | Qwen2.5-Omni-7B upstream |
|---|---|---|---|
| Parametros | ~7B (Q4_K_M) | ~7B (Q4_K_M) | ~7B |
| Contexto | 32.768 tokens por peticion | No disponible en la informacion | No disponible en la informacion |
| Decode, prompt corto | 47,8 tok/s | 46,3 tok/s | No disponible |
| Decode, 32k de contexto | 33,6 tok/s | 20,9 tok/s | No disponible |
| Prefill, 1k de documento | 1928,1 tok/s | 1117,5 tok/s | No disponible |
| Vision | No soportada por Loom | No documentado | Si |
| Audio | No soportado por Loom | No documentado | Si |
| Tool calling | No aplicable | No documentado | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 (heredada del base) | Apache 2.0 |
| Formato | `.loom` + `model.json` sobre GGUF | GGUF | Pesos originales |

La comparativa se limita a estos tres artefactos porque la informacion proporcionada no incluye otros modelos de la misma categoria. No hay datos de benchmarks de calidad que permitan comparar frente a alternativas como Qwen2.5-7B-Instruct o Llama 3.1 8B.

## Limitaciones y advertencias

- Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `consistency`) figuran como "sin evidencia" en la documentacion del autor: no hay pruebas publicadas de que los kernels generados coincidan con las implementaciones de referencia ni de que las salidas codiciosas coincidan token a token con llama.cpp.
- El estado de la puerta `agent` (bucle multiturno de tool calling) aparece truncado en la informacion disponible; junto con el "no aplicable" de tool calling, no se debe asumir soporte de agentes.
- Vision y audio estan explicitamente no soportados por Loom, aunque el modelo upstream Qwen2.5-Omni-7B si los ofrece: el paquete es solo texto.
- El muestreo figura como "no determinado", lo que impide garantizar reproducibilidad de las respuestas.
- Las mediciones de rendimiento son la mediana de una unica sesion y no se registraron los argumentos de servidor de llama.cpp, por lo que las cifras deben tomarse como indicativas y no como una comparativa controlada.
- La decodificacion especulativa no esta disponible en este GGUF (sin cabecera MTP ni drafter).
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con otros procesos puede degradar el rendimiento global.
- El paquete esta generado y medido exclusivamente sobre AMD Ryzen AI Max+ 395 con Radeon 8060S; no hay evidencia de funcionamiento en otras GPU.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura de idiomas en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del paquete ni del modelo base.
- El paquete tiene 86 descargas y 0 likes, y no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-7b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
