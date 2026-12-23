# loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3-4B-Instruct-2507-GGUF`, en su variante `Qwen3-4B-Instruct-2507-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), orientada al runtime Loom sobre hardware AMD Strix Halo con ROCm/hrx-system.

No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado que permite servir el modelo base Qwen3-4B-Instruct-2507 (4.000 millones de parametros, licencia MIT) a traves de `loom-serve` o Lemonade con una API compatible con OpenAI. Su relevancia es acotada: se trata de un runtime en estado de borrador ("draft runtime") con benchmarks propios frente a llama.cpp ROCm sobre Strix Halo, y con los gates de correccion numerica sin evidencia publicada.

El repo ocupa 0,0 GB y registra 151 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507); empaquetado Loom sobre GGUF Q4_K_M |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | lmstudio-community/Qwen3-4B-Instruct-2507-GGUF |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no define arquitectura ni entrenamiento propios: hereda el checkpoint Qwen3-4B-Instruct-2507 en cuantizacion Q4_K_M y lo compila a programas `.loom` mediante `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El modelo base es un transformer denso de 4.000 millones de parametros de la familia Qwen3, en su revision instruct de julio de 2025.

El artefacto es un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se documentan datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion especulativa; de hecho, la tabla de caracteristicas marca la decodificacion especulativa como no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida segun el preset.
- Concurrencia: 1 peticion simultanea.
- Tool calling: no determinado en la tarjeta del paquete ("not determined").
- Razonamiento / modo thinking: no determinado.
- Sampling: no determinado.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` y ROCm, con un preset ya ajustado (`completion_spin_ns=4294967295`, `--pool_backing=fixed`), lo que simplifica la puesta en marcha en ese hardware concreto.
- Evaluacion comparativa de runtimes: su proposito principal es medir Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF y las mismas peticiones; util para decidir que motor usar en Strix Halo.
- Asistente conversacional de un solo usuario: con 1 peticion concurrente y 40.960 tokens de contexto, encaja en escenarios de escritorio donde no se requiere paralelismo, como resumen de documentos largos o chat con historial extenso.
- Procesamiento de documentos de hasta 32k tokens: la tarjeta reporta prefill de 111,3 tok/s a 32k y decodificacion de 27,2 tok/s tras 32k de contexto, cifras utiles para tareas de lectura y resumen de documentos largos en local.
- Integracion con Lemonade: el flujo documentado (`lemonade pull loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom`) permite incorporar el paquete a un cliente compatible con la API OpenAI, aunque el propio autor advierte de que Lemonade aun no puede servirlo con la version publicada.
- Pruebas de infraestructura de inferencia: util para validar la cadena `loom-fetch` + `loom-serve` y los kernels generados antes de adoptar Loom en produccion, dado que los gates de correccion no tienen evidencia publicada.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D07), limite de 85 W, Linux, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas peticiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 76,8 | +2 % |
| Decode tok/s, contexto 2k | 68,0 | +2 % |
| Decode tok/s, contexto 32k | 27,2 | -7 % |
| Prefill tok/s, documento 1k | 1654,1 | -25 % |
| Prefill tok/s, documento 2k | 1220,1 | -44 % |
| Prefill tok/s, documento 8k | 451,2 | -75 % |
| Prefill tok/s, documento 16k | 233,2 | -84 % |
| Prefill tok/s, documento 32k | 111,3 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 6 sesiones; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom cronometrado por el cliente y llama.cpp por su servidor; roofline no calculado. Medicion del 2026-12-20. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 4.000 millones de parametros, lo que en la practica se situa en torno a 2,5-3 GB de pesos mas cache KV para 40.960 tokens (estimacion no confirmada en la tarjeta).
- GPU objetivo: AMD Strix Halo (ROCm, dispositivo `amdgpu://`); es el unico hardware con mediciones publicadas.
- GPU recomendadas: no disponible; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos publicados para tarjetas consumer NVIDIA o AMD.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de `loom-port`) y Lemonade (`lemonade pull`). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 76,8 tok/s de decode en prompt corto y 68,0 tok/s a 2k de contexto; prefill de 1654,1 tok/s en 1k y 111,3 tok/s en 32k, medidos a 85 W en Strix Halo.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | Qwen3-4B-Instruct-2507-GGUF (lmstudio-community) | llama.cpp ROCm b1412 |
|---|---|---|---|
| Parametros | 4.000 millones | 4.000 millones | 4.000 millones |
| Contexto | 40.960 tokens por peticion | no disponible en la informacion | 65.536 configurado en el benchmark |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Licencia | MIT | MIT (heredada) | no aplica (motor) |
| Motor | Loom / hrx-loom | llama.cpp, LM Studio, etc. | llama.cpp |
| Rendimiento en Strix Halo | 76,8 tok/s decode corto; prefill 1654,1 tok/s a 1k | misma base, depende del motor | referencia: Loom queda entre +2 % y -89 % segun metrica |
| Estado | Borrador, gates de correccion sin evidencia | Publicado | Publicado |

## Limitaciones y advertencias

- Runtime en estado de borrador: hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tarjeta; no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Prefill muy inferior a llama.cpp en contextos largos: -75 % a 8k, -84 % a 16k y -89 % a 32k, lo que penaliza tareas de lectura de documentos extensos.
- Decode ligeramente inferior a 32k de contexto (-7 %).
- Concurrencia limitada a 1 peticion simultanea; no apto para cargas multiusuario sin cambios de configuracion.
- Tool calling, razonamiento y sampling marcados como "not determined": no conviene asumir soporte de agentes o function calling en produccion.
- Sin datos de idiomas soportados; el modelo base Qwen3 es multilingue, pero la tarjeta del paquete no lo documenta.
- Hardware restringido: solo hay mediciones y flujo documentado para AMD Strix Halo con ROCm; no hay soporte publicado para NVIDIA ni para GPUs consumer.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el estado de borrador del runtime y la ausencia de gates de correccion son un riesgo operativo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen3-4B-Instruct-2507.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50582933454): https://github.com/loom-fun/loom-port/actions/runs/50582933454
