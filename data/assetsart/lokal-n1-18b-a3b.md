# assetsart/lokal-n1-18B-A3B

## Resumen

lokal-n1-18B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo mezcla de expertos (MoE) publicado por el desarrollador independiente assetsart. Se construye como un *finetune* destilado del modelo Thinking Machines/Inkling-2-Mini (Apache 2.0) y está orientado específicamente a tool calling, generación de código, trabajo web y flujos de agentes. Su propuesta central es la eficiencia: reduce el modelo original de 19,5 GB a 6,5 GB mediante poda de expertos y cuantización agresiva, manteniendo un contexto declarado de hasta 1M de tokens.

La arquitectura conserva el diseño de "bucle" del modelo base: 24 capas, de las cuales las 12 centrales se ejecutan tres veces por token, con 8 expertos activos por token. El autor declara 18,4B de parámetros totales y unos 2,6B activos por token, aunque el recuento real de safetensors en el repositorio es de 6.094.975.289 parámetros, una discrepancia que conviene tener en cuenta.

Es relevante ahora porque ofrece un modelo capaz de razonar, llamar herramientas y generar código en un único archivo de 6,5 GB que cabe en una GPU de consumo alta o en un Mac de 16 GB de RAM unificada, con un servidor compatible con la API de OpenAI y soporte para vLLM mediante un fork específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (24 capas, las 12 centrales se ejecutan 3 veces por token) |
| Parametros totales | 18,4B declarados por el autor; 6.094.975.289 según safetensors del repo |
| Parametros activos | Aproximadamente 2,6B por token (8 expertos por token) |
| Longitud de contexto | Hasta 1M de tokens (según model card) |
| Tipos de cuantizacion | Pesos ya cuantizados: expertos en 3 o 2 bits, atención, tablas de tokens y codificador visual en 4 bits; tag 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere código de modelo propio (`lokal_n1`), no es un checkpoint de Transformers; incluye ruta MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini y mantiene su diseño de bucle: 24 capas en las que las 12 intermedias se aplican tres veces por token, con enrutamiento a 8 expertos por token. Incluye además un codificador visual (pipeline image-text-to-text) y tablas de tokens propias. El autor señala que los expertos, los anchos de bit y la disposición de archivos son propios, por lo que el modelo necesita su propio código de inferencia (`lokal_n1`) y no funciona con el código de Inkling 2.

El proceso de construcción tiene tres fases: poda de expertos (se conservan 2.105 de 3.072, algunos reentrenados), cuantización (expertos en 3 o 2 bits, resto en 4 bits) y destilación. Durante la destilación el modelo aprende en cada posición la distribución del siguiente token del modelo original, sobre datos públicos de tool-use, agentes y código (Rust, TypeScript, Python, HTML, CSS, JavaScript), transcripciones multiagente generadas por el modelo original y datos de trabajo web (apps React + TypeScript + Tailwind, HTML/CSS, componentes Tailwind y escenas Three.js). Además, se incorporan tres "habilidades" que el modelo original tenía en contexto: karpathy-guidelines, vibe-arch y el uso de Bun para TypeScript; los archivos están en `skills/` para agentes que cargan habilidades.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort` de 0 a 0,99, con presets `none`, `minimal`, `low`, `medium`, `high`, `max`).
- Tool calling / function calling con parser dedicado (`inkling`) en vLLM y soporte en el servidor de lokal.
- Flujos de agente y razonamiento multi-paso, con transcripciones multiagente en el entrenamiento.
- Generación de código en Rust, TypeScript, Python, HTML, CSS y JavaScript.
- Desarrollo web frontend: apps React + TypeScript + Tailwind, componentes Tailwind y escenas Three.js.
- Comprensión de imágenes (image-text-to-text) mediante codificador visual.
- Capacidades multilingües limitadas al inglés.
- Habilidades integradas para agentes: karpathy-guidelines, vibe-arch y uso de Bun.

## Casos de uso

- Agentes de coding en terminal: el modelo puede integrarse con una herramienta bash (la ruta MLX incluye `chat.py --bash`) para leer, editar y ejecutar comandos en un repositorio, con confirmación previa de cada comando.
- Generación de aplicaciones web frontend: a partir de requisitos en lenguaje natural puede producir apps React + TypeScript + Tailwind, al haber sido destilado sobre ese tipo de datos y con la habilidad vibe-arch integrada.
- Asistentes con tool calling en producción: el servidor de lokal expone una API compatible con OpenAI con soporte de tool calls, razonamiento, imágenes y streaming, lo que permite integrarlo en pipelines existentes.
- Automatización de tareas multi-paso: su entrenamiento con transcripciones multiagente y su modo de pensamiento ajustable lo hacen adecuado para orquestar cadenas de llamadas a herramientas con distinto nivel de razonamiento por petición.
- Despliegue en hardware de consumo: con 6,5 GB de archivo y unos 7 GB de memoria en GPU, puede ejecutarse en una única GPU NVIDIA o en un Mac de 16 GB, útil para prototipado local y entornos sin clúster.
- Procesamiento de documentación con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o maquetas junto con texto en tareas de soporte técnico o revisión de interfaz.
- Servicio de chat de alto rendimiento: con lokal o vLLM sobre RTX PRO 6000 Blackwell alcanza hasta 2.804 y 2.775 tokens/s agregados con 32 peticiones, adecuado para cargas concurrentes medias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de velocidad:

| Runtime | Hardware | 1 petición (tok/s) | 8 peticiones (tok/s) | 32 peticiones (tok/s) |
|---|---|---|---|---|
| lokal | RTX PRO 6000 Blackwell | 200 | 1.159 | 2.804 |
| vLLM (fork) | RTX PRO 6000 Blackwell | 179 | 999 | 2.775 |

Lectura de prompt con lokal: aproximadamente 4.400 tokens/s con un prompt de 1K tokens. Medido tras calentamiento, 256 tokens por petición, media de tres ejecuciones.

## Requisitos de hardware

- VRAM estimada: unos 7 GB en GPU más el espacio para el contexto; 7,1 GB en Mac con MLX.
- GPU recomendadas: NVIDIA con soporte CUDA (el autor mide sobre RTX PRO 6000 Blackwell); funciona en una única GPU NVIDIA.
- Cabe en GPU de consumo: sí, según el tamaño declarado; también en Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: lokal (binario con kernels CUDA propios y servidor compatible con OpenAI), vLLM mediante el fork `AssetsArt/vllm` (rama `lokal-n1`) y MLX en Mac.
- Latencia y throughput: 200 tok/s con una petición y 2.804 tok/s agregados con 32 peticiones en lokal sobre RTX PRO 6000 Blackwell; lectura de prompt a unos 4.400 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lokal-n1-18B-A3B | 18,4B totales / ~2,6B activos (declarado) | Hasta 1M | Apache 2.0 | Hugging Face, código lokal y fork de vLLM | Cuantizado a 2-4 bits, 6,5 GB, multimodal, solo inglés |
| Thinking Machines/Inkling-2-Mini | No disponible en la información proporcionada | Hasta 1M (heredado) | Apache 2.0 | Hugging Face | Modelo base; 19,5 GB según la model card de lokal-n1 |
| Otras alternativas de tamaño y tarea similares | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades en castellano ni en otros idiomas.
- Discrepancia entre los 18,4B declarados y los 6.094.975.289 parámetros reales en safetensors; conviene verificar el comportamiento antes de asumir el tamaño nominal.
- No es un checkpoint de Transformers: requiere el código `lokal_n1`, el fork de vLLM o la ruta MLX; no funciona con herramientas estándar sin adaptación.
- El autor advierte de que temperaturas muy bajas (cercanas a 0) pueden provocar bucles en respuestas largas; recomienda temperatura entre 0,6 y 1,0.
- Riesgo de alucinación inherente a los modelos destilados y cuantizados a 2-3 bits en los expertos; la poda de 967 expertos puede degradar capacidades no cubiertas por los datos de destilación.
- La destilación se centró en tool-use, agentes, código y web; el rendimiento en otras tareas (matemáticas avanzadas, conocimiento general, idiomas distintos del inglés) no está documentado.
- El proyecto no está afiliado ni respaldado por Thinking Machines Lab; el soporte y mantenimiento dependen de un desarrollador independiente.
- Licencia Apache 2.0, que permite uso comercial, pero debe revisarse `NOTICE` por las obligaciones de atribución respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assetsart/lokal-n1-18B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio lokal: https://github.com/AssetsArt/lokal
- Fork de vLLM: https://github.com/AssetsArt/vllm/tree/lokal-n1
- Habilidades karpathy-guidelines: https://github.com/multica-ai/andrej-karpathy-skills
- Habilidad vibe-arch: https://github.com/AssetsArt/vibe-arch
