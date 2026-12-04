# Hoyant-Su/Spancast

## Resumen

Spancast es un modelo borrador (*drafter*) nativo para decodificacion especulativa, desarrollado por Haoyang Su y Weiran Huang. A diferencia de los drafters convencionales, que suelen ser versiones reducidas del modelo objetivo o cabezas auxiliares acopladas a su tokenizador, Spancast opera sobre texto plano con un vocabulario de borrador independiente (BPE a nivel de byte, 32.768 entradas). Esto le permite acelerar 17 LLM objetivo de 15 familias distintas (3B–32B) sin ajuste fino especifico para cada modelo.

El modelo insignia liberado, `step_72000.pt`, tiene 98,6 millones de parametros y se compone de 6 bloques de prefijo mas 2 celdas decodificadoras compartidas. No es un transformer: emplea una arquitectura recurrente con *Grouped State Channel* (GSC) y *Null-Key Attention*, disenada para mantener continuidad sintactica en horizontes largos y para copiar fielmente tramos repetidos. La decodificacion se realiza mediante un arbol paralelo enmascarado con profundidad constante (~2,25 ms de latencia CUDA-Graph con K=32 en H100).

Su relevancia actual radica en que desacopla el borrador del modelo objetivo: un unico checkpoint de ~0,4 GB acelera entre 2,9x y 5,0x la generacion en modelos tan dispares como SmolLM3-3B, Llama-3.1-8B, StarCoder2-15B o Qwen2.5-32B, con una longitud media de aceptacion entre 6,2 y 10,3 tokens. Esta pensado especialmente para generacion de codigo, aunque los benchmarks cubren 18 tareas diversas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente nativa no transformer con Grouped State Channel (GSC) y Null-Key Attention; decodificacion paralela en arbol enmascarada |
| Parametros totales | 98,6 M (checkpoint `step_72000.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; evaluado con modelos objetivo de hasta 8.192 tokens de longitud maxima |
| Tipos de cuantizacion | No disponible (pesos en `bfloat16` para evaluacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch); tokenizador en `drafter_tokenizer.json`; configuracion en `config.yaml` |

## Arquitectura y entrenamiento

Spancast abandona el transformer para el borrador y apuesta por una arquitectura recurrente con dos mecanismos propios. El *Grouped State Channel* (GSC) desacopla la propagacion del estado esferico recurrente (normalizado con unit-RMS) de las lecturas de caracteristicas con compuertas, lo que favorece la continuidad sintactica sobre horizontes largos. La *Null-Key Attention* anade a la atencion de prefijo una clave nula aprendida (con valor cero) y RoPE de fase continua, de modo que los tokens novedosos pueden abstenerse de atender al prefijo mientras se agudiza la copia literal en tramos repetidos.

La decodificacion se organiza como un arbol paralelo enmascarado: el borrador propone varios candidatos a la vez y expande las ramas de mayor probabilidad con profundidad paralela constante, con una latencia de aproximadamente 2,25 ms por paso CUDA-Graph con K=32. El modelo se entrena sobre texto plano con su propio vocabulario, lo que explica la transferencia cero-shot a familias y tokenizadores distintos. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en el paper arXiv:2612.05048.

## Capacidades

- Generacion de borradores para decodificacion especulativa: propone secuencias candidatas que el modelo objetivo verifica, acelerando la inferencia autoregresiva.
- Transferencia cero-shot: funciona con 17 modelos objetivo de 15 familias (SmolLM, Phi, Falcon, OLMo, EXAONE, Qwen, Llama, OpenCoder, Granite, InternLM, Yi, StarCoder2, Gemma, Muse, GLM) sin ajuste fino por modelo.
- Operacion sobre texto plano: no depende del tokenizador del modelo objetivo, gracias a su vocabulario BPE independiente de 32.768 entradas.
- Copia fiel de tramos repetidos: la Null-Key Attention mejora la aceptacion en spans verbatim, util en codigo y plantillas.
- Decodificacion paralela en arbol: expande multiples ramas de candidatos en profundidad constante.
- Enfoque en generacion de codigo: el diseno y los benchmarks estan orientados a la "era del codigo", con resultados destacados en StarCoder2-15B y OpenCoder-8B.
- No es un modelo de chat ni de proposito general: no genera respuestas finales por si mismo, solo borradores que otro LLM verifica.

## Casos de uso

- Aceleracion de servidores de codigo: desplegar Spancast junto a StarCoder2-15B o OpenCoder-8B para reducir la latencia de autocompletado en IDE, con speedups medidos de 5,02x y 3,96x respectivamente en H100.
- Reduccion de costes en inferencia de LLM: usar el drafter con Llama-3.1-8B o Qwen3-8B en produccion para bajar el ITL de ~6 ms a ~1,6–1,9 ms por token, manteniendo la calidad del modelo objetivo.
- Servicio multi-modelo con un unico drafter: al no requerir ajuste por modelo, un solo checkpoint de 0,4 GB sirve para toda la flota de modelos de 3B a 32B de una plataforma.
- Generacion de codigo en pipelines de CI/CD: acelerar la sintesis de parches o tests con modelos de 14B–32B (Qwen3-14B, Qwen2.5-32B, GLM-4-32B) donde la latencia autoregresiva es el cuello de botella.
- Investigacion en decodificacion especulativa: servir como linea base nativa no transformer para comparar con drafters tipo EAGLE o Medusa sobre los mismos 18 benchmarks.
- Prototipado en GPU de consumo: al ocupar solo ~0,4 GB, el drafter puede acompanar a modelos de 7B–8B cuantizados en una sola RTX 4090, siempre que el runtime soporte el flujo de verificacion.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card: longitud media de aceptacion (τ), latencia inter-token (ITL) y speedup en tiempo real con decodificacion greedy, `bfloat16`, batch 1 y longitud maxima 8.192 en NVIDIA H100.

| Modelo objetivo | Familia | ITL AR (ms/tok) | τ medio Spancast | ITL Spancast (ms/tok) | Speedup |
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

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para el drafter, lo cual es coherente con su funcion: no se evalua como generador autonomo sino por su tasa de aceptacion y latencia.

## Requisitos de hardware

- VRAM para el drafter: ~0,4 GB en `bfloat16` (98,6 M de parametros), mas el coste del arbol de candidatos y del estado recurrente.
- VRAM total: dominada por el modelo objetivo; por ejemplo, ~16 GB para un 8B en bf16 o ~6–8 GB cuantizado a 4 bits, mas el drafter.
- GPU recomendadas: NVIDIA H100 para los resultados publicados; A100 80 GB valida para modelos objetivo de hasta 32B; RTX 4090 (24 GB) suficiente para objetivos de 7B–14B en bf16 o 32B cuantizados.
- GPU de consumo: si, el drafter cabe en cualquier GPU con mas de 1 GB libre; el limite lo pone el modelo verificado.
- Despliegue: repositorio GitHub oficial con `run_inference.sh`; integracion con vLLM citada en los tags. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia: ~2,25 ms por paso de borrador con K=32 en H100 (CUDA-Graph); ITL final medido entre 1,08 y 5,80 ms/token segun modelo objetivo.
- Throughput: no disponible como valor absoluto; los datos publicados son con batch 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Transferencia a otros modelos |
|---|---|---|---|---|---|
| Spancast | Drafter nativo no transformer | 98,6 M | Recurrencia GSC + Null-Key Attention, vocabulario propio | No disponible | Cero-shot a 17 objetivos / 15 familias |
| EAGLE (referencia) | Drafter tipo transformer | Variable (cabezas acopladas) | Predice features ocultas del objetivo | No disponible en esta ficha | Requiere entrenamiento por modelo objetivo |
| Medusa (referencia) | Cabezas especulativas | Variable | Multiples cabezas sobre el modelo base | No disponible en esta ficha | Acoplado al modelo base |
| Lookahead decoding | Metodo sin drafter | 0 | Ramas de n-gramas | No aplica | Generico pero menor speedup tipico |

La comparativa cuantitativa con EAGLE o Medusa no esta disponible en la informacion proporcionada; los unicos numeros publicados son los speedups frente a decodificacion autoregresiva del propio modelo objetivo.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: sin un modelo objetivo que verifique, no produce respuestas utiles.
- Licencia no especificada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas no declarados: el rendimiento multilingue no esta documentado; los benchmarks se centran en codigo e ingles tecnico.
- Resultados medidos solo en H100, batch 1 y greedy: el comportamiento con sampling, batch grande o GPUs distintas no esta publicado.
- Dependencia del runtime: requiere el repositorio oficial o integracion con vLLM; no hay soporte documentado para llama.cpp u Ollama.
- Riesgo de aceptacion baja en dominios muy alejados del entrenamiento (texto creativo, idiomas no vistos), lo que reduciria el speedup.
- Modelo muy reciente y con traccion minima (0 descargas, 1 like en el momento de la consulta): ecosistema y validacion externa practicamente inexistentes.
- El paper esta fechado en 2026 y el identificador arXiv es futuro respecto a la practica habitual; verificar su disponibilidad real antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoyant-Su/Spancast
- Paper arXiv: https://arxiv.org/abs/2612.05048
- Repositorio GitHub: https://github.com/Hoyant-Su/Spancast
- Checkpoint directo: https://huggingface.co/Hoyant-Su/Spancast/blob/main/step_72000.pt
- Tokenizador: https://huggingface.co/Hoyant-Su/Spancast/blob/main/drafter_tokenizer.json
- Configuracion: https://huggingface.co/Hoyant-Su/Spancast/blob/main/config.yaml
