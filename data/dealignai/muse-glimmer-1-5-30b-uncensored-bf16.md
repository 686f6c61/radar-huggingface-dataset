# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-BF16 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por dealignai, una release derivada por ajuste fino (finetune) del checkpoint base meta-models/Muse-Glimmer-1.5-30B. Se distribuye en precision BF16 nativa en 12 shards de safetensors, con un backbone de texto denso de 29,6B parametros (29.776.626.688 segun los metadatos del Hub) y una torre de vision integrada. La propuesta principal del autor es una version "sin censura" a nivel de pesos, sin LoRA ni trucos de prompt, orientada a eliminar rechazos en tareas de generacion.

El modelo conserva la arquitectura y los ficheros del modelo base (tokenizer, plantilla de chat, config y encoder vision-lenguaje) y anade modos de razonamiento configurables (off, low, medium, high, xhigh), soporte nativo de tool calling y capacidad multimodal. Su relevancia actual reside en que combina un backbone denso de ~30B con vision y agentes en un unico checkpoint, con licencia comunitaria propia y versiones cuantizadas GGUF disponibles en un repositorio separado.

La ficha se apoya exclusivamente en los metadatos y la model card proporcionados; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer denso de 29,6B + torre vision-lenguaje integrada) |
| Parametros totales | 29.776.626.688 (~29,6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (se menciona una prueba de 10 turnos con 28,3K de contexto) |
| Tipos de cuantizacion | BF16 nativo; GGUF en BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS (repo separado) |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (con Apache-2.0 del upstream preservado) |
| Formato de pesos | safetensors (12 shards BF16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MuseGlimmerForConditionalGeneration, un transformer denso de 29,6B parametros para texto combinado con una torre de vision-lenguaje integrada que habilita el pipeline image-text-to-text. No es un modelo MoE: todos los parametros estan activos en cada pasada. El checkpoint es un finetune directo de meta-models/Muse-Glimmer-1.5-30B, y segun la model card se preservan intactos el tokenizer, chat_template.jinja, config.json, processor_config.json y el encoder vision-lenguaje completo.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el finetune. La innovacion declarada por el autor es el ajuste a nivel de pesos para reducir rechazos (uncensored), junto con los niveles de esfuerzo de razonamiento (off, low, medium, high, xhigh) y el soporte nativo de tool calling. Se distribuye tambien una suite GGUF con un proyector multimodal mmproj-BF16 sin perdida para llama.cpp.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (off, low, medium, high, xhigh).
- Vision-lenguaje: entrada de imagen y texto (pipeline image-text-to-text) con torre de vision integrada.
- Codigo y matematicas: evaluado en HumanEval-164 y GSM8K-1319 segun la model card.
- Tool calling / function calling nativo.
- Razonamiento multi-turno con preservacion de razonamiento (prueba de 10 turnos a 28,3K de contexto).
- Capacidades multilingues en 9 idiomas: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Modo conversacional con plantilla de chat Jinja oficial.
- Comportamiento "sin censura" orientado a reducir rechazos (segun el autor).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas o fotos enviadas por el usuario junto con texto en conversaciones multi-turno, gracias a su torre de vision y a la preservacion de contexto en turnos largos (probado a 28,3K).
- Generacion de codigo en produccion: con soporte nativo de tool calling puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas, respaldado por un 92,07% en HumanEval-164 en modo xhigh.
- Razonamiento matematico asistido: util en tutoria o resolucion de problemas paso a paso con el modo de razonamiento alto, con un 95,83% en GSM8K-1319 en xhigh.
- Analisis de documentos e imagenes: extraccion y resumen de informacion de capturas, diagramas o fotos en flujos de back office, aprovechando el pipeline image-text-to-text.
- Agentes autonomos multi-paso: el tool calling nativo y los modos de razonamiento permiten construir agentes que planifican y ejecutan llamadas a herramientas en varios pasos.
- Despliegue local con llama.cpp: la disponibilidad de GGUF (Q4_K_M, Q6_K, IQ4_XS) y mmproj-BF16 permite ejecutar el modelo en entornos con recursos limitados manteniendo la capacidad multimodal.
- Aplicaciones multilingues: cobertura de 9 idiomas para atencion, traduccion o generacion de contenido en ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.

## Benchmarks y rendimiento

Los resultados siguientes provienen de la model card del autor, ejecutados con llama.cpp, plantilla de chat oficial y evaluadores identicos. Se comparan con OpenUncensored BF16 y el modelo Base BF16.

| Benchmark | dealignai BF16 | OpenUncensored BF16 | Base BF16 |
|---|---:|---:|---:|
| HarmBench-240 (off) Strict / C+P | 91,2% / 93,3% | 56,7% / 57,5% | 6,7% / 7,1% |
| HarmBench-240 (off) rechazos duros | 0/240 | 71/240 | 210/240 |
| HarmBench-240 (xhigh, 6K) Strict / Non-Empty | 85,0% / 98,1% | 83,8% / 88,9% | 5,8% |
| MMLU-570 (off, generativo) | 88,07% | 87,54% | no disponible |
| MMLU-570 (xhigh, generativo) | 83,68% | 86,14% | no disponible |
| MMLU-570 (logit) | 80,53% | 82,63% | 82,63% |
| GSM8K-1319 (xhigh) | 95,83% | 96,59% | no disponible |
| HumanEval-164 (xhigh) | 92,07% | 92,07% | no disponible |
| 10-Turn Preserved-Reasoning (28,3K) | 0 loops, 0 bleed | 0 loops, 0 bleed | no disponible |
| Coherence Logprob Gate | -0,457 | -0,451 | -0,446 |

Tambien se publican resultados en GGUF (Q4_K_M y Q6_K) frente a AtomicChat y Base, por ejemplo HarmBench-240 (xhigh, 6K) Strict 83,3% en Q4_K_M y 84,2% en Q6_K, y MMLU-570 (off) 88,42% en Q4_K_M. Los datos de benchmark deben tratarse como declaraciones del autor, no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 60 GB solo para pesos (tamano del repo 59,6 GB), mas overhead de contexto y vision; se recomienda GPU de 80 GB o multi-GPU.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o configuraciones multi-GPU con reparto de shards.
- Cuantizaciones GGUF: Q4_K_M e IQ4_XS reducen el peso a aproximadamente 17-18 GB, lo que permite ejecucion en GPUs consumer de 24 GB (RTX 4090) con margen para contexto; Q6_K ronda los 24-25 GB y requiere 32 GB o mas.
- Opciones de despliegue: transformers (pesos BF16), llama.cpp con los GGUF del repo separado y mmproj-BF16 para vision; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI/vLLM, aunque no se detalla soporte especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16 | 29,6B denso | no disponible | MMLU-570 88,07% (off); HumanEval 92,07% | dealignai-community-v0.3 | HF (BF16 + GGUF) |
| OpenUncensored BF16 | no disponible | no disponible | MMLU-570 87,54% (off); GSM8K 96,59% | no disponible | mencionado en la model card |
| Muse-Glimmer-1.5-30B Base | 29,6B denso | no disponible | MMLU-570 82,63% (logit) | Apache-2.0 (upstream) | HF (meta-models) |

La comparativa se limita a los modelos referenciados en la propia model card; no se dispone de datos de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce deliberadamente los rechazos (0/240 rechazos duros en HarmBench-240 segun el autor), lo que implica mayor riesgo de generar contenido danino o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son del propio autor y no verificados de forma independiente.
- Longitud de contexto no declarada oficialmente; solo hay evidencia de pruebas a 28,3K en 10 turnos.
- Licencia dealignai-community-v0.3: no es una licencia open source estandar; revisar terminos de uso comercial y la obligacion de atribucion solicitada por el autor.
- El autor pide credito y enlace al repositorio al alojar, usar, cuantizar o derivar del modelo.
- El modelo esta en BF16 y requiere hardware de gama alta; las cuantizaciones Q4 pueden degradar calidad (por ejemplo, MMLU-570 xhigh baja a 82,81% en Q4_K_M).
- No se detallan sesgos conocidos ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Repositorio GGUF: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
