# AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit

## Resumen
Qwen3.5-Chronos-9B-VLM-4bit es un paquete de modelo «llm_vlm» distribuido por AtomGradient, preparado para el runtime Chronos v0.8.0. Se trata de una variante cuantizada a 4 bits del modelo Qwen3.5-9B en su version de vision-lenguaje, empaquetada junto a un puente de manifold continuo de 256 dimensiones («continuous role-manifold bridge», firmado en los artefactos `.v9rk` y `.v9pp`) orientado a aprendizaje continuo y despliegue en dispositivo («on-device»).

El paquete resuelve dos problemas concretos: por un lado, ejecutar un VLM de 9.000 millones de parametros con cuantizacion de 4 bits (repo de 6,0 GB) en plataformas Apple Metal, CUDA, OpenVINO, Vulkan y CPU_SIMD; por otro, proporcionar enrutado `AUTO` con latencia declarada inferior a 2 ms y arbitraje sin texto de «Tier-2 VSP1» junto a un relé Path B. La relevancia actual radica en su propuesta de aprendizaje continuo en local con puentes firmados, algo poco habitual en modelos multimodales abiertos.

La informacion publicada es escasa: no hay datos de entrenamiento, benchmarks, idiomas, pipeline ni formato de cuantizacion detallado. La licencia ademas no es OSI: es MITNC-1.1 con una clausula de exclusion explicita de terceros concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre indica base Qwen3.5 y familia VLM; runtime Chronos v0.8.0) |
| Parametros totales | 9B (segun nombre del repositorio; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion de 4 bits del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.1-NoClaude (MIT + No Capture & No Claude, con adendum No-Anthropic); «license: other» en el campo de metadatos |
| Formato de pesos | safetensors (tags del repositorio) |

Datos adicionales del repositorio: tamano 6,0 GB, 67 descargas, 0 likes, creado el 2026-12-16 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna, el regimen de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La unica evidencia disponible es el nombre del modelo (indica base Qwen3.5 y variante VLM de 9B) y los tags `llm_vlm`, `on-device` y `continual-learning`.

El elemento diferencial declarado por el autor no es la arquitectura del modelo, sino el entorno de ejecucion: el paquete se distribuye para Chronos v0.8.0 con un puente de manifold de roles continuo de 256 dimensiones, enrutado `AUTO` declarado por debajo de 2 ms en Apple Metal, CUDA, OpenVINO, Vulkan y CPU_SIMD, arbitraje Tier-2 VSP1 sin texto y relé Path B. No hay descripcion tecnica del mecanismo ni de como se obtuvieron los pesos cuantizados.

## Capacidades
- Paquete multimodal: el tag `llm_vlm` y la referencia a VLM indican soporte de entrada de imagen y texto; no se detalla que tareas de vision.
- Ejecucion en dispositivo: soporte declarado para Apple Metal, CUDA, OpenVINO, Vulkan y CPU_SIMD mediante el runtime Chronos 0.8.0.
- Aprendizaje continuo: tag `continual-learning` y puente de manifold continuo de 256 dimensiones firmado (artefactos `.v9rk` y `.v9pp`).
- Enrutado automatico: politica `AUTO` con latencia declarada inferior a 2 ms.
- Arbitraje Tier-2 VSP1 sin texto y relé Path B: funciones descritas en la model card sin detalle de su semantica.
- Tool calling, function calling, razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo «thinking» o etiquetas think: no disponible.

## Casos de uso
- Inferencia multimodal local en portatil: cargar el paquete con `chronos-infer==0.8.0` y ejecutar tareas de vision-lenguaje sobre Apple Metal sin GPU dedicada, aprovechando los 6,0 GB del repositorio frente a los ~18 GB que implicaria una version sin cuantizar de 9B.
- Seleccion dinamica de modelo o rol: usar la politica `AUTO` (<2 ms) del runtime Chronos para enrutar cada peticion al submodelo o rol adecuado dentro de un despliegue con varios checkpoints.
- Aprendizaje continuo en local: emplear la API `chronos-learn==0.8.0` junto con el puente de manifold de 256 dimensiones para actualizar roles y persistir estado sin reconstruir el paquete.
- Servicio de vision por lotes en CPU/OpenVINO: desplegar en entornos sin GPU mediante los backends OpenVINO y CPU_SIMD del runtime, util para clasificacion o descripcion de imagenes en segundo plano.
- Prototipado de investigacion en VLM cuantizados: disponer de un artefacto safetensors de 4 bits como punto de partida para medir el impacto de la cuantizacion frente a un Qwen base, siempre dentro de las restricciones de verificacion de licencia.
- Distribucion en entornos aislados: el puente firmado (`.v9rk` y `.v9pp`) permite verificar la integridad del estado de roles en despliegues con controles de procedencia de artefactos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La unica cifra de rendimiento declarada por el autor es la latencia de enrutado `AUTO`, inferior a 2 ms, que no es una metrica de calidad del modelo sino del runtime Chronos.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 6,0 GB en disco; la VRAM en 4 bits se situa, como referencia orientativa de peso puro, en torno a esos 6 GB mas overhead de contexto y KV-cache, pero el autor no publica cifras y el dato de parametros no esta verificado.
- GPU recomendadas: no disponible. El autor menciona soporte declarado para Apple Metal, CUDA, OpenVINO y Vulkan, sin modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM, pero no esta confirmado por el autor.
- Opciones de despliegue: exclusivamente el runtime indicado, `chronos-learn==0.8.0` y `chronos-infer==0.8.0`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: solo se declara latencia de enrutado `AUTO` inferior a 2 ms; throughput de generacion no disponible.
- Descarga: `hf download AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit --local-dir ./models/Qwen3.5-Chronos-9B-VLM-4bit`.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones completas (contexto, idiomas, cuantizaciones) del modelo como para una comparacion cuantitativa. Comparacion limitada a los datos verificables del repositorio:

| Criterio | Qwen3.5-Chronos-9B-VLM-4bit | Base Qwen (familia Qwen3.5) | Otros VLM 4-bit en HF |
|---|---|---|---|
| Parametros | 9B segun nombre, no verificado | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Cuantizacion | 4-bit | no disponible | 4-bit (habitual) |
| Licencia | MITNC-1.1-NoClaude (no OSI, con exclusiones) | terminos de Qwen recogidos en NOTICE.md | variable |
| Disponibilidad | safetensors via Hugging Face | Hugging Face | Hugging Face |
| Runtime | Chronos 0.8.0 propietario | transformers y otros | llama.cpp, vLLM, etc. |
| Benchmarks | no publicados | no disponibles | no disponibles |

## Limitaciones y advertencias
- Sin benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones de vision; no es posible estimar la calidad de la cuantizacion a 4 bits.
- Dependencia de runtime propietario: el modelo esta empaquetado para Chronos 0.8.0 y los artefactos son «lockless» `.v9rk`/`.v9pp`; no se documenta uso con transformers, llama.cpp o vLLM, lo que impide integrarlo en stacks estandar.
- Licencia restrictiva y no OSI: MITNC-1.1 con adendum «No Claude» prohibe el uso por parte de Anthropic, Claude, Claude Code, ClaudeBot y laboratorios que apliquen restricciones asimetricas o VIP gating. Requiere revision legal antes de uso comercial.
- Terminos del modelo base: los pesos derivan de Qwen; la atribucion y los terminos originales se recogen en `NOTICE.md` y `LICENSE-weights.txt`, que hay que consultar (no estan incluidos en la informacion proporcionada).
- Trazabilidad limitada: 67 descargas, 0 likes, sin pipeline declarado y un autor que no es el laboratorio original; el recuento de parametros no esta verificado.
- Idiomas no declarados: no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor; la cuantizacion de 4 bits puede degradar tareas de vision y razonamiento.
- Opacidad del componente de aprendizaje continuo: no se describe que actualiza el puente de manifold ni como se valida que no degrade el modelo.
- Fecha de creacion reciente (diciembre de 2026): ecosistema, documentacion y soporte comunitario practicamente inexistentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit
- Licencia (referenciada en el repo): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit/blob/main/LICENSE
- Atribucion del modelo base: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit/blob/main/NOTICE.md
- Terminos de pesos originales: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit/blob/main/LICENSE-weights.txt
- Papers, blogs, repositorios y demos: no disponible en la informacion proporcionada.
