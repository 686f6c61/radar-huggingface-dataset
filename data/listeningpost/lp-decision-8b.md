# listeningpost/LP-Decision-8B

## Resumen

LP-Decision-8B es un modelo de decisión tipada ("typed decision engine") publicado por Listening Post sobre la base de google/gemma-4-E4B-it. No se trata de un modelo de propósito general entrenado desde cero, sino de un artefacto construido mediante una técnica que el autor denomina Weight-Space Programming: se combina el checkpoint base con un adaptador LoRA de rango 192 (denominado "flipped-LoRA thinking toggle") y un router ligero de dos capas, sin reentrenamiento adicional. El resultado declara 8,44B de parámetros servidos, dentro del bracket "<=10B" que anuncia el autor.

El modelo se presenta como un motor de decisión orientado a producir salidas estructuradas y tipadas a partir de un estado y un conjunto de preguntas, en lugar de texto libre. Según la model card, alcanza un "Public Decision Index 0.3" de 63,62 (raw 72,77, breadth 62,97) con cobertura del 100% (0 errores, 0 no soportados) y una latencia medida en una única RTX PRO 6000 de 47,1 ms de mediana (676,0 ms de media, 524,6 ms p80).

Es relevante ahora porque ejemplifica una tendencia de reutilización de pesos: partir de un modelo instructivo abierto y añadir capas de comportamiento (en este caso, un "toggle" de razonamiento y un router) sin reentrenar. La licencia Apache-2.0 y el etiquetado como "commercial-safe" y "100% US open-weight" son parte del atractivo declarado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-E4B-it) con adaptador LoRA de rango 192 y router de 2 capas |
| Parametros totales | 8,44B servidos (~16 GiB System-1 BF16 + ~8,5 GiB System-2 vLLM FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa vllm_max_model_len=16384) |
| Tipos de cuantizacion | BF16 (System-1) y FP8 (System-2 en vLLM); no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (lp_8b_think_lora_r192.safetensors, router_8b.pt) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: se construye por "Weight-Space Programming" a partir de google/gemma-4-E4B-it y del checkpoint Apache-2.0 StrandsAgents/strands-decider-E4B-gemma4-v2-2611 (System 1). El componente central es un adaptador LoRA de rango 192 que almacena el delta truncado por SVD entre los pesos del modelo base y los de System 1, con los valores singulares plegados simétricamente en las matrices A y B. El script build_think_vllm.py reconstruye el checkpoint "think" aplicando ese delta con signo +1,0 y escala 1,0 sobre los pesos de System 1, capturando el 99,77% de la energía de Frobenius del delta original y añadiendo ~0,44B de parámetros al total servido.

Sobre esa base se añade un router ligero de 2 capas que decide el modo de razonamiento, con parámetros declarados tau_obj=0,75, tau_lp=0,60, w_sys2=0,30 y agregación loglineal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor describe el proceso explícitamente como "zero-retraining". La innovación técnica destacable es, por tanto, el mecanismo de toggle de razonamiento reconstruido de forma exacta desde un adaptador LoRA truncado, más el router de decisión que selecciona entre System 1 y System 2.

## Capacidades

- Motor de decisión tipada: recibe un estado y un conjunto de preguntas y devuelve decisiones estructuradas mediante el método decide() del engine.
- Toggle de razonamiento ("thinking toggle"): alterna entre un modo System 1 (rápido) y un modo System 2 (con razonamiento) controlado por el router.
- Razonamiento multi-paso: el router y la agregación loglineal están diseñados para encadenar decisiones sobre estados.
- Cobertura declarada del 100% sobre el Public Decision Index 0.3 (0 errores, 0 no soportados).
- Integración con vLLM y con el paquete público strands-decider==0.4.0.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Enrutado de decisiones en pipelines de agentes: el engine decide() puede actuar como capa de selección entre acciones o herramientas en un agente, usando el router para elegir el modo de razonamiento según la complejidad del estado.
- Clasificación y tipado de estados en producción: dado un estado y un conjunto de preguntas, el modelo emite decisiones tipadas en lugar de texto libre, lo que facilita su validación y su consumo por sistemas posteriores.
- Automatización de triaje: en escenarios donde hay que decidir categoría, prioridad o siguiente paso a partir de un estado estructurado, el modelo ofrece salidas con cobertura declarada del 100% sobre el índice del autor.
- Moderation y policy checks: el patrón estado + preguntas encaja en la evaluación de políticas donde se requiere una decisión binaria o categórica por cada pregunta.
- Despliegue en GPUs de 40-80 GB: con gpu_memory_utilization=0.25, kv_cache_memory_bytes=4 GiB y vllm_max_model_len=16384, el autor indica que corre en ~30-32 GiB de VRAM con puntuaciones idénticas, lo que permite servirlo en una sola GPU consumer de gama alta o en una A100.
- Baja latencia interactiva: con una mediana de 47,1 ms en una RTX PRO 6000, es adecuado para decisiones en línea dentro de bucles de agente donde el coste por paso importa.
- Prototipado de sistemas de decisión con licencia Apache-2.0: al ser "commercial-safe", puede integrarse en productos sin las restricciones de licencias de modelos base más cerradas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public Decision Index 0.3 (global) | 63,62 |
| Public Decision Index 0.3 (raw) | 72,77 |
| Public Decision Index 0.3 (breadth) | 62,97 |
| Cobertura | 100,0% (0 errores, 0 no soportados) |
| Latencia mediana (bs=1, RTX PRO 6000) | 47,08 ms |
| Latencia media | 675,97 ms |
| Latencia p80 | 524,57 ms |
| VRAM pico (gpu_memory_utilization=0.55) | 75,24 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son los que reporta el autor en su model card.

## Requisitos de hardware

- VRAM estimada: pesos combinados ~24,5 GiB (~16 GiB System-1 BF16 + ~8,5 GiB System-2 vLLM FP8).
- VRAM pico medida en RTX PRO 6000 (96 GB): 75,24 GiB con gpu_memory_utilization=0,55; el autor atribuye ese pico a la preasignación de KV cache de vLLM.
- Configuración para 40 GB / 80 GB: gpu_memory_utilization=0,25, kv_cache_memory_bytes=4 * 1024**3 y vllm_max_model_len=16384, con un pico de ~30-32 GiB y puntuaciones idénticas en greedy (temperature=0,0).
- GPU recomendadas: RTX PRO 6000 (96 GB) verificada; A100 80 GB y GPUs de 40 GB compatibles según el autor. No se confirma soporte en GPUs consumer de 24 GB.
- Opciones de despliegue: vLLM (vllm==0.34.1rc1.dev474+g6b013f577), transformers==5.24.1, safetensors==0.8.0, strands-decider==0.4.0 y el script build_think_vllm.py para reconstruir think_vllm/.
- Stack verificado: Python 3.12.16, CUDA 13.0, torch==2.14.0.
- Latencia y throughput: mediana 47,08 ms, media 675,97 ms, p80 524,57 ms con bs=1 sobre 200 peticiones estratificadas; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Decision-8B | 8,44B servidos | no disponible | Decision Index 0.3: 63,62 | Apache-2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| StrandsAgents/strands-decider-E4B-gemma4-v2-2611 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base que permitan una comparación cuantitativa directa. Los dos modelos de la tabla son las referencias que el propio autor cita como origen del artefacto.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados declarados.
- El "Public Decision Index 0.3" es una métrica definida por el propio autor; no es un benchmark estándar y no es comparable con MMLU, HumanEval u otros.
- La latencia reportada es de una única GPU (RTX PRO 6000) y con bs=1; la media (676 ms) es muy superior a la mediana (47 ms), lo que indica alta variabilidad y posibles colas largas.
- El modelo no se entrena desde cero; su comportamiento depende de los checkpoints base y del adaptador, y el proceso de reconstrucción (build_think_vllm.py) debe ejecutarse correctamente para reproducir los pesos.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- La licencia Apache-2.0 se declara "commercial-safe", pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it antes de un uso comercial.
- El uso previsto es la decisión tipada mediante decide(); no está claro su comportamiento como modelo de texto general.
- No se especifican limitaciones de contexto más allá del ejemplo de vllm_max_model_len=16384.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-8B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint System 1: https://huggingface.co/StrandsAgents/strands-decider-E4B-gemma4-v2-2611
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
