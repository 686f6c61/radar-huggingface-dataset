# loom-draft/lmstudio-community-Qwen3.8-27B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.8-27B-loom` es un paquete de despliegue para AMD Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3.8-27B-GGUF`, en concreto la cuantizacion `Qwen3.8-27B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), construida contra ROCm/hrx-system.

El modelo subyacente es Qwen3.8-27B, un transformer de 27.000 millones de parametros en formato GGUF cuantizado a Q4_K_M, orientado a inferencia local en GPUs AMD Strix Halo (APUs con memoria unificada). El paquete no modifica los pesos: aporta los kernels y la configuracion de runtime para servir ese GGUF con `loom-serve` o Lemonade.

Su relevancia es acotada pero tecnica: es una publicacion de borrador (draft runtime) que demuestra el rendimiento de Loom frente a llama.cpp ROCm en Strix Halo, con mejoras de prefill del 21-46 % y decode practicamente empatado. No es un modelo nuevo ni un fine-tune, sino un artefacto de portabilidad de runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; detalles de capas no disponibles) |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3.8-27B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.8-27B-GGUF` y lo compila a programas `.loom` mediante `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports de runtime. La arquitectura efectiva es la del transformer Qwen3.8-27B original; no se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del artefacto esta en el runtime, no en el modelo: kernels generados para AMD Strix Halo, espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`) que reserva la memoria del preset por adelantado en lugar de crecer de forma elastica. El paquete es un draft runtime: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de loom-port.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado (`?` en la model card).
- Razonamiento / thinking mode: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: servir el GGUF Q4_K_M con `loom-serve` o Lemonade para chat en local con 40.960 tokens de contexto, aprovechando el prefill de 381-512 tok/s medido en documentos de 1k a 32k tokens.
- Procesamiento de documentos largos: el prefill de 492,3 tok/s en 1k y 381,6 tok/s en 32k permite resumir o extraer informacion de documentos extensos en hardware de consumo con memoria unificada.
- Evaluacion comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) con el mismo GGUF, mismo runner y mismos prompts.
- Integracion via API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (scripts, herramientas de desarrollo) sin adaptar el codigo al runtime.
- Despliegue en pipelines de desarrollo: compilar `loom-serve` desde el commit de loom-port y usarlo en entornos de CI o laboratorio para validar kernels generados antes de adoptar una version estable de hrx-loom.
- Prototipado de agentes conversacionales de un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida, es adecuado para asistentes de un usuario en maquina local, no para servicios multiusuario.

## Benchmarks y rendimiento

Benchmark en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D04), limite de 85 W, Linux, medido el 2026-12-17. Comparativa Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner, mismos prompts; Loom con espera activa. Valores: mediana de 3 sesiones (mediana de muestras por sesion; 4 muestras para decode_2k, 1 muestra para el resto). Argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 492,3 | +44 % |
| Prefill tok/s, documento 2k | 512,5 | +46 % |
| Prefill tok/s, documento 8k | 512,3 | +45 % |
| Prefill tok/s, documento 16k | 452,7 | +32 % |
| Prefill tok/s, documento 32k | 381,6 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Un margen dentro de +-3 % se considera empate (ruido del mismo runner). Roofline no calculado. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad del modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 27B, lo que situa el peso en torno a 16-17 GB, pero la model card no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` (compilado desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/lmstudio-community-Qwen3.8-27B-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia.
- Throughput medido: decode 11,0-13,4 tok/s; prefill 381,6-512,5 tok/s segun longitud del documento.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/lmstudio-community-Qwen3.8-27B-loom | 27B | 40.960 tokens (preset) | decode 13,4 tok/s, prefill 492,3 tok/s en Strix Halo | MIT | borrador, requiere compilar loom-serve |
| lmstudio-community/Qwen3.8-27B-GGUF (modelo base) | 27B | hasta 65.536 en llama.cpp | referencia de la comparativa; Loom +21-46 % en prefill | MIT | publico en Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1411`) sirviendo el mismo GGUF | 27B | 65.536 (`-c 65536`) | decode +-2 % frente a Loom; prefill 21-46 % por debajo | MIT (herramienta) | publico |

No hay datos de otros modelos de 27B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron contra una revision no publicada de hrx-loom; la version 0.3.0 y Lemonade no pueden servirlos hasta que se incluya ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida maximos.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento y muestreo no determinados.
- Licencia MIT, permisiva para uso comercial, pero el estado de borrador y la falta de pruebas de correctitud desaconsejan produccion.
- Repo de 0,0 GB en Hugging Face: los pesos no parecen alojados en el repositorio, solo el paquete `.loom` y `model.json`.
- No hay informacion sobre sesgos, alucinacion ni idiomas soportados.
- Los resultados de rendimiento provienen de un unico tipo de hardware (Strix Halo a 85 W) y runners que varian entre sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.8-27B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50163518377
