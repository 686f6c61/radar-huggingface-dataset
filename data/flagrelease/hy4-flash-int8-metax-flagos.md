# FlagRelease/Hy4-flash-INT8-metax-FlagOS

## Resumen

Hy4 Flash es un modelo multimodal de gran escala desarrollado por Tencent Hunyuan y publicado en abierto bajo licencia Apache 2.0. La versión recogida en esta ficha es la adaptación INT8 W8A8 realizada por la comunidad FlagRelease sobre la pila de software multi-chip FlagOS, específicamente optimizada para aceleradores MetaX C550. El modelo acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1 millón de tokens.

Con aproximadamente 220.000 millones de parámetros totales (de los cuales unos 64.000 millones corresponden a parámetros Engram) y unos 12.000 millones activados por token, Hy4 Flash emplea una arquitectura híbrida que combina atención híbrida, Latent MoE y Engram. Su huella de KV Cache es solo una sexta parte de la de Hy4, lo que reduce de forma notable el coste por tarea en despliegues de larga duración.

El modelo está orientado a cargas de trabajo de oficina: búsqueda profunda, procesamiento de documentos, generación de presentaciones y Computer Use. En el benchmark interno WorkIndex de Tencent Hunyuan obtiene 42,1 frente a los 39,7 de Hy4 Preview, con un coste por tarea inferior. La adaptación FlagOS sobre NVIDIA H100 reporta hasta un 35,9% más de throughput de salida y hasta un 29,1% menos de latencia hasta el primer token respecto a la pila nativa de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida, Latent MoE y Engram; 42 capas, hidden 3072, 512 expertos, top-16 |
| Parametros totales | 220.251.201.958 (~220 mil millones) |
| Parametros activos | ~12 mil millones por token (incluye ~64 mil millones de parámetros Engram en el total) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | INT8 W8A8 (compressed-tensors, 8-bit); pesos publicados solo en esta variante |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (268,6 GiB, 148 shards) |

## Arquitectura y entrenamiento

Hy4 Flash es un transformer multimodal con atención híbrida que combina mecanismos de atención lineal y completa para reducir el coste de la KV Cache, que según el autor es una sexta parte de la del modelo Hy4. La capa MoE es de tipo Latent MoE con 512 expertos y selección top-16, lo que explica que solo unos 12.000 millones de parámetros se activen por token pese a los 220.000 millones totales. La arquitectura incorpora además un componente Engram de unos 64.000 millones de parámetros, que en el despliegue documentado requiere 126,9 GB de memoria anclada en host.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa; el despliegue de referencia no incluye MTP (multi-token prediction). La variante aquí descrita es una cuantización INT8 W8A8 generada con compressed-tensors y adaptada por FlagRelease a la pila FlagOS sobre aceleradores MetaX, con kernels específicos para operaciones del modelo (fused MoE, cuantización FP8, indexado rotatorio y gestión de grupos de expertos).

## Capacidades

- Generación de texto y razonamiento de propósito general en chino e inglés.
- Comprensión de imágenes: el modelo acepta entradas de texto e imagen y produce salidas de texto (nativamente multimodal).
- Procesamiento de documentos extensos gracias a la ventana de 1 millón de tokens.
- Búsqueda profunda (deep search) y razonamiento multi-paso sobre grandes corpus.
- Generación de presentaciones y contenido de oficina.
- Computer Use: interacción con entornos de escritorio y aplicaciones.
- Capacidad de selección dispersa de expertos (top-16 sobre 512) que permite inferencia eficiente en memoria.
- No se documenta en la información disponible soporte explícito de tool calling ni de function calling.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Procesamiento de documentos largos: con 1 millón de tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos sin fragmentación, lo que encaja con flujos de análisis documental en oficinas.
- Búsqueda profunda sobre corpus internos: el modelo puede recorrer colecciones extensas de texto y sintetizar respuestas multi-paso, adecuado para asistentes de investigación corporativa.
- Generación de presentaciones: a partir de un documento fuente o un conjunto de notas, el modelo produce el contenido estructurado de una presentación, aprovechando su contexto largo para mantener coherencia entre diapositivas.
- Computer Use y automatización de escritorio: el modelo puede interpretar capturas de pantalla y texto de interfaz para guiar la interacción con aplicaciones de oficina, un caso alineado con su entrenamiento multimodal.
- Asistentes de atención al cliente con historial largo: la ventana de 1 millón de tokens permite mantener conversaciones multi-turno con todo el historial y documentación de producto en contexto.
- Análisis de imágenes en flujos documentales: la entrada multimodal permite extraer información de capturas, formularios escaneados o gráficos dentro de un pipeline de digitalización.
- Despliegue en infraestructura no NVIDIA: la adaptación FlagOS permite ejecutar el modelo en aceleradores MetaX C550 (8 tarjetas de 64 GB) y, según el autor, en otras ocho plataformas de chips, lo que facilita operar en entornos con hardware heterogéneo.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card (FlagEval, enviados el 18 y 19 de noviembre de 2026):

| Metrica | HY4-flash-Nvidia-Origin | HY4-flash-MetaX-FlagOS |
|---|---|---|
| Math-500 | 96 | 98,2 |
| GPQA_Diamond | 92,42 | 91 |
| MMBench | 92,6 | En evaluación |
| MMStar | 80,93 | En evaluación |

El lote NLP de FlagEval terminó con estado C (0/2, sin muestras) y el lote multimodal seguía en ejecución, por lo que los resultados de la variante FlagOS no están completos.

Rendimiento de inferencia medido (4k entrada / 1k salida, `vllm bench serve --num-prompts 8 --request-rate inf`, MetaX C550 x8):

| Configuracion | Output tok/s | Total tok/s | TTFT medio | TPOT medio |
|---|---|---|---|---|
| TP8 graph, 8 concurrentes, max-len 65536 | 50,14 | 255,53 | 32,18 s | 127,09 ms |
| TP8 graph, 16 concurrentes, max-len 65536 | 71,95 | 366,66 | 57,25 s | 164,45 ms |

## Requisitos de hardware

- Pesos: 268,6 GiB en 148 shards, con un requisito de disco de al menos 300 GB.
- Memoria anclada en host: 126,9 GB para el componente Engram; se recomienda un host con 512 GB o más de RAM.
- Despliegue de referencia: 8 aceleradores MetaX C550 de 64 GB (TP8).
- GPU NVIDIA: el autor reporta mejoras de throughput (hasta 35,9%) y de TTFT (hasta 29,1%) en H100 con la pila FlagOS frente a la pila nativa, lo que indica que el modelo es desplegable en H100, aunque no se detalla el número de tarjetas necesario.
- No cabe en GPU de consumo: el tamaño de pesos INT8 (más de 260 GiB) exige agregación de memoria en múltiples aceleradores profesionales.
- Opciones de despliegue: contenedor FlagOS-MetaX con vLLM 0.32.0, plugin vllm-plugin-FL y FlagGems; se documentan dos imágenes (graph con CUDA graph FULL_DECODE_ONLY, recomendada, y eager como alternativa).
- Throughput medido: entre 50 y 72 tokens de salida por segundo con 8 y 16 peticiones concurrentes respectivamente; TTFT entre 32 y 57 segundos en esas condiciones.
- No se documenta soporte de llama.cpp, Ollama ni TGI para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4 Flash (esta ficha) | ~220 mil millones | ~12 mil millones | 1.000.000 | Apache 2.0 | Pesos INT8 en Hugging Face / ModelScope |
| Hy4 Preview | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card como versión previa |
| Hy4 | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo base con mayor KV Cache |

La model card solo ofrece comparación interna con Hy4 Preview (WorkIndex 42,1 frente a 39,7) y con Hy4 en huella de KV Cache (una sexta parte). No se dispone de datos de benchmarks ni de especificaciones completas de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea limitado.
- Resultados de evaluación incompletos: el lote NLP de FlagEval terminó sin muestras y el multimodal seguía en ejecución en el momento de la publicación, por lo que las cifras de MMBench y MMStar de la variante FlagOS no están disponibles.
- La variante INT8 W8A8 puede degradar ligeramente la calidad frente a los pesos originales en precisión completa; no se aporta una comparación sistemática de calidad entre cuantizaciones.
- El despliegue documentado está atado a la pila FlagOS y a aceleradores MetaX; fuera de ese entorno el soporte es incierto y requiere adaptación.
- No se documenta soporte de tool calling, function calling ni modo thinking, lo que limita su uso en pipelines agénticos que dependan de esas interfaces.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se aportan tasas de error ni evaluaciones de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de Tencent Hunyuan y de los componentes de la pila FlagOS.
- El requisito de 126,9 GB de memoria anclada en host para Engram y de 512 GB de RAM encarece el despliegue y complica la portabilidad.
- La publicación en ModelScope figura como pendiente en la model card, lo que puede afectar a la disponibilidad de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-metax-FlagOS
- ModelScope (descarga referenciada): `modelscope download --model FlagRelease/Hy4-flash-INT8-metax-FlagOS`
- Imagen de contenedor graph: harbor.baai.ac.cn/flagrelease-public/vllm0.24.0-metax-maca3.8.1.3:hy4-flash-metax-graph-20261118
- Imagen de contenedor eager: harbor.baai.ac.cn/flagrelease-public/vllm0.24.0-metax-maca3.8.1.3:hy4-flash-metax-20261118
