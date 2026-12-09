# Hoyant-Su/Spancast

## Resumen

Spancast es un modelo borrador (drafter) nativo para decodificación especulativa, desarrollado por Haoyang Su y Weiran Huang. A diferencia de los drafters convencionales, que suelen ser versiones destiladas o recortadas del propio modelo objetivo, Spancast emplea una arquitectura no-Transformer independiente que opera sobre texto plano con un vocabulario borrador propio de 32.768 tokens. Su objetivo es acelerar la inferencia de modelos generativos de gran tamano sin necesidad de ajuste fino especifico por modelo objetivo.

El modelo se presenta como un acelerador universal: un unico checkpoint de 98,6 millones de parametros acelera 17 modelos objetivo de 15 familias distintas (3B-32B) en modo zero-shot, incluyendo Qwen3, Llama-3.1, Gemma-3, StarCoder2, GLM-4 y Phi-4-mini, entre otros. La propuesta resulta relevante porque elimina el coste de entrenar un drafter dedicado por cada modelo desplegado, algo especialmente util en pipelines de generacion de codigo donde el coste de inferencia es critico.

La arquitectura combina tres mecanismos: Grouped State Channel (GSC) para propagacion de estado recurrente esferico, Null-Key Attention para permitir que tokens novedosos se desvinculen del prefijo, y Masked Parallel Tree Decoding para generar candidatos en paralelo con una latencia de aproximadamente 2,25 ms en CUDA-Graph con K=32. El modelo se distribuye como pesos PyTorch (.pt) acompanados de un tokenizer BPE propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-Transformer, drafter con Grouped State Channel, Null-Key Attention y Masked Parallel Tree Decoding |
| Parametros totales | 98,6 M (6 bloques de prefijo + 2 celdas decodificadoras compartidas) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (longitud maxima usada en evaluacion) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt); tokenizer en JSON |

## Arquitectura y entrenamiento

Spancast no es un transformer al uso. Su nucleo es una arquitectura recurrente con estado esferico propagado mediante unit-RMS (Grouped State Channel), separada de las lecturas de caracteristicas con compuertas. Esta separacion busca mantener continuidad sintactica en horizontes largos. La Null-Key Attention anade una clave nula aprendida de valor cero y RoPE de fase continua, de modo que los tokens generados pueden abstenerse de atender al prefijo cuando no aporta informacion, a la vez que se agudiza la copia literal en tramos repetidos.

La decodificacion se realiza mediante Masked Parallel Tree Decoding: el drafter propone varios spans candidatos en paralelo y expande las ramas de mayor probabilidad con profundidad paralela constante. El modelo se evalua en modo greedy, en bfloat16, con batch size 1 y longitud maxima de 8.192 tokens sobre una NVIDIA H100. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre modelos objetivo de 3B a 32B.
- Transferencia zero-shot a 17 modelos objetivo de 15 familias sin ajuste fino especifico.
- Aceleracion especialmente marcada en generacion de codigo (StarCoder2-15B alcanza 5,02x de speedup).
- Copia literal de spans repetidos gracias a Null-Key Attention.
- Generacion paralela de candidatos con profundidad constante (K=32, ~2,25 ms de latencia en CUDA-Graph).
- Integracion con vLLM segun los tags del repositorio.
- No es un modelo de chat ni de instrucciones: no genera respuestas de forma autonoma, solo borradores para otro modelo.
- Soporte de tool calling, agentes o vision: no disponible (fuera del alcance del drafter).

## Casos de uso

- Aceleracion de inferencia en produccion de LLM de codigo: desplegar Spancast junto a StarCoder2-15B u OpenCoder-8B para reducir la latencia por token hasta 5,02x y 3,96x respectivamente, sin reentrenar un drafter dedicado.
- Servidores multi-modelo: al ser un unico checkpoint que cubre 15 familias, un proveedor de API puede usar el mismo drafter para todos sus modelos servidos, simplificando el mantenimiento del stack.
- Asistentes de autocompletado en IDE: la baja latencia del drafter (~2,25 ms por paso) y la buena aceptacion en spans de codigo repetitivo lo hacen adecuado para sugerencias en tiempo real.
- Pipelines de CI/CD con generacion de codigo: integrar Spancast en tareas de generacion de tests o parches donde el coste por token es alto y se ejecutan muchos lotes pequenos.
- Despliegue en hardware limitado: con solo 98,6 M de parametros, el drafter ocupa una fraccion minima de VRAM frente al modelo objetivo, permitiendo acelerar modelos de 7B-32B en GPUs con poca memoria adicional disponible.
- Investigacion en decodificacion especulativa: servir como baseline reproducible y como plataforma para estudiar transferencia cross-modelo y arquitecturas no-Transformer de drafter.
- Reduccion de coste energetico en inferencia: al disminuir el numero de pasos autorregresivos del modelo grande, se reduce el consumo por respuesta en cargas de generacion de codigo.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card: media de longitud de aceptacion (tau), latencia inter-token (ITL) y speedup en tiempo real bajo decodificacion greedy, bfloat16, batch 1, longitud maxima 8.192, en NVIDIA H100.

| Modelo objetivo | Familia | ITL AR (ms/tok) | tau media | ITL Spancast (ms/tok) | Speedup |
|---|---|---:|---:|---:|---:|
| SmolLM3-3B | HuggingFace SmolLM | 3,36 | 8,17 | 1,08 | 3,11x |
| Phi-4-mini | Microsoft Phi | 3,80 | 7,81 | 1,30 | 2,92x |
| Falcon3-7B | TII Falcon | 5,79 | 8,30 | 1,50 | 3,86x |
| OLMo-2-7B | AI2 OLMo | 6,03 | 6,79 | 1,80 | 3,35x |
| EXAONE-3.5-7.8B | LG EXAONE | 6,26 | 6,59 | 1,79 | 3,50x |
| Qwen3-8B | Alibaba Qwen3 | 6,61 | 6,98 | 1,90 | 3,48x |
| Llama-3.1-8B | Meta Llama | 6,16 | 7,49 | 1,64 | 3,76x |
| OpenCoder-8B | OpenCoder | 6,02 | 8,15 | 1,52 | 3,96x |
| Granite-3.3-8B | IBM Granite | 6,94 | 8,12 | 1,88 | 3,69x |
| InternLM3-8B | Shanghai AI Lab | 7,28 | 6,20 | 2,17 | 3,35x |
| Yi-1.5-9B | 01.AI Yi | 7,62 | 9,17 | 1,75 | 4,35x |
| Qwen3-14B | Alibaba Qwen3 | 11,03 | 7,17 | 2,93 | 3,76x |
| StarCoder2-15B | BigCode StarCoder2 | 12,11 | 9,02 | 2,41 | 5,02x |
| Gemma-3-27B | Google Gemma | 21,06 | 10,31 | 4,35 | 4,84x |
| Muse-Glimmer-30B | Meta Muse | 21,16 | 7,61 | 5,80 | 3,65x |
| Qwen2.5-32B | Alibaba Qwen2.5 | 24,26 | 6,88 | 5,68 | 4,27x |
| GLM-4-32B | Zhipu GLM | 24,14 | 7,83 | 5,33 | 4,53x |

No se proporcionan resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible; los datos son exclusivamente de aceptacion y latencia del drafter.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,2 GB en bfloat16 (98,6 M de parametros), mas la memoria del modelo objetivo.
- GPU recomendadas: NVIDIA H100 para los resultados publicados; cualquier GPU con soporte de CUDA-Graph y suficiente memoria para el modelo objetivo deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, el drafter por si solo ocupa una fraccion minima de VRAM; la viabilidad depende del modelo objetivo (por ejemplo, un 8B en bfloat16 requiere ~16 GB).
- Opciones de despliegue: repositorio de inferencia propio (run_inference.sh) y vLLM segun los tags; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia: ~2,25 ms por paso de decodificacion paralela con K=32 en CUDA-Graph; ITL medido entre 1,08 y 5,80 ms/tok segun modelo objetivo.
- Throughput: no disponible mas alla de los speedups por modelo.

## Comparativa con modelos similares

La informacion proporcionada no incluye comparaciones con otros drafters (EAGLE, Medusa, Lookahead Decoding u otros). Se ofrece una comparativa cualitativa con las aproximaciones habituales:

| Enfoque | Parametros | Entrenamiento por objetivo | Contexto | Licencia |
|---|---|---|---|---|
| Spancast | 98,6 M | No (zero-shot) | 8.192 | no disponible |
| Drafter destilado del objetivo (p. ej. EAGLE) | Variable, tipicamente cientos de M | Si, por cada modelo | Depende del objetivo | Depende del objetivo |
| Medusa heads | Pequeno, sobre el propio modelo | Si, por cada modelo | Depende del objetivo | Depende del objetivo |
| Lookahead Decoding | Sin modelo adicional | No | Depende del objetivo | N/A |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere siempre un modelo objetivo; no produce respuestas por si mismo.
- Los resultados publicados se limitan a decodificacion greedy, batch 1 y bfloat16 en H100; el comportamiento con sampling, batch mayor o cuantizacion no esta documentado.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no se especifican; el tokenizer es un BPE a nivel de byte propio del drafter, lo que anade complejidad de integracion.
- La evaluacion se limita a 18 benchmarks y 17 modelos; el rendimiento fuera de ese conjunto no esta verificado.
- Riesgo de alucinacion y sesgos: no aplica directamente al drafter, pero la aceptacion de tokens incorrectos puede degradar la calidad del modelo objetivo si la verificacion no es estricta.
- El checkpoint esta en formato .pt, no en safetensors ni GGUF, lo que limita su uso en ecosistemas como llama.cpp u Ollama.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoyant-Su/Spancast
- Paper en arXiv: https://arxiv.org/abs/2612.05048
- Pagina del proyecto: https://hoyant-su.github.io/Spancast/
- Repositorio de codigo: https://github.com/Hoyant-Su/Spancast
