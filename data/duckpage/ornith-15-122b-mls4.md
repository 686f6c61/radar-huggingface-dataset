# duckpage/ornith-15-122b-mls4

## Resumen

Ornith-1.5-122B MLS4 es una conversión cuantizada a 4 bits del modelo multimodal Ornith-1.5-122B (125 000 millones de parámetros, arquitectura MoE con 256 expertos y 8 activos, 48 capas, contexto nativo de 262 144 tokens) al formato MLS4 del motor de inferencia Malleus, desarrollado por el usuario duckpage. El objetivo de la conversión es ejecutar un modelo MoE de 122B en un único equipo con APU AMD con gráficos integrados RDNA 3.5 (gfx1150 / gfx1151), como los Strix Halo de 128 GB de memoria GTT, sin exigir una GPU con memoria dedicada de gran capacidad.

El modelo ocupa 66,8 GB en disco en 4 bits (grupo de 128 con rotación Hadamard aleatorizada y calibración GPTQ). La pieza diferencial de MLS4 es que una sola copia de pesos sirve tanto para decodificación como para prefill (`W4A8`), evitando una segunda copia de mayor anchura en el dispositivo. El checkpoint incluye una cabeza MTP (`nextn`) para decodificación especulativa, con un modo de verificación de exactitud en el motor (`malleus spec-exact`).

Es relevante ahora porque demuestra que un MoE de 122B en 4 bits puede residir en 72,6 GiB de memoria compartida en un APU de 128 GB, a 13,7 tok/s en decodificación, con la alternativa de caché de expertos en NVMe cuando no cabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, 8 activos, 48 capas) ; head MTP `nextn` para decodificacion especulativa |
| Parametros totales | 125B (122B segun el nombre) |
| Parametros activos | 8 de 256 expertos por token |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | 4 bits, grupo 128, rotacion Hadamard aleatorizada + calibracion GPTQ ; activaciones W4A8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLS4 (contenedor GGUF v3, extension `.malleus`) |

## Arquitectura y entrenamiento

La base es un transformer con capas de mezcla de expertos (MoE): 256 expertos por capa, con 8 activos por token, repartidos en 48 capas, lo que da 125B de parámetros totales y una fracción activa de aproximadamente 1/32 del total en lo relativo al bloque de expertos. El modelo base es necesariamente multimodal, ya que la pipeline tag del repositorio es `image-text-to-text`. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni el esquema de alineación (RLHF o DPO) aplicado al modelo original.

Sobre esa base, la conversión aplica cuantización de 4 bits con rotación Hadamard aleatorizada y calibración GPTQ, empaquetada en un contenedor GGUF v3 propio del motor Malleus. La innovación destacable es doble: por un lado, una sola copia de pesos (`W4A8`) alimenta prefill y decode, manteniendo el consumo de memoria estable; por otro, el checkpoint incluye una capa MTP (`nextn`) para decodificación especulativa que el motor valida con `malleus spec-exact`. La conversión solo cambia formato y precisión, no los pesos conceptuales.

## Capacidades

- Generación de texto condicionada por imagen (entrada image-text-to-text).
- Razonamiento y generación de código y matemáticas propias de un modelo de 125B, aunque sin benchmarks publicados en la información disponible.
- Decodificación especulativa nativa mediante la cabeza MTP incluida en el checkpoint.
- Contexto ultralargo de 262 144 tokens, útil para documentos, repositorios y conversaciones extensas.
- Soporte de cuantización W4A8 con una sola copia de pesos para prefill y decode.
- Tool calling, function calling, modo agente o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia sobre documentos largos en local: con 262 144 tokens de contexto, el modelo puede procesar informes extensos o varios ficheros sin trocear, ejecutándose íntegramente en un APU de 128 GB sin enviar datos a servicios en la nube.
- Análisis de imágenes con texto (capturas, diagramas, documentos escaneados) en un flujo image-text-to-text que aprovecha el contexto largo para acumular varias imágenes y su descripción en una única sesión.
- Automatización de tareas de razonamiento offline en entornos regulados: al residir en 72,6 GiB de GTT y no requerir GPU dedicada, encaja en estaciones de trabajo con Strix Halo donde no se pueden despachar cargas a clústeres.
- Servidor de inferencia de un solo nodo para prototipado: `malleus serve` expone el modelo con contexto configurable (`--ctx 262144`) y permite validar aplicaciones de MoE grande antes de moverlas a hardware de centro de datos.
- Experimento con decodificación especulativa: la cabeza MTP permite medir la ganancia real de decodificación especulativa con exactitud verificada (`malleus spec-exact`), útil para investigar optimizaciones en MoE cuantizados.
- Puesta a punto de despliegues con caché de expertos en NVMe: cuando el GTT no llega a 72,6 GiB, el modo `MALLEUS_EXPERT_CACHE=24` permite operar con 44,6 GiB vivos y 1,5-3 tok/s, útil para validar prototipos en máquinas más modestas.
- Reproducción y evalucación de calidad de la cuantización: el arsenal `malleus golden` y la referencia publicada en `duckpage/malleus-golden` permiten comparar el MLS4 con el checkpoint bf16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí documenta cifras operativas del propio motor Malleus en un APU de 128 GB:

| Metrica | Valor |
|---|---|
| Memoria residente (pesos + estado + working set) | 72,6 GiB |
| Contexto en modo residente | 262 144 tokens |
| Velocidad de decodificacion residente | 13,7 tok/s |
| Memoria viva con expertos en NVMe (`MALLEUS_EXPERT_CACHE=24`) | 44,6 GiB |
| Prefill en modo streaming de expertos | ~76 s por chunk (streaming de 59,8 GB de expertos por chunk) |
| Decodificacion con expertos en NVMe | 1,5-3 tok/s |
| Tamaño en disco del repositorio | 66,8 GB |

## Requisitos de hardware

- Memoria residente estimada: 72,6 GiB de GTT (pesos + estado de sesión + working set). Un host de 93,4 GiB con otros contenedores provoca OOM global (issue #75); el objetivo recomendado es un APU de 128 GB.
- Modo con expertos en NVMe: 44,6 GiB vivos con `MALLEUS_EXPERT_CACHE=24`, a costa de prefill de ~76 s por chunk y decodificación de 1,5-3 tok/s.
- GPUs compatibles: APUs AMD RDNA 3.5, gfx1150 y gfx1151 (Strix Halo), que es el único ecosistema soportado por Malleus. No hay soporte documentado para GPU discretas convencionales en esta información.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) por el formato del motor y por los 72,6 GiB necesarios.
- Despliegue: imagen de contenedor `malleus` (Podman) con `malleus serve --model <ruta> --ctx 262144`. No hay referencia a vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Throughput y latencia: 13,7 tok/s en decode residente; 1,5-3 tok/s con expertos en NVMe. Latencia de prefill en residente no disponible.
- El motor hace un pre-flight que imprime pesos, estado por sesión y working set antes de asignar memoria y rechaza la ejecución con el número exacto si no cabe.

## Comparativa con modelos similares

| Modelo | Parametros | Activos (MoE) | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Ornith-1.5-122B MLS4 (este) | 125B | 8 de 256 | 262 144 | 4 bits MLS4 | MIT | Malleus, AMD RDNA 3.5 |
| Ornith-1.5-122B (bf16) | 125B | 8 de 256 | 262 144 | bf16 | MIT | Motor original del modelo (no disponible) |
| Ornith-1.5-122B Malleus (otro formato) | 125B | 8 de 256 | no disponible | no disponible | no disponible | Malleus |
| Modelos MoE de ~120-130B con cuantizacion GGUF | no disponible en la informacion proporcionada | — | — | — | — | llama.cpp, vLLM, etc. |

No hay en la información disponible más alternativas reales con las que comparar cifras de rendimiento o licencia. La referencia natural es el checkpoint bf16 del que se deriva este.

## Limitaciones y advertencias

- La cuantización 4 bits con calibración GPTQ introduce degradación frente al bf16; la referencia de calidad (`duckpage/malleus-golden`) está publicada para los modelos cuyos tensores de referencia se han generado, lo cual conviene verificar antes de usarlo en producción.
- La conversión no es neutral a niveles de formato y precisión; los pesos cuantizados son los únicos disponibles en este repositorio y no se puede recuperar el bf16 exacto a partir de ellos.
- El checkpoint está ligado al motor Malleus (contenedor GGUF v3 con extensión `.malleus`); no se indica que sea compatible con vLLM, llama.cpp, Ollama o TGI. Depender de un motor propio tiene el coste de mantenimiento asociado.
- El despliegue residente exige un APU de 128 GB dedicado; un entero de 93,4 GiB con otros contenedores provoca OOM global.
- El modo con expertos en NVMe reduce la decodificación a 1,5-3 tok/s y el prefill a ~76 s por chunk, insuficiente para aplicaciones interactivas.
- La pipeline image-text-to-text no implica soporte de audio ni video; el formato de las entradas de imagen no está documentado en la información disponible.
- Idiomas soportados no está declarado; no hay garantía explícita sobre el castellano.
- La licencia MIT del modelo base se mantiene, pero el motor Malleus es Apache-2.0; el uso comercial del modelo convertido arrastra los términos MIT del original (sin restricciones de uso comercial, con atribución).
- Riesgo de alucinación, sesgos y comportamiento de seguridad del modelo original: no documentados en esta información; hay que evaluar antes de exponerlo a usuarios finales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/duckpage/ornith-15-122b-mls4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Repositorio del motor Malleus: https://github.com/duckpage/malleus
- Documentación de formatos y modelos de Malleus: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Referencia de calidad (tensores golden): https://huggingface.co/datasets/duckpage/malleus-golden
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
- Issues con medidas de memoria y prefill (referenciados en la model card): https://github.com/duckpage/malleus/issues/75 y https://github.com/duckpage/malleus/issues/81
- Checkpoint alternativo en Malleus: https://huggingface.co/duckpage/ornith-15-122b-malleus
