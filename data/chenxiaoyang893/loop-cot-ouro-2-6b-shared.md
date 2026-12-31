# chenxiaoyang893/Loop-CoT-Ouro-2.6B-Shared

## Resumen

Loop-CoT-Ouro-2.6B-Shared es un checkpoint de investigacion publicado por Xiaoyang Chen y colaboradores (Universidad de Fudan y Shanghai Innovation Institute, segun la afiliacion del dataset SII-GAIR-NLP/801) como parte del articulo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?". Se trata de un modelo de 2,67 mil millones de parametros basado en Ouro-2.6B-Base, un transformer con pesos compartidos entre capas y ejecucion recurrente: un nucleo de 48 capas aplicado en 4 pasadas, lo que equivale a 192 capas efectivas.

El checkpoint corresponde al protocolo "Method 1" del estudio: SFT de cadena de pensamiento larga (long-CoT) con pesos atados (weight-tied), es decir, sin desenlazar los pesos compartidos durante el ajuste. El objetivo experimental es medir si la recursion reduce la longitud de las cadenas de razonamiento sin degradar la precision en matematicas.

Es relevante porque forma parte de un conjunto controlado de 16 modelos liberados para aislar variables (arquitectura recurrente frente a transformer estandar, pesos atados frente a desenlazados) y porque publica tanto precision como longitud media de generacion en seis benchmarks de razonamiento, un dato poco habitual en fichas de modelos de razonamiento. Su licencia Apache 2.0 facilita la reproducibilidad, aunque el modelo solo esta entrenado y evaluado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con pesos atados (weight-tied): nucleo de 48 capas x 4 pasadas recurrentes = 192 capas efectivas |
| Parametros totales | 2.667.974.657 (2,67B) |
| Parametros activos | No aplica (no es MoE; los 2,67B se ejecutan en cada token) |
| Longitud de contexto | No disponible (la evaluacion usa `max_tokens=32.768` de generacion, lo que no equivale a ventana de contexto) |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en `bfloat16` (`safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16), requiere `trust_remote_code=True` y codigo personalizado |

## Arquitectura y entrenamiento

El modelo es un transformer recurrente con ataduras de pesos: un unico bloque de 48 capas se aplica cuatro veces sobre la representacion, de modo que el modelo realiza 192 pasos de capa por token con el coste de memoria de 48. Esta comprobacion corresponde al protocolo "Method 1 (Pretrained Looped LLM · Weight-Tied Shared SFT)": se parte de Ouro-2.6B-Base y se hace SFT manteniendo los pesos compartidos, sin introducir parametros adicionales para desenlazar pasadas.

El entrenamiento es exclusivamente SFT de cadena de pensamiento larga sobre el subconjunto de matematicas del dataset `SII-GAIR-NLP/801`, filtrado a trayectorias de longitud L menor o igual a 32.768 tokens y con particion disjunta por problema (13.324 de entrenamiento, 656 de validacion, 1.304 de test). Se ejecutaron 5 epocas con batch global de 128, optimizador AdamW con schedule coseno de 4e-5 a 4e-6, warmup de 10 pasos y semilla 42. No se documenta en la informacion disponible ninguna fase de RLHF, DPO ni RL con recompensa verificable; el ajuste es puramente supervisado sobre soluciones largas.

## Capacidades

- Generacion de texto y razonamiento matematico de cadena de pensamiento larga (medias de 19.800 a 28.400 tokens por respuesta en evaluacion).
- Resolucion de problemas de competicion: AIME, HMMT (febrero y noviembre de 2025 y febrero de 2026), IMO-Answer y GPQA-Diamond.
- Generacion de soluciones paso a paso con verificacion de respuesta final en formato matematico (evaluado con `math-verify==0.8.0`).
- Razonamiento de multiples pasos por construccion: las 192 capas efectivas permiten computo iterativo sin aumentar el numero de parametros.
- Capacidad multilingue: limitada al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito con etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Generacion de soluciones matematicas verificables en pipelines de evaluacion: el modelo produce cadenas largas (hasta 32.768 tokens) que pueden validarse automaticamente con `math-verify`, encajando en procesos de anotacion o sintesis de datos de entrenamiento para modelos mayores.
- Investigacion sobre recursion en transformers: es una de las 16 condiciones controladas del articulo, por lo que sirve como linea base reproducible para medir el efecto de compartir pesos frente a desenlazarlos en tareas de razonamiento.
- Destilacion de cadenas de pensamiento: con 43,69% de macro-precision en seis benchmarks de nivel olimpiada, puede generar trayectorias largas de calidad suficiente para filtrar y destilar en modelos menores o para aumentar datasets de matematicas.
- Agente de resolucion de problemas con verificacion por muestreo: el modelo esta evaluado con `avg@32` y `avg@8`, de modo que en produccion se usaria muestreo multiple y seleccion por consenso o por verificador, no una unica pasada.
- Banco de pruebas de infraestructura de inferencia: al requerir `trust_remote_code=True` y ejecutar 4 pasadas sobre 48 capas, es util para validar soporte de modelos recurrentes en motores como vLLM o TGI en fases de integracion.
- Experimentos de eficiencia de computo: permite estudiar el compromiso entre profundidad efectiva (192 capas) y coste de memoria (pesos de 48 capas) frente a modelos densos de parametros comparables.
- Evaluacion de GPQA-Diamond en dominio cientifico: util como generador de respuestas razonadas de respaldo en tareas de fisica, quimica y biologia a nivel de posgrado, siempre con verificacion humana.

## Benchmarks y rendimiento

Evaluacion del autor con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, 8.720 trayectorias en 6 benchmarks y correccion con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 59,17 | 48,12 | 50,83 | 36,65 | 27,25 | 40,10 | 43,69 |
| Longitud media (tokens) | 19.812 | 22.971 | 21.418 | 24.407 | 28.354 | 20.128 | 22.848 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de las tablas 1 y 2 del articulo, ni cifras de MMLU o HumanEval.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 5,3 GB solo de pesos (2,67B x 2 bytes), mas cache de KV y activaciones; con 32.768 tokens de generacion la cache de KV domina el consumo y puede superar ampliamente el de los pesos. No se especifica el numero de capas, cabezas ni dimension del KV cache en la informacion disponible, por lo que la cifra exacta de VRAM no esta publicada.
- Cabe en GPU de consumo: al partir de ~5,3 GB de pesos en BF16, es viable en RTX 4090 (24 GB) y, con cuantizacion a 8 o 4 bits (no publicada por el autor), previsiblemente en tarjetas de 8-16 GB; las cuantizaciones GGUF no estan disponibles oficialmente.
- GPU de datacenter recomendadas: A100 (40/80 GB), H100 y L40S para ejecutar los 32.768 tokens de generacion con `avg@32` sin limitaciones de memoria; una unica A100 80 GB permitiria lotes mayores que una RTX 4090.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la ruta documentada. El soporte en vLLM, TGI, llama.cpp u Ollama no se ha confirmado en la informacion disponible y depende de que esos motores implementen la recurrencia y el codigo personalizado del checkpoint.
- Latencia y throughput: no disponibles. Como referencia del coste, cada respuesta en evaluacion consumia de media entre 19.812 y 28.354 tokens generados sobre 192 capas efectivas, lo que implica un coste por respuesta alto.

## Comparativa con modelos similares

| Modelo | Parametros | Profundidad efectiva | Contexto / generacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Ouro-2.6B-Shared | 2,67B | 192 capas (48 x 4 pasadas) | No disponible; evaluado con 32.768 tokens de generacion | Apache 2.0 | Hugging Face, codigo personalizado |
| Ouro-2.6B-Base | 2,67B | 192 capas (48 x 4 pasadas) | No disponible | No disponible en la informacion proporcionada | Checkpoint base referenciado en la model card |
| Otros checkpoints del conjunto de 16 condiciones (no identificados individualmente) | 2,67B (mismo base) | Variable segun protocolo | No disponible | Apache 2.0 | Publicados junto al articulo, segun la model card |
| Transformers densos de ~2,5-3B de la misma categoria | ~2,5-3B | 24-36 capas tipicas | No disponible | Variable | No disponible como referencia concreta de benchmark en la informacion proporcionada |

La comparativa cuantitativa de rendimiento frente a estos modelos no esta disponible: la model card no incluye la tabla de las 16 condiciones ni referencias a modelos de terceros.

## Limitaciones y advertencias

- Sesgos: no se documenta analisis de sesgos; el entrenamiento se limita al subconjunto de matematicas de `SII-GAIR-NLP/801`, por lo que el comportamiento fuera de ese dominio (conversacion abierta, redaccion, codigo) no esta caracterizado.
- Alucinacion: el modelo es un generador autoregresivo sin verificador interno; las evaluaciones usan `avg@32` con comprobacion externa (`math-verify`), de modo que una unica pasada puede producir respuestas incorrectas con cadenas muy largas.
- Longitud extrema de salida: las medias de 19.812 a 28.354 tokens implican costes de inferencia y latencias elevadas; no se reporta rendimiento con presupuestos de tokens cortos.
- Idioma: entrenado y evaluado solo en ingles; el rendimiento en castellano no esta documentado.
- Codigo personalizado: la carga exige `trust_remote_code=True`, lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el checkpoint es un artefacto de investigacion sin soporte, sin comprobaciones de seguridad y con 0 descargas y 0 me gusta en el momento de la consulta.
- Estado experimental: forma parte de un estudio controlado; su proposito es comparar protocolos de entrenamiento, no servir como modelo generalista de produccion.
- Ventana de contexto: no se publica la longitud de contexto soportada; confundirla con los 32.768 tokens de `max_tokens` de evaluacion llevaria a planificar mal la integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Ouro-2.6B-Shared
- Articulo (arXiv): https://arxiv.org/abs/2612.45939
- Codigo del proyecto: https://github.com/Lankshdj/Loop
- Dataset de entrenamiento: https://huggingface.co/datasets/SII-GAIR-NLP/801
