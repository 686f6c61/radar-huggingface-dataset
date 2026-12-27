# maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8

## Resumen

Qwen4-35B-A3B-ApexRL-FP8 es una cuantizacion en FP8 por bloques de un modelo multimodal de tipo Mixture of Experts desarrollado por el usuario maxhuangmax sobre la familia Qwen4. Con 35.000 millones de parametros totales y unos 3.000 millones activos por token, el modelo combina un codificador de vision y video con un backend de razonamiento entrenado mediante RLVR (reinforcement learning with verifiable rewards), segun se desprende de los tags del repositorio.

La variante aqui descrita aplica cuantizacion dinamica por bloques de ``float8_e4m3fn`` con tamaños de bloque ``[128, 128]`` sobre los 256 expertos enrutados del MoE y la tabla de embeddings n-gram por capa, manteniendo en BF16 las capas de atencion, el encodificador visual, los routers y las cabezas de salida. Segun el autor, esto reduce la huella de VRAM en torno al 43 por ciento (una cifra orientativa de unos 60 GB) y permite servir el modelo con ventana completa de 1.048.576 tokens en una sola GPU de 96 GB.

Su relevancia practica radica en que un MoE multimodal con contexto de 1M y modo de razonamiento nativo a cuatro niveles (``reasoning_effort``: off, low, high, xhigh) puede desplegarse en un unico acelerador H100 o A100 de 80 GB con vLLM, algo fuera del alcance de la mayoria de los modelos densos de prestaciones comparables. El repositorio esta publicado bajo licencia Apache 2.0 y su tamaño reportado en Hugging Face es de 0,0 GB, lo que indica que los pesos pueden no estar completamente subidos en el momento de consultar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion completa mas capas de atencion lineal Gated DeltaNet (GDN), Hyper-Connections y multi-token prediction (MTP); encoder visual y de video multimodal |
| Parametros totales | 35.000 millones (segun el nombre del modelo) |
| Parametros activos | 3.000 millones (segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (1M); peticiones de ejemplo con 262.144 tokens y hasta 128.000 tokens de salida |
| Tipos de cuantizacion | FP8 por bloques ``float8_e4m3fn`` con ``weight_block_size [128, 128]`` y esquema de activaciones dinamico; variantes GGUF publicadas por separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Pesos cuantizados en FP8 con escalas ``weight_scale_inv`` por bloque, para vLLM; el repo hermano GGUF cubre llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento

El modelo es un transformer disperso del tipo MoE con 35B parametros totales y 3B activos por token. El bloque de computo combina atencion completa con capas de atencion lineal Gated DeltaNet, ademas de Hyper-Connections y una cabeza de multi-token prediction (``mtp``) que permite decodificacion especulativa rapida. La representacion multimodal se cubre con un componente ``model.visual.*`` que procesa imagenes y video, y se incorpora una tabla de embeddings n-gram por capa (``ple.ple_embedding.ngram_embedding``). Los 256 expertos enrutados del MoE son los unicos tensores cuantizados a FP8, junto con esa tabla n-gram; el resto —atencion, GDN, expertos compartidos, routers, normas y encoder visual— se conserva en BF16.

El tag ``rlvr`` apunta a que el ajuste posterior al preentrenamiento se ha realizado con reinforcement learning de recompensa verificable. No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de fases adicionales como DPO o RLHF. Respecto a la cuantizacion, el autor declara una verificacion de humo directa con vLLM donde se ejecutan los kernels FP8 y se confirma el soporte nativo de ``reasoning_effort``; no hay evidencia independiente de la perdida de precision en comparacion con el modelo BF16.

## Capacidades

- Generacion de texto conversacional con until 128.000 tokens de salida y 1M tokens de contexto.
- Razonamiento multi-paso con control nativo de esfuerzo (``reasoning_effort``: off, low, high, xhigh), lo que permite trazar un equilibrio entre coste y precision.
- Comprension multimodal de imagenes y video mediante el encoder visual (pipeline ``image-text-to-text``).
- Ejecucion y planificacion de codigo y tareas computacionales, segun los ejemplos del propio repositorio (generacion de simulacion Three.js WebGL en un unico archivo).
- Tool calling y function calling con auto-seleccion (``--enable-auto-tool-choice``) y parser ``qwen4``.
- Capacidad multilingue limitada a ingles y chino.
- Integracion con el bucle de servicio de vLLM 0.36.0 o superior y transformers 5.0.0 o superior.

## Casos de uso

- Atencion al cliente automatizada: la ventana de hasta un millon de tokens permite cargar manuales, ficheros de politicas y el historial completo de un cliente sin recortes, manteniendo coherencia en conversaciones multi-turno largas.
- Analisis de video extenso en tareas de vigilancia o контроля de calidad: el encoder visual procesa video acompañado de hasta 1M tokens de contexto, de modo que puede resumir o localizar eventos en grabaciones completas.
- Asistente de programacion en repositorios grandes: con 128.000 tokens de salida y contexto de 1M, el modelo puede razonar sobre varios ficheros y proponer refactorizaciones o generaciones como el ejemplo de Three.js, manteniendo el plan entero en memoria.
- Orquestacion de agentes y pipelines con tool calling: el soporte nativo de tool choice y parser ``qwen4`` hace viable un agente que llama a herramientas (busqueda, bases de datos, APIs) y razone sobre los resultados.
- Razonamiento controlado por coste: al activar ``reasoning_effort: low`` se reduce el numero de tokens de cadena de pensamiento para tareas sencillas como clasificacion o suma de datos, mientras que ``xhigh`` reserva el presupuesto de computo para problemas complejos.
- Despliegue en un unico H100 96 GB: el autor reporta aproximadamente 60 GB de huella para el modelo cuantizado y ejecucion verificada con ventana completa de 1M, lo que convierte al modelo en una opcion para entornos con una sola GPU de centro de datos.
- Procesamiento de documentos bilingües (ingles y chino) con OCR implicito: al combinar vision y 1M de contexto, es una alternativa para extraer informacion de lotes de PDF o imagenes de pantalla en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a tres imagenes (``benchmark_vs_base.png``, ``benchmark_vs_frontier.png`` y ``speed_and_4level_thinking.png``) y a la ficha del modelo BF16 base para obtener cifras detalladas, pero en la informacion proporcionada no aparece ningun valor numerico comparable. Tampoco hay cifras de throughput o latencia verificables.

## Requisitos de hardware

- VRAM estimada: unos 60 GB segun el autor para el peso cuantizado en FP8, con un 43 por ciento de reduccion aproximada frente al BF16.
- Ejecucion en un unico acelerador de 80-96 GB: el README indica que con ``--kv-cache-dtype fp8`` y ``--gpu-memory-utilization 0.94`` se puede servir la ventana completa de 1.048.576 tokens en una GPU de 80 GB (H100, A100) o 96 GB (RTX PRO 6000).
- Configuracion recomendada para 262K tokens: ``--gpu-memory-utilization 0.92`` y ``--max-model-len 262144`` en una GPU de centro de datos.
- GPUs de consumo: no hay datos de despliegue en RTX 4090 ni en otras consumer GPU; el tamaño de pesos (~60 GB) excluye en la practica una 4090 de 24 GB salvo combinaciones de descarga de pesos no documentadas.
- Opciones de despliegue: vLLM (``vllm>=0.36.0``, ``transformers>=5.0.0``) como via principal; variantes GGUF publicadas por el mismo autor para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-FP8 (este) | 35B / 3B | 1.048.576 tokens | Vision, video, razonamiento con 4 niveles, tool calling | Apache 2.0 | Repositorio Hugging Face, vLLM |
| maxhuangmax/Qwen4-35B-A3B-ApexRL (BF16) | 35B / 3B | 1.048.576 tokens | Identicas, sin cuantizar | Apache 2.0 | Hugging Face |
| maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF | 35B / 3B | no disponible en la informacion suministrada | Cuantizado para llama.cpp, Ollama, LM Studio | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B | no disponible en la informacion suministrada | Segun la ficha base de Qwen | Apache 2.0 | Hugging Face |

No se han encontrado en la informacion disponible comparativas con modelos de otras familias (por ejemplo MoE densos de 30-40 mil millones). La referencia principal es el modelo BF16 del que procede esta cuantizacion, con arquitectura identica y un peso en VRAM notablemente superior segun el autor.

## Limitaciones y advertencias

- La cuantizacion FP8 reduce precision sobre los expertos enrutados y la tabla de embeddings n-gram; aunque el autor la describe como "casi sin perdida", no existe un informe publico de evaluacion independiente.
- El repositorio aparece con tamano 0,0 GB y 0 descargas (estado consultado el 2026-12-27), por lo que los pesos pueden no estar subidos o la publicacion puede estar incompleta; conviene verificar el contenido real antes de desplegar.
- Cobertura multilingue limitada a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinacion en tareas abiertas, especialmente si se activa ``reasoning_effort`` alto sin verificacion externa; el modo de razonamiento alarga las cadenas y puede aumentar el coste sin mejorar la exactitud.
- El modelo depende de kernels FP8 y de la implementacion de vLLM 0.36.0+ y transformers 5.0.0+; versiones anteriores no funcionaran.
- No se detallan sesgos conocidos ni datos del dataset de entrenamiento; al proceder de un fine-tuning RLVR sobre Qwen4, hereda los sesgos del modelo base.
- La carga de 1M tokens requiere ``--kv-cache-dtype fp8`` y una GPU de 80 GB como minimo, lo cual limita la concurrencia en comparacion con contextos mas cortos.
- No hay informacion sobre evaluacion de seguridad ni filtros de contenido integrados en esta variante.

## Enlaces

- Repositorio principal (FP8): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Modelo base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Variante GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Referencia de la arquitectura de cuantizacion (no verificada en el repositorio): Qwen/Qwen4-35B-A3B-FP8
- vLLM: https://github.com/vllm-project/vllm
