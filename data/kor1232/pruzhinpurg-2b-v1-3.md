# kor1232/Pruzhinpurg-2B-v1.3

## Resumen

Pruzhinpurg-2B-v1.3 es un ajuste fino de 2.000 millones de parametros construido sobre Qwen/Qwen3.5-2B por el autor kor1232, dentro de su proyecto open source Pruzhinpurg. El objetivo es mejorar el razonamiento matematico, el seguimiento de instrucciones y el conocimiento enciclopedico del modelo base sin degradar sus capacidades generales, con especial atencion al ruso y al ingles.

La version 1.3 introduce el metodo RGD (Recursive Self-Distillation via Entropy-Filtered Rollouts), que autodestila trayectorias de razonamiento propias filtradas por baja entropia, combinado con un fusionado lineal de tres componentes mediante MergeKit (70 % del modelo RGD, 20 % de v1.2 y 10 % del base). El autor reporta un promedio de 61,12 % en su bateria de evaluacion, una mejora de 4,49 puntos sobre el modelo base.

Es relevante porque demuestra que tecnicas de autodestilacion y model merging permiten superar a un modelo base de 2B en tareas de razonamiento e instrucciones con una huella reducida, y porque publica pesos GGUF listos para GPUs de 4 y 6 GB de VRAM, lo que lo hace desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B), segun tags qwen3_5 |
| Parametros totales | 2B (declarados por el autor; recuento sin verificar en HF) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~1,29 GB), GGUF Q5_K_M (~1,50 GB); safetensors en fp16 segun benchmarks |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros, y se somete a un proceso de ajuste fino en tres etapas segun la model card: primero una version 1.1 con SFT y fusionado 80/20, luego una 1.2 con RL mediante GRPO y fusionado 75/25, y finalmente la 1.3 con el metodo RGD (autodestilacion recursiva con rollouts filtrados por entropia). El RGD genera un abanico de trayectorias de razonamiento sobre problemas logicos y matematicos, selecciona pares contrastivos entre las soluciones correctas mas cortas y de menor entropia frente a errores que el modelo produce con alta confianza, y ajusta sobre ellos.

El fusionado final combina un 70 % de los pesos del modelo RGD, un 20 % de Pruzhinpurg-2B-v1.2 y un 10 % del Qwen3.5-2B base, con el objetivo declarado de evitar la degradacion del conocimiento general. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; las etiquetas del repositorio mencionan dpo y grpo, pero no se aportan cifras.

## Capacidades

- Generacion de texto y conversacion en ruso e ingles.
- Razonamiento matematico y resolucion de problemas logicos (mejoras declaradas en GSM8K).
- Seguimiento de instrucciones complejas, incluida la generacion de JSON estricto con parametros recomendados de baja temperatura.
- Conocimiento enciclopedico (MMLU reportado en 61,96 %).
- Generacion de codigo: no documentada en la model card.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el ajuste via RGD se orienta a trayectorias de razonamiento.
- Capacidades multilingues limitadas a ruso e ingles declarados.
- Modo thinking: no disponible o no documentado.

## Casos de uso

- Asistente conversacional en ruso: el modelo esta ajustado especificamente para ruso e ingles, por lo que puede gestionar dialogos multi-turno en esos idiomas, con parametros recomendados de temperatura 0,6 y top_p 0,9 para conversacion.
- Resolucion de problemas matematicos en produccion educativa: el ajuste via RGD y la mejora declarada en GSM8K (62,00 %) lo hacen apto para correccion o resolucion paso a paso de ejercicios escolares, con temperatura 0,15 y repeat_penalty 1,1.
- Generacion de respuestas en formato JSON estricto: el autor recomienda bajas temperaturas para logica y JSON, lo que permite integrarlo en pipelines que requieran salida estructurada, como extraccion de campos o clasificacion de tickets.
- Despliegue embebido en hardware de consumo: las cuantizaciones GGUF Q4_K_M (~1,29 GB) y Q5_K_M (~1,50 GB) permiten ejecutarlo en GPUs de 4 a 6 GB de VRAM o en CPU, adecuado para prototipos, demos offline y aplicaciones de escritorio con llama.cpp, LM Studio u Ollama.
- Evaluacion de tecnicas de autodestilacion y merging: el repositorio documenta las versiones 1.1, 1.2 y 1.3 con distintas tecnicas (SFT, GRPO, RGD) y sus resultados, por lo que es un caso practico para investigadores que quieran reproducir o comparar pipelines de ajuste fino sobre modelos de 2B.
- Filtrado y moderacion de textos en ruso: como modelo de 2B con licencia Apache 2.0 y bajo coste de inferencia, puede usarse en tareas de clasificacion o reformulacion de contenido en servidores con recursos limitados.
- Generacion de texto de bajo coste en entornos con restricciones: para tareas de redaccion breve, resumen o reescritura donde no se requiera razonamiento avanzado ni contexto largo.

## Benchmarks y rendimiento

Resultados publicados en la model card con lm-evaluation-harness, `limit=50`, `max_gen_toks=512`, fp16:

| Modelo | Metodo | AVERAGE | GSM8K | IFEval (inst_loose) | HellaSwag (acc_norm) | MMLU | Delta |
|---|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | Base | 56,63 % | 56,00 % | 44,74 % | 64,00 % | 61,79 % | 0,00 % |
| Pruzhinpurg-2B-v1.1 | SFT + Merge (80/20) | 59,96 % | 60,00 % | 57,89 % | 60,00 % | 61,96 % | +3,33 % |
| Pruzhinpurg-2B-v1.2 | GRPO + Merge (75/25) | 60,29 % | 60,00 % | 59,21 % | 60,00 % | 61,96 % | +3,66 % |
| Pruzhinpurg-2B-v1.3 | RGD + Merge (70/20/10) | 61,12 % | 62,00 % | 60,53 % | 60,00 % | 61,96 % | +4,49 % |

Notas: la mejora se concentra en GSM8K e IFEval; en HellaSwag la version 1.3 pierde 4 puntos frente al base (60,00 % frente a 64,00 %). Las evaluaciones usan `limit=50`, una muestra reducida, por lo que las cifras tienen margen de variacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,29 GB para GGUF Q4_K_M y 1,50 GB para GGUF Q5_K_M (pesos); en fp16 los 2B parametros ocupan alrededor de 4 GB de VRAM solo para pesos.
- GPUs recomendadas: cualquier GPU con 4 GB de VRAM o mas para las cuantizaciones GGUF; modelos como RTX 3050 4 GB, RTX 4060 8 GB o superiores. En fp16, se recomienda al menos 6-8 GB (RTX 3060 12 GB, RTX 4070, A10, A100, H100).
- Cabe en GPU de consumo: si, en GPUs con 4 GB o mas usando GGUF Q4_K_M, y en CPUs modernas con Q5_K_M segun el autor.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (ejemplo con `llama-cli`), y por formato safetensors compatible con vLLM o TGI aunque no se documentan en la model card.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruzhinpurg-2B-v1.3 | 2B | no disponible | AVERAGE 61,12 % (GSM8K 62,00 %, MMLU 61,96 %, IFEval 60,53 %) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen3.5-2B | 2B | no disponible | AVERAGE 56,63 % (GSM8K 56,00 %, MMLU 61,79 %, IFEval 44,74 %) | Apache 2.0 | Hugging Face |
| Pruzhinpurg-2B-v1.2 | 2B | no disponible | AVERAGE 60,29 % (GSM8K 60,00 %, MMLU 61,96 %, IFEval 59,21 %) | Apache 2.0 | Hugging Face |
| Otros modelos de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen3.5-2B y entrenarse con datos no descritos, heredara los sesgos del base y del dataset de ajuste no detallado.
- Riesgo de alucinacion: presente en un modelo de 2B; los benchmarks se miden con `limit=50`, una muestra pequena que puede sobreestimar el rendimiento real.
- Limitaciones de contexto e idioma: solo ruso e ingles declarados; la longitud de contexto no se especifica, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B y de los pesos derivados.
- La mejora en HellaSwag cae de 64,00 % (base) a 60,00 % (v1.3), lo que sugiere cierta perdida en sentido comun y comprension general tras el ajuste.
- El recuento de parametros no esta verificado en Hugging Face; el tamano del repositorio es de 7,1 GB, coherente con safetensors fp16 mas GGUF.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kor1232/Pruzhinpurg-2B-v1.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de herramientas de evaluacion citado en la model card (lm-evaluation-harness): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
