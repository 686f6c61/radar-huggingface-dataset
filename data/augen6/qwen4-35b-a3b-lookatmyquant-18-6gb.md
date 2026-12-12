# augen6/Qwen4-35B-A3B-LookAtMyQuant-18.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-18.6GB es una compresion del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. El autor de esta version, augen6, aplica el compilador de cuantizacion LookAtMyQuant v4 para reducir los pesos de 69,06 GB en BF16 a 18,57 GB en memoria de GPU (26,49 GB en disco), sin fine-tuning ni reentrenamiento del modelo original.

La propuesta central es comprimir un MoE de 35B parametros totales (3B activos por token, segun la nomenclatura A3B) hasta que quepa en una sola GPU consumer o en un Apple Silicon de gama alta, manteniendo practicamente intacta la calidad del BF16 original. Segun la model card, el checkpoint retiene el 99,67% del rendimiento del BF16 sin tocar en un conjunto de evaluacion de razonamiento largo (AIME 2025, GPQA Diamond y LiveCodeBench v6).

El modelo es relevante porque demuestra que la cuantizacion agresiva de MoE con tablas n-gram externas y streaming desde SSD puede llevar inferencia de un modelo de clase 35B a hardware mucho mas modesto, con divergencia KL de 0,0315 nats por token frente al BF16 en contexto de 4K. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 (compilador propietario); pesos comprimidos a 18,57 GB en GPU |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | Pesos propietarios del runtime LookAtMyQuant (no safetensors ni GGUF estandar); tabla n-gram en disco de 6,88 GB; embedding BF16 de 16 bits |
| Tamano en disco | 26,49 GB (incluye tabla n-gram de 6,88 GB y embedding BF16) |
| Memoria de GPU | 18,57 GB (excluye embedding CPU de 1,02 GB y tabla n-gram en SSD) |
| Libreria | trellis (runtime LookAtMyQuant >= 0.6.1) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token. La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentacion oficial de Qwen, que no se incluye en la informacion proporcionada.

La innovacion tecnica de este checkpoint es el compilador LookAtMyQuant v4, que comprime los pesos del transformer de 69,06 GB a 18,57 GB sin reentrenamiento. El esquema separa tres componentes: los pesos comprimidos del transformer, un embedding de tokens en BF16 de 1,02 GB que reside en CPU (0 MB de RAM en v0.6.2) y una tabla n-gram de 6,88 GB que se transmite desde SSD durante la inferencia. La model card reporta una tasa de cambio de router del 7,27% y una divergencia KL de 0,0315 nats por token frente al BF16 en contexto de 4K, lo que indica que la compresion preserva en gran medida el comportamiento del modelo original. El checkpoint tambien soporta decodificacion especulativa nativa (MTP) con un drafter de 51,9 MB que mantiene paridad exacta de tokens en modo greedy (1,15 tokens por paso de verificacion).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, incluyendo modo de razonamiento largo (reasoning_effort="xhigh" en la evaluacion).
- Razonamiento matematico de competicion: AIME 2025 evaluado con avg@10.
- Razonamiento cientifico de posgrado: GPQA Diamond.
- Generacion de codigo: LiveCodeBench v6, con soporte de razonamiento previo a la respuesta.
- Capacidad de pensamiento extendido con presupuesto de hasta 128.000 tokens de salida en la evaluacion.
- Decodificacion especulativa nativa (MTP) con drafter dedicado para acelerar la generacion.
- Capacidades multimodales (vision) mencionadas en la model card como parte del modelo base, aunque el detalle esta truncado en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (en).

## Casos de uso

- Razonamiento matematico asistido en entornos de investigacion: el modelo mantiene un 95,33% en AIME 2025 con la cuantizacion, por lo que puede usarse para resolver problemas de competicion y verificar demostraciones en una sola GPU de 24 GB.
- Generacion de codigo en pipelines de desarrollo: con un 72,95% en LiveCodeBench v6, es adecuado para autocompletar funciones, generar tests y resolver tareas de programacion competitiva dentro de un IDE o un pipeline de CI, siempre que se acepte el runtime propietario.
- Evaluacion de modelos de razonamiento en hardware limitado: investigadores que necesiten reproducir resultados de un MoE de 35B sin acceso a un nodo multi-GPU pueden desplegar este checkpoint en una H100 o en un Apple M5 Max.
- Prototipado de asistentes tecnicos en local: al caber en 18,57 GB de VRAM, permite levantar un asistente de razonamiento y codigo en una estacion de trabajo con una RTX 4090 o similar, sin depender de la nube.
- Investigacion sobre cuantizacion de MoE: el checkpoint sirve como referencia para estudiar el impacto de la compresion en el enrutamiento (7,27% de router flip) y en la calidad final frente al BF16.
- Despliegue en Apple Silicon para desarrollo offline: el runtime MLX permite ejecutar el modelo en un M5 Max a 44,1 tokens/s, util para entornos de desarrollo sin GPU NVIDIA.
- Generacion de soluciones verificables con decodificacion especulativa: el drafter de 51,9 MB permite acelerar la generacion manteniendo paridad exacta en modo greedy, util en servicios de inferencia de baja latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el protocolo `GSQ-RCO-eval` xhigh (1.419 completaciones por modelo, `max_tokens=128.000`, `temperature=1.0`, `top_p=0.95`, `top_k=20`). AIME 2025 con avg@10, GPQA Diamond con pass@1 sobre n=3, LiveCodeBench v6 con pass@1 sobre n=3.

| Modelo | VRAM (GB) | Disco (GB) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar (eval propia) | 69,06 | 111,04 | 96,67 | 87,37 | 71,81 | 85,28 |
| BF16 sin tocar (tarjeta ISTA) | 69,06 | 111,04 | 95,33 | 88,72 | 70,86 | 84,97 |
| **LookAtMyQuant v4 18,6 GB (este repo)** | **18,57** | **26,49** | **95,33** | **86,70** | **72,95** | **85,00** |
| LookAtMyQuant v4 14,0 GB | 14,02 | 21,94 | 95,33 | 87,88 | 72,00 | 85,07 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00 | 87,54 | 71,24 | 84,59 |
| LookAtMyQuant v2 19,1 GB | 19,03 | 26,13 | 94,67 | 86,70 | 71,43 | 84,27 |
| ISTA-DASLab GSQ-RCO IQ3_S | 15,11 | 57,57 | 94,33 | 86,20 | 72,19 | 84,24 |

Rendimiento medido (single-stream, bs=1, incluyendo streaming de tabla n-gram desde SSD):

| Hardware | Backend | Memoria pico (GB) | Velocidad de decodificacion (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (`runtime_cuda`, con KV cache y drafter de 51,9 MB) | 19,44 | 68,8 |
| Apple M5 Max | Metal (`runtime_mlx`, carga en 4,09 s) | 19,05 | 44,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,57 GB para los pesos del transformer, mas KV cache; medido en 19,44 GB de pico en H100 con CUDA y 19,05 GB en Apple M5 Max.
- El embedding de tokens BF16 (1,02 GB) reside en CPU y la tabla n-gram (6,88 GB) se transmite desde SSD, por lo que se necesita espacio en disco y ancho de banda de almacenamiento.
- GPU recomendadas: NVIDIA H100 80 GB (68,8 tokens/s medidos). Cualquier GPU con al menos 20 GB de VRAM libre deberia poder alojar los pesos, aunque no se han publicado mediciones en otras tarjetas.
- GPU consumer: cabe en tarjetas con 24 GB de VRAM (RTX 4090, RTX 3090) segun el tamano de pesos, aunque no hay mediciones publicadas en esas tarjetas. No cabe en GPUs de 16 GB o menos.
- Apple Silicon: soportado via runtime MLX, medido en M5 Max a 44,1 tokens/s.
- Opciones de despliegue: exclusivamente el runtime LookAtMyQuant (`lookatmyquant >= 0.6.1`) con backends CUDA y MLX. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,8 tokens/s en H100 y 44,1 tokens/s en M5 Max en decodificacion single-stream. El drafter de decodificacion especulativa aporta 1,15 tokens por paso de verificacion en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM (GB) | Contexto | AIME 2025 (%) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| LookAtMyQuant v4 18,6 GB (este repo) | 35B totales / 3B activos | 18,57 | no disponible | 95,33 | no disponible | Hugging Face (runtime propietario) |
| LookAtMyQuant v4 14,0 GB | 35B totales / 3B activos | 14,02 | no disponible | 95,33 | no disponible | Hugging Face (runtime propietario) |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B totales / 3B activos | 14,03 | no disponible | 95,00 | no disponible | Hugging Face |
| ISTA-DASLab GSQ-RCO IQ3_S | 35B totales / 3B activos | 15,11 | no disponible | 94,33 | no disponible | Hugging Face |
| BF16 sin tocar (Qwen4-35B-A3B) | 35B totales / 3B activos | 69,06 | no disponible | 96,67 | no disponible | Hugging Face |

Las alternativas comparables son otras cuantizaciones del mismo modelo base Qwen4-35B-A3B. No se dispone de informacion sobre modelos de otros desarrolladores con el mismo tamano y categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar si permite uso comercial. Es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- El modelo solo declara soporte de ingles; no se han publicado capacidades multilingues.
- La cuantizacion introduce una divergencia respecto al BF16: 0,0315 nats por token de KL en contexto de 4K y un 7,27% de router flip, lo que puede afectar a tareas sensibles al enrutamiento fino.
- En la evaluacion se observaron 65 truncamientos por longitud en 1.419 completaciones (frente a 52 del BF16), lo que sugiere una ligera tendencia a generar respuestas mas largas o a agotar el presupuesto de tokens.
- El checkpoint depende de un runtime propietario (LookAtMyQuant) y de un formato de pesos no estandar; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en stacks existentes.
- La tabla n-gram se transmite desde SSD durante la inferencia, por lo que el rendimiento depende del ancho de banda del almacenamiento; en discos lentos la latencia puede degradarse.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o tasa de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto reciente sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-18.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con tabla completa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del compilador LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
