# loom-draft/Qwen-Qwen3-0.6B-loom

## Resumen

`loom-draft/Qwen-Qwen3-0.6B-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-0.6B-GGUF` en formato de programas `.loom` mas una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: es una portabilidad de inferencia generada con la herramienta `loom-port` (commit `85a695125d`, sin LLM en el bucle) para ejecutar Qwen3-0.6B sobre GPUs AMD, en concreto Strix Halo.

El interes Practico esta en el rendimiento comparado con llama.cpp ROCm sobre el mismo GGUF y el mismo hardware: decode de 233,6 tok/s en prompt corto (+8 % frente al mejor llama.cpp) y 194,3 tok/s con 2k de contexto (+13 %), con prefill de 8.924,5 tok/s en documentos de 1k (-27 %). La licencia es MIT y el modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros.

Es relevante ahora porque demuestra una via alternativa de serving para hardware AMD de consumo y gama prosumer (Strix Halo) con API compatible con OpenAI, aunque el runtime es un borrador y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B; detalle de capas no disponible en la informacion proporcionada) |
| Parametros totales | 0,6 mil millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q8_0 (GGUF `Qwen3-0.6B-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros publicado por Qwen. Esta ficha no aporta detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; toda esa informacion corresponde a la model card original de Qwen3-0.6B, no disponible aqui.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels especificos para AMD a partir del GGUF sin modificarlo. El serving se hace con `loom-serve` (hrx-loom) o con Lemonade, con dos opciones relevantes de configuracion: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y chat multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Capacidades de razonamiento y modo thinking: no determinadas en la model card (el modelo base Qwen3 las contempla con etiquetas think, pero el paquete no las verifica).
- Tool calling / function calling: no determinado.
- Soporte de agentes y razonamiento multi-paso: no determinado.
- Capacidades multilingues: no disponibles.
- Vision y audio: no aplicables en este paquete.
- Muestreo: no determinado.
- Concurrencia: limitada a 1 peticion concurrente en el preset.

## Casos de uso

- Serving local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar Qwen3-0.6B con `loom-serve` o Lemonade sobre `amdgpu://`, aprovechando el decode de 233,6 tok/s en prompt corto y 194,3 tok/s con 2k de contexto.
- Prototipado de aplicaciones de chat con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por este servidor local sin cambiar el codigo de la aplicacion.
- Procesado de documentos de hasta 32k tokens: el prefill medido de 3.164,8 tok/s a 32k y el decode de 43,5 tok/s a esa longitud permiten resumen o extraccion sobre documentos largos, aunque el rendimiento cae frente a llama.cpp (-10 % en decode a 32k).
- Evaluacion comparativa de runtimes: util como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts.
- Generacion de texto ligera en entornos con VRAM reducida: con 0,6 mil millones de parametros en Q8_0 el modelo cabe con holgura en GPUs de consumo, lo que facilita tareas de clasificacion, etiquetado o generacion de borradores.
- Experimentacion con el ecosistema Loom: sirve para probar `loom-port`, `loom-fetch` y `loom-serve` en un caso real antes de portar modelos mayores.
- Inferencia de baja concurrencia en un unico flujo: el preset admite 1 peticion concurrente, adecuado para uso personal o herramientas internas de un solo usuario.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 233,6 | +8 % |
| Decode tok/s, contexto 2k | 194,3 | +13 % |
| Decode tok/s, contexto 32k | 43,5 | -10 % |
| Prefill tok/s, documento 1k | 8.924,5 | -27 % |
| Prefill tok/s, documento 2k | 9.216,6 | -21 % |
| Prefill tok/s, documento 8k | 5.794,1 | -26 % |
| Prefill tok/s, documento 16k | 4.509,4 | -4 % |
| Prefill tok/s, documento 32k | 3.164,8 | +11 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no disponible |

Metodologia: mediana de 6 sesiones (cada sesion, mediana de sus muestras: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en runner X2-LA05-S01-D01. El margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,6 mil millones de parametros en Q8_0 el peso ocupa del orden de 0,6-0,7 GB, mas overhead de contexto y pool de memoria del runtime (no cuantificado en la informacion proporcionada).
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch a 85 W). El runtime usa el backend `amdgpu://` de ROCm/hrx-system.
- GPU recomendadas: no se listan A100, H100 ni RTX 4090 en la informacion proporcionada; el paquete esta orientado a AMD.
- Cabe en GPU de consumo: si, por tamano del modelo, aunque el soporte de runtime esta limitado a AMD Loom.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-0.6B-loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode 233,6 tok/s en prompt corto, 194,3 tok/s a 2k y 43,5 tok/s a 32k; prefill entre 3.164,8 y 9.216,6 tok/s segun longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-0.6B-loom` | 0,6B | 40.960 tokens | MIT | Paquete Loom (`.loom` + GGUF Q8_0) sobre `loom-serve`/Lemonade | Draft runtime; sin evidencia en puertas de correccion |
| `Qwen/Qwen3-0.6B-GGUF` | 0,6B | no disponible en esta ficha | MIT (heredada) | GGUF | Checkpoint base sin modificar; sirve en llama.cpp y otros motores GGUF |
| llama.cpp ROCm `b1412` con el mismo GGUF | 0,6B | 65.536 (`-c 65536`) | MIT (modelo) / MIT (llama.cpp) | GGUF | Referencia de rendimiento: mejor prefill en 1k-8k, peor decode en corto y 2k |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada frente a la implementacion de referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente en el preset, lo que descarta cargas de produccion con varios usuarios simultaneos.
- Prefill mas lento que llama.cpp en documentos de 1k a 8k (-21 % a -27 %), y decode mas lento a 32k (-10 %).
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Tool calling, razonamiento/thinking y muestreo no determinados; no asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados para este paquete; el modelo subyacente Qwen3-0.6B es pequeno y cabe esperar las limitaciones tipicas de ese tamano.
- Dependencia de hardware AMD y del stack ROCm/hrx-system; no hay soporte documentado para CUDA.
- Tamano del repo de 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los artefactos reales pueden no estar completos o se almacenan fuera del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50632586212
