# na-dev-12/Gemma-4-E4B-it-MLX-PLE3-Core6-Audited

## Resumen

Gemma-4-E4B-it-MLX-PLE3-Core6-Audited es una cuantizacion de precision mixta en formato MLX del modelo google/gemma-4-E4B-it, publicada por el usuario na-dev-12. Se trata de un checkpoint solo de texto orientado a Apple Silicon, construido a partir del modelo base oficial con el objetivo de reducir el peso en disco sin degradar la calidad de comprension lectora multilingue. El resultado ocupa 4,860 GB (4,53 GiB) con 5,210 bits efectivos por peso, frente a los 14,93 GB que ocupa el modelo base en BF16.

La aportacion principal es una asignacion no uniforme de bits por bloque: la tabla de embeddings por capa (PLE, 2,819B parametros, el 37,8% de los pesos de texto) se comprime a 3 bits con group_size=64, los embeddings principales a 4 bits, las proyecciones per_layer a 8 bits y el nucleo transformer (atencion y MLP lineales, 3,890B parametros) a 6 bits. Segun la model card, este reparto alcanza 82,31% en las 5.400 preguntas de facebook/belebele (ingles y cinco idiomas del sur de Asia), practicamente identico al 82,24% de BF16, y supera en +6,02 puntos porcentuales a la cuantizacion uniforme de 4 bits de la comunidad MLX.

Es relevante ahora porque demuestra que, en arquitecturas con tablas de embeddings muy grandes como Gemma-4, la cuantizacion uniforme de 4 bits penaliza de forma desigual a los idiomas no ingleses, y que una ablacion arquitectonica permite recuperar esa calidad con menor huella de disco. El checkpoint incluye ademas una auditoria conductual abierta sobre 40 prompts (greedy, temperatura 0,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Per-Layer Embedding (PLE); solo texto (el checkpoint base es multimodal) |
| Parametros totales | 7,463B en el modelo de texto base (BF16); el repositorio ocupa 4,860 GB en disco pero el recuento de parametros del checkpoint no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: PLE a 3 bits (group_size=64), embed_tokens a 4 bits, proyecciones per_layer a 8 bits, nucleo de atencion y MLP a 6 bits; 5,210 bits efectivos por peso; 1.355 tensores, 0 valores no finitos, 0 escalas nulas |
| Idiomas soportados | Ingles (en), urdu (ur), hindi (hi), bengali (bn), tamil (ta), malayo (ml) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, biblioteca mlx |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it contiene un modelo de texto de 7,463B parametros en BF16 (14,93 GB), de los cuales 2,819B (37,8%) residen en una unica tabla de embeddings llamada embed_tokens_per_layer (262.144 filas de vocabulario). Sobre esa arquitectura, el autor aplica una cuantizacion post-entrenamiento de precision mixta en MLX, guiada por una ablacion de seis variantes documentada en audit/ablation_600.json con 600 items. No se especifica en la informacion disponible nada sobre el entrenamiento del modelo base original (tokens, composicion del dataset, RLHF o DPO).

La ablacion muestra que subir embed_tokens e per_layer de 4 a 8 bits (8/4/8/4, 4,576 GB) recupera +18/600 items (+3,00 pp), mientras que subir ademas el PLE a 8 bits (8/8/8/4, 5,985 GB) solo anade +3/600 (+0,50 pp) con 1,125 GB extra. Subir el nucleo de atencion y MLP a 6 bits (8/4/8/6, 5,548 GB) aporta +23/600 (+3,83 pp). La combinacion final 4/3/8/6 da +42/600 (+7,00 pp) sobre la cuantizacion uniforme de 4 bits y +24/600 (+4,00 pp) sobre 8/4/8/4, con 286,4 MB menos en disco que el archivo multimodal de mlx-community/gemma-4-e4b-it-4bit y 3,07x menos que el BF16 de texto. El autor advierte de que el PLE a 3 bits empeora el NLL de 4 opciones frente a 4 bits en los cuatro idiomas de la ablacion (+0,019 a +0,052 de NLL), aunque iguala la precision (486/600) con 352,3 MB menos de pesos.

## Capacidades

- Generacion de texto y conversacion multilingue en ingles y cinco idiomas del sur de Asia (urdu, hindi, bengali, tamil, malayo).
- Comprension lectora de opcion multiple evaluada en facebook/belebele sobre 900 preguntas paralelas x 6 alfabetos.
- Razonamiento, codigo y matematicas basicas, segun los prompts de la auditoria conductual (categorias code_*, log_*, ml_*, unc_* mencionadas en la model card).
- Modo de pensamiento desactivable: la auditoria se ejecuto con etiquetas think deshabilitadas (enable_thinking=False).
- Inferencia en Apple Silicon mediante MLX, con reconstruccion de pesos desde BF16 en 10-15 segundos.
- No es multimodal: el checkpoint es solo de texto pese a derivar de un modelo base multimodal.
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Comprension lectora multilingue en idiomas del sur de Asia: el modelo mantiene precision cercana a BF16 (82,31% frente a 82,24%) en las 5.400 preguntas de Belebele, con mejoras de hasta +7,78 pp en urdu sobre la cuantizacion de 4 bits, por lo que sirve para sistemas de QA sobre articulos en esos alfabetos.
- Despliegue local en Mac con chip de Apple: el formato MLX y el peso reducido de 4,860 GB permiten ejecutar el modelo en memoria unificada de equipos Apple Silicon, algo inviable con el BF16 de 14,93 GB en configuraciones modestas.
- Investigacion reproducible sobre cuantizacion: el repositorio incluye audit/build_quant.py y audit/ablation_600.json, lo que permite reconstruir el checkpoint y repetir la ablacion arquitectonica en minutos, util para estudios de precision mixta.
- Prototipado de asistentes conversacionales en ingles: la auditoria con 40 prompts greedy muestra 39/40 aciertos y un 85% de coincidencia exacta con BF16, adecuado para pruebas de comportamiento antes de pasar a modelos mayores.
- Generacion de codigo y explicaciones tecnicas ligeras: los prompts code_03 y code_05 del audit pasan el evaluador automatico, por lo que cabe usar el modelo para borradores y autocompletado en entornos de desarrollo locales.
- Filtrado y moderacion de contenido multilingue: razonamiento de opcion multiple y clasificacion de textos en seis idiomas con latencia de inferencia local, sin dependencia de la nube.
- Evaluacion de riesgos antes de produccion: los resultados de la auditoria conductual permiten comparar el impacto de la cuantizacion frente al modelo oficial antes de sustituirlo en un pipeline.

## Benchmarks y rendimiento

| Benchmark | Este modelo | BF16 (google/gemma-4-E4B-it) | mlx-community/gemma-4-e4b-it-4bit |
|---|---|---|---|
| Belebele (5.400 items, 6 idiomas) | 4.445/5.400 (82,31%) | 4.441/5.400 (82,24%) | no disponible en detalle; +6,02 pp inferior (429 victorias, 104 derrotas) |
| Belebele, subconjunto disjunto por pregunta (3.600 items) | 2.975/3.600 (82,64%) | 2.981/3.600 (82,81%) | 2.762/3.600 (76,72%) |
| Acuerdo de prediccion con BF16 (Belebele) | 5.284/5.400 (97,85%) | referencia | 4.719/5.400 (87,39%) |
| Urdu (900 items) | +70/900 (+7,78 pp) sobre 4 bits | no disponible | referencia 4 bits |
| Malayalam (900 items) | +66/900 (+7,33 pp) sobre 4 bits | no disponible | referencia 4 bits |
| Hindi (900 items) | +52/900 (+5,78 pp) sobre 4 bits | no disponible | referencia 4 bits |
| Tamil (900 items) | +48/900 (+5,33 pp) sobre 4 bits | no disponible | referencia 4 bits |
| Bengali (900 items) | +44/900 (+4,89 pp) sobre 4 bits | no disponible | referencia 4 bits |
| Ingles (900 items) | +45/900 (+5,00 pp) sobre 4 bits | no disponible | referencia 4 bits |
| Auditoria conductual greedy (40 prompts, 39/40 pasan BF16) | 39/40, 34/40 coincidencia exacta (85,0%) | 39/40 | 38/40, 32/40 coincidencia exacta |

Otros datos de la model card: el intervalo de confianza del 95% agrupado por 900 qids para la diferencia frente a BF16 es [-0,24, +0,41] pp, y frente a 4 bits uniforme [+4,96, +7,09] pp. En el subconjunto disjunto, la diferencia frente a BF16 es de 97,8% de coincidencia de predicciones. Las truncaciones por limite de 256 tokens fueron 3/40 en BF16, 4/40 en este modelo y 3/40 en 4 bits de la comunidad. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 4,860 GB decimales (4,53 GiB), lo que requiere al menos esa memoria libre en el dispositivo; no hay datos de VRAM con cuantizaciones adicionales.
- Plataforma objetivo: Apple Silicon con memoria unificada, por el formato MLX y la etiqueta apple-silicon; no se ofrecen cifras de VRAM para GPU NVIDIA.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible; el autor no publica pruebas en RTX u otras tarjetas.
- Opciones de despliegue: biblioteca MLX y reconstruccion con audit/build_quant.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se indica que la reconstruccion de pesos desde BF16 cacheado tarda 10-15 segundos en Apple Silicon (sin contar la descarga inicial de ~16 GB).

## Comparativa con modelos similares

| Modelo | Tamano en disco | Precision | Belebele (5.400) | Licencia | Formato |
|---|---|---|---|---|---|
| Este checkpoint (PLE3-Core6) | 4,860 GB | 5,210 bpw, precision mixta 4/3/8/6 | 82,31% | Apache 2.0 | safetensors MLX |
| google/gemma-4-E4B-it (BF16, texto) | 14,93 GB | 16 bits | 82,24% | Apache 2.0 (segun licencia del repo) | safetensors |
| mlx-community/gemma-4-e4b-it-4bit | 5,147 GB (multimodal) | 4 bits uniforme | 82,31% - 6,02 pp (aprox. 76%) | no disponible | safetensors MLX |
| Control uniform_4bit_text | 4,199 GB | 4 bits uniforme | no detallado, -6,02 pp frente a este | no disponible | MLX |

Frente al modelo base cuesta mas del triple en disco y rinde practicamente igual; frente a la cuantizacion uniforme de 4 bits de la comunidad, gana 286,4 MB de espacio y entre 4,89 y 7,78 puntos porcentuales segun el idioma.

## Limitaciones y advertencias

- La afirmacion de paridad con BF16 es empirica y sobre un unico benchmark (Belebele, opcion multiple): el autor explicita que la diferencia tiene un intervalo de confianza que cruza cero y que hubo 116 cambios de prediccion (39 aciertos nuevos, 35 aciertos perdidos y 42 cambios entre opciones erroneas, con -3/900 en bengali).
- El PLE a 3 bits empeora el NLL en los cuatro idiomas de la ablacion (+0,019 a +0,052), riesgo de peor calibracion de probabilidades aunque la precision sea similar.
- Auditoria conductual limitada a 40 prompts greedy con temperatura 0,0 y sin etiquetas think: no cubre muestreo estocastico ni otros idiomas.
- El repositorio registra 0 descargas y 0 likes y fue creado el 2027-01-01, por lo que la validacion independiente es nula; se trata de un artefacto recien publicado.
- El checkpoint es solo de texto: las capacidades multimodales del modelo base no estan disponibles aqui.
- No se documentan sesgos conocidos, riesgo de alucinacion en tareas abiertas ni resultados en un conjunto mayor de tareas; la unica evidencia es lectura comprensiva y los 40 prompts de la auditoria.
- Licencia Apache 2.0 declarada en el repo, pero no se indica verificacion de condiciones adicionales del modelo base google/gemma-4-E4B-it; conviene revisar su licencia antes de uso comercial.
- No hay datos de contexto maximo, tool calling, agentes ni idiomas fuera de los seis listados.
- El alcance del recuento de parametros es sin verificar; no debe inferirse el tamano real de los pesos del checkpoint a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/na-dev-12/Gemma-4-E4B-it-MLX-PLE3-Core6-Audited
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizacion de comparacion: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Script de construccion citado en la model card: audit/build_quant.py (dentro del repositorio)
- Resultados de ablacion citados en la model card: audit/ablation_600.json (dentro del repositorio)
- Benchmark citado: facebook/belebele
- Commit del modelo base citado: 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Commit de comparacion citado: 475b9088d29754a3379866cf5aeb6b41acd313c2
