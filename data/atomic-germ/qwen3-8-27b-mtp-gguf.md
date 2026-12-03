# Atomic-Germ/Qwen3.8-27B-MTP-GGUF

## Resumen

Atomic-Germ/Qwen3.8-27B-MTP-GGUF es una cuantización GGUF del modelo Swift-1.5-Qwen3.8-27B-Uncensored-MTP, un fine-tune de razonamiento sin censura (abliterated) construido sobre Qwen3.8-27B por UkisAI y empaquetado por ajgazin. Esta edición la publica Atomic-Germ (cuantizada por IsValorum) con la receta propietaria VAL-APEX-I MiniPlus V3, que aplica cuantización asimétrica por capas preservando matrices de atención y recurrentes, y fija el tipo de cuantización en IQ4_XS.

El modelo es denso (no MoE) y destaca por tres características poco habituales en el ecosistema GGUF: conserva la cabeza de predicción multi-token (MTP) nativa para decodificación especulativa sin modelo draft externo, mantiene el codificador de visión multimodal (mmproj en Q8_0) y preserva el tokenizador multilingüe original con ocho idiomas. El resultado es un paquete de 14,16 GB (4,15 bits por peso) que cabe en GPUs de consumo de 16 GB.

Es relevante ahora porque combina razonamiento, visión y decodificación especulativa en un único archivo GGUF ejecutable en llama.cpp, con licencia Apache 2.0 y sin dependencia de servicios en la nube. La ficha del autor reporta una perplejidad de 6,2501 en WikiText-2, un 6,25 % inferior a la receta anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8) con cabeza MTP auxiliar y encoder de visión |
| Parametros totales | 27.320.697.856 almacenados en el GGUF (incluye MTP); el campo safetensors del repo indica 460.730.096, dato inconsistente con la nomenclatura 27B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (receta VAL-APEX-I MiniPlus V3); mmproj en Q8_0 |
| Idiomas soportados | en, fr, es, de, zh, ru, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con 27B parámetros, afinado por UkisAI (Swift-1.5) para razonamiento y posteriormente sometido a un proceso de abliteration que elimina las direcciones de rechazo del espacio de activaciones. Sobre esa base, ajgazin publica Swift-1.5-Qwen3.8-27B-Uncensored-MTP, que conserva la cabeza MTP nativa (tensores `blk.64.*`, 15 tensores) para decodificación especulativa auto-regresiva.

La cuantización de Atomic-Germ/IsValorum aplica la receta VAL-APEX-I, que combina calibración con la importance matrix oficial de ISTA-DASLab (`imatrix-qwen3.8-27b.gguf`) y protección explícita de las matrices de atención y recurrentes frente a outliers. El resultado se fija en IQ4_XS con 4,15 bits por peso. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento heredado del fine-tune Swift-1.5 (etiquetas think).
- Codificación y matemáticas, capacidades heredadas del modelo Qwen3.8 subyacente.
- Visión multimodal: conserva el encoder `mmproj-Q8_0.gguf` para razonamiento sobre imágenes y documentos.
- Decodificación especulativa nativa mediante la cabeza MTP, sin necesidad de modelo draft externo en backends compatibles.
- Multilingüe en ocho idiomas: inglés, francés, español, alemán, chino, ruso, japonés y coreano.
- Comportamiento sin censura (abliterated): menor tendencia al rechazo de peticiones.
- Compatibilidad con llama.cpp (CUDA, Vulkan, CPU) y con el agente de escritorio V-Agent del mismo autor.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistente local de razonamiento y análisis documental: el modelo combina ventana de contexto (no especificada) con visión, lo que permite procesar capturas, PDFs escaneados y texto en una sola sesión sin salir del equipo.
- Inferencia privada en estación de trabajo: al ejecutarse en llama.cpp sobre GPU de consumo, encaja en flujos donde los datos no pueden salir de la máquina (legal, sanidad, investigación).
- Generación de código en local: útil para autocompletado y revisión en entornos sin conexión, con la salvedad de que el soporte de tool calling no está confirmado.
- Traducción y atención multilingüe: el tokenizador nativo cubre ocho idiomas, lo que permite construir pipelines de traducción y atención al cliente en español, francés, alemán, chino, ruso, japonés y coreano.
- Prototipado de agentes con V-Agent: el agente de escritorio del autor integra herramientas de ficheros, búsqueda web, navegador y servidores MCP con aprobaciones por acción, y detecta si el cuantizado cabe en la GPU.
- Investigación sobre alineación y abliteration: al ser un modelo sin censura, sirve para estudiar comportamiento, sesgos y robustez frente a prompts adversarios en entornos controlados.
- Aceleración con decodificación especulativa: la cabeza MTP permite medir ganancias de throughput en backends compatibles sin desplegar un modelo draft separado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WikiText-2 PPL | 6,2501 | llama-perplexity, contexto 512, batch 512, 4 chunks, `-ngl 99`, llama.cpp build 11512 (`a11f57ba9`) |
| WikiText-2 PPL (receta anterior) | 6,6669 | mismas condiciones; mejora del 6,25 % |
| BPW global del fichero | 4,15 | calculado sobre 14,16 GB y 27.320.697.856 parámetros |

La model card menciona benchmarks de comunidad (Shortbench / NanoBench v0.5.0) pero el contenido disponible está truncado y no incluye cifras. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 14,16 GB (13,19 GiB); con overhead de contexto y caché KV se recomienda un mínimo de 16 GB de VRAM para carga completa en GPU.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para carga total; A100 o H100 para despliegues con contexto largo o concurrencia; GPUs de 12 GB pueden ejecutar el cuantizado NanoPlus V3 (12,18 GB) con offload parcial.
- Cabe en GPU de consumo: sí, en RTX 4080, 4090, 5080 y modelos con 16 GB o más.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (agente de escritorio del autor) y backends compatibles con decodificación especulativa MTP.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está pensada para reducir latencia en backends que la soporten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Vision | MTP | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (MiniPlus V3) | 27B denso | no disponible | IQ4_XS, 14,16 GB | Sí (mmproj Q8_0) | Sí | Apache 2.0 |
| Qwen3.8-27B VAL-APEX-I MiniPlus V3 (estándar) | 27B denso | no disponible | IQ4_XS, 14,16 GB | no disponible | no disponible | Apache 2.0 |
| Swift-1.5 Qwen3.8-27B Uncensored MTP NanoPlus V3 | 27B denso | no disponible | IQ4_XS, 12,18 GB | no disponible | Sí | Apache 2.0 |
| Qwen3.8-27B VAL-APEX-I NanoPlus V3 (estándar) | 27B denso | no disponible | IQ4_XS, 12,18 GB | no disponible | no disponible | Apache 2.0 |

Las tres alternativas proceden del mismo autor de cuantización (IsValorum) y comparten base Qwen3.8-27B; la diferencia principal es el perfil de tamaño (MiniPlus 14,16 GB frente a NanoPlus 12,18 GB) y la presencia o ausencia de abliteration y de cabeza MTP.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de direcciones de rechazo puede aumentar la probabilidad de contenido dañino, sesgado o inexacto; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: inherente a los modelos de 27B en tareas de razonamiento largo; no hay datos de benchmarks que permitan acotarlo.
- El campo de parámetros safetensors del repo (460.730.096) es inconsistente con la nomenclatura 27B y con los 27.320.697.856 parámetros del GGUF; conviene verificar antes de dimensionar infraestructura.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas sin comprobación empírica.
- El soporte de tool calling y function calling no está confirmado explícitamente en la model card.
- La decodificación especulativa MTP solo funciona en backends que la implementen; en otros, la cabeza MTP queda inactiva.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del fine-tune deben revisarse por separado.
- El contenido de la model card está parcialmente truncado (sección de benchmarks de comunidad), lo que limita la evaluación independiente del rendimiento.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Atomic-Germ/Qwen3.8-27B-MTP-GGUF
- Modelo base: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Qwen3.8 27B MiniPlus V3 (estándar): https://huggingface.co/IsValorum/Qwen3.8-27B-VAL-APEX-I-MiniPlus-V3-GGUF
- Qwen3.8 27B NanoPlus V3 (estándar): https://huggingface.co/IsValorum/Qwen3.8-27B-VAL-APEX-I-NanoPlus-V3-GGUF
- Swift-1.5 Qwen3.8 27B Uncensored MTP NanoPlus V3: https://huggingface.co/IsValorum/Swift-1.5-Qwen3.8-27B-Uncensored-MTP-VAL-APEX-I-NanoPlus-V3-GGUF
- Colección MiniPlus Abliterated 27B: https://huggingface.co/collections/IsValorum/val-apex-miniplus-abliterated-27b-6acfec541ee5628d2632c663
- Colección MiniPlus Standard 27B: https://huggingface.co/collections/IsValorum/val-apex-miniplus-standard-27b-6acfec54ca4ce4cf5cd5bdb6
- Colección NanoPlus Abliterated 27B: https://huggingface.co/collections/IsValorum/val-apex-nanoplus-abliterated-27b-6acfec5503f6e74218f71f64
- Colección NanoPlus Standard 27B: https://huggingface.co/collections/IsValorum/val-apex-nanoplus-standard-27b-6acfec55c1c99e2a23ebbd9b
- V-Agent (agente de escritorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Job de evaluación canónica V3: https://huggingface.co/jobs/IsValorum/6ac97502095c57808930b6b1
- Job de la receta anterior: https://huggingface.co/jobs/IsValorum/6ac9202ffee2c9007017aab3
- Apoyo al autor de cuantización: https://ko-fi.com/isvalorum
