# karwin7664/Qwen4-35B-A3B-FITQ2-4.5bpw

## Resumen

Qwen4-35B-A3B-FITQ2-4.5bpw es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario karwin7664. Se trata de una cuantización de tipo MoE (Mixture of Experts) con arquitectura trellis y formato FITQ 2.0, generada con la herramienta Morrowmake/fitq (v2.0.1) y orientada a la ejecución en GPUs con 24 GB de VRAM o más. El modelo está pensado para inferencia de imagen-texto a texto, con capacidades multimodales y de generación de texto.

El checkpoint mantiene los pesos del modelo base en un formato cuantizado de 4,50 bits por peso (bpw) con pesos GPU totales de 19,75 GiB (aproximadamente 21,21 GB), incluyendo 0,32 GiB para visión y 0,61 GiB para el borrador MTP. La tabla de búsqueda exacta (Engram) se almacena en RAM del host con 38,15 GiB (40,96 GB), lo que requiere al menos 48-64 GB de RAM del sistema. El tamaño total del repositorio es de 62,2 GB distribuidos en 37 archivos.

El modelo es relevante porque permite ejecutar un modelo MoE multimodal de Qwen4 con un presupuesto de VRAM reducido (24 GB), manteniendo una calidad casi idéntica al modelo BF16 original: la evaluación describe 0,02294 de KL media, 95,45% de acuerdo top-1 y 99,90% de acuerdo top-5 sobre 94.347 tokens puntuados, con un delta de perplejidad relativa de -0,003%. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Mezcla de Expertos), multimodal (image-text-to-text), con cuantización trellis FITQ 2.0 |
| Parametros totales | 26.754.813.320 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica "A3B", pero no se publica el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 con trellis de 15 codigos, 2-sided H_out trellis rounding, 4,50 bpw efectivos |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (19 shards) |
| Tamano total del repositorio | 62,2 GB (37 archivos) |
| Pesos GPU totales | 19,75 GiB (21,21 GB), incluye 0,32 GiB vision + 0,61 GiB MTP |
| Tabla host (Engram) | 38,15 GiB (40,96 GB), exacta, en RAM/almacenamiento |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Herramienta de cuantizacion | Morrowmake/fitq v2.0.1 |
| Motores de inferencia compatibles | CUDAXceed v1.1 y forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE (Mixture of Experts) multimodal con el que se genera salida de texto a partir de entradas de imagen y texto. El checkpoint FITQ2-4.5bpw no reentrena el modelo, sino que lo cuantiza mediante FITQ 2.0 (v2.0.1), una técnica de cuantización trellis que utiliza 15 códigos y redondeo trellis de dos caras (H_out). El formato resultante reduce los pesos a 4,50 bits por peso, con shards safetensors.

La cuantización separa los pesos GPU de la tabla de búsqueda exacta (Engram), que se mantiene en host con 38,15 GiB. El checkpoint incluye además un componente de visión (0,32 GiB, fq6) y un borrador MTP (0,61 GiB, fq6). La evaluación frente al modelo BF16 original informa de una pérdida ínfima: KL media de 0,02294, KL macro por dominio de 0,02218, 95,45% de coincidencia top-1 y 99,90% de coincidencia top-5, con una variación de perplejidad relativa de -0,003% (2,3911 a 2,3910). No se especifican datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en tareas generales, con razonamiento y matemáticas como capacidades esperadas por la familia Qwen4 (no detalladas en la model card).
- Procesamiento de imagen y texto a texto (pipeline image-text-to-text), con componente de visión incluido.
- Decodificación especulativa mediante el borrador MTP incluido en el checkpoint.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilíngües: no disponibles (no se enumeran idiomas).
- Modo de pensamiento (thinking mode): no disponible en la model card.
- Ejecución compatible con CUDAXceed v1.1 y sus forks por arquitectura para MoE y Dense.

## Casos de uso

- Despliegue de un MoE multimodal en una GPU de 24 GB: utilizar el checkpoint en una RTX 4090 o GPU de 24 GB con 48-64 GB de RAM del host para ejecutar Qwen4-35B-A3B sin necesidad de un acelerador de gama alta, manteniendo casi el mismo rendimiento que el BF16.
- Atención al cliente multimodal con imágenes: el modelo acepta imagen y texto, por lo que puede gestionar consultas que incluyan capturas, productos o documentos, respondiendo con texto; la ventana de contexto no está publicada, así que habría que validarla antes de producción.
- Automatización de tareas de visión y texto en lotes: procesar imágenes con preguntas asociadas (extracción de datos, descripción, clasificación) en pipelines con CUDAXceed, aprovechando el bajo consumo de VRAM del formato cuantizado.
- Evaluación e investigación de cuantizaciones trellis: el checkpoint sirve como referencia reproducible de FITQ 2.0 con datos de KL y coincidencia frente al BF16 para estudios de cuantización.
- Prototipado en estaciones de trabajo con GPU de arquitecturas variadas: al estar soportado por CUDAXceed y forks para Volta (V100), Turing (T4/2080 Ti), Ampere (A100/RTX 30), Ada (RTX 40/L40S), Hopper (H100/H200) y Blackwell (B200/RTX 50), se puede ejecutar en hardware existente sin migrar de plataforma.
- Generación y revisión de código con contexto multimodal: usar entradas de captura de pantalla o diagramas junto con texto para asistencia de programación, siempre que se valide la calidad de cuantización en las tareas específicas.
- Investigación de decodificación especulativa: aprovechar el borrador MTP incluido (0,61 GiB) para medir ganancias de latencia en entornos controlados.
- Despliegue de bajo presupuesto de VRAM en servidores: reservar 24 GB de VRAM para los pesos GPU y cargar la tabla Engram en RAM del host, reduciendo el coste frente a instancias con GPU de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo consta la evaluación de calidad de cuantización frente al BF16:

| Metrica | Valor |
|---|---|
| Tokens evaluados (held-out) | 94.347 |
| KL media | 0,02294 |
| KL macro por dominio | 0,02218 |
| Coincidencia top-1 | 95,45% |
| Coincidencia top-5 | 99,90% |
| Delta de perplejidad relativa | -0,003% (2,3911 → 2,3910) |

## Requisitos de hardware

- VRAM estimada: 19,75 GiB (21,21 GB) de pesos GPU en el formato de 4,50 bpw, más activaciones y KV cache según la longitud de contexto (no publicada).
- RAM del host: al menos 38,15 GiB (40,96 GB) para la tabla Engram exacta; la model card recomienda 48-64 GB o más.
- Almacenamiento: 62,2 GB (37 archivos, 19 shards safetensors).
- GPUs recomendadas: cualquier GPU con 24 GB o más de VRAM compatible con CUDAXceed (RTX 4090, L40S, RTX 6000 Ada, A100, H100, H200, B200, RTX 50, entre otras según la tabla de forks).
- Cabe en GPU de consumo: sí, en modelos de 24 GB como la RTX 4090, siempre que la RAM del host sea suficiente para la tabla Engram.
- Opciones de despliegue: CUDAXceed v1.1 (hub unificado) y forks nativos por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-4.5bpw | 26,75 mil millones (metadatos Hub) | no disponible | FITQ 2.0, 4,50 bpw | Apache-2.0 | Pesos GPU 19,75 GiB + tabla Engram 38,15 GiB en host |
| Qwen/Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B | no disponible | BF16 | Apache-2.0 | Modelo base sin cuantizar; referencia de calidad |
| Otras cuantizaciones de Qwen4-35B-A3B (GGUF, AWQ, etc.) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de calidad solo cubre 94.347 tokens de held-out; no hay benchmarks de razonamiento, código o matemáticas que confirmen el comportamiento en esas tareas.
- La longitud de contexto no está publicada, lo que impide estimar requisitos de KV cache y latencia con contextos largos.
- La model card no enumera idiomas soportados; no se puede asumir cobertura multilingüe sin validación.
- El checkpoint depende de la tabla Engram en RAM del host (38,15 GiB); si no se carga con la opción --table exact, el comportamiento puede degradarse.
- La cuantización de 4,50 bpw introduce pérdida frente al BF16 (KL media 0,02294); en tareas sensibles conviene validar con una muestra representativa.
- No se documenta soporte explícito de tool calling, agentes o thinking mode; su disponibilidad debe verificarse.
- Riesgo de alucinación propio de los modelos de lenguaje generativos; no hay datos específicos del checkpoint.
- El formato FITQ 2.0 y la ejecución nativa requieren CUDAXceed v1.1 o un fork compatible; no se garantiza el uso con motores estándar como vLLM o llama.cpp.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el archivo LICENSE y las atribuciones del modelo base.
- El repositorio es de un autor tercero (karwin7664), no del equipo de Qwen; conviene auditar la integridad de los shards antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Configurador interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq: https://github.com/Morrowmake/fitq
