# hpof/ERNIE-5.5-Flash-Preview

## Resumen

ERNIE 5.5 Flash Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Baidu, publicado como checkpoint intermedio de la fase de post-entrenamiento sobre ERNIE 5.5 Flash Base. Cuenta con 280.000 millones de parámetros totales de los que 14.000 millones se activan por token, y una ventana de contexto de 1.048.576 tokens, ampliada desde los 128K del modelo base durante el mid-training. Está orientado a tareas de código, modelado 3D, trabajo de conocimiento y creación de contenido, con soporte explícito para flujos agénticos de larga duración.

La arquitectura combina atención HCA (37 capas, dimensión de cabeza 512) con MLA-DSA (6 capas, dimensión de cabeza 256) sobre 43 capas totales (1 densa y 42 MoE), con 512 expertos enrutados (top-10) más un experto compartido. Incorpora una cabeza de borrador DSpark para decodificación especulativa, pesos de expertos en MXFP4 (W4A8) entrenados con cuantización consciente, FP8 por bloques en el resto de la red y caché KV en FP8.

El modelo se distribuye bajo licencia Apache 2.0 en tres variantes de pesos (FP4/FP8 por defecto, FP8 y BF16), lo que facilita su despliegue en hardware heterogéneo. Al ser una versión Preview, Baidu advierte de que el post-entrenamiento sigue en curso y algunas capacidades pueden quedar por debajo del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (1 capa densa + 42 MoE), atención híbrida HCA + MLA-DSA |
| Parametros totales | 280B (299.559.241.286 según safetensors) |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 por bloques + expertos MXFP4 (W4A8); variantes FP8 y BF16 disponibles |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP4/FP8 por defecto, FP8 y BF16 alternativos) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura y el tokenizador de ERNIE 5.5 Flash Base. La red tiene 43 capas: una densa y 42 MoE, con un tamaño oculto de 4096 y 64 cabezas de atención. La atención es híbrida: 37 capas usan HCA con dimensión de cabeza 512 y 6 capas usan MLA-DSA con dimensión de cabeza 256. El componente MoE consta de 512 expertos enrutados con top-10 más un experto compartido, sobre un vocabulario de 201.216 tokens. La innovación principal respecto al base es la cabeza de borrador DSpark para decodificación especulativa, que acelera tareas agénticas largas con poca pérdida de precisión.

El entrenamiento se organiza en mid-training y post-training. El mid-training amplía la longitud de contexto de 128K a 1M tokens. El post-training incluye datos de 300.000 espacios de trabajo en dominios como finanzas y derecho, con 10 millones de archivos de referencia en más de 40 tipos, y más de 150.000 entornos de creación para vídeo. La cuantización es parte del entrenamiento: los expertos enrutados se entrenan con cuantización consciente en MXFP4 (W4A8), el resto de la red usa FP8 por bloques, la caché KV va en FP8 y el indexador DSA en FP4. No se especifican en la información disponible el número total de tokens de entrenamiento ni los detalles de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto, desactivable con `enable_thinking: false` y con niveles de esfuerzo `reasoning_effort` low, medium y high (por defecto high).
- Programación en producción: corrección en bases de código reales y construcción de aplicaciones complejas desde cero, con planificación y ejecución sostenida en tareas largas.
- Desarrollo de videojuegos con conocimiento de Unreal Engine, Unity y Godot; según la model card, completó un juego wuxia en tercera persona en C++ sobre Unreal Engine 5.8 en una tarea de 11 horas y construyó cerca de 100 minijuegos móviles a partir de documentos de diseño.
- Modelado 3D y diseño: interpreta forma, proporción y relaciones espaciales desde texto y genera scripts para Blender y CAD.
- Trabajo de conocimiento: hojas de cálculo, documentos y presentaciones de calidad profesional a partir de material disperso.
- Creación de vídeo: recopila, genera y organiza material, define ritmo y visuales, y entrega vídeos finales en sesiones de una a dos horas.
- Capacidades agénticas y de razonamiento multi-paso en arneses de agente.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del repositorio).

## Casos de uso

- Desarrollo de videojuegos asistido: el modelo puede planificar y escribir código C++ para Unreal Engine, Unity o Godot en tareas de varias horas, aprovechando su contexto de 1M tokens para mantener el estado del proyecto y las decisiones de diseño a lo largo de la sesión.
- Modelado 3D y CAD automatizado: a partir de una descripción textual, deduce proporciones y relaciones espaciales y genera scripts que controlan Blender o software CAD para producir piezas de motor o edificios, integrable en pipelines de diseño iterativo.
- Automatización de trabajo de oficina: procesa material disperso en más de 40 formatos de archivo y entrega hojas de cálculo, documentos o presentaciones, adecuado para dominios como finanzas y derecho donde se entrenó con 300.000 espacios de trabajo.
- Producción de vídeo semiautomática: organiza y genera material audiovisual, define el montaje y el ritmo, y entrega un vídeo final en una o dos horas, útil para explicadores de divulgación o ediciones creativas.
- Agentes de código autónomos en CI/CD: con soporte de razonamiento multi-paso y contexto de 1M tokens, puede integrarse en pipelines que requieren corrección de errores, refactorización y ejecución de tareas largas con planificación sostenida.
- Asistencia en bases de código grandes: la ventana de 1M tokens permite cargar repositorios extensos y realizar correcciones contextualizadas sin truncar archivos relevantes.
- Generación de minijuegos y prototipos móviles: a partir de documentos de diseño, produce prototipos funcionales de forma masiva, como demuestra la generación de cerca de 100 minijuegos en la model card.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card referencia una imagen (`assets/eval-results.png`) con ocho benchmarks y una tabla con 20, pero los valores no se incluyen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repositorio por defecto ocupa 165,9 GB en FP4/FP8; la variante BF16 requiere aproximadamente el doble, en torno a 560 GB para 280B parámetros en BF16.
- GPU recomendadas: para la variante FP4/FP8, nodos multi-GPU con H100 o H200; la variante BF16 exige múltiples A100 80GB o H100 80GB.
- No cabe en GPU de consumo: 280B parámetros exceden la VRAM de cualquier tarjeta consumer, incluso en FP4.
- Opciones de despliegue: la model card no detalla frameworks de servicio; el repositorio declara compatibilidad con endpoints y la librería transformers. Para hardware sin kernels FP4 debe usarse la variante FP8 o BF16.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza DSpark y los expertos en FP4 están diseñados para acelerar tareas agénticas largas, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio de post-entrenamiento: Baidu advierte de que algunas capacidades pueden quedar por debajo del modelo final y que el entrenamiento sigue en curso.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La variante por defecto requiere kernels FP4; en hardware sin soporte hay que usar FP8 o BF16, con mayor huella de memoria.
- Para fine-tuning debe partirse del repositorio BF16, no de los pesos cuantizados.
- Licencia Apache 2.0 permite uso comercial, pero al ser una versión Preview conviene validar el comportamiento en producción antes de adoptarla.
- El contexto de 1M tokens implica costes de memoria y latencia elevados en caché KV, aunque se almacene en FP8.

## Enlaces

- Hugging Face: https://huggingface.co/hpof/ERNIE-5.5-Flash-Preview
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base
- Variante FP8: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Variante BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- ModelScope: https://www.modelscope.cn/models/baidu/ERNIE-5.5-Flash-Preview
- Blog de lanzamiento: https://ernie.baidu.com/release/ernie-5-5-flash-preview/
- Chat: https://ernie.baidu.com/web
- API Qianfan: https://cloud.baidu.com/product/qianfan.html
- X (Twitter): https://x.com/Baidu_ERNIE
- Licencia: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/main/LICENSE
- Papers referenciados en los tags: arxiv:2610.24766, arxiv:2610.17959, arxiv:2610.40577
