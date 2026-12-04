# ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF_v2

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la conversión a GGUF publicada por el usuario ji-farthing bajo el identificador `ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF_v2`, una cuantización IQ4_KT_v2 en formato GGUF optimizada para el runtime ik_llama.cpp. El modelo base cuenta con 176.943.899.520 parámetros totales (aproximadamente 177.000 millones), lo que lo sitúa en la categoría de modelos de gran tamaño, con una arquitectura que incluye tablas PLE y expertos enrutados y compartidos, según se deduce de los nombres de tensores mencionados en la model card.

La relevancia de esta publicación concreta radica en que permite ejecutar un modelo de ~177.000 millones de parámetros en hardware de consumo, gracias a una cuantización mixta de aproximadamente 80,72 GiB que combina IQ4_KT, IQ3_KT, Q8_0 y F16 según el tipo de tensor. El autor documenta mediciones de divergencia KL frente a la fuente en BF16, así como validación en una única RTX 4070 con 64 GB de RAM, lo que constituye un caso práctico de despliegue de un modelo de esta escala en una GPU consumer.

La model card está íntegramente centrada en los detalles de la cuantización, el runtime requerido y la validación, no en las capacidades del modelo base. Por ello, los datos sobre arquitectura interna, contexto nativo, idiomas o entrenamiento del modelo original no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona tablas PLE, expertos enrutados y compartidos, y un cabezal MTP, lo que sugiere una arquitectura MoE con módulos adicionales; no se detalla) |
| Parametros totales | 176.943.899.520 (~177.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | IQ4_KT_v2 (tabla PLE, gate/up de expertos enrutados), IQ3_KT (`ffn_down_exps`, `ffn_down_shexp`), Q8_0 (embeddings de tokens), F16 (convolución PLE de cuatro columnas) |
| Idiomas soportados | No disponible (la model card solo menciona textos de validación en inglés y código) |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF (dos shards: 44,41 GiB + 36,31 GiB = 80,72 GiB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Qwen3.8-Flash-Next más allá de los nombres de tensores que aparecen en la receta de cuantización. Se mencionan explícitamente una tabla PLE de 160 columnas, expertos enrutados (`ffn_down_exps`), expertos compartidos (`ffn_down_shexp`) y una convolución PLE de cuatro columnas, lo que apunta a una arquitectura de mezcla de expertos (MoE) con componentes adicionales tipo PLE. También se menciona un cabezal borrador MTP (multi-token prediction) opcional, alojado en el repositorio principal y no en este. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Lo que sí está documentado con precisión es el proceso de cuantización. La matriz de importancia (imatrix) se calculó sobre 700 fragmentos de 2048 tokens procedentes de un corpus construido para imitar código agéntico. La versión v2 cambia el orden de bytes de la cola de IQ4_KT respecto a la versión anterior; se trata de una permutación de bytes sin pérdida que preserva los valores cuantizados y el tamaño del archivo. El cambio afectó a 320.994.816 filas de cola IQ4 en 98 tensores, y cada fila modificada superó una comparación de bytes inversa. Los tensores IQ3 y los bloques IQ4 completos no se modificaron.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el uso de `--jinja` con plantilla de chat indican soporte de diálogo multi-turno.
- Razonamiento con modo thinking: la model card menciona `preserve_thinking` y advierte de que, si se desactiva, la plantilla de chat descarta el razonamiento de turnos anteriores. Esto implica que el modelo base incorpora un modo de razonamiento con etiquetas think.
- Generación de código: la imatrix se construyó con un corpus de código agéntico, y la validación usa textos de CPython y PostgreSQL. El autor advierte que la coincidencia de texto no garantiza la corrección del código generado.
- Soporte de agentes: el corpus de calibración está orientado a flujos agénticos de código, lo que sugiere capacidades de razonamiento multi-paso y uso de herramientas, aunque la model card no lo confirma explícitamente.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Visión o audio: no disponible; la conversión se etiqueta como `text-only`.

## Casos de uso

- Asistencia de código en local sobre GPU consumer: con 80,72 GiB en dos shards y la configuración de offload documentada (`-ngl 49 -ot 'ffn_.*_exps=CPU'`), el modelo puede ejecutarse en una RTX 4070 con 64 GB de RAM, lo que permite usar un modelo de ~177.000 millones de parámetros para autocompletado y revisión de código sin depender de la nube.
- Agentes de programación multi-turno: el uso de `preserve_thinking` y la imatrix orientada a código agéntico lo hacen adecuado para bucles de agente que iteran sobre un repositorio, siempre que se use la versión de ik_llama.cpp `391a95f` o posterior.
- Análisis de código fuente de gran tamaño: el ejemplo de ejecución con `-c 32768` permite procesar archivos y fragmentos de CPython o PostgreSQL en una sola ventana de contexto.
- Laboratorio de investigación en cuantización: los datos de divergencia KL y de coincidencia top-1 publicados permiten comparar recetas de cuantización sobre un modelo de gran escala con referencias en BF16 reproducibles.
- Despliegue de bajo coste en estaciones de trabajo: al requerir solo una GPU consumer y RAM del sistema, sirve para prototipos internos donde el coste de GPU de datacenter no está justificado.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para ik_llama.cpp frente a llama.cpp en modelos MoE grandes, dado que el autor documenta requisitos de versión y comandos concretos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica mediciones de divergencia KL y coincidencia top-1 frente a la fuente en BF16, sobre diez fragmentos de 2048 tokens (texto en inglés y código). Las perplejidades de referencia fueron 3,3316 para inglés y 1,7218 para código.

| Archivo | Tamano | KLD medio ingles | Top-1 igual | KLD medio codigo | Top-1 igual |
|---|---:|---:|---:|---:|---:|
| IQ3_KT anterior con fallbacks IQ4_NL | 80,22 GiB | 0,151454 | 85,054% | 0,134990 | 92,131% |
| IQ4_KT anterior con fallbacks IQ4_NL | 88,42 GiB | 0,132548 | 85,738% | 0,124749 | 92,414% |
| IQ4_KT_v2 | 80,72 GiB | 0,132805 | 86,276% | 0,124558 | 93,216% |

Según el autor, v2 presenta una divergencia aproximadamente igual a la IQ4_KT anterior con un tamaño cercano a la IQ3_KT anterior, y una coincidencia top-1 superior a ambas. No se midieron otras cargas de trabajo. La validación se realizó en una RTX 4070, 64 GB de RAM y un Core i7-11700K.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra de VRAM; el autor indica que v2 usa menos memoria de GPU para los tensores del modelo que v3 bajo la configuración de offload documentada. El tamaño total de pesos es de 80,72 GiB repartidos en dos shards.
- Configuración validada: una RTX 4070 con 64 GB de RAM de sistema y Core i7-11700K, con `-ngl 49 -ot 'ffn_.*_exps=CPU'`, es decir, offload de los expertos a CPU y 49 capas en GPU.
- GPU recomendadas: no disponible más allá de la RTX 4070 validada. Con más VRAM se podría reducir el offload a CPU, pero no se documentan configuraciones alternativas.
- Cabe en GPU consumer: sí, al menos en la configuración validada con offload parcial a CPU y 64 GB de RAM.
- Opciones de despliegue: ik_llama.cpp `main` en el commit `cb860a9` (PR #2481) o posterior; para chat multi-turno, `391a95f` (PR #2524) o posterior, o bien `"preserve_thinking": true` en `chat_template_kwargs`.
- Plataformas no validadas: Metal, Vulkan, ARM y ejecución multi-GPU.
- Latencia y throughput: no disponibles. El comando de ejemplo usa `-b 2048 -ub 2048 -fa on -ctk q8_0 -ctv q8_0 --jinja` y `GGML_CUDA_NO_PINNED=1`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de especificaciones de contexto o parámetros activos que permitan una comparación rigurosa con alternativas de la misma categoría. La comparación posible se limita a las recetas de cuantización del propio repositorio:

| Receta | Tamano | KLD ingles | Top-1 ingles | KLD codigo | Top-1 codigo |
|---|---:|---:|---:|---:|---:|
| IQ3_KT con fallbacks IQ4_NL | 80,22 GiB | 0,151454 | 85,054% | 0,134990 | 92,131% |
| IQ4_KT con fallbacks IQ4_NL | 88,42 GiB | 0,132548 | 85,738% | 0,124749 | 92,414% |
| IQ4_KT_v2 | 80,72 GiB | 0,132805 | 86,276% | 0,124558 | 93,216% |

Comparativa con otros modelos de la misma categoría: no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación: no cuantificado en la información disponible. El autor advierte explícitamente que la coincidencia de texto con la referencia no establece la corrección del código generado.
- Requisito estricto de runtime: los archivos requieren ik_llama.cpp `main` en `cb860a9` o posterior. Versiones anteriores almacenan las colas IQ4_KT en otro orden y leen los bytes de forma incorrecta. El widget de descarga de Hugging Face no reconoce estos GGUF `_KT`; hay que usar los enlaces directos de la tabla.
- Chat multi-turno: en builds desde PR #2382 hasta PR #2524, `preserve_thinking` se fuerza a off salvo que la petición lo active. Con él desactivado, la plantilla descarta el razonamiento de turnos anteriores y cada mensaje nuevo hace que el servidor reprocese el intercambio previo, con el coste de latencia asociado.
- Plataformas no validadas: Metal, Vulkan, ARM y multi-GPU. La validación se limita a una RTX 4070 con CUDA.
- Idiomas: no se documentan los idiomas soportados; la validación solo cubre inglés y código.
- Licencia: qwen-community-license-1.0, que no es una licencia de código abierto estándar. Es necesario revisar sus términos antes de cualquier uso comercial.
- Conversión de un tercero: esta publicación es una cuantización de ji-farthing, no un artefacto oficial de Qwen. Los datos de calidad se refieren únicamente a la fidelidad de la cuantización frente al BF16, no al rendimiento absoluto del modelo.
- El sufijo `_v2` no identifica la última versión; el autor remite al repositorio principal para comparar recetas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio principal de la conversión: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2481 (orden de bytes de colas IQ4_KT): https://github.com/ikawrakow/ik_llama.cpp/pull/2481
- PR #2524 (preserve_thinking en chat multi-turno): https://github.com/ikawrakow/ik_llama.cpp/pull/2524
- PR #2382: https://github.com/ikawrakow/ik_llama.cpp/pull/2382
