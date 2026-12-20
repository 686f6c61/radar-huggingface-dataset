# loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom

## Resumen

SC117-Qwen4-35B-A3B-abliterated-UD-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado para el checkpoint GGUF SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, una variante "abliterated" del modelo Qwen4-35B-A3B en cuantización UD-Q4_K_XL. El paquete lo publica el usuario loom-draft y se ha generado con la herramienta loom-port, sin intervención de un LLM en el proceso.

El interés de esta ficha no reside en el modelo base en sí, sino en el runtime: Loom es una pila de ejecución orientada a GPUs AMD (en concreto Strix Halo, APU con memoria unificada) que compite con llama.cpp ROCm en decodificación. El paquete es un "draft runtime": requiere compilar `loom-serve` desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos (según la nomenclatura A3B), cuantizado a Q4_K_XL y con una ventana de contexto configurada en 40.960 tokens por petición. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, 2 shards) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF envuelto en paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no contiene pesos nuevos: envuelve el GGUF `Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-00001-of-00002.gguf` del repositorio SC117/Qwen4-35B-A3B-abliterated-UD-GGUF. La nomenclatura indica un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, en una variante "abliterated" (eliminación de direcciones de rechazo en los pesos) y cuantización dinámica UD-Q4_K_XL de Unsloth.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card tampoco documenta innovaciones técnicas del modelo base; toda la información técnica del paquete se refiere al runtime Loom: generación de kernels con loom-port (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, con una sola petición concurrente.
- Límite de salida de 4.096 tokens (preset `max_tokens`).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Reasoning effort: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la soporta).
- Entrada/salida de audio: no determinado.
- Muestreo: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Multilingüismo: no disponible.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete está pensado para ejecutarse en memoria unificada de esta APU con `loom-serve`, ofreciendo ~48 tok/s de decodificación a 85 W, adecuado para asistentes locales de un solo usuario.
- Evaluación de runtimes alternativos a llama.cpp: sirve como banco de pruebas reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) para comparar Loom frente a llama.cpp ROCm en decodificación y prefill.
- Chat conversacional de contexto largo: con 40.960 tokens por petición y decodificación estable (~47,4 tok/s incluso tras 32k tokens de contexto), es viable para resúmenes y preguntas sobre documentos extensos en local.
- Integración vía Lemonade: el paquete se puede traer con `lemonade pull` y consumir desde cualquier cliente compatible con la API OpenAI, una vez disponible un hrx-loom que incluya el commit requerido.
- Prototipado de agentes y tool calling: aunque no está determinado, el modelo base Qwen4-35B-A3B es candidato para flujos con llamadas a herramientas; el límite de 1 petición concurrente y 4.096 tokens de salida restringe su uso a agentes de un solo hilo.
- Investigación sobre modelos "abliterated": permite probar en local una variante sin direcciones de rechazo para estudiar comportamiento y sesgos, con la advertencia de que el filtrado de seguridad es limitado.
- Benchmarking de prefill en documentos largos: útil para medir el coste de procesar prompts de 1k a 32k tokens en Strix Halo, aunque en este apartado Loom queda muy por detrás de llama.cpp (-76 % a -78 %).

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` en AMD Strix Halo (DevLab Dispatch, límite de 85 W), mismo GGUF y mismos prompts; mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 48,0 | +8 % |
| Decode tok/s, contexto 2k | 47,4 | +9 % |
| Decode tok/s, contexto 32k | 47,4 | +15 % |
| Prefill tok/s, documento 1k | 255,1 | -76 % |
| Prefill tok/s, documento 2k | 256,8 | -76 % |
| Prefill tok/s, documento 8k | 254,3 | -78 % |
| Prefill tok/s, documento 16k | 259,6 | -77 % |
| Prefill tok/s, documento 32k | 259,2 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: el GGUF en UD-Q4_K_XL ocupa aproximadamente 20-22 GB (estimación a partir de 35B parámetros a ~4,5 bits); en Strix Halo se usa memoria unificada compartida con la CPU.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners DevLab Dispatch a 85 W.
- GPU consumer: no hay datos de ejecución en RTX 4090 ni otras GPU NVIDIA o AMD discretas; el runtime Loom está orientado a `amdgpu://`.
- Despliegue: `loom-serve` (compilado desde loom-port commit `85a695125d` con Bazel) o Lemonade (`lemonade pull loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom`), con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no sirven este paquete.
- Throughput: 48,0 tok/s de decode en prompt corto y 255-260 tok/s de prefill en documentos de 1k a 32k tokens.
- Latencia: no disponible.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117-Qwen4-35B-A3B-abliterated-UD-loom (este) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 48 tok/s decode, 255-260 tok/s prefill en Strix Halo | MIT | Paquete Loom (draft runtime) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | MIT (según este paquete) | GGUF en Hugging Face |
| llama.cpp ROCm con el mismo GGUF | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | ~44 tok/s decode, ~1.060 tok/s prefill (implícito en los márgenes) | MIT | Runtime estable |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: el paquete requiere compilar `loom-serve` desde un commit concreto de loom-port; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo todavía.
- Prefill muy lento frente a llama.cpp: entre un 76 % y un 78 % por debajo, lo que penaliza cargas con prompts largos (RAG, documentos extensos).
- Una sola petición concurrente y límite de 4.096 tokens de salida: insuficiente para cargas multiusuario o generaciones largas.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la soporta.
- Variante "abliterated": se ha eliminado el mecanismo de rechazo, por lo que cabe esperar una menor adherencia a salvaguardas y un mayor riesgo de contenido inapropiado; no es apta para producción expuesta a usuarios sin filtros adicionales.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de calidad ni puertas de corrección superadas ("sin evidencia").
- Idiomas soportados no documentados.
- Licencia MIT declarada en el paquete, pero sin información sobre las condiciones del modelo base Qwen4 ni del checkpoint abliterated.
- Mediciones realizadas en runners DevLab que varían entre sesiones; el margen de ruido es de ±3 %.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/SC117-Qwen4-35B-A3B-abliterated-UD-loom
- Checkpoint GGUF base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark DevLab: https://github.com/loom-fun/loom-port/actions/runs/50638586819
