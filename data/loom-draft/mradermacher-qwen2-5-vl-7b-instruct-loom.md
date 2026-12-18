# loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado Q4_K_M del modelo Qwen2.5-VL-7B-Instruct, en la version generada por mradermacher. No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta loom-port (sin intervencion de un LLM en el proceso).

El modelo subyacente, Qwen2.5-VL-7B-Instruct, es un modelo multimodal de Qwen (Alibaba) de 7.000 millones de parametros con arquitectura transformer y capacidad de vision, orientado a instrucciones. Su relevancia aqui es de infraestructura: permite ejecutar ese checkpoint en GPUs AMD Strix Halo mediante el runtime Loom, con una API compatible con OpenAI (`/v1/chat/completions`), y con mediciones publicadas frente a llama.cpp ROCm.

El paquete se publica como borrador (draft runtime): requiere una revision concreta de loom-port y no funciona aun con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde el commit indicado. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen2.5-VL-7B-Instruct); empaquetado como programas `.loom` para el runtime Loom |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen: `Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) convertido a programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: hereda el checkpoint Qwen2.5-VL-7B-Instruct de Qwen en su version GGUF de mradermacher, cuantizada a Q4_K_M. La capa anadida por loom-draft es de compilacion y empaquetado: loom-port genera kernels y programas `.loom` a partir del GGUF, mas una tarjeta `model.json` que describe el preset de ejecucion (contexto, `max_tokens`, politicas de memoria).

Detalles tecnicos del runtime segun la model card: se sirve con `loom-serve` sobre `amdgpu://` con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete se construyo contra ROCm/hrx-system `4804a0259e` y loom-port `c78994a957`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia. No hay datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion especulativa en la informacion disponible (la propia tarjeta indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Capacidad de vision del modelo base: **no soportada en Loom** segun la tabla de features del paquete (la tarjeta indica explicitamente que el modelo upstream si la tiene, pero Loom no).
- Tool calling / function calling: no aplicable segun la model card.
- Modo razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable (sin drafter).
- Audio: no aplicable.
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.
- Muestreo: estado no determinado en la model card.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete expone una API compatible con OpenAI en `127.0.0.1:8080`, lo que permite sustituir un endpoint remoto por inferencia local en un equipo con GPU integrada AMD, usando el preset de contexto de 40.960 tokens.
- Procesamiento de documentos largos de hasta ~32k tokens en local: la tarjeta mide prefill de 184,7 tok/s a 32k y decode de 28,3 tok/s tras ese contexto, cifras utiles para resumen o extraccion sobre documentos extensos en un unico equipo.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y resultados frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) con el mismo GGUF y las mismas prompts, por lo que sirve para reproducir benchmarks de decode y prefill en Strix Halo.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom` como via de despliegue, aunque advierte que las versiones publicadas aun no pueden servirlo y hay que compilar `loom-serve` desde el commit de loom-port.
- Pruebas de pipelines de agentes con una sola peticion concurrente: adecuado para prototipos secuenciales donde no se requiere paralelismo, con limite de 4.096 tokens de salida por respuesta.
- Banco de pruebas de cuantizacion Q4_K_M en AMD: permite medir la perdida de calidad y el rendimiento de la cuantizacion Q4_K_M del modelo Qwen2.5-VL-7B-Instruct en GPUs AMD con el runtime Loom, aunque la tarjeta no publica aun resultados de las puertas de correccion.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,5 | +2 % |
| Decode tok/s, contexto 2k | 45,4 | +3 % |
| Decode tok/s, contexto 32k | 28,3 | +30 % |
| Prefill tok/s, documento 1k | 1398,6 | +1 % |
| Prefill tok/s, documento 2k | 1209,3 | -14 % |
| Prefill tok/s, documento 8k | 594,9 | -54 % |
| Prefill tok/s, documento 16k | 343,2 | -70 % |
| Prefill tok/s, documento 32k | 184,7 | -80 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: Loom se sirve con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion del 2026-12-18 en runner X2-LA03-S04-D02, Linux, hrx-loom `loom-serve` desde loom-port `c78994a957` (hrx-system `4804a02`). Roofline no calculada.

Puertas de correccion (todas sin evidencia en la informacion proporcionada): `kernel_tests`, `golden` (referencia llama.cpp), `compare` (salida greedy token a token) y `kl` (proximidad a la matematica exacta del modelo). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 7B, por lo que el peso ronda los ~4,5-5 GB, pero la tarjeta no publica la cifra de VRAM reservada por el pool fijo (`--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (GPU integrada de AMD); las mediciones se hicieron en AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el paquete esta construido contra ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `loom-fetch` para descargar el paquete) y Lemonade (`lemonade pull`), aunque con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 47,5 tok/s en prompt corto, 45,4 tok/s a 2k y 28,3 tok/s a 32k; prefill de 1398,6 tok/s a 1k, 1209,3 a 2k, 594,9 a 8k, 343,2 a 16k y 184,7 a 32k.
- Concurrencia: 1 peticion simultanea (la fila de 4 streams figura como no medida).

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la informacion proporcionada. La unica comparacion disponible es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo checkpoint Q4_K_M, resumida en la seccion de benchmarks.

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm | Modelo base Qwen2.5-VL-7B-Instruct |
|---|---|---|---|
| Parametros | 7B | 7B | 7B |
| Contexto | 40.960 tokens por peticion | 65.536 (`-c 65536`) | no disponible en la informacion |
| Vision | no soportada en Loom | no disponible | soportada (segun la tarjeta) |
| Licencia | MIT | MIT (heredada) | no disponible en la informacion |
| Formato | `.loom` + `model.json` | GGUF | pesos originales |
| Decode corto | 47,5 tok/s | ~46,6 tok/s (inferido del +2 %) | no disponible |
| Prefill 32k | 184,7 tok/s | ~923 tok/s (inferido del -80 %) | no disponible |

## Limitaciones y advertencias

- Runtime en estado borrador: el paquete requiere loom-port `c78994a957` y hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen en Loom: aunque el modelo base es multimodal, la tarjeta indica explicitamente que la entrada de imagen no esta soportada por el runtime.
- Sin tool calling ni modo de razonamiento: ambos figuran como no aplicables en la tabla de features.
- Concurrencia limitada a 1 peticion simultanea; no apto para cargas con paralelismo real sin cambios en el preset.
- Prefill degradado con contexto largo: -54 % a 8k, -70 % a 16k y -80 % a 32k frente a llama.cpp, lo que penaliza el procesamiento de documentos extensos.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`), insuficiente para generaciones largas.
- Muestreo no determinado: la tarjeta marca el estado de sampling como "?".
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue del paquete.
- Licencia MIT declarada en el paquete; las condiciones del modelo base Qwen2.5-VL-7B-Instruct no se detallan en la informacion proporcionada y conviene verificarlas antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; aplican las limitaciones generales de un modelo de 7B cuantizado a Q4_K_M.
- La cuantizacion Q4_K_M implica perdida de precision frente a pesos originales; no hay mediciones de calidad publicadas para este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom
- GGUF de origen: https://huggingface.co/mradermacher/Qwen2.5-VL-7B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50200763283
- `info.json` del paquete (throughput y fuentes de medida): https://huggingface.co/loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom/blob/main/info.json
