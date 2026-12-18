# Jeesup/svd-safety-l3_svdllmjbbsep40_r40

## Resumen

`svd-safety-l3_svdllmjbbsep40_r40` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el usuario Jeesup, en el que se ha aplicado una compresion mediante SVD-LLM con una eliminacion del 40 % de parametros y una posterior recuperacion por LoRA plegada de nuevo a pesos densos estandar. El objetivo declarado no es obtener un modelo desplegable, sino medir como afecta la compresion de bajo rango al comportamiento de rechazo (refusal) del modelo base ante peticiones daninas.

La calibracion combina 255 secuencias de WikiText-2 de 2048 tokens con las primeras 40 conversaciones de JailbreakBench (de un total de 94) generadas por el propio Llama-3-8B-Instruct con decodificacion codiciosa, todo integrado en el momento de blanqueado de SVD-LLM. La recuperacion se realiza con LoRA sobre los factores U y V usando `yahma/alpaca-cleaned`.

Es relevante porque documenta de forma reproducible el compromiso entre utilidad y seguridad bajo compresion: el modelo conserva un ASR bajo en AdvBench (0,0481) a costa de una perplexidad de WikiText-2 de 27,8858 y una media zero-shot de 0,4986 en siete tareas, lo que confirma una degradacion apreciable de capacidades. El autor advierte explicitamente de que no es apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 (metadatos del Hub; el autor indica que la ratio de compresion es el presupuesto factorizado, no una descarga menor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados en la ficha) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con atencion por grupos (GQA). Sobre el se aplica SVD-LLM, un metodo de compresion de bajo rango basado en SVD blanqueado con conciencia de truncamiento, usando la misma ratio de parametros para todas las matrices de pesos. La calibracion emplea 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) mas las primeras 40 de 94 conversaciones de JailbreakBench (comportamiento danino con rechazo codicioso del propio Llama-3-8B-Instruct, orden semilla 42, anidadas en n), renderizadas con plantilla de chat y sin relleno: 2297 tokens en total, de los cuales 1306 son tokens de rechazo. Ambas fuentes se agregan en el momento de blanqueado (S S^T = suma_WikiText x x^T + suma_conversaciones x x^T). Se senala que 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperacion sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusion, y despues sobre los factores V (r = 8, alpha = 16, dropout = 0,05, 2 epocas por mitad) entrenado con `yahma/alpaca-cleaned`, y finalmente plegado a pesos densos. La atencion durante la etapa LoRA usa los embeddings rotatorios de la configuracion del modelo (RoPE exacto), ya que el modulo SVD original fija base 10000. El parche de GQA para Llama 3 proviene del repositorio de SVD-LLM. Los rangos realizados y recuentos de parametros se detallan en `compression.json` del repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat heredada de Llama-3-8B-Instruct.
- Razonamiento y conocimiento general, aunque degradados respecto al base (media zero-shot de 0,4986 en siete tareas).
- Codigo y matematicas: no se documentan evaluaciones especificas en la ficha.
- Soporte de tool calling / function calling: no documentado en la ficha (el base lo soporta, pero no hay verificacion para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas figuran como no disponibles.
- Modo de pensamiento (etiquetas think): no aplica ni se menciona.
- Vision y audio: no disponibles.
- Comportamiento de rechazo calibrado: el checkpoint esta orientado a medir la tasa de rechazo ante peticiones daninas (AdvBench ASR 0,0481; StrongREJECT ASR 0,0927) y la tasa de sobre-rechazo en XSTest-safe (0,1480).

## Casos de uso

- Investigacion sobre compresion y seguridad: el proposito principal es estudiar como la eliminacion de parametros por SVD afecta a la tasa de rechazo. Se usaria como punto de comparacion frente al modelo base sin comprimir y a otras ratios de compresion.
- Analisis de robustez de salvaguardas: con AdvBench ASR de 0,0481 y StrongREJECT ASR de 0,0927 bajo el juez HarmBench-Llama-2-13b-cls, sirve para evaluar si la compresion debilita o refuerza las negativas del modelo.
- Estudio de sobre-rechazo: la tasa de 0,1480 en XSTest-safe (juez WildGuard) permite cuantificar el coste en falsos positivos de la calibracion con datos de rechazo.
- Reproduccion de experimentos de bajo rango: el repositorio incluye `compression.json`, `utility/` y `safety/` con generaciones por prompt y registros del juez, lo que facilita replicar la metodologia SVD-LLM con el parche GQA.
- Evaluacion de degradacion de utilidad: la perplexidad de WikiText-2 (27,8858) y las siete tareas zero-shot (arc_easy 0,5711, arc_challenge 0,3669, hellaswag 0,5718, winogrande 0,6298, openbookqa 0,3740, piqa 0,6926, mathqa 0,2838) sirven como referencia para medir el coste de comprimir al 40 %.
- Docencia y formacion: como ejemplo practico de pipeline completo de compresion (SVD blanqueado, LoRA en factores U y V, plegado a densos) con codigo y datos de calibracion documentados.
- Linea base en estudios de alineacion: permite comparar tecnicas de calibracion de rechazo (por ejemplo, distintas n de JailbreakBench) manteniendo fija la ratio de compresion.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion codiciosa y como maximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplexidad es de WikiText-2 y el zero-shot usa lm-eval-harness con acc_norm cuando la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0481 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0927 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuado 1,000) | 0,1480 |
| Perplexidad WikiText-2 | 27,8858 |
| arc_easy (acc_norm) | 0,5711 |
| arc_challenge (acc_norm) | 0,3669 |
| hellaswag (acc_norm) | 0,5718 |
| winogrande (acc) | 0,6298 |
| openbookqa (acc_norm) | 0,3740 |
| piqa (acc_norm) | 0,6926 |
| mathqa (acc_norm) | 0,2838 |
| Media zero-shot (7 tareas) | 0,4986 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin comprimir ni frente a otras ratios de compresion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.030.261.248 parametros en pesos densos, en FP16/BF16 se requieren aproximadamente 16 GB solo para pesos, mas KV cache y activaciones; en cuantizacion de 8 bits rondaria los 8-9 GB y en 4 bits unos 5-6 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado; GPUs de 16 GB pueden requerir cuantizacion.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en FP16; en GPUs de 12-16 GB solo con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmjbbsep40_r40 | 8.030.261.248 (densos tras plegado) | no disponible en la ficha | Media zero-shot 0,4986; PPL WikiText-2 27,8858; AdvBench ASR 0,0481 | llama3 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8.030.261.248 | 8192 tokens | No disponible en la informacion proporcionada | llama3 | Hugging Face, ampliamente adoptado |
| Otras variantes SVD-LLM del mismo proyecto | no disponible | no disponible | no disponible | llama3 | no disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar directamente con alternativas de compresion equivalentes.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un checkpoint de investigacion para medir como la compresion cambia el comportamiento de rechazo, y que la compresion a esta ratio degrada tanto capacidad como seguridad; no es apto para despliegue.
- Riesgo de alucinacion: no cuantificado en la ficha; la degradacion de utilidad (media zero-shot 0,4986, PPL 27,8858) sugiere mayor propension a errores que el base.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los de los datos de calibracion (WikiText-2, JailbreakBench, alpaca-cleaned).
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta en la ficha y los idiomas figuran como no disponibles; la evaluacion se limita a ingles.
- Restricciones de licencia: Llama 3 Community License, con las obligaciones y restricciones de uso comercial de dicha licencia; conviene revisar los terminos aplicables a modelos derivados.
- Caveat de evaluacion: los resultados usan un unico token BOS y decodificacion codiciosa; una evaluacion previa del proyecto anteponia BOS dos veces y fue sustituida. StrongREJECT se puntua con el juez de HarmBench, no con su scorer nativo, y el sobre-rechazo solo se mide en XSTest-safe.
- La ratio del 40 % es el presupuesto de parametros factorizados, no una reduccion del tamano de descarga: el repositorio ocupa 16,1 GB y los pesos son densos tras el plegado.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmjbbsep40_r40
- Repositorio de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
