# gergei/ERNIE-5.5-Flash-Preview

## Resumen

ERNIE 5.5 Flash Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Baidu, publicado como checkpoint intermedio de post-entrenamiento sobre ERNIE 5.5 Flash Base. Cuenta con 280.000 millones de parámetros totales, de los cuales 14.000 millones se activan por token, y una ventana de contexto de 1.048.576 tokens. Es un modelo texto-a-texto orientado a tareas de agente de larga duración: programación, desarrollo de videojuegos, modelado 3D, trabajo de conocimiento y creación de vídeo.

La arquitectura mantiene la del modelo base e incorpora una cabeza de borrador DSpark para decodificación especulativa, junto con pesos de expertos en FP4 y entrenamiento con cuantización (W4A8). El contexto se extendió de 128K a 1M tokens durante el mid-training. Está disponible en tres variantes de pesos (FP4+FP8 por defecto, FP8 y BF16) bajo licencia Apache 2.0.

El modelo es relevante porque combina una ventana de contexto de un millón de tokens con decodificación rápida y un modo de razonamiento explícito configurable, lo que lo sitúa en la categoría de modelos abiertos para agentes autónomos de ejecución prolongada. Al ser un checkpoint de preview, algunas capacidades pueden estar por debajo del rendimiento final previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (1 capa densa + 42 MoE), atención híbrida HCA/MLA-DSA, decodificación especulativa DSpark |
| Parametros totales | 280B (299.559.241.286 según safetensors) |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 blockwise + expertos MXFP4 (W4A8), FP8 blockwise, BF16; caché KV en FP8; indexador DSA en FP4 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo consta de 43 capas (1 densa y 42 MoE), tamaño oculto de 4096 y 64 cabezas de atención. La atención es híbrida: 37 capas con HCA (dimensión de cabeza 512) y 6 capas con MLA-DSA (dimensión de cabeza 256). El MoE usa 512 expertos enrutados con top-10 más un experto compartido, sobre un vocabulario de 201.216 tokens. La arquitectura y el tokenizador son idénticos a los de ERNIE 5.5 Flash Base, por lo que las herramientas construidas para el base son reutilizables.

El entrenamiento parte del modelo base y añade mid-training y post-training. El mid-training extendió la longitud de contexto de 128K a 1M tokens. Los expertos enrutados están entrenados con cuantización MXFP4 (W4A8), lo que reduce el coste de servicio con pérdida mínima de precisión. La cabeza de borrador DSpark habilita decodificación especulativa para acelerar tareas de agente de larga duración. El modelo incorpora un modo de razonamiento activado por defecto, con niveles de esfuerzo de razonamiento bajo, medio y alto (por defecto alto). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto y niveles de esfuerzo configurables (bajo, medio, alto).
- Programación: corrección en bases de código reales y construcción de aplicaciones complejas desde cero, con planificación e iteración sobre tareas largas.
- Desarrollo de videojuegos: conocimiento de Unreal Engine, Unity y Godot; capaz de escribir un juego completo en C++ sobre Unreal Engine 5.8 en una tarea de 11 horas y de generar cerca de 100 minijuegos móviles a partir de documentos de diseño.
- Modelado 3D y diseño: interpreta forma, proporción y relaciones espaciales a partir de texto y genera scripts para Blender y software CAD.
- Trabajo de conocimiento: elaboración de hojas de cálculo, documentos y presentaciones de calidad profesional a partir de material disperso.
- Creación de vídeo: recopilación, generación y disposición de material, ajuste de visuales y ritmo, entrega de vídeo finalizado en trabajos de una a dos horas.
- Soporte de agentes y razonamiento multi-paso en entornos de ejecución prolongada.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan en la información disponible capacidades de visión, audio ni tool calling explícito.

## Casos de uso

- Desarrollo de videojuegos asistido: el modelo puede planificar y ejecutar la construcción de prototipos completos en Unreal Engine, Unity o Godot, generando código C++ y scripts de escena a lo largo de sesiones de varias horas gracias a su contexto de 1M tokens.
- Generación de scripts de modelado 3D: a partir de una descripción textual, produce scripts para Blender o CAD que construyen piezas de ingeniería, edificios o escenas complejas, integrándolas en un flujo de trabajo existente.
- Automatización de trabajo de conocimiento: procesa material disperso en más de 40 tipos de archivo y entrega hojas de cálculo, documentos o presentaciones, adecuado para dominios como finanzas y derecho donde se entrenó con 300.000 espacios de trabajo.
- Producción de vídeo automatizada: recopila y organiza material, define visuales y ritmo, y entrega un vídeo finalizado en tareas de una a dos horas, útil para divulgación científica, cómics animados o edición creativa.
- Agentes autónomos de larga duración: la ventana de 1M tokens y la decodificación especulativa DSpark permiten mantener estado y contexto en pipelines de agente multi-paso con latencia reducida.
- Corrección y mantenimiento de código en producción: puede operar sobre bases de código extensas dentro de una sola ventana de contexto, planificando e iterando sobre cambios sin perder el hilo de la tarea.
- Asistencia en investigación técnica: con contexto de un millón de tokens, puede ingerir documentación extensa o repositorios completos y responder consultas con razonamiento de esfuerzo alto.

## Benchmarks y rendimiento

La model card indica que el modelo evalúa 20 benchmarks y muestra una gráfica de resultados, pero los valores numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 165,9 GB en la variante por defecto (FP8 blockwise + expertos FP4). La variante BF16 requiere aproximadamente el doble de memoria de pesos.
- GPU recomendadas: hardware con soporte de kernels FP4 para la variante por defecto; en su defecto, usar las variantes FP8 o BF16. Se requieren GPUs de centro de datos (A100, H100 o equivalentes) por el tamaño de 280B parámetros.
- No cabe en GPU de consumo convencionales; el despliegue requiere múltiples GPUs o nodos.
- Opciones de despliegue: transformers (librería declarada); no se detallan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card destaca decodificación rápida gracias a FP4 y la cabeza DSpark, pero no se proporcionan cifras concretas en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el propio modelo se posiciona entre modelos MoE de su tamaño con contexto de 1M tokens.

| Modelo | Parametros totales | Activos | Contexto | Licencia |
|---|---|---|---|---|
| ERNIE 5.5 Flash Preview | 280B | 14B | 1M | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio de post-entrenamiento: algunas capacidades pueden estar por debajo del rendimiento final, y el post-entrenamiento sigue en curso.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de fidelidad en la información disponible.
- No se documentan sesgos conocidos en la información proporcionada.
- La variante por defecto requiere hardware con kernels FP4; sin ellos debe usarse FP8 o BF16, con mayor coste de memoria.
- Para fine-tuning debe partirse del repositorio BF16.
- La licencia Apache 2.0 permite uso comercial, pero al ser un preview conviene validar el comportamiento en producción antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/gergei/ERNIE-5.5-Flash-Preview
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base
- Blog de lanzamiento: https://ernie.baidu.com/release/ernie-5-5-flash-preview/
- Chat: https://ernie.baidu.com/web
- API Qianfan: https://cloud.baidu.com/product/qianfan.html
- X (Baidu ERNIE): https://x.com/Baidu_ERNIE
- Licencia: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/main/LICENSE
- ModelScope: https://www.modelscope.cn/models/baidu/ERNIE-5.5-Flash-Preview
- Variante FP8: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Variante BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Papers referenciados: arxiv:2610.24766, arxiv:2610.17959, arxiv:2610.40577
