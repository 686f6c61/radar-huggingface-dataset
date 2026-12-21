# loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` más un `model.json`) generado a partir del checkpoint GGUF `Huihui-Qwen3.6-35B-A3B-abliterated.i1-Q4_K_M.gguf` de mradermacher, que a su vez deriva de `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated`. El paquete lo publica el usuario `loom-draft` y está orientado a ejecutar el modelo sobre GPUs AMD mediante el runtime hrx-loom, con un preset optimizado para Strix Halo.

El modelo subyacente es un Qwen3.6 de 35.000 millones de parámetros totales y 3.000 millones activos (arquitectura MoE, según la nomenclatura `35B-A3B`), en una variante "abliterated" que elimina los mecanismos de rechazo del modelo original. La relevancia de este repositorio concreto es de infraestructura: demuestra la portabilidad del GGUF a Loom con ganancias medidas frente a llama.cpp ROCm en el mismo hardware, y sirve como artefacto de borrador para validar el runtime.

Es un repositorio pequeño (0,1 GB) con 118 descargas y sin likes, publicado en diciembre de 2026. No aporta pesos nuevos ni datos de entrenamiento: su valor está en el preset de ejecución, el servidor compatible con la API de OpenAI y las mediciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura `35B-A3B`; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; `-c 65536` en la comparativa con llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado, `Huihui-Qwen3.6-35B-A3B-abliterated.i1-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que sitúa su coste de inferencia en el orden de un modelo denso de 3B mientras conserva la capacidad de representación de un 35B. La variante "abliterated" de huihui-ai se obtiene modificando las direcciones de rechazo en los pesos, de modo que el modelo deja de negarse a responder ante determinadas categorías de peticiones.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del checkpoint. El repositorio Loom no añade entrenamiento: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin bucle de LLM, y el preset incluye ajustes de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto conversacional a través de un endpoint compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición en el preset publicado, con salida máxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 petición simultánea en la configuración publicada.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la soporta.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de chat local en estaciones de trabajo AMD: el preset permite levantar un servidor compatible con la API de OpenAI en Strix Halo con 77,8 tokens/s de decodificación en prompts cortos, suficiente para asistentes interactivos de un solo usuario.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y 1.480-1.722 tokens/s de prefill en documentos de 1k a 8k tokens, el modelo puede resumir, extraer datos o responder preguntas sobre informes extensos en una sola pasada.
- Evaluación de runtimes alternativos: el paquete sirve como banco de pruebas para comparar hrx-loom frente a llama.cpp ROCm con el mismo GGUF, mismo hardware y mismos prompts, con márgenes medidos de entre el 7 % y el 23 %.
- Prototipado de aplicaciones con restricciones de contenido relajadas: la variante abliterated evita rechazos en dominios sensibles (redacción creativa, análisis de seguridad, investigación de sesgos), aunque con los riesgos que se detallan más abajo.
- Generación de código y texto en entornos sin GPU NVIDIA: al ser un MoE de 3B activos en Q4_K_M, el coste por token es bajo y encaja en GPUs de consumo con memoria unificada.
- Integración en pipelines de CI para validación de kernels: el repositorio expone puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para verificar la fidelidad numérica del runtime frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D06), límite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,8 | +7 % |
| Decode tok/s, contexto de 2k | 75,2 | +7 % |
| Decode tok/s, contexto de 32k | No medido | No medido |
| Prefill tok/s, documento de 1k | 1.480,6 | +14 % |
| Prefill tok/s, documento de 2k | 1.699,5 | +23 % |
| Prefill tok/s, documento de 8k | 1.721,9 | +20 % |
| Prefill tok/s, documento de 16k | 1.497,3 | +14 % |
| Prefill tok/s, documento de 32k | 1.228,3 | +7 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Metodología: mediana de 3 sesiones, sin barrido de ajustes en ninguno de los dos motores, sin drafting en ninguna de las filas de un stream. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un MoE de 35B en Q4_K_M ocupa del orden de 20 GB de pesos, más el pool de memoria fijado por `--pool_backing=fixed` y la caché KV para 40.960 tokens.
- GPU medidas: AMD Strix Halo (memoria unificada), en runners de AMD DevLab Dispatch a 85 W.
- GPU recomendadas: el paquete está construido exclusivamente para el backend `amdgpu://` de hrx-loom; no hay soporte documentado para NVIDIA ni CPU.
- GPU de consumo: no hay datos de compatibilidad con RTX 4090 u otras GPUs de consumo; el runtime Loom no las soporta en esta versión.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/...`), `loom-fetch` + `loom-serve`, o `loom-serve` compilado desde el commit `85a695125d` de loom-port con Bazel. La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: 77,8 tokens/s de decode en prompt corto, 75,2 tokens/s a 2k de contexto, y prefill entre 1.228 y 1.722 tokens/s según la longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.6-35B-A3B abliterated) | 35B totales / 3B activos | 40.960 tokens | 77,8 tok/s decode, 1.722 tok/s prefill en Strix Halo | MIT | Solo AMD vía hrx-loom |
| GGUF original de mradermacher | 35B totales / 3B activos | No disponible | Referencia de la comparativa (llama.cpp ROCm) | MIT | llama.cpp, Ollama y otros motores GGUF |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | No disponible | MIT (según el paquete) | Pesos originales, incluye visión |
| Qwen3.6-35B-A3B sin abliterar | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base; no hay datos suficientes para comparar con arquitecturas de otros fabricantes.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos y requieren compilar `loom-serve` desde ese commit.
- Puertas de corrección sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no hay garantía publicada de fidelidad numérica frente a la referencia de llama.cpp.
- Variante abliterated: la eliminación de los mecanismos de rechazo aumenta la probabilidad de generar contenido dañino, sesgado o inexacto en dominios sensibles; no es recomendable en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no hay evaluaciones de calidad publicadas que permitan acotarlo.
- Concurrencia limitada a 1 petición simultánea en el preset publicado.
- Sin soporte de imagen en Loom, pese a que el modelo original sí la soporta.
- Tool calling y modo thinking sin determinar.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- Licencia MIT declarada en el paquete, pero la procedencia de los pesos originales (Qwen3.6) no se detalla en la información disponible.
- Rendimiento medido únicamente en Strix Halo a 85 W; no hay datos para otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom
- GGUF base: https://huggingface.co/mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF
- Modelo original: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port utilizado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50600466243
