# loom-draft/Qwen-Qwen2.5-3B-Instruct-loom

## Resumen

Qwen-Qwen2.5-3B-Instruct-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar Qwen/Qwen2.5-3B-Instruct-GGUF, concretamente del archivo `qwen2.5-3b-instruct-q4_k_m.gguf`. No es un modelo nuevo ni un fine-tuning: es un artefacto de despliegue que empaqueta los pesos originales de Qwen2.5-3B-Instruct (3.000 millones de parametros, cuantizacion Q4_K_M) para ejecutarse sobre el runtime Loom de ROCm/hrx-system en GPUs AMD, con objetivo declarado en los tags de Strix Halo.

El modelo base Qwen2.5-3B-Instruct es un transformer decoder-only de Qwen (Alibaba) orientado a instrucciones, con ventana de contexto de 32.768 tokens. La relevancia de este paquete radica en que proporciona una via de ejecucion optimizada en hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm en runners AMD DevLab Dispatch Strix Halo a 85 W.

El paquete se distribuye bajo licencia MIT y se genero con `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso de generacion. Es un runtime en estado de borrador: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, modelo base Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El artefacto no introduce cambios en la arquitectura ni en los pesos: empaqueta el GGUF `qwen2.5-3b-instruct-q4_k_m.gguf` del modelo base Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El proceso de generacion (`loom-port`, commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`) produce kernels y programas `.loom` a partir del checkpoint, sin bucle de LLM en la generacion.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada; esos detalles corresponden al modelo base Qwen2.5-3B-Instruct y no se documentan en esta tarjeta. La innovacion tecnica del paquete es de runtime: servidor `loom-serve` con API OpenAI, espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria de asignacion fija (`--pool_backing=fixed`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, con salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: estado "no determinado" en la tabla de features de la tarjeta.
- Razonamiento / modo thinking: no aplicable.
- Entrada de imagen y entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPUs AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el codigo de cliente.
- Procesamiento de documentos largos de hasta 32k tokens: la ventana de contexto de 32.768 tokens y un prefill medido de 1.579,6 tok/s a 32k permiten resumir o extraer informacion de documentos extensos en una sola peticion.
- Prototipado de aplicaciones de IA en hardware AMD: al ser un runtime en borrador con API OpenAI, sirve para validar pipelines antes de migrar a despliegues productivos, siempre que se compile `loom-serve` desde el commit indicado.
- Evaluacion comparativa de motores de inferencia: las mediciones publicadas frente a llama.cpp ROCm (decode y prefill a distintos tamanos de contexto) permiten usar el paquete como referencia en estudios de rendimiento sobre Strix Halo a 85 W.
- Generacion de codigo y tareas de instrucciones generales: el modelo base Qwen2.5-3B-Instruct es un modelo instructivo de 3B; el paquete lo sirve con cuantizacion Q4_K_M, adecuado para tareas de generacion y edicion de codigo en entornos con recursos limitados.
- Inferencia en un solo flujo con latencia interactiva: con 95,4 tok/s de decode en prompt corto y 91,2 tok/s a 2k de contexto, es apto para asistentes interactivos de un solo usuario en GPU integrada o de gama media AMD.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W (medido el 2026-12-18, run 50227712089):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 95,4 | +3 % |
| Decode, contexto 2k | 91,2 | +2 % |
| Decode, contexto 32k | 48,8 | -19 % |
| Prefill, documento 1k | 4.218,9 | +43 % |
| Prefill, documento 2k | 3.823,1 | +36 % |
| Prefill, documento 8k | 3.106,2 | +26 % |
| Prefill, documento 16k | 2.357,0 | +14 % |
| Prefill, documento 32k | 1.579,6 | +2 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 6 sesiones; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; roofline no calculado. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_M de un modelo de 3B, la huella de pesos es de aproximadamente 2 GB, mas el pool de memoria y el contexto de hasta 32k tokens.
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch); el paquete esta etiquetado con `strix-halo` y el servidor se lanza con `--device=amdgpu://`.
- GPU recomendadas: no se documentan otras GPU; el runtime es ROCm/hrx-system, orientado a AMD.
- Compatibilidad con GPU de consumo: no disponible; el unico hardware medido es Strix Halo a 85 W.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-3B-Instruct-loom`), con la advertencia de que las versiones publicadas no pueden servir el paquete todavia.
- Latencia y throughput: ver tabla de benchmarks (95,4 tok/s decode en prompt corto; 4.218,9 tok/s prefill a 1k).
- Nota de ejecucion: `completion_spin_ns=4294967295` activa la espera activa en CPU mientras hay trabajo GPU en curso; `--pool_backing=fixed` reserva el pool de memoria al inicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-3B-Instruct-loom | 3B | 32.768 | GGUF Q4_K_M empaquetado en `.loom`, runtime Loom (AMD) | MIT | 95,4 tok/s decode, 4.218,9 tok/s prefill (Strix Halo 85 W) |
| Qwen/Qwen2.5-3B-Instruct-GGUF | 3B | 32.768 | GGUF, llama.cpp | MIT (modelo base) | no disponible en la informacion proporcionada |
| llama.cpp ROCm `b1411` con el mismo GGUF | 3B | 32.768 | GGUF, llama.cpp | MIT | referencia de la comparativa; Loom le supera en prefill (+14 % a +43 %) y queda por detras en decode a 32k (-19 %) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `c78994a957`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay verificacion publicada frente a la referencia de llama.cpp.
- Decode a 32k de contexto un 19 % por debajo del mejor llama.cpp; el rendimiento decae con el contexto (95,4 tok/s en prompt corto frente a 48,8 tok/s a 32k).
- Concurrencia limitada a 1 peticion simultanea; no apto para cargas multi-usuario sin escalado horizontal.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling, muestreo y capacidades multilingues sin determinar en la informacion disponible.
- Sin decodificacion especulativa (no hay MTP head ni drafter para este modelo).
- Riesgo de alucinacion y sesgos del modelo base Qwen2.5-3B-Instruct: no documentados en esta tarjeta; deben evaluarse antes de uso en produccion.
- Licencia MIT declarada en el paquete; el uso comercial esta permitido por la licencia, pero conviene verificar las condiciones del modelo base.
- Hardware validado unicamente en AMD Strix Halo; no hay datos de rendimiento en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-3B-Instruct-loom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50227712089
