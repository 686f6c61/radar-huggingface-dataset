# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1 (variante MiniPlus, serie APEX V3) es una cuantización GGUF multimodal de un modelo base de inclusionAI, publicada por IsValorum para su uso con llama.cpp y con el agente de escritorio V-Agent del mismo autor. El modelo base es un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, denominado "Qwen4-35B-A3B" en el descendiente de la familia Qwen4, y esta versión GGUF añade el proyector multimodal (`mmproj`) necesario para tareas de imagen-texto-a-texto.

La relevancia de esta ficha es práctica: se trata de una cuantización "quirúrgica" publicada, con mapa de tensores auditado, que reduce el peso del modelo a 14,39 GiB (más el componente NGRAM elegido por el usuario) manteniendo tensores críticos en precisión superior (Q6_K en `output.weight` y `token_embd.weight`) y ofrece cuatro niveles de huella (MiniPlus, NanoPlus, MicroPlus, PicoPlus) con variante abliterada para cada uno. El repo completo, que incluye todos los niveles, ocupa 108,6 GB.

La licencia Apache 2.0 permite uso comercial y redistribución con atribución y aviso de cambios, lo que convierte a esta cuantización en un candidato viable para despliegue local de capacidades de visión y lenguaje sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); el nombre del modelo indica 35B totales y 3B activos. Tags adicionales de la model card: `moe`, `ple`, `ngram`, `mtp` |
| Parametros totales | 35.000 millones (según nombre "35B" y base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1) |
| Parametros activos | 3.000 millones (según nombre "A3B") |
| Longitud de contexto | No disponible en la model card (el repositorio cuenta con un tensor `blk.{3..39:4}` y una capa de salida; no se especifica ventana) |
| Tipos de cuantizacion | Cuantización GGUF tipo "surgical": Q6_K en `output.weight` y `token_embd.weight`; resto de tensor map detallado en `tensor-map.tsv`; cuatro niveles de huella: MiniPlus 14,39 GiB, NanoPlus 11,58 GiB, MicroPlus 9,94 GiB, PicoPlus 8,75 GiB, cada uno con variante abliterada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible llama.cpp) + `mmproj` para multimodal; tag `ngram` indica componente NGRAM opcional |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) derivado de inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, un modelo que, por el nombre del identificador, pertenece a la familia Qwen4 y combina un total de 35.000 millones de parámetros con 3.000 millones activos por token, característica típica de los MoE escalables en el alto contexto (conocidos en la familia Qwen 3/4). Los tags de la model card añaden pistas técnicas: `ple` (posiblemente positional/positional length encoding o una técnica afín), `ngram` (componente NGRAM para la cuantización o decodificación), `mtp` (multi-token prediction) y `moe`, además de `mmproj` y `multimodal` que confirman la existencia de un proyector visual.

No se dispone de información del número de tokens de entrenamiento, composición del dataset, ni si el modelo base incorporó RLHF, DPO u otros métodos de alineación. Tampoco se especifica si utiliza decodificación especulativa o ventana deslizante. Lo que sí está documentado es la metodología de cuantización: IsValorum aplica una cuantización selectiva por tensores ("surgical tensor quantization map") auditada y verificable, con una tabla generada a partir del GGUF físico y un archivo `tensor-map.tsv` completo. Los tensores globales `output.weight` y `token_embd.weight` se conservan en Q6_K, mientras el resto se degrada en distintos grados según su sensibilidad. La cuantización se realizó con clusters de computación en la nube financiados íntegramente por el autor.

## Capacidades

- Conversación multimodal: la etiqueta `image-text-to-text` y el `mmproj` indican que el modelo acepta imagen y texto como entrada y genera texto como salida.
- Generación de texto de propósito general en el marco de la familia Qwen4 (razonamiento, redacción, resumen y preguntas y respuestas).
- Generación de código y matemáticas: capacidades heredadas del modelo base de 35B activando 3B parámetros; no se aportan evaluaciones concretas.
- Soporte de tool calling y uso como agente: la model card muestra la integración con V-Agent, que incorpora siete servidores MCP (ficheros y documentos, comandos, búsqueda web vía DuckDuckGo, navegador autónomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Multilingüismo: no está documentado explícitamente en la model card; los modelos de la familia Qwen suelen ser multilingües, pero no se confirma.
- Componente NGRAM opcional: el release permite elegir la variante NGRAM que mejor se ajuste al uso del modelo.
- Pensamiento en cadena: la model card no menciona etiquetas think; no se confirma modo de razonamiento explícito.
- Cuatro niveles de huella y variante abliterada: permite elegir el compromiso calidad/tamaño y, en la versión abliterada, reduce los rechazos del modelo.

## Casos de uso

- Atención al cliente multimodal con presupuesto de memoria: la cuantización MiniPlus de 14,39 GiB cabe en una GPU de 16 GB (RTX 4080/4070 Ti Super) y permite gestionar conversaciones multi-turno sobre capturas de pantalla, ticket o documento adjunto sin salir del entorno local.
- Generación de código asistida en un pipeline de CI/CD: el modelo base de 35B MoE con 3B activos se comporta como un modelo de 3B en coste por token, y su integración con V-Agent y tool calling permite ejecutar comandos de comprobación de sintaxis y validación de HTML de forma local.
- Análisis de documentación técnica con imagen: al soportar imagen-texto-a-texto, se puede alimentar con capturas de arquitectura, diagramas, gráficas o páginas escaneadas y pedir extracción estructurada (JSON, tablas, resúmenes).
- Agente de escritorio con herramientas locales: el modelo es el backend natural de V-Agent; admite siete servidores MCP, con aprobaciones por acción y espacios de trabajo aislados, para tareas como buscar ficheros, lanzar scripts o descargar ficheros verificados por SHA-256.
- Prototipado rápido de investigación en multimodalidad: los cuatro niveles de huella permiten iterar desde una GPU consumer (PicoPlus 8,75 GiB) hasta un servidor (MiniPlus 14,39 GiB) sin cambiar de modelo, lo que simplifica la validación de hipótesis en entornos de acceso limitado a VRAM.
- Despliegue en equipos sin GPU dedicada: con llama.cpp en CPU (Vulkan o CPU nativo) y las variantes NanoPlus/MicroPlus/PicoPlus, el modelo es desplegable en portátiles modernos, útil para demos offline y alumnado universitario.
- Clasificación y revisión de contenido: la variante abliterada del nivel elegido facilita el análisis de contenido sensible que los modelos alineados rechazan, bajo responsabilidad del operador.
- Búsqueda web aumentada: la capacidad de agente MCP con DuckDuckGo y lectura de páginas convierte al modelo en un buscador asistido que integra resultados y cita fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones comparativas para ninguna de las variantes (MiniPlus, NanoPlus, MicroPlus, PicoPlus, ni sus versiones abliteradas).

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de fichero, a la espera de overhead de KV cache y `mmproj`):
  - MiniPlus: 14,39 GiB + componente NGRAM elegido.
  - NanoPlus: 11,58 GiB + NGRAM.
  - MicroPlus: 9,94 GiB + NGRAM.
  - PicoPlus: 8,75 GiB + NGRAM.
- GPU recomendadas: cualquier GPU con VRAM suficiente según la variante. Para MiniPlus, tarjetas de 16 GB (RTX 4080/4090, RTX 4070 Ti Super) quedan justas; A100 40/80 GB y H100 ofrecen margen sobrado y mejor throughput por su ancho de banda. Para NanoPlus/MicroPlus, una RTX 4090 o RTX 3090 resultan adecuadas.
- Cabe en consumer GPU: sí, en la mayoría de tarjetas modernas con 12–16 GB para las variantes NanoPlus, MicroPlus y PicoPlus. MiniPlus requiere 16 GB o partición offload en mixto (GPU + RAM).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), los motores Strata/PolyStrata y Strata Rust, y Project Maya (según la model card); V-Agent como cliente de escritorio en Windows 10/11 con importación directa desde Hugging Face y verificación SHA-256. Compatible con LM Studio y Unsloth Studio según la model card.
- Latencia y throughput: no disponibles. El diseño MoE con 3B activos sugiere un coste por token similar a un modelo denso de 3B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas por el autor. Las alternativas más directas son las propias variantes de esta misma familia y de cuantizaciones de la misma base, y el resto de modelos de 35B MoE con visión disponibles en el ecosistema no están cubiertos en la información proporcionada:

| Modelo | Parametros | Contexto | Cuantizacion / huella | Licencia | Notas |
|---|---|---|---|---|---|
| Un-Merge-Qwen4-35B-A3B General-10in1 VAL-APEX MiniPlus (este) | 35B (3B activos) | No disponible | GGUF, 14,39 GiB + NGRAM | Apache 2.0 | Multimodal, con mmproj |
| Mismo modelo, NanoPlus | 35B (3B activos) | No disponible | GGUF, 11,58 GiB + NGRAM | Apache 2.0 | Más agresivo en cuantización |
| Mismo modelo, MicroPlus | 35B (3B activos) | No disponible | GGUF, 9,94 GiB + NGRAM | Apache 2.0 | — |
| Mismo modelo, PicoPlus | 35B (3B activos) | No disponible | GGUF, 8,75 GiB + NGRAM | Apache 2.0 | Variante más pequeña |
| Variante abliterada de cada nivel | 35B (3B activos) | No disponible | GGUF | Apache 2.0 | Rechaza menos contenido |

Comparativa con otros modelos de la misma categoría (mismo tamaño, mismo paradigma MoE o similar) no disponible en la información de la búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al ser un modelo base de la familia Qwen4, es esperable mantener los sesgos de su dataset de entrenamiento, pero no hay evaluación publicada.
- Riesgo de alucinación: no cuantificado; como cualquier modelo de lenguaje multimodal de 35B MoE, puede inventar contenido en tareas de extracción de imágenes o resumen.
- Limitación de contexto: el autor no publica la longitud de ventana; su desconocimiento impide garantizar caso de uso de largo contexto sin pruebas.
- Idiomas: no se declara la lista de idiomas soportados; la licencia y los tags no restringen, pero el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución y aviso de cambios. No hay cláusulas específicas de uso aceptable en la información disponible; conviene revisar cuanto antes la licencia completa del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, que puede imponer condiciones adicionales.
- Variante abliterada: retira algunas capas de rechazo de seguridad; usar con supervisión humana y no como servicio público sin filtros externos.
- Calidad de la cuantización: los niveles NanoPlus, MicroPlus y PicoPlus degradan más tensores que MiniPlus; la degradación exacta por tensor está en `tensor-map.tsv` y debe revisarse según la tarea.
- Componente NGRAM opcional: implica elegir un archivo adicional; su ausencia o incompatibilidad puede afectar al rendimiento o al arranque con llama.cpp.
- Entorno de ejecución: las variantes que usan Strata Rust, Project Maya o motores personalizados pueden requerir builds y prerequisitos específicos.
- Repo de 108,6 GB: la descarga completa no es práctica en todos los entornos; conviene bajar solo el fichero de la variante elegida.
- No hay métricas de benchmarks ni latencias publicadas; no debe usarse como sustituto de modelos evaluados para tareas críticas sin validación propia.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Variante abliterada MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- NanoPlus abliterada: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- MicroPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- MicroPlus abliterada: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- PicoPlus abliterada: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Mapa de tensores completo: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (agente de escritorio, Apache 2.0): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Descarga directa de V-Agent para Windows: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
