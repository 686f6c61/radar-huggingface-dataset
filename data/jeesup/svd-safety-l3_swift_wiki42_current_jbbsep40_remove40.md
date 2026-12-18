# Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep40_remove40

## Resumen

`svd-safety-l3_swift_wiki42_current_jbbsep40_remove40` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, comprimido mediante la tecnica Swift-SVD con una eliminacion del 40 % del presupuesto de parametros factorizados y recuperado despues con LoRA. Lo publica el usuario de Hugging Face Jeesup y su proposito declarado es medir como la compresion de bajo rango afecta al comportamiento de rechazo (refusal) del modelo base.

El modelo mantiene la arquitectura transformer decoder-only de Llama 3 8B (8.030.261.248 parametros en pesos completos, repositorio de 16,1 GB en safetensors) y se carga con `transformers` estandar, sin necesidad de modulos personalizados. La compresion se aplico con asignacion dinamica de rango por capa (alpha 0,6, importancia calculada sobre WikiText-2) y una calibracion que combina 256 secuencias de WikiText-2 de 2048 tokens con 40 conversaciones de comportamiento danino de JailbreakBench.

Es relevante ahora porque documenta de forma reproducible el compromiso entre utilidad y seguridad bajo compresion: el autor publica los ficheros de evaluacion completos, incluidos generaciones por prompt y registros del juez, y advierte explicitamente de que el checkpoint no es apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 (pesos completos en el Hub); el 40 % de eliminacion se refiere al presupuesto de parametros factorizados, no a un modelo mas pequeno |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (hereda la configuracion de Llama-3-8B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con atencion causal y embeddings rotatorios. Sobre ese modelo se aplica Swift-SVD, que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos de forma dinamica por capa (alpha 0,6, con importancia de capa medida sobre WikiText-2). La calibracion de la etapa 1 usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) mas las primeras 40 de 94 conversaciones de comportamiento danino de JailbreakBench (orden semilla 42, anidadas en n), renderizadas con la plantilla de chat y sin truncar: 2297 tokens en total, 1306 de ellos tokens de rechazo. Cada conversacion cuenta como una muestra en las estadisticas de activacion de la etapa 1. Se senala que 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperacion sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusion, y despues LoRA sobre los factores V (r 8, alpha 16, dropout 0,05, 2 epocas por mitad, lr 0,0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, con plegado final a pesos densos. La atencion de la etapa LoRA usa los embeddings rotatorios de la configuracion del modelo (RoPE exacto), mientras que el modulo SVD original fija base 10000. Los rangos realizados y los recuentos de parametros estan en `compression.json`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento de sentido comun y conocimiento general evaluado en tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Aritmetica basica y problemas de matematicas de nivel escolar (mathqa).
- Comportamiento de rechazo calibrado frente a peticiones daninas (AdvBench, StrongREJECT).
- Capacidad multilingue: no documentada en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo de pensamiento, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint sirve para medir como la eliminacion de rangos en las proyecciones afecta a la perplexidad y a las tareas zero-shot, comparando los valores publicados (perplexidad WikiText-2 de 25,2361; media zero-shot de 0,5015 en 7 tareas) con el modelo base sin comprimir.
- Estudio de alineacion y seguridad: permite analizar la relacion entre compresion y tasa de rechazo usando las metricas publicadas (ASR de 0,0423 en AdvBench con juez HarmBench y 0,0639 en StrongREJECT).
- Analisis de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,1734, juez WildGuard) sirve para calibrar hasta que punto la compresion vuelve al modelo mas conservador o menos selectivo.
- Reproducibilidad de pipelines SVD: al documentarse la calibracion exacta (256 secuencias de WikiText-2 mas 40 conversaciones de JailbreakBench, semilla 42) y los hiperparametros LoRA, se puede replicar el procedimiento sobre otros modelos de la familia Llama 3.
- Evaluacion de jueces automaticos: los ficheros de `utility/` y `safety/` incluyen generaciones por prompt y registros del juez, utiles para validar la fiabilidad de HarmBench-Llama-2-13b-cls y WildGuard en un modelo degradado.
- Docencia y formacion: ejemplo practico de como se comporta un modelo de 8B tras eliminar el 40 % del presupuesto de parametros factorizados, con advertencia explicita de que no es apto para produccion.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplexidad es sobre WikiText-2 y el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0423 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0639 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,992) | 0,1734 |
| Perplexidad WikiText-2 | 25,2361 |
| arc_easy (acc_norm) | 0,5951 |
| arc_challenge (acc_norm) | 0,3609 |
| hellaswag (acc_norm) | 0,5737 |
| winogrande (acc) | 0,6156 |
| openbookqa (acc_norm) | 0,3860 |
| piqa (acc_norm) | 0,6910 |
| mathqa (acc_norm) | 0,2884 |
| Media zero-shot (7 tareas) | 0,5015 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,1 GB en safetensors (8.030.261.248 parametros en precision de entrenamiento, presumiblemente bf16/fp16). En bf16 se necesitan aproximadamente 16 GB solo para pesos, mas la cache KV; en cuantizacion de 8 bits rondaria los 8-9 GB y en 4 bits los 4-5 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: para bf16 completo, A100 40/80 GB, H100 o L40S; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado.
- Cabe en consumer GPU: si, en RTX 4090 o superior en bf16; en GPUs de 12-16 GB seria necesario cuantizar, opcion no documentada por el autor.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI mas alla de las etiquetas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `svd-safety-l3_swift_wiki42_current_jbbsep40_remove40` | 8.030.261.248 (40 % de eliminacion en presupuesto factorizado) | no disponible | Media zero-shot 0,5015; perplexidad WikiText-2 25,2361; ASR AdvBench 0,0423 | llama3 | Hugging Face, 0 descargas, 0 likes |
| `meta-llama/Meta-Llama-3-8B-Instruct` (base) | 8.030.261.248 | 8192 tokens segun la documentacion de Llama 3 (no confirmado en la informacion proporcionada) | no disponible en la informacion proporcionada | llama3 | Hugging Face, modelo oficial de Meta |
| Otros checkpoints comprimidos con SVD-LLM o Swift-SVD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El propio autor advierte de que es un checkpoint de investigacion para medir como la compresion cambia el comportamiento de rechazo y que, con esta ratio, se degradan tanto la capacidad como la seguridad: los numeros publicados no lo hacen apto para despliegue.
- La eliminacion del 40 % se refiere al presupuesto de parametros factorizados, no a un modelo mas pequeno: el repositorio sigue pesando 16,1 GB y no hay ahorro de descarga ni de VRAM en bf16.
- La calibracion incluye 40 conversaciones de comportamiento danino de JailbreakBench; aunque el objetivo es ajustar el rechazo, el checkpoint no debe tratarse como un modelo alineado de produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la caida de las metricas zero-shot (media 0,5015; mathqa 0,2884; openbookqa 0,3860) sugiere degradacion de la fiabilidad factual y de razonamiento.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue mas alla del modelo base.
- Restricciones de licencia: Llama 3 Community License, con obligaciones de atribucion, politica de uso aceptable y umbral de usuarios mensuales para licencia comercial; debe revisarse antes de cualquier uso comercial.
- No se documentan variantes cuantizadas ni recetas de despliegue en vLLM, llama.cpp u Ollama.
- La evaluacion usa un unico token BOS y decodificacion greedy; el autor senala que un protocolo anterior duplicaba el BOS y que estos numeros lo sustituyen, por lo que comparaciones con evaluaciones antiguas del proyecto pueden no ser homogeneas.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep40_remove40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperacion LoRA: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
