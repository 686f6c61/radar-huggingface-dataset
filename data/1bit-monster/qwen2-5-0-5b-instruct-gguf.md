# 1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Repositorio espejo de los pesos GGUF de Qwen2.5-0.5B-Instruct, publicado por el usuario 1bit-MONSTER. El modelo subyacente es el instruct de Qwen2.5 de 0,5B parámetros, desarrollado por el equipo Qwen de Alibaba Cloud, en su cuantización Q4_K_M generada originalmente por Qwen y re-alojada aquí sin modificaciones en los bytes (`Qwen/Qwen2.5-0.5B-Instruct-GGUF` @ `9217f5db`). Resuelve el caso de uso de inferencia conversacional en local con huella de memoria mínima: un archivo GGUF de unos 0,5 GB que cabe en CPU y en GPU integradas.

La relevancia de este repositorio concreto es doble: por un lado, da acceso al Q4_K_M de Qwen2.5-0.5B-Instruct con mediciones públicas de rendimiento en AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) bajo el motor 1bit; por otro, el propio autor advierte de que la calidad de la cuantización queda por debajo de su umbral interno (92,3 % de coincidencia top-1 frente a FP16, con KLD media de 0,0293), por lo que recomienda Q8_0 o superior cuando la calidad prime.

El modelo base es un transformer denso decodificador de 630.167.424 parámetros según los metadatos del Hub, orientado a tareas conversacionales, con licencia Apache 2.0 y formato GGUF compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (contenido en este repo); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`qwen2.5-0.5b-instruct-q4_k_m.gguf`) |

Otros metadatos del Hub: tamaño del repositorio 0,5 GB, 557 descargas, 0 likes, tags `gguf`, `base_model:quantized:Qwen/Qwen2.5-0.5B-Instruct`, `endpoints_compatible`, `conversational`, región `us`. Creado el 2026-09-26 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El repositorio no aporta información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base; la model card se limita a documentar el re-alojamiento y las mediciones de inferencia. Por los metadatos del Hub se sabe que deriva de `Qwen/Qwen2.5-0.5B-Instruct`, un modelo denso de 630 millones de parámetros de la familia Qwen2.5, con fine-tuning de instrucciones y formato conversacional. Se desconoce aquí el número exacto de tokens de entrenamiento, la composición del dataset y si se emplearon técnicas de RLHF o DPO, ya que no figuran en la información proporcionada.

La innovación técnica documentada en esta ficha es de proceso, no de arquitectura: el autor fija la revisión exacta de los pesos de Qwen (`9217f5db79a29953eb74d5343926648285ec7e67`) para garantizar reproducibilidad y publica mediciones reproducibles con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU (2026-12-16). El veredicto: coincidencia top-1 del 92,3 % y KLD media de 0,0293 frente a FP16, por debajo del 95 % que el autor exige como umbral de calidad para una cuantización anunciada.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct (tag `conversational`).
- Razonamiento básico y respuesta a preguntas por su condición de modelo instruct.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo tras una API compatible con OpenAI.
- Ejecución en CPU y GPU vía GGUF/llama.cpp.
- Capacidades de código, matemáticas, tool calling o función de agente: no documentadas en la información disponible.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- No se documentan modos especiales (thinking, visión, audio) en el repositorio.

## Casos de uso

- Clasificación y enrutado de texto en servidores sin GPU: el GGUF Q4_K_M ocupa una fracción de los 0,5 GB del repo y se ejecuta con llama.cpp a velocidades de CPU aceptables para tareas de etiquetado y triaje de tickets, donde no se requiere alta fidelidad semántica.
- Asistente conversacional embebido en dispositivos de borde: su tamaño de 630M parámetros permite desplegarlo en Raspberry Pi, portátiles sin GPU dedicada o mini-PC, gestionando diálogos simples con un presupuesto de memoria inferior a 1 GB.
- Generación de texto en flujos de automatización con requisitos de latencia estrictos: el autor mide 11.679 tok/s de prefill y 294 tok/s de generación en Strix Halo, más que suficiente para respuestas cortas de baja latencia en local.
- Pruebas de integración de pipelines de inferencia GGUF: útil como archivo de humo para validar un servidor llama.cpp, Ollama o el motor 1bit (probado en el repo con `1bit serve -m ... --device hrx`) antes de cargar modelos mayores.
- Prototipado de agentes conversacionales en entornos de desarrollo sin acceso a la nube, aprovechando la compatibilidad con endpoints para conectar clientes que esperan una API tipo OpenAI.
- Benchmarking de cuantizaciones: el repo incluye el método y los números de KLD/top-1 frente a FP16, por lo que sirve como caso de estudio para evaluar el impacto de Q4_K_M en modelos sub-1B antes de adoptar una cuantización en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de la cuantización y throughput de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs FP16 | 92,3 % | 8 × 512 tokens wikitext-2, CPU, 2026-12-16 |
| KLD media vs FP16 | 0,0293 | Misma medición (`llama-perplexity --kl-divergence`, fork 345dbad3c) |
| pp512 (prefill) | 11.679 ± 52 tok/s | Ryzen AI Max+ 395 / Radeon 8060S, `--device HRX0 -ngl 99` |
| tg128 (generación) | 294 ± 1,7 tok/s | `llama-bench -p 512 -n 128 -r 3`, una ventana, máquina compartida |
| pp512 / tg128 (histórico) | 14.483 / 348 tok/s | Backend Vulkan del motor 1bit, desde retirado (2026-09) |

## Requisitos de hardware

- VRAM/RAM: el archivo Q4_K_M ronda los 0,4-0,5 GB (repo completo de 0,5 GB); los 630M parámetros en Q4_K_M caben holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: valido en CPU de escritorio, GPUs integradas y consumer GPU (GTX 1660, RTX 3050 o superiores sobran); las cifras del autor son con Radeon 8060S integrada en Ryzen AI Max+ 395.
- Cabe en cualquier GPU consumer con más de 1 GB de VRAM libre, incluida Apple Silicon con Metal y GPU integradas vía Vulkan.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, Llamafile, vLLM o TGI en rutas GGUF, y el motor 1bit (`1bit serve -m qwen2.5-0.5b-instruct-q4_k_m.gguf --device hrx`). El tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia del Hub.
- Throughput estimado: 294 tok/s de generación y 11.679 tok/s de prefill en Strix Halo; en CPU x86 de escritorio el rendimiento será sustancialmente menor y no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion en repo | Licencia | Nota |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (Qwen original) | 630M | no disponible aquí | Qwen publica varias, incluida Q4_K_M | Apache 2.0 | Fuente de estos bytes; mismo rendimiento medido |
| 1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF (este repo) | 630M | no disponible | Q4_K_M | Apache 2.0 | Re-host con mediciones 1bit y aviso de calidad (92,3 % top-1) |
| Alternativas de 0,5B en formato GGUF (no evaluadas) | aprox. 500M | no disponible | varias | Apache/MIT según modelo | no disponible: no se aportan datos concretos en la información |

## Limitaciones y advertencias

- El propio autor desaconseja este archivo cuando la calidad importa: 92,3 % de coincidencia top-1 frente a FP16 es inferior a su umbral del 95 %; recomienda usar un Q8_0 o cuantización mayor del mismo modelo.
- Riesgo de alucinación inherente a un modelo de 0,5B parámetros: adecuado para tareas acotadas, no para generación fiable de datos estructurados ni respuestas factuales de alta exigencia.
- Longitud de contexto, idiomas soportados y comportamiento fuera de los datos de wikitext-2 no están documentados en el repositorio; conviene validar antes de usarlo en producción.
- El repositorio es un re-host de terceros: la integridad debe comprobarse contra la revisión y SHA-256 de Qwen referenciados (`9217f5db`, sha256 `8e0ae26000627ed6…` parcial en la model card).
- Licencia Apache 2.0 heredada: sin restricciones comerciales conocidas, pero sin garantías de las gestoras del modelo base; revisar los términos completos de Qwen y de los pesos.
- El soporte Vulkan del motor 1bit citado fue retirado; las cifras actuales corresponden al backend HRX con `llama.cpp` build `5776842df`.
- No hay información sobre sesgos; asumir ausencia de evaluación de seguridad en este repo.

## Enlaces

- Repositorio: https://huggingface.co/1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio (HF Space): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Motor en GitHub: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
