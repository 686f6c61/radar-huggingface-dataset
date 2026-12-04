# 1bit-MONSTER/qwen3.5-27b-loom

## Resumen

Qwen3.5-27B Loom es un paquete de despliegue (no un modelo nuevo) que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3.5-27B-GGUF` en el formato `.loom`, un formato de programas y tarjeta `model.json` propio del ecosistema Loom, orientado a servir modelos en GPUs AMD integradas. Lo publica el usuario 1bit-MONSTER, generado con el flujo `loom-skills` sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El modelo subyacente es Qwen3.5-27B, un transformer denso de 27.000 millones de parametros con ventana de contexto de 262.144 tokens y modo de razonamiento activable.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen3.5-27B; por otro, presenta una via de inferencia alternativa a llama.cpp en hardware AMD de consumo (APU con memoria unificada), con mejoras medidas de +17 % en decodificacion corta y +57 % a +65 % en prefill, ademas de decodificacion especulativa DFlash activada por defecto. El paquete incluye servidor compatible con la API de OpenAI, tool calling y 4 peticiones concurrentes.

El checkpoint se sirve en cuantizacion UD-Q4_K_XL (GGUF) y esta pensado para ejecutarse integramente en la memoria unificada de una APU Strix Halo, sin GPU discreta. La licencia del paquete es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5); el paquete es un runtime Loom sobre GGUF |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones del base en `unsloth/Qwen3.5-27B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dentro de paquete `.loom` con `model.json`) |
| Tamano del checkpoint | no disponible |
| Tokens de salida maximos | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto |
| Drafter | Anbeeld/Qwen3.5-27B-DFlash-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Runtime | hrx-loom 0.3.0 (`loom-serve`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen3.5 de 27.000 millones de parametros. La model card del paquete no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO); esos datos corresponden a la documentacion oficial de Qwen y no estan incluidos en la informacion disponible. El paquete Loom no modifica los pesos: sirve el GGUF original de unsloth.

La innovacion tecnica del paquete reside en el runtime, no en el modelo. Loom compila programas `.loom` y ejecuta el GGUF mediante IREE sobre ROCm, con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). Incorpora decodificacion especulativa DFlash con un drafter dedicado (Qwen3.5-27B-DFlash-GGUF) a profundidad 3, activada por defecto. El modo de razonamiento (etiquetas think) esta activado por defecto y se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (activado por defecto).
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo de 262.144 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Decodificacion especulativa DFlash para acelerar la generacion.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplica.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat con contexto largo: desplegar `loom-serve` en una APU Strix Halo y atender conversaciones multi-turno de hasta 262.144 tokens, util para analisis de documentos extensos sin GPU discreta.
- Asistente de codigo en estacion de trabajo AMD: el tool calling y la API OpenAI permiten integrarlo en editores o pipelines internos que ya hablan el protocolo de OpenAI.
- Procesamiento por lotes de documentos largos: el prefill medido de 418-498 tok/s en documentos de 1k a 32k tokens lo hace adecuado para resumir o extraer informacion de contratos, informes o papers.
- Razonamiento con traza explicita: activando el modo thinking (por defecto) para tareas de matematicas, logica o planificacion donde se requiere cadena de razonamiento.
- Agentes multi-paso con herramientas: el soporte de tool_calls permite construir agentes que consultan APIs o bases de datos en varios pasos.
- Inferencia en hardware de consumo sin GPU dedicada: escenario principal del paquete, aprovechando la memoria unificada de la APU para cargar el GGUF Q4_K_XL.
- Benchmarking de runtimes alternativos: comparar Loom frente a llama.cpp ROCm en el mismo hardware con las mismas prompts.

## Benchmarks y rendimiento

Datos medidos en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 228 GB/s, 44 TFLOP/s a 85 W) el 2026-12-03. Comparativa Loom frente a llama.cpp ROCm, mismo GGUF y mismas prompts.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,6 | 26,4 | +17 % | 13,5 | 196 % |
| Decode tok/s, contexto 2k | 21,1 | 23,9 | +13 % | 13,4 | 178 % |
| Decode tok/s, contexto 32k | 19,6 | 19,8 | +1 % | 12,0 | 165 % |
| Prefill tok/s, documento 1k | 311,9 | 488,6 | +57 % | 895,7 | 55 % |
| Prefill tok/s, documento 2k | 302,5 | 498,1 | +65 % | 892,1 | 56 % |
| Prefill tok/s, documento 8k | 304,6 | 494,3 | +62 % | 871,2 | 57 % |
| Prefill tok/s, documento 16k | 293,5 | 467,9 | +59 % | 844,7 | 55 % |
| Prefill tok/s, documento 32k | 265,3 | 418,6 | +58 % | 796,4 | 53 % |
| 4 streams, decode agregado tok/s | 38,2 | 45,8 | +20 % | 53,8 | 85 % |
| Speculative decoding, tokens aceptados | — | — | — | n/a | n/a |

Notas metodologicas: valores mediana de 1 sesion; Loom con espera activa y DFlash profundidad 3, llama.cpp sin drafting (no es la misma eleccion en ambos motores); 4 streams en ambos sin drafting. Los porcentajes por encima del 100 % del roofline indican que la estimacion de techo (228 GB/s) queda por debajo de lo medido. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_XL de 27B requiere aproximadamente 16-18 GB de memoria; se ejecuta sobre memoria unificada de la APU, no sobre VRAM dedicada. El tamano exacto del checkpoint no esta disponible.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151). No se documenta soporte para otras GPUs en la informacion disponible.
- GPU de consumo: el paquete esta disenado para APU de gama alta con memoria unificada; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` (hrx-loom 0.3.0) via `pipx install "hrx-loom[hf]==0.3.0"`; descarga con `loom-fetch`. No usa vLLM, llama.cpp, Ollama ni TGI.
- En hosts con memlock de 8 MiB hay que lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia/throughput: decode 26,4 tok/s en prompt corto, 23,9 tok/s a 2k y 19,8 tok/s a 32k; prefill 418-498 tok/s; 45,8 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B Loom (este) | 27B denso | 262.144 | MIT | `.loom` + GGUF, loom-serve | Paquete de despliegue para Strix Halo; DFlash por defecto |
| unsloth/Qwen3.5-27B-GGUF | 27B denso | 262.144 (heredado) | MIT | GGUF | Checkpoint base sin empaquetar; compatible con llama.cpp |
| Qwen3.5-27B servido con llama.cpp ROCm | 27B denso | 262.144 | MIT | GGUF, llama.cpp | Referencia de rendimiento: 22,6 tok/s decode corto, 311,9 tok/s prefill 1k |
| Anbeeld/Qwen3.5-27B-DFlash-GGUF | drafter (tamano no disponible) | no disponible | no disponible | GGUF | Drafter de decodificacion especulativa usado por Loom |

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: es un runtime y formato de empaquetado sobre el GGUF original; cualquier limitacion del modelo base Qwen3.5-27B aplica igual.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Solo se documenta un hardware objetivo (Strix Halo gfx1151); no hay garantia de funcionamiento en otras GPUs AMD o NVIDIA.
- Decodificacion especulativa activada por defecto: consume memoria adicional para el drafter y puede no ser optima en todos los escenarios.
- Los benchmarks son de una sola sesion (mediana de 1), en una maquina concreta y con la build de llama.cpp no registrada; la comparacion tiene incertidumbre y no es extrapolable.
- El roofline se supera en decode (196 %), lo que indica que la estimacion de techo es conservadora; no debe interpretarse como rendimiento absoluto.
- Idiomas soportados no documentados; riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-27B y del drafter por separado.
- El paquete tiene 24 descargas y 0 likes: ecosistema muy reciente, poca validacion comunitaria.
- Requiere gestionar memlock/io_uring en hosts estandar; sin ello el servidor no arranca correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-27b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-27B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
