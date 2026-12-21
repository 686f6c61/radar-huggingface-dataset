# loom-draft/empero-ai-Qwen3.8-2B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-2B-Distill-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `empero-ai/Qwen3.8-2B-Distill-GGUF`, en su variante `Qwen3.8-2B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune adicional: los pesos son los del GGUF original, y el repositorio aporta el artefacto de ejecución que permite servirlos en el runtime Loom sobre GPUs AMD.

El paquete se ha producido con la herramienta `loom-port` (commit `85a695125d`), compilada contra ROCm/hrx-system (`cffb8e5e85`), sin ningún LLM en el bucle de generación. Su interés radica en el rendimiento medido frente a llama.cpp ROCm en hardware AMD Strix Halo: mejoras de entre el 3 % y el 6 % en decodificación y de hasta el 77 % en prefill de documentos de 1k tokens, con una ventana de contexto de 40.960 tokens por petición y una concurrencia de una sola petición simultánea.

La relevancia es fundamentalmente operativa para quien despliega modelos pequeños (2B) en APUs AMD con memoria unificada. Conviene tener presente que se trata de un runtime en estado de borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y las puertas de verificación de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos provienen del GGUF `Qwen3.8-2B-Distill`, sin detalle arquitectónico en la información proporcionada) |
| Parametros totales | 2B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en programas `.loom` + `model.json` |
| Modelo base | `empero-ai/Qwen3.8-2B-Distill-GGUF` |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| Descargas / likes | 97 descargas, 0 likes |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: empaqueta el GGUF `Qwen3.8-2B-Q4_K_M.gguf` de `empero-ai/Qwen3.8-2B-Distill-GGUF` en un formato de ejecución propio de Loom. Los programas `.loom` se generan con `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime, y la generación es puramente mecánica: no interviene ningún LLM en el proceso.

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento ni si hubo RLHF o DPO). Tampoco se documenta ninguna innovación técnica del modelo en sí; la única innovación relevante del paquete es de sistema: el runtime Loom sobre AMD, con opciones de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y de reserva fija del pool de memoria (`--pool_backing=fixed`), que son las empleadas en las mediciones de rendimiento publicadas.

## Capacidades

- Generación de texto y conversación mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, con decodificación medida hasta 32k tokens de contexto.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio de chat local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o con Lemonade (`lemonade pull loom-draft/empero-ai-Qwen3.8-2B-Distill-loom`) y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin cambios de código.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 4.387 tok/s sobre documentos de 32k tokens, resulta adecuado para resumir o extraer información de contratos, informes o expedientes que no caben en modelos de contexto corto.
- Prototipado de aplicaciones de IA en memoria unificada: al ser un modelo de 2B en Q4_K_M, el consumo de memoria es bajo y permite ejecutar el servicio junto a otras cargas en el mismo equipo.
- Evaluación de motores de inferencia: el repositorio incluye una metodología reproducible de comparación frente a llama.cpp ROCm (`llamacpp-rocm/b1412`), útil para quien quiera medir el rendimiento de Loom en su propio hardware.
- Integración en pipelines de CI con runners AMD: los jobs de `devlab-perf` documentados muestran cómo automatizar benchmarks de throughput de decodificación y prefill sobre runners Strix Halo.
- Inferencia de baja latencia en un solo flujo: con 140 tok/s de decodificación en prompt corto, es viable para asistentes interactivos de un solo usuario donde la concurrencia no es un requisito.
- No es adecuado, en cambio, para escenarios que requieran entrada de imagen, múltiples peticiones concurrentes o tool calling verificado, dado el estado de esas capacidades en la ficha.

## Benchmarks y rendimiento

Rendimiento medido frente a llama.cpp ROCm `b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, los mismos prompts y sin barrido de ajuste en ninguno de los dos motores. Valores mediana de 6 sesiones:

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 140,0 | +4 % |
| Decode, contexto 2k | 133,6 | +6 % |
| Decode, contexto 32k | 102,5 | +3 % |
| Prefill, documento 1k | 6862,2 | +77 % |
| Prefill, documento 2k | 6429,9 | +63 % |
| Prefill, documento 8k | 6617,8 | +68 % |
| Prefill, documento 16k | 5515,8 | +47 % |
| Prefill, documento 32k | 4387,4 | +30 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología: el margen se calcula como (Loom / max(ROCm, Vulkan) − 1) × 100 %; un margen dentro de ±3 % se considera empate por ruido del runner. Loom se cronometra desde el cliente y llama.cpp desde su servidor. llama.cpp se ejecuta con `-ngl 99 -cram 0 -c 65536 -np 1`. La medición es del 19 de diciembre de 2026 en un runner X2-LA05-S01-D06 con Linux. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un GGUF Q4_K_M de 2B, el peso de los pesos es de aproximadamente 1,5 GB, a lo que se suma la memoria del pool del preset Loom y la caché KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), única plataforma medida en la documentación.
- GPU recomendadas: no se documentan modelos concretos de A100, H100 o RTX 4090; el runtime Loom apunta a `amdgpu://` vía ROCm.
- Cabe en GPU de consumo: sí, por tamaño del modelo, aunque la ruta de ejecución documentada es AMD Strix Halo con Loom; en otras GPU habría que usar el GGUF original con llama.cpp u otro motor.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade, y el GGUF original mediante llama.cpp ROCm. La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 140,0 tok/s de decode en prompt corto, 133,6 tok/s a 2k de contexto y 102,5 tok/s a 32k; prefill entre 4.387 y 6.862 tok/s según el tamaño del documento. Con `completion_spin_ns=4294967295` la espera activa consume CPU mientras hay trabajo en la GPU.

## Comparativa con modelos similares

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Pesos | GGUF Q4_K_M empaquetado en `.loom` | Mismo GGUF | No puede servir estos programas |
| Decode, prompt corto | 140,0 tok/s | ~134,6 tok/s (referencia del margen +4 %) | no disponible |
| Prefill, documento 1k | 6862,2 tok/s | ~3877 tok/s (referencia del margen +77 %) | no disponible |
| Contexto por petición | 40.960 tokens | 65.536 configurado en el benchmark | no disponible |
| Concurrencia | 1 petición | `-np 1` en el benchmark | no disponible |
| Decodificación especulativa | no aplicable | no aplicable | no disponible |
| Licencia | MIT | MIT (heredada del GGUF) | MIT |
| Estado | Runtime en borrador | Estable | Estable, pero incompatible con este paquete |

No se dispone de comparación con otros modelos de 2B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; la versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlos.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay verificación publicada de que la salida codiciosa coincida token a token con la referencia de llama.cpp ni de que las probabilidades de siguiente palabra se aproximen al cálculo exacto del modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo original sí la soporta; cualquier caso de uso multimodal queda fuera de este paquete.
- Concurrencia limitada a una petición simultánea, lo que impide servir a varios usuarios a la vez sin desplegar varias instancias.
- Tool calling y modo de razonamiento sin determinar; no deben asumirse en producción.
- Límite de salida de 4.096 tokens por petición, insuficiente para tareas de generación muy larga.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- Licencia MIT, permisiva para uso comercial, pero el paquete hereda las características del GGUF base, cuyos términos y limitaciones no se detallan aquí.
- Las mediciones de rendimiento se hicieron en runners DevLab concretos y los runners varían entre sesiones; los márgenes inferiores al 3 % deben tratarse como empate.
- El repositorio figura con tamaño 0.0 GB en los metadatos de Hugging Face, lo que no refleja el tamaño real de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-2B-Distill-loom
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50550263959
