# loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3.6-35B-A3B-GGUF`, concretamente la cuantizacion `Qwen3.6-35B-A3B-Q4_K_M.gguf`. El autor es `loom-draft`, un espacio de borradores del ecosistema Loom, y el paquete se ha producido con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system.

El modelo subyacente es Qwen3.6-35B-A3B, un Mixture-of-Experts de aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, del que este repositorio no redistribuye los pesos completos (el repo ocupa 0,1 GB) sino el artefacto de despliegue para GPUs AMD Strix Halo. Su relevancia es de nicho: permite servir el GGUF en el runtime Loom con una API compatible con OpenAI (`/v1/chat/completions`) y un rendimiento de decodificacion comparable a llama.cpp ROCm en prompts cortos, con mejoras de prefill de hasta el 21 % en documentos de 2k tokens.

La ficha se centra en el paquete Loom; los datos de arquitectura, entrenamiento y capacidades del modelo base Qwen3.6-35B-A3B no se detallan en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen3.6-35B-A3B); runtime Loom sobre GGUF Q4_K_M |
| Parametros totales | ~35B (segun el nombre del modelo base; no detallado en la model card) |
| Parametros activos | ~3B (segun el nombre del modelo base; no detallado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,1 GB |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no contiene pesos en el sentido habitual: es un artefacto de despliegue para el runtime Loom que referencia el GGUF `Qwen3.6-35B-A3B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.6-35B-A3B-GGUF`. Los programas `.loom` se generaron con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime de loom-port. El modelo base es un Mixture-of-Experts de ~35B totales y ~3B activos, pero la model card no aporta detalles sobre capas, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom compila kernels especificos para la GPU AMD Strix Halo y expone un servidor compatible con OpenAI. El paquete es un borrador ("draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, por lo que hay que compilar `loom-serve` desde el mismo commit de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria comprometido por adelantado). No hay cabeza MTP en el GGUF ni drafter publicado, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con una sola peticion concurrente.
- Maximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card (el modelo base Qwen3.6 declara etiquetas think, pero el estado en Loom no se ha verificado).
- Esfuerzo de razonamiento: no aplicable en este runtime.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: parametros no determinados en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en GPUs AMD Strix Halo: desplegar el GGUF Q4_K_M con `loom-serve` y exponer un endpoint compatible con OpenAI para aplicaciones de chat internas, aprovechando los 40.960 tokens de contexto por peticion.
- Procesamiento de documentos largos en local: el prefill de Loom alcanza 1.692,5 tok/s en documentos de 8k y 1.175,3 tok/s en 32k, lo que hace viable resumir o extraer informacion de documentos de decenas de miles de tokens en hardware de escritorio con iGPU.
- Evaluacion comparativa de runtimes: usar el paquete como banco de pruebas para comparar Loom frente a llama.cpp ROCm/Vulkan con el mismo GGUF y los mismos prompts, tal como hace la propia model card.
- Prototipado de agentes con contexto largo: el limite de 40.960 tokens permite mantener historiales extensos o documentos de referencia en el prompt, aunque la concurrencia de 1 peticion limita el uso a un usuario o flujo secuencial.
- Generacion de codigo asistida en local: con un MoE de ~3B activos y 4.096 tokens de salida maxima, es adecuado para completar funciones o explicar fragmentos en un entorno sin conexion, siempre que se valide la salida por el riesgo de alucinacion.
- Investigacion sobre compilacion de kernels: los programas `.loom` generados por `loom-port` sirven para estudiar la traduccion de GGUF a kernels especificos de Strix Halo y medir el impacto de la espera activa (`completion_spin_ns`) y del pool fijo.
- Despliegue en Lemonade: una vez que hrx-loom publique una version con el commit necesario, el paquete se puede instalar con `lemonade pull loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom` para integrarlo en flujos de escritorio.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones, 2026-12-17):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +0 % |
| Decode tok/s, contexto 2k | 69,2 | +0 % |
| Decode tok/s, contexto 32k | 50,7 | -12 % |
| Prefill tok/s, documento 1k | 1.384,5 | +7 % |
| Prefill tok/s, documento 2k | 1.664,4 | +21 % |
| Prefill tok/s, documento 8k | 1.692,5 | +19 % |
| Prefill tok/s, documento 16k | 1.456,5 | +11 % |
| Prefill tok/s, documento 32k | 1.175,3 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, es decir, sin evidencia registrada.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (iGPU de AMD); el paquete esta generado y medido exclusivamente en esa plataforma.
- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de un MoE de ~35B totales ronda decenas de GB, pero la model card no publica la cifra. El preset usa `--pool_backing=fixed`, que compromete el pool de memoria por adelantado.
- GPU recomendadas: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S04-D07). No hay datos para A100, H100 ni RTX 4090.
- Consumer GPU: no hay confirmacion de que quepa en GPUs de consumo discretas; el runtime Loom esta orientado a `amdgpu://` en Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port `c78994a957`), `loom-fetch` para descargar el paquete y Lemonade (aun no soportado por las versiones publicadas de hrx-loom 0.3.0).
- Latencia y throughput: decodificacion de 71,7 tok/s en prompt corto, 69,2 tok/s a 2k y 50,7 tok/s a 32k; prefill entre 1.175,3 y 1.692,5 tok/s segun longitud del documento, a 85 W.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo / runtime | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom sobre Qwen3.6-35B-A3B (este paquete) | ~35B totales / ~3B activos | 40.960 tokens | Decode 71,7 tok/s (corto), prefill 1.692,5 tok/s (8k) en Strix Halo | MIT | Borrador; requiere `loom-serve` desde commit concreto |
| llama.cpp ROCm sobre el mismo GGUF | ~35B / ~3B | 65.536 tokens (`-c 65536`) | Referencia: hasta 12 % mejor en decode a 32k, hasta 21 % peor en prefill a 2k | MIT (modelo) | Estable, ampliamente disponible |
| Qwen3.6-35B-A3B en LM Studio (GGUF) | ~35B / ~3B | no disponible | no disponible | MIT | Publicado por lmstudio-community |

No se dispone de datos de otros modelos comparables (por ejemplo, otros MoE de ~30-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia registrada, por lo que no hay garantia publicada de que la salida coincida token a token con llama.cpp.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, insuficiente para cargas multiusuario o generaciones muy largas.
- Contexto limitado a 40.960 tokens por peticion, inferior a los 65.536 configurados en la comparativa con llama.cpp.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling, razonamiento y parametros de muestreo sin determinar: no se pueden asumir en produccion sin verificacion previa.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-12 %).
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de seguridad, sesgos o calidad del modelo base en la model card.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT en el paquete, pero conviene revisar la licencia y condiciones del modelo base Qwen3.6-35B-A3B antes de uso comercial.
- Los runners de medida difieren entre sesiones y los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3.6-35B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50163514922
- `info.json` con datos brutos de rendimiento: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom/blob/main/info.json
