# Mugearite/Qwen3.8-Flash-Next-UD-IQ1_M

## Resumen

Qwen3.8-Flash-Next UD-IQ1_M es un empaquetado cuantizado del modelo Qwen3.8-Flash-Next de Alibaba Qwen, preparado por el usuario Mugearite en formato `.basalt`, un contenedor propietario para su fork personal del motor de inferencia Basalt. El modelo base es una arquitectura MoE (mezcla de expertos) con atención híbrida que combina capas transformer clásicas con capas Gated DeltaNet, e incluye un cabezal MTP (multi-token prediction) para decodificación especulativa y un proyector de visión en BF16, lo que indica capacidades multimodales.

El pack está pensado para ejecutarse en una única GPU consumer RTX 5090 (Blackwell) bajo Windows con CPU AVX-512, con configuraciones de servidor que permiten contextos de hasta 262.144 tokens. Su interés técnico reside en la estrategia de cuantización agresiva de los expertos enrutados (IQ2_XXS, IQ2_XS, IQ2_S, Q2_0) manteniendo atención y proyecciones en Q6_K/Q8_0, lo que reduce el tamaño a 71,3 GB y acelera la decodificación alrededor de un 20 % frente a un pack IQ3_S-Q4 más grande del mismo autor, a costa de mayor divergencia KL.

Es un artefacto experimental, orientado a un motor concreto (Mugearite, no compatible con Basalt 0.2 o superior), con solo 15 descargas y sin pipeline declarado. La licencia es la Qwen Community License 1.0, que impone restricciones de uso comercial que conviene revisar antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (transformer + Gated DeltaNet) y cabezal MTP; modelo base Qwen3.8-Flash-Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE, pero el número de expertos activos no se especifica) |
| Longitud de contexto | 262.144 tokens (configs 1-slot y 8-slot); 131.072 tokens en la config light |
| Tipos de cuantizacion | Expertos enrutados: IQ2_XXS (23 capas, gate/up), IQ2_XS (7), IQ2_S (18), Q2_0 (46 capas, down), IQ4_NL (2); atención Q6_K; Gated DeltaNet q/k/v Q5_K; proyecciones de salida de Gated DeltaNet, expertos compartidos y hyper-connections Q8_0; salida Q6_K; embeddings IQ4_XS; tabla n-gram IQ4_NL; proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | `.basalt` versión 1 (contenedor propietario del fork Mugearite de Basalt); origen GGUF de Unsloth (UD-IQ1_M) sin re-cuantización |
| Tamano del repo | 71,3 GB (fichero principal 66,4 GiB) |
| Libreria | basalt |
| Modelo base | Qwen/Qwen3.8-Flash-Next; unsloth/Qwen3.8-Flash-Next-GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con atención híbrida: capas transformer convencionales combinadas con capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente), además de hyper-connections y expertos compartidos. El pack incluye un cabezal MTP (multi-token prediction) que actúa como borrador para decodificación especulativa, y un proyector de visión almacenado en BF16 que habilita entrada de imágenes. La presencia de una tabla n-gram (`per_layer_token_embd`) sugiere un mecanismo de embeddings por capa o de memoria asociativa que el motor explota para lecturas rápidas de contexto largo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la documentación proporcionada. El pack en sí no re-entrena ni re-cuantiza: todos los tensores son los bytes almacenados por Unsloth en su GGUF UD-IQ1_M, convertidos al contenedor `.basalt` sin modificar la cuantización. La innovación técnica del artefacto es la mezcla de precisiones por tipo de tensor (expertos muy comprimidos, atención y estados recurrentes en precisión alta) y la gestión de memoria del motor: caché de expertos residentes en VRAM, tabla n-gram fijada en RAM (unos 31 GiB) o leída desde SSD, y conversaciones aparcadas en disco.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable por esfuerzo; el pack reporta un consumo de tokens de razonamiento aproximadamente un 9 % superior al del pack IQ3_S-Q4 en GPQA-Diamond.
- Razonamiento científico y de nivel experto: el autor reporta 90,91 sobre 198 preguntas de GPQA-Diamond con una sola muestra.
- Entrada de imágenes a través del proyector de visión en BF16 (no disponible en la configuración light).
- Procesamiento de contexto largo: hasta 262.144 tokens por petición en las configs de 1 y 8 slots.
- Decodificación especulativa mediante el cabezal MTP incluido, idéntico byte a byte al del pack IQ3_S-Q4.
- Servicio concurrente: la config de 8 slots admite 8 peticiones simultáneas con 262.144 tokens cada una.
- API compatible con OpenAI a través del servidor `basalt serve`, con alias de modelo `qwen3.8-flash-next-ud-iq1m`.
- Soporte de tool calling y comportamiento agéntico: no confirmado explícitamente en la información disponible, aunque el escenario de 8 agentes de código en uso real medido por el autor sugiere que el modelo base lo soporta.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de razonamiento científico en local: servir el pack con la config 1-slot y consultar problemas de nivel GPQA o similar; el modelo mantiene precisión dentro del ruido estadístico respecto a packs más grandes y responde en torno a 48 s por pregunta en una RTX 5090.
- Agentes de código concurrentes: la config de 8 slots, con conversaciones de 30.000 a 70.000 tokens, sostiene entre 550 y 600 tok/s agregados con 8 agentes en uso real, adecuado para un equipo pequeño que ejecute asistentes de programación contra una única GPU.
- Análisis de documentos largos: con 262.144 tokens de contexto se pueden ingerir informes, expedientes o bases de código completas; la lectura inicial de 100.000 tokens se realiza a unos 10.000 tok/s y las relecturas de seguimiento tardan 168 ms.
- Procesamiento por lotes con imágenes: la config de 1 o 8 slots reserva 1.500 MiB de VRAM para el codificador de imagen, permitiendo tareas de descripción, extracción o clasificación de capturas y documentos escaneados.
- Despliegue en estación de trabajo con una sola GPU consumer: un investigador con RTX 5090, 128 GB de RAM y CPU AVX-512 puede ejecutar un MoE de contexto largo sin infraestructura de centro de datos, con decodificación de 355 tok/s a 10.000 tokens de contexto.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de mezclas de precisión agresivas (IQ2/Q2_0 en expertos) sobre perplejidad, divergencia KL y precisión en benchmarks, dado que el autor publica métricas de KLD y top-1 agreement.
- Prototipado en máquinas modestas: la config light permite probar el modelo en una GPU de 16 GB y 32 GB de RAM con decodificación de 171-196 tok/s cuando los expertos caben en RAM, a costa de latencia en el primer prompt y lecturas desde SSD.

## Benchmarks y rendimiento

Calidad sobre Wikitext-2 (100 fragmentos de 512 tokens, referencia de divergencia KL llama.cpp Q8_0, PPL base 3,2808, caché KV int8):

| Pack | Tamano | PPL | KLD media | same top-1 |
|---|---:|---:|---:|---:|
| Este pack (UD-IQ1_M) | 71,3 GB | 3,3781 | 0,2563 | 83,05 % |
| GSQ-RCO IQ3_S | 87,6 GB | 3,3738 | 0,1520 | 87,29 % |
| Mugearite IQ3_S-Q4 | 119,6 GB | 3,2309 | 0,0979 | 89,65 % |

Razonamiento (GPQA-Diamond, API compatible OpenAI, una pregunta a la vez, esfuerzo de pensamiento por defecto, temperatura 1.0, top_p 0.95, top_k 20, presupuesto de 262.144 tokens):

| Pack | GPQA-Diamond | Tiempo medio por respuesta |
|---|---:|---:|
| Este pack | 90,91 (180/198, 1 muestra) | 47,9 s |
| Mugearite IQ3_S-Q4 | 92,93 (184/198, 1 muestra) | 60,3 s |

Velocidad en una RTX 5090 a 450 W con Ryzen 7 9800X3D (mediciones de desarrollo, no ejecuciones de benchmark formales), una petición a la vez:

| Metrica | IQ3_S-Q4 | Este pack |
|---|---:|---:|
| Decodificación a 10K / 100K de contexto (tok/s) | 288 / 281 | 355 / 334 |
| Relectura de seguimiento a 10K / 100K (ms) | 254 / 292 | 140 / 168 |
| Primera lectura a 10K / 100K (tok/s) | 8.900 / 9.800 | 9.200 / 10.000 |

Concurrencia (tokens agregados): unas 410 tok/s con 4 peticiones de 80.000 tokens y respuestas de 256 tokens; unas 435 tok/s con 8 peticiones equivalentes; 550-600 tok/s con 8 agentes de código en uso real de 30.000-70.000 tokens. Con 8 peticiones simultáneas, el 97,7 % de las consultas a expertos enrutados encontraron su experto en VRAM, frente al 90,8 % del IQ3_S-Q4 (247 tok/s) en la misma prueba.

Config light (caché de expertos limitada a una GPU de 16 GB, RAM suficiente para todos los expertos): decodificación de 171-196 tok/s, lectura nueva de 50.000 tokens en 17,5 s, relecturas de 600-1.300 tokens en 0,7-1,3 s, retorno a una conversación aparcada en torno a 1 s y unos 36 GiB de RAM en uso.

## Requisitos de hardware

- VRAM: el fichero principal ocupa 66,4 GiB; las configs 1-slot y 8-slot están dimensionadas para una RTX 5090 (32 GB) y reservan 1.500 MiB para el codificador de imagen (`vram-reserve-mib`). El resto de expertos y la tabla n-gram se apoyan en RAM y SSD.
- RAM: las configs completas fijan la tabla n-gram en RAM (unos 31 GiB) y permiten hasta 96 GiB adicionales para conversaciones aparcadas; en la práctica se recomienda una máquina con mucha memoria (128 GB o más). La config light está pensada para 32 GB de RAM y 16 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series) es el objetivo declarado; el autor ha medido en RTX 5090. No se documenta soporte para A100, H100 ni RTX 4090.
- CPU: se requiere AVX-512 según las instrucciones de ejecución del autor.
- Sistema operativo: Windows, según la documentación del pack.
- Cabe en GPU consumer: sí, en RTX 5090 con 32 GB de VRAM usando el motor Mugearite; en una GPU de 16 GB solo con la config light y apoyo de RAM/SSD.
- Opciones de despliegue: exclusivamente el servidor `basalt serve` del fork Mugearite (comando `basalt serve --config <config>.json --api-key <clave>`). No es compatible con Basalt 0.2 o superior, ni se indica compatibilidad con llama.cpp, vLLM, Ollama o TGI, dado el formato `.basalt` versión 1.
- Latencia y throughput: 355 tok/s de decodificación a 10K de contexto y 334 tok/s a 100K en 1-slot; 410-435 tok/s agregados con 4-8 peticiones; 171-196 tok/s en config light. GPQA-Diamond a 47,9 s por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / GPQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen3.8-Flash-Next UD-IQ1_M) | no disponible (MoE) | 262.144 | 0,2563 / 90,91 | Qwen Community 1.0 | Hugging Face, formato `.basalt` v1, motor Mugearite |
| Mugearite IQ3_S-Q4 (mismo modelo base) | no disponible (MoE) | 262.144 | 0,0979 / 92,93 | Qwen Community 1.0 | Hugging Face, formato `.basalt` |
| GSQ-RCO IQ3_S (mismo modelo base) | no disponible (MoE) | no disponible | 0,1520 / no disponible | Qwen Community 1.0 | Hugging Face, GGUF |
| unsloth/Qwen3.8-Flash-Next-GGUF (origen) | no disponible (MoE) | no disponible | no disponible | Qwen Community 1.0 | Hugging Face, GGUF |

La comparación con modelos de otros desarrolladores (por ejemplo, otras familias MoE de contexto largo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: el fichero es `.basalt` versión 1 y solo lo lee el fork Mugearite; Basalt 0.2 y posteriores leen únicamente versión 2, por lo que el pack no funciona en el Basalt upstream ni en el ecosistema GGUF estándar (llama.cpp, Ollama, vLLM).
- Calidad degradada: la divergencia KL media es 0,2563 frente a 0,0979 del pack IQ3_S-Q4, y el acuerdo top-1 baja al 83,05 % frente al 89,65 %; la perplejidad sube de 3,2309 a 3,3781.
- Variabilidad en benchmarks: el propio autor señala que una única ejecución de GPQA varía unos 2 puntos, de modo que la diferencia de 90,91 frente a 92,93 está dentro del ruido y no debe interpretarse como superioridad de ninguno de los dos packs.
- Estado experimental: el autor etiqueta el artefacto como experimental, con 15 descargas y sin pipeline declarado; no hay garantías de mantenimiento ni de soporte.
- Requisitos de plataforma estrictos: Windows, GPU NVIDIA Blackwell y CPU con AVX-512; no se documenta funcionamiento en Linux, A100, H100 ni RTX 4090.
- Consumo de RAM elevado: las configs completas fijan unos 31 GiB de tabla n-gram en RAM y pueden reservar hasta 96 GiB más para conversaciones; en máquinas de 32 GB no se ha medido el rendimiento y se esperan ralentizaciones cuando los expertos se lean desde SSD, con primeros prompts de varios minutos.
- Sin visión en config light: esa configuración no admite entrada de imágenes y reduce el contexto a 131.072 tokens.
- Licencia: Qwen Community License 1.0, que establece condiciones y restricciones específicas para uso comercial; es necesario revisar el fichero LICENSE antes de cualquier explotación comercial.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingüe del pack ni del modelo base a partir de la información disponible.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser una cuantización de un modelo base de terceros, hereda los sesgos y limitaciones de Qwen3.8-Flash-Next, que no se detallan.
- Seguridad del servidor: el autor recomienda mantener el servidor en 127.0.0.1 o configurar una clave de API real antes de exponerlo.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Mugearite/Qwen3.8-Flash-Next-UD-IQ1_M
- Pack alternativo del mismo autor: https://huggingface.co/Mugearite/Qwen3.8-Flash-Next-IQ3_S-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Fork del motor Basalt usado: https://github.com/jesdga95/basalt
