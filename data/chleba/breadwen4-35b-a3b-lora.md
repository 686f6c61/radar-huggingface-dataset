# chleba/breadwen4-35b-a3b-lora

## Resumen

Breadwen4-35B-A3B (`v3`) es un adaptador LoRA de rango 16 entrenado por el usuario chleba sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones de parametros activos y una tabla PLE de n-gramas de capa 2 de 20.000 millones de parametros. El adaptador se ha post-entrenado con una combinacion de SFT verificado con doble esfuerzo y anclaje KL, GRPO estabilizado con acumulacion de gradientes y un mecanismo de reranking latente contrastivo denominado JEPA (Detached Contrastive Tangent-Bundle Latent Reranking).

El objetivo declarado es mejorar el razonamiento y la generacion de codigo en un unico GPU de 32 GiB (RTX 5090) sin sacrificar capacidades generales. El autor afirma que, pese a entrenar solo con codigo Python verificable y matematicas olimpicas, se obtienen mejoras en evaluaciones no relacionadas con codigo (GPQA-Diamond +10,0 puntos, MMLU-Pro +5,0 puntos) y que el verificador latente alcanza un AUROC de 0,8609 en dominios no vistos.

La relevancia actual reside en su enfoque de eficiencia: un adaptador de 14 MB que se fusiona sin perdida en BF16 o en paquetes NVFP4, con un verificador adicional de 9,2 MB para reranking Best-of-N sin ejecucion de codigo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano total del repo es de 0,0 GB segun la API de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4 con atencion dispersa QSA; el modelo base incluye tabla PLE de n-gramas de capa 2 |
| Parametros totales | 35B en el modelo base; adaptador LoRA de 3,44M parametros |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GPTQ-Int4 (expertos enrutados), NVFP4 (Basalt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), .pt (verificador JEPA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en BF16/FP32 con `lora_alpha=32` y 3,44 millones de parametros, aplicado exclusivamente a las 10 capas de atencion dispersa QSA de Qwen4 (`layers.{3,7,11,...,39}.self_attn.{q,k,v,o}_proj`). Segun la model card, se fusiona sin perdida en safetensors BF16 o de forma bit-exacta en paquetes Basalt NVFP4, con un 0 % de sobrecoste en tiempo de ejecucion. El entrenamiento combina tres tecnicas: SFT verificado con doble esfuerzo y anclaje KL, GRPO con acumulacion de gradientes estabilizada y reranking latente contrastivo JEPA con gradiente detenido (`sg(z_b)`).

El verificador JEPA (`contrastive_jepa_verifier.pt`, 9,2 MB) implementa un `ContrastiveBlockTangentPredictor` y un `LatentTrajectoryVerifier` con pesos de reranking validados mediante validacion cruzada de 5 pliegues. El autor indica que el entrenamiento se realizo estrictamente sobre codigo Python verificable y matematicas de olimpiada, y que no se utilizo "benchmaxing". No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modos de esfuerzo configurables (`reasoning_effort="low"` y `"high"`).
- Generacion de codigo Python, con evaluacion en LiveCodeBench v6, HumanEval+ y MBPP+.
- Razonamiento matematico, incluyendo problemas de nivel olimpiada y AIME25.
- Reranking Best-of-N sin ejecucion de codigo mediante el verificador latente JEPA incluido.
- Capacidad de verificacion de trayectorias latentes con AUROC de 0,8609 en dominios no vistos.
- Soporte de plantilla de chat de Qwen4 mediante `apply_chat_template`.
- Compatibilidad con cuantizacion GPTQ-Int4 para ejecucion en un unico GPU de 32 GiB.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no se menciona explicitamente en la model card.

## Casos de uso

- Generacion de codigo Python en produccion: el modelo puede integrarse en pipelines de generacion asistida de codigo aprovechando su mejora declarada de +12,5 puntos en `pass@1` sobre el modelo base en tareas de codigo de bajo esfuerzo (60,42 % frente a 47,92 %).
- Reranking de soluciones sin ejecucion: el verificador JEPA incluido permite seleccionar la mejor de N trayectorias generadas sin ejecutar el codigo, lo que resulta util en entornos donde la ejecucion no es viable por coste o seguridad (el autor reporta un `latent_bo4@1` de 75,00 % frente a 60,42 % de `pass@1`).
- Razonamiento matematico de nivel avanzado: con `reasoning_effort="high"` y hasta 2048 tokens, el modelo mantiene un 85,0 % en MATH-500 niveles 4-5 y mejora en LiveCodeBench v6, adecuado para asistencia en problemas de competicion.
- Despliegue en estacion de trabajo con un unico GPU: al caber en una RTX 5090 de 32 GiB con GPTQ-Int4 (20,73 GiB de VRAM base), es apto para prototipado local de agentes de razonamiento sin infraestructura de cluster.
- Evaluacion de modelos y verificacion de trayectorias: el componente `LatentTrajectoryVerifier` puede emplearse como filtro de calidad en pipelines de generacion sintetica de datos, puntuando trayectorias sin necesidad de ejecutar tests.
- Investigacion en post-entrenamiento eficiente: el adaptador de 14 MB y el codigo de fusion incluido (`jepa_rsi/merge_safetensors.py`, `jepa_rsi/merge_to_basalt.py`) sirven como referencia reproducible para experimentos de LoRA sobre modelos MoE con atencion dispersa.
- Asistencia en ciencias no relacionadas con codigo: las mejoras declaradas en GPQA-Diamond (+10,0 %) y MMLU-Pro (+5,0 %) sugieren uso como asistente de preguntas de nivel avanzado en fisica, quimica y biologia, aunque con muestras pequenas (n=20).

## Benchmarks y rendimiento

Resultados declarados por el autor en evaluaciones retenidas (greedy, n=1) frente al modelo base Qwen4-35B-A3B:

| Benchmark | Base Qwen4-35B-A3B | Breadwen4 v3 | Delta |
|---|---|---|---|
| GPQA-Diamond (n=20) | 50,0 % | 60,0 % | +10,0 % |
| MMLU-Pro (n=20) | 75,0 % | 80,0 % | +5,0 % |
| BBH Logic (n=20) | 100,0 % | 95,0 % | -5,0 % |
| Media 60 tareas generales | 75,00 % | 78,33 % | +3,33 % |
| LiveCodeBench v6 (n=18) | 44,4 % | 50,0 % | +5,6 % |
| MATH-500 niveles 4-5 (n=20) | 85,0 % | 85,0 % | 0,0 % |
| Media 42 tareas dificiles | 59,52 % | 61,90 % | +2,38 % |
| Codigo bajo esfuerzo `pass@1` (n=24) | 47,92 % | 60,42 % | +12,5 % |
| Codigo bajo esfuerzo `pass@4` (n=24) | 58,33 % | 79,17 % | +20,8 % |
| HumanEval+ p1 / p4 | 95,8 % / 100 % | 91,7 % / 100 % | -4,1 % / 0,0 % |
| MBPP+ p1 / p4 | 36,5 % / 53,8 % | 61,5 % / 92,3 % | +25,0 % / +38,5 % |
| AUROC verificador zero-shot | 0,300 (sin entrenar) | 0,8609 | transferencia entre dominios |

Nota: los tamanos de muestra son pequenos (n entre 18 y 60), por lo que las diferencias tienen alta incertidumbre estadistica. Los resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 20,73 GiB para el modelo base en GPTQ-Int4 con atencion QSA en BF16; el adaptador anade 14 MB y el verificador 9,2 MB.
- GPU recomendada segun el autor: una RTX 5090 de 32 GiB para ejecucion en un unico GPU.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GiB con cuantizacion GPTQ-Int4; en BF16 completo se requiere mas memoria (no se especifica la cifra exacta).
- Opciones de despliegue: `transformers` + `peft` (ruta estandar), cargador propio `code/qwen4_loader.py` para GPTQ-Int4, y fusion a Basalt NVFP4 mediante `jepa_rsi/merge_to_basalt.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica que el adaptador anade un 0 % de sobrecoste en tiempo de ejecucion y que la media de 60 tareas generales es un 7,1 % mas rapida que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breadwen4-35B-A3B v3 | 35B (3B activos) + LoRA 3,44M | no disponible | Media 78,33 % en 60 tareas generales; `pass@1` 60,42 % en codigo bajo esfuerzo | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Media 75,00 % en 60 tareas generales; `pass@1` 47,92 % en codigo bajo esfuerzo | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible en la informacion proporcionada es frente al modelo base. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Los tamanos de muestra de los benchmarks son muy pequenos (n entre 18 y 60), lo que limita la significancia estadistica de las mejoras declaradas.
- Los resultados proceden unicamente de la model card del autor y no han sido replicados de forma independiente.
- El modelo muestra un retroceso de -5,0 % en BBH Logic y de -4,1 % en HumanEval+ `pass@1`, lo que indica que las mejoras no son uniformes entre tareas.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al tratarse de un modelo de razonamiento y codigo, debe asumirse el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (Apache 2.0 segun la model card).
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad, y el tamano reportado por la API es de 0,0 GB frente a los aproximadamente 23 MB que declara la model card.
- La ejecucion en un unico GPU depende de una cuantizacion GPTQ-Int4 y de un cargador propio (`code/qwen4_loader.py`) no integrado en bibliotecas estandar.
- No se documenta soporte de tool calling, agentes ni modo thinking con etiquetas think, lo que limita su uso en pipelines de agentes sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/chleba/breadwen4-35b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper referenciado en tags: arxiv:2607.26056 (no verificado en la informacion disponible)
