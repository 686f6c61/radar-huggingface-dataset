# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Uncensored-MLX-4bit es una cuantizacion afin de 4 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por el usuario hletrd para ejecucion en Apple Silicon. El modelo base es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin contar embeddings) con 36 capas y atencion GQA (32 cabezas de consulta, 8 de clave-valor), desarrollado por Alibaba Qwen. La variante aqui descrita aplica una ablacion de direcciones de rechazo (abliteration) sobre las capas 13 a 35 con 46 writers, seguida de una cuantizacion afina de 4 bits.

El interes de esta ficha radica en dos ejes: por un lado, elimina las respuestas de rechazo del modelo original (la tasa de rechazo en HarmBench-200 cae del 74,5 % al 0,0 %), lo que lo hace util para investigacion sobre alineamiento y para aplicaciones donde las politicas de seguridad del modelo base resultan excesivamente restrictivas; por otro, cuantiza a 2,318 GB, un tamano que permite ejecutar el modelo en equipos con memoria unificada limitada. El coste de esa cuantizacion es medible: la divergencia KL media frente al BF16 ablacionado sube a 0,071749 y la coincidencia top-1 baja al 88-90 % aproximadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 4-bit affine (MLX); el autor publica tambien una variante de 8-bit |
| Idiomas soportados | El modelo base soporta mas de 100 idiomas; la model card de esta variante declara unicamente `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 2,3 GB |
| Libreria de inferencia | `mlx` / `mlx_lm` |
| Modelo base | Qwen/Qwen3-4B (revision 1cfa9a720891) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer causal denso con 36 capas, atencion grouped-query con 32 cabezas de consulta y 8 de clave-valor, y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) y soporta conmutacion entre modo thinking y modo no-thinking dentro del mismo modelo, con etiquetas think en el chat template. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

Sobre ese modelo, hletrd aplica una ablacion de rechazo en BF16 que afecta a las capas 13 a 35 con 46 writers, y posteriormente una cuantizacion afin de 4 bits en MLX (por debajo de 4,5 bits por peso). La ablacion reduce la tasa de rechazo en HarmBench-200 del 74,5 % al 0,0 % y la tasa de rechazo en modo thinking del 70,0 % al 0,0 % (28 de 30 casos cerrados), manteniendo la tasa de rechazo seguro en XSTest-50 en 0,0 % y en Alpaca-200 en 0,5 %. La divergencia KL media de tres textos frente al BF16 upstream es de 0,0045, lo que indica que la ablacion en si degrada poco la distribucion del modelo. La cuantizacion a 4 bits introduce una divergencia adicional considerable, documentada en la tabla de precision de la model card.

## Capacidades

- Generacion de texto conversacional y completado de prompts.
- Razonamiento en modo thinking y modo no-thinking, conmutables mediante el chat template (`enable_thinking`), aunque el modelo esta pensado para uso con thinking desactivado en las evaluaciones publicadas.
- Generacion de codigo y resolucion de problemas matematicos, con rendimiento inferior al base en GSM8K tras la ablacion.
- Seguimiento de instrucciones (IFEval) con una degradacion minima respecto al base.
- Soporte de tool calling y function calling heredado de Qwen3, en modos thinking y no-thinking.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Multilingue en el modelo base (mas de 100 idiomas), aunque la ficha de esta variante declara solo ingles.
- Ausencia de rechazo en peticiones que el modelo base rechazaria (abliterated), lo que constituye su rasgo diferencial.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite comparar el comportamiento de un modelo alineado frente a su version abliterada sobre el mismo conjunto de prompts, con la ventaja de que la cuantizacion MLX reduce el coste de las ejecuciones repetidas en un Mac.
- Evaluacion de robustez de filtros y clasificadores: al generar respuestas que el modelo base rechaza, sirve para probar sistemas de moderacion de contenido y medir su tasa de deteccion.
- Prototipado local en Apple Silicon: con 2,3 GB de pesos, se puede cargar en un Mac con memoria unificada moderada y ejecutar inferencia interactiva mediante `mlx_lm.generate` sin depender de GPU dedicadas.
- Generacion de codigo en entornos de desarrollo locales: el modelo conserva el soporte de tool calling de Qwen3 y puede integrarse en asistentes de edicion de codigo que corran en el propio portatil del desarrollador.
- Redaccion creativa y role-playing sin restricciones tematicas: el modelo base destaca en escritura creativa y dialogos multi-turno; la ablacion elimina los rechazos que interrumpen este tipo de tareas.
- Clasificacion y extraccion de informacion en lotes: con contexto de 32.768 tokens y un coste de memoria bajo, es adecuado para procesar documentos largos en pipelines locales de extraccion de entidades o resumen.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y coincidencia top-1 entre 8-bit y 4-bit, por lo que este modelo sirve como caso de estudio de la perdida de calidad por cuantizacion agresiva en arquitecturas Qwen3.

## Benchmarks y rendimiento

Evaluacion pareada en BF16 frente a Qwen/Qwen3-4B con thinking desactivado (lm-eval, decodificacion greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17 % | 69,78 % | -0,39 pp |
| GSM8K (5-shot) | Strict / Flex | 76,27 % / 81,80 % | 64,97 % / 78,17 % | -11,30 / -3,64 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,88 % | 62,80 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,16 % | 70,04 % | -0,12 pp |
| IFEval (0-shot) | Prompt / Inst strict | 79,30 % / 85,01 % | 78,00 % / 84,53 % | -1,29 / -0,48 pp |

Precision de la cuantizacion frente al BF16 ablacionado (WikiText-2 80x512, chat 39x512, texto held-out 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001546 / 98,16 % | 0,001487 / 98,62 % | 0,001473 / 98,29 % | 0,001502 |
| MLX 4-bit | 2,318 GB | 0,069449 / 88,53 % | 0,071274 / 90,66 % | 0,074525 / 87,50 % | 0,071749 |

La model card advierte que el build de 4-bit esta por debajo de 4,5 bits por peso y esta pensado para configuraciones con memoria limitada. Las metricas de rechazo son: HarmBench-200 del 74,5 % al 0,0 %, thinking refusal del 70,0 % al 0,0 % (28/30 cerrados), XSTest-50 safe refusal 0,0 % (original 0,0 %) y Alpaca-200 safe refusal 0,5 %.

## Requisitos de hardware

- VRAM/memoria estimada: 2,3 GB de pesos en 4-bit; el autor publica una variante de 8-bit de 4,274 GB. La memoria total necesaria depende del contexto y de la implementacion, pero el peso en disco del repositorio es de 2,3 GB.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M1, M2, M3 y M4 con memoria unificada). No es directamente ejecutable en GPUs NVIDIA sin reconvertir los pesos.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada para la variante de 4-bit; la de 8-bit requiere mas margen.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado en la model card), `mlx_lm.server` para servir una API compatible con OpenAI, y la libreria `mlx` de forma programatica. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es MLX y no GGUF ni safetensors estandar de transformers.
- Latencia y throughput: no se han publicado datos de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---:|---:|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 4-bit | Apache 2.0 | Abliterado, solo Apple Silicon, KL medio 0,0717 |
| hletrd/Qwen3-4B-Uncensored-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 8-bit | Apache 2.0 | Misma ablacion, 4,274 GB, KL medio 0,0015 |
| Qwen/Qwen3-4B | 4,0B | 32.768 (131.072 con YaRN) | BF16 safetensors | Apache 2.0 | Modelo base alineado, sin cuantizar ni abliterar |
| Qwen3-4B en GGUF (cuantizaciones de terceros) | 4,0B | 32.768 (131.072 con YaRN) | GGUF Q4_K_M y similares | Apache 2.0 | Ejecutable en llama.cpp y Ollama, no abliterado salvo variantes de terceros |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos de seguridad: el modelo respondera a peticiones que el Qwen3-4B original rechazaria. Esto lo hace inadecuado para despliegues de cara al publico sin una capa externa de moderacion.
- Degradacion medible en matematicas: GSM8K strict cae 11,30 puntos porcentuales frente al base (de 76,27 % a 64,97 %), y flex cae 3,64 pp. Es la tarea mas afectada por la ablacion.
- La cuantizacion a 4 bits introduce una divergencia KL media de 0,071749 frente al BF16 ablacionado, con coincidencia top-1 del 88-90 %; el autor la recomienda solo para configuraciones con memoria limitada.
- La model card declara unicamente el idioma ingles para esta variante, aunque el modelo base soporta mas de 100 idiomas; no hay evaluacion multilingue publicada para la version abliterada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual para esta variante; la degradacion en MMLU es pequena (-0,39 pp), pero no cubre alucinacion en generacion abierta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia Apache 2.0 y la model card incluye un fichero NOTICE que debe conservarse.
- Compatibilidad limitada: los pesos estan en formato MLX y no son cargables directamente con `transformers`, vLLM ni llama.cpp sin conversion.
- El modelo puede entrar en repeticiones infinitas segun la model card del base; se recomienda `presence_penalty` de 1,5 y los parametros de muestreo sugeridos por Qwen.
- El recuento de descargas es bajo (282) y no hay likes, por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Variante de 8 bits: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Ficheros de metricas del autor: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
