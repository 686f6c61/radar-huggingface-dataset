# loom-draft/DeepBeepMeep-Wan2.1-loom

## Resumen

DeepBeepMeep-Wan2.1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF `DeepBeepMeep/Wan2.1`, en concreto el archivo `Qwen3_8_27B_Uncensored/Qwen3.8-27B-Uncensored-Q4_K_M.gguf`. Lo publica el usuario loom-draft dentro del ecosistema Loom, orientado a la ejecucion de modelos GGUF sobre hardware AMD (ROCm/hrx-system), con foco declarado en Strix Halo.

El modelo subyacente es un LLM de la familia Qwen3 (etiquetado como "Uncensored") cuantizado en Q4_K_M, servido a traves de una API compatible con OpenAI (`/v1/chat/completions`). El paquete es relevante porque demuestra la ejecucion de un GGUF de 27B en GPUs integradas AMD Strix Halo con un runtime alternativo a llama.cpp, con mejoras medidas de prefill (hasta +44 % frente a llama.cpp ROCm) a cambio de cifras de decodificacion similares o ligeramente inferiores en contexto largo.

Es un artefacto en estado de borrador (draft runtime): requiere una revision concreta de hrx-system/loom-port y no es servible con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el nombre del checkpoint; no se detalla en la model card) |
| Parametros totales | 27B (segun el nombre del archivo `Qwen3.8-27B-Uncensored-Q4_K_M.gguf`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La model card solo identifica el checkpoint de origen (`DeepBeepMeep/Wan2.1`, archivo `Qwen3_8_27B_Uncensored/Qwen3.8-27B-Uncensored-Q4_K_M.gguf`) y describe el empaquetado Loom generado con loom-port (`c78994a957`), construido contra ROCm/hrx-system (`4804a0259e`) con backports del runtime.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: Loom compila kernels especificos para AMD (Strix Halo) y expone el modelo mediante una API compatible con OpenAI. El paquete habilita espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no es aplicable.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia de 1 peticion simultanea en el preset incluido.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP ni drafter).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local de un LLM de 27B en equipos con GPU integrada AMD Strix Halo: el paquete permite servir el modelo cuantizado Q4_K_M sin GPU discreta, usando el runtime Loom sobre ROCm.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 375,9 tok/s a 32k, es adecuado para resumir o analizar documentos extensos en una sola peticion.
- Asistentes conversacionales de un solo usuario: el preset admite 1 peticion concurrente, encajando en escenarios de escritorio o estacion de trabajo individual.
- Integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a herramientas que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones.
- Prototipado de pipelines de generacion de texto en entornos de desarrollo AMD: util para validar prompts y flujos antes de mover cargas a infraestructura mayor.
- Experimentacion con modelos "uncensored": el checkpoint de origen esta etiquetado como tal, lo que puede interesar en investigacion sobre comportamiento de modelos sin filtros, con las cautelas correspondientes.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D04), limite de 85 W, Linux, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,1 | +1 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 478,5 | +42 % |
| Prefill tok/s, documento 2k | 499,0 | +44 % |
| Prefill tok/s, documento 8k | 501,5 | +44 % |
| Prefill tok/s, documento 16k | 444,2 | +32 % |
| Prefill tok/s, documento 32k | 375,9 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-17.

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF de 27B en Q4_K_M ocupa aproximadamente 15-16 GB de pesos, mas overhead de contexto y pool fijo.
- GPU objetivo: AMD Strix Halo (GPU integrada), segun los benchmarks publicados.
- No se documenta compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas.
- No cabe en GPU consumer de 8-12 GB; encaja en soluciones con memoria unificada de 32 GB o mas como Strix Halo.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade; requiere recompilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput medido: 13,4 tok/s de decode en prompt corto y hasta 501,5 tok/s de prefill en documentos de 8k.
- Latencia: no disponible.
- Opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas por este paquete; llama.cpp solo se usa como referencia de comparacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepBeepMeep-Wan2.1-loom (Qwen3 27B Q4_K_M) | 27B | 40.960 tokens | 13,4 tok/s decode; 501,5 tok/s prefill (Strix Halo) | MIT | Paquete Loom en HF, runtime draft |
| DeepBeepMeep/Wan2.1 (GGUF original) | 27B | no disponible | no disponible | no disponible | Checkpoint GGUF en HF |
| llama.cpp ROCm con el mismo GGUF | 27B | 65.536 configurado | Decode similar (+-3 %); prefill hasta 44 % inferior | MIT (llama.cpp) | Runtime estable |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde el commit indicado de loom-port.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que la fidelidad numerica frente a llama.cpp no esta verificada.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Decodificacion de 10,9 tok/s a 32k de contexto, un 5 % por debajo de llama.cpp ROCm.
- El checkpoint de origen esta etiquetado como "Uncensored", lo que implica mayor riesgo de contenido inapropiado o sesgado en produccion.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base `DeepBeepMeep/Wan2.1` no se detallan; conviene verificarlas antes de uso comercial.
- Riesgo de alucinacion no evaluado; no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles.
- Solo se documenta hardware AMD Strix Halo; no hay garantias en otras GPUs.
- Los runners de benchmark difieren entre sesiones, lo que introduce variabilidad en las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/DeepBeepMeep-Wan2.1-loom
- Modelo base: https://huggingface.co/DeepBeepMeep/Wan2.1
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50065593772
