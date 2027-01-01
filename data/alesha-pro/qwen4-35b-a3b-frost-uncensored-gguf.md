# alesha-pro/Qwen4-35B-A3B-FROST-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-FROST-Uncensored-GGUF es una redistribución en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario alesha-pro. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, empaquetado en un formato propietario denominado FROST y diseñado específicamente para ejecutarse en tarjetas NVIDIA Ampere (RTX 30 series y RTX A-series) con 24 GB de VRAM.

La propuesta técnica principal es la gestión de contexto largo en hardware de consumo: el autor afirma que se puede ejecutar el modelo con una ventana de 262.144 tokens en una única RTX 3090, dividiendo los pesos en tres variantes (FROST3, FROST3.5 y FROST4) con distinto compromiso entre calidad y memoria libre. Incluye además una tabla de n-gramas compartida en RAM del sistema (11,52 GB) para la decodificación especulativa DFlash-2, un proyector de visión que se ejecuta en CPU y un vector de reorientación activable para un modo sin censura.

El interés actual del repositorio radica en su enfoque de optimización para hardware Ampere y en el soporte multimodal anexado, aunque se trata de un proyecto con 0 descargas, 3 likes y un runtime propio (Tundra v0.3.0) fuera del ecosistema estándar de llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio y model card |
| Parametros totales | 35B (35.000 millones, segun nombre y model card) |
| Parametros activos | 3B (A3B, segun nombre y model card) |
| Longitud de contexto | 262.144 tokens declarados (por cuantizacion: FROST3 262.144 CUDA / 229.376 FP16; FROST3.5 262.144 CUDA / 163.840 FP16; FROST4 131.072 CUDA / 65.536 FP16) |
| Tipos de cuantizacion | Variantes FROST3, FROST3.5 y FROST4 sobre GGUF; tabla n-grama en IQ4_NL; proyector de vision en F16; DFlash-2 en q4_0 |
| Idiomas soportados | No disponible (el autor menciona vocabulario cirilico opcional para ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multishard, 2 ficheros por variante) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos por token. El repositorio no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; todos esos datos están marcados como no disponibles. La model card del adaptador tampoco especifica número de capas, dimensión del modelo ni número de expertos, aunque menciona "all 10.240 experts fit on the GPU for generation" y un perfil de expertos "40x256".

La innovación técnica propietaria es el formato FROST, que combina tres componentes: un empaquetado de pesos GGUF optimizado para GPUs Ampere sm_86 con el conjunto completo de expertos residente en VRAM; una tabla de n-gramas IQ4_NL de 11,52 GB en RAM del sistema que alimenta la decodificación especulativa DFlash-2 (variante del autor sobre técnica de speculative decoding); y un proyector de visión F16 (mmproj-F16.gguf) que se ejecuta en CPU y no consume VRAM adicional. Adicionalmente, el repositorio incluye un vector de reorientación (qwen4-35b-a3b-cvec-nht.gguf) con direcciones fuente en `dir-NHT-gs.npz`, pensado para reducir rechazos sin modificar los pesos cuantizados.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 262.144 tokens según el autor).
- Generación de código y conversaciones multi-turno extensas (destacado por el autor en la sección "Choose your quant" como uso recomendado de FROST3.5 en chats largos y código).
- Procesamiento multimodal de entrada: capturas de pantalla y documentos mediante el proyector de visión `mmproj-F16.gguf` que corre en CPU.
- Decodificación especulativa DFlash-2 con tabla n-grama para aceleración de generación (~186 a ~238 tok/s en pruebas de prompt corto).
- Modo "uncensored" opcional mediante vector de reorientación activable en tiempo de servicio (flags `--cvec` y `--cvec-layers`).
- Vocabulario cirílico opcional (`draft_vocab_cyrillic.bin`) para borradores en ruso.
- Servidor compatible con API estilo OpenAI (`http://127.0.0.1:8080/v1`) mediante el runtime Tundra, lo que permite integración con clientes de chat local.
- Soporte de tool calling, function calling o agentes: no indicado explícitamente en la documentación disponible.

## Casos de uso

- Asistente de chat local con ventanas enormes: ejecutar conversaciones muy largas (hasta 262.144 tokens en FROST3.5) en una sola RTX 3090 sin necesidad de servicios en la nube, manteniendo el historial íntegro en caché.
- Analización de documentos y capturas de pantalla: usar el proyector de visión en CPU, sin gasto adicional de VRAM, para extraer texto, tablas o describir documentos directamente en un flujo local.
- Generación de código en entornos con un solo GPU: las variantes FROST3/3.5 maximizan la memoria libre para otras tareas mientras se presta servicio a la API como servidor OpenAI-compatible.
- Investigación sobre decodificación especulativa: el stack DFlash-2 y la tabla n-grama permiten experimentar con aceleración de inferencia en GPUs Ampere sin salir del runtime Tundra.
- Experimentos de alineación y red teaming: el vector de reorientación activable permite comparar respuestas del mismo modelo con y sin el filtro aplicado sin recargar pesos.
- Despliegue offline en máquinas sin conexión: la guía manual permite copiar el directorio `models/qwen4` a una máquina sin internet y arrancar el servidor Tundra localmente.
- Flujos multilingües con énfasis en inglés y ruso: el vocabulario cirílico opcional mejora la generación en ruso en la fase de borrador de DFlash-2.
- Aplicaciones de investigación en modelos con capacidades multimodales en hardware modesto: el proyecto demuestra un patrón de reparto CPU/GPU que puede adaptarse a otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta tasas de generación de la propia inferencia:

| Metrica | FROST3 | FROST3.5 | FROST4 |
|---|---:|---:|---:|
| Throughput DFlash-2 (T=0, prompt corto) | 237,5 tok/s | 238,2 tok/s | 186,6 tok/s |
| Contexto maximo con cache en GPU (INT8) | 262.144 | 262.144 | 131.072 |
| Contexto maximo con cache en GPU (FP16) | 229.376 | 163.840 | 65.536 |
| Tamano del primer shard | 17,18 GiB | 18,28 GiB | 20,46 GiB |

El autor afirma que FROST4 coincide con el modelo de referencia con más frecuencia que la cuantizacion UD-IQ4_XS "cuando la referencia estaba segura", pero no publica cifras concretas de acuerdo ni la metodología de evaluación. No hay datos de MMLU, HumanEval, GSM8K ni de comparativa numérica frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM: diseñado para 24 GB (RTX 3090). El primer shard ocupa 17,18 GiB (FROST3), 18,28 GiB (FROST3.5) y 20,46 GiB (FROST4), más el espacio para la cache del contexto según la longitud deseada.
- GPU objetivo: NVIDIA Ampere sm_86 (RTX 30 series) y RTX A-series; el etiquetado indica "ampere, sm_86". No se documenta soporte para Ada, Hopper ni GPUs consumer de generaciones anteriores o AMD.
- Cabe en consumer GPU: sí, según el autor, en una RTX 3090 de 24 GB con una única tarjeta; no se confirma en GPUs de 12–16 GB.
- RAM del sistema: se requiere al menos ~11,52 GB para la tabla n-grama compartida, además del espacio para el proyector de visión en CPU.
- Opciones de despliegue: runtime Tundra v0.3.0 (propietario, GH releases del autor, disponible para Linux x86_64 y Windows x64). No se menciona soporte en vLLM, llama.cpp, Ollama o TGI. El servidor expone una API compatible con OpenAI en el puerto 8080.
- Requisitos de software: driver NVIDIA actual, CUDA 12.8 runtime, Python 3.10 o superior.
- Latencia y throughput: ~237,5 tok/s (FROST3), ~238,2 tok/s (FROST3.5) y ~186,6 tok/s (FROST4) en pruebas de prompt corto con DFlash-2 y T=0; no se reportan latencias para prompts largos.
- Perfil de expertos: `expert-profile-40x256.bin`, generado por el propio runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FROST (FROST3.5) | 35B / 3B activos | 262.144 (INT8, 24 GB) | 238,2 tok/s DFlash-2 | Apache 2.0 | Tundra v0.3.0 |
| Qwen/Qwen4-35B-A3B (referencia) | 35B / 3B activos | No disponible | No disponible | No disponible | Hugging Face, runtime estandar |
| UD-IQ4_XS (mencionada en la model card del autor) | No disponible | No disponible | Inferior a FROST4 en acuerdo segun el autor | No disponible | No disponible |

No hay otros modelos comparables documentados de forma numérica en la información disponible. El autor referencia exclusivamente a la cuantizacion UD-IQ4_XS como término de comparación cualitativa, sin reportar cifras.

## Limitaciones y advertencias

- Proyecto con 0 descargas y 3 likes en el momento de la consulta; el runtime Tundra es propietario y no se ha validado fuera del ecosistema del autor.
- La licencia apache-2.0 cubre el empaquetado, pero no se especifica si el modelo base Qwen4-35B-A3B permite el mismo uso comercial; conviene verificar la licencia del padre antes de producción.
- El modo "uncensored" mediante vector de reorientación elimina o reduce filtros sin modificar los pesos; el comportamiento de seguridad resultante no está documentado y puede producir contenido no apto para entornos públicos.
- Los datos de benchmarks son inexistentes: no hay MMLU, HumanEval, GSM8K ni evaluación reproducible; las únicas cifras publicadas son tasas de generación en prompt corto.
- El soporte de hardware se limita a Ampere sm_86 según el etiquetado; no está documentado su funcionamiento en Ada (RTX 40xx), Hopper ni GPUs sin CUDA.
- El dataset de entrenamiento, la composición del corpus, la existencia de RLHF/DPO y los sesgos del modelo base no están documentados; el riesgo de alucinación y de sesgo lingüístico es desconocido.
- El alcance de parámetros del repositorio es "sin verificar"; el tamaño del repo (72,7 GB) engloba múltiples variantes, la tabla n-grama y varios artefactos, pero no se confirma el tamaño real de los pesos de cada variante.
- La alineación del modelo se altera mediante un vector externo opcional; cambiar los flags de servicio modifica el comportamiento de salida sin aviso explícito más allá de la activación.
- Los idiomas soportados no están formalmente declarados; el vocabulario cirílico es una adición opcional que mejora solo la fase de borrador, no la calidad final del modelo base.
- La preparación del entorno requiere escritura sobre el directorio `models/qwen4` para enlazar la tabla compartida, lo que complica despliegues en sistemas de ficheros de solo lectura.
