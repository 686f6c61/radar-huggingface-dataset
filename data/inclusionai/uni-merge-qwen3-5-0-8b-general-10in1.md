# inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1 es un checkpoint multimodal (image-text-to-text) de 0,8 B de parámetros publicado por inclusionAI (equipo vinculado a Ant Group) el 24 de diciembre de 2026. No es un modelo entrenado desde cero, sino el resultado de fusionar 10 especialistas abiertos bajo licencia Apache-2.0 (5 LLM y 5 MLLM) derivados todos de Qwen/Qwen3.5-0.8B mediante la técnica CalibFlow (configuración λ_gen = 1.0, IRLS con tangente hiperbólica suavizada en dos pasadas). El resultado es un único checkpoint de 1,75 GB en bfloat16, sin reentrenamiento y sin sobrecoste de inferencia en producción.

El objetivo del modelo es resolver un problema concreto de los modelos pequeños: el Base Qwen3.5-0.8B rinde muy mal en tareas generales (GSM8K 0,0, MMLU 3,86, GPQA-Diamond 0,0) y además no cierra las etiquetas think en los benchmarks de razonamiento. La fusión incorpora capacidades de razonamiento, matemáticas, código, herramienta, OCR, grounding de GUI y razonamiento espacial en un mismo modelo de menos de 1 GB, pensado para despliegue en edge.

Es relevante ahora por dos motivos: demuestra que la fusión de modelos (sin datos de entrenamiento propios) puede recuperar decenas de puntos frente al Base en un modelo de 0,8 B, y distribuye pesos en BF16, GGUF (Q8_0 y Q4_K_M) con imatrix y mmproj-F16.gguf, lo que permite ejecutarlo en ordenadores personales con llama.cpp, Ollama o LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-0.8B; fusionado mediante CalibFlow |
| Parámetros totales | 0,8 B (etiqueta del modelo; cifra no verificada en el repo) |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (hay benchmarks con protocolo de 16 K en 16K Thinking) |
| Tipos de cuantización | BF16 (checkpoint raíz); GGUF Q8_0, GGUF Q4_K_M (con imatrix) y mmproj-F16.gguf |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, una arquitectura transformer multimodal con codificador de visión y proyector. Sobre esa base se han fusionado 10 especialistas Apache-2.0, cinco de texto y cinco multimodales:

- LLM: occ-ai/Qwen3.5-0.8B-Unloop (instrucciones y razonamiento), apodex/Apodex-1.0-0.8B-SFT (agentes y SFT general), qvac/BotPsy-0.8B (herramientas e instrucciones), rahul7star/Qwen3.5-0.8B-Coder-Calude-Full (código y QA general) y rilixai/Qwen3.5-0.8B-Beaker-math-all-fixes (matemáticas y razonamiento).
- MLLM: qvac/VisionPsy2-850M (visión general y OCR), Hcompany/Holo-3.1-0.8B (grounding de GUI y espacial), ATH-MaaS/OvisOCR3 (OCR), internlm/Sage-Decision-1.5-0.8B (decisiones) y OmniJev/OneJev1.6-0.8B.

El método es CalibFlow: una fusión de pesos con calibración de segundo orden (IRLS con función tangente hiperbólica suavizada en dos pasadas) y parámetro λ_gen = 1.0. No hay datos nuevos de entrenamiento, ni RLHF ni DPO posteriores; el conocimiento proviene íntegramente de los especialistas. La consecuencia técnica más visible es que la fusión restaura el cierre de las etiquetas think: según la model card, el Base deja de cerrar esas etiquetas en benchmarks de razonamiento y, tras fusionar, el cierre llega al 89,2 % en GSM8K.

## Capacidades

- Generación de texto, razonamiento multi-paso y cadena de pensamiento (protocolo thinking con etiquetas think).
- Razonamiento matemático y resolución de problemas (expectativas moderadas en un modelo de 0,8 B).
- Programación y QA técnica (el especialista coder ha sido valorado en HumanEval+).
- Comprensión de imagen y texto (image-text-to-text) con pipeline de visión.
- OCR sobre documentos y capturas.
- Grounding de GUI y razonamiento espacial (referenciado en ScreenSpot-Pro y ZoomBench).
- Uso de herramientas e instrucciones (el especialista BotPsy cubre tool use e IFEval).
- Capacidades multilingües centradas en inglés y chino.
- Soporte de imatrix en GGUF para cuantización con calibración de activaciones.

## Casos de uso

- OCR y extracción de datos de documentos: el modelo acepta imagen y texto, y la fusión incorpora especialistas dedicados a OCR (OvisOCR3, VisionPsy2). Se puede usar como extractor de campos en facturas, formularios o tickets.
- Automatización de interfaces gráficas (GUI agents): con la capacidad de grounding heredada de Holo-3.1 puede localizar botones y campos dentro de una captura; el modelo es candidato para agentes ligeros que ejecutan pasos concretos sobre escritorio o móvil.
- Asistente local en dispositivos edge: pesa 1,75 GB en BF16 y cabe fácilmente en una GPU integrada o en backlog de CPU con GGUF Q4_K_M, lo que permite ejecutar un VLM conversacional offline sin dependencias de API.
- Procesamiento masivo de imágenes con baja latencia: al ser un modelo de 0,8 B con contexto multimodal, permite clasificar, describir y filtrar capturas en pipelines por lotes donde un VLM de 7-9 B no es viable por coste o por memoria.
- Pruebas de razonamiento y matemáticas como base de prototipos: con GSM8K 46,10 y MATH-500 12,00 es un punto de partida útil para problemas escolares simples; no es indicado para matemáticas avanzadas.
- Prototipado de tool calling e instrucciones en local: el especialista BotPsy añade comportamiento de instrucciones y uso de herramientas, por lo que se puede experimentar con function calling en un modelo pequeño antes de pasar a una versión mayor.
- Aprendizaje y demostraciones de fusión de modelos: la propia librería Uni-merge y la receta CalibFlow se publican bajo Apache-2.0, así que este checkpoint sirve como caso reproducible para investigar fusión de especialistas en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3.5-0.8B) | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 72,27 | +28,84 |
| MMBench-EN | 62,70 | 81,50 | +18,80 |
| MMMU | 22,33 | 38,67 | +16,34 |
| C-Eval | 42,35 | 50,74 | +8,39 |
| BBH | 31,26 | 38,96 | +7,70 |
| Common-8 Improved Avg (5 benchmarks) | 40,41 | 56,43 | +16,01 |
| GSM8K | 0,00 | 46,10 | +46,10 |
| MMLU | 3,86 | 37,47 | +33,61 |
| Jev-Decisions | 35,00 | 60,00 | +25,00 |
| HR-Bench-4K | 60,88 | 64,50 | +3,62 |
| vstar | 70,68 | 72,25 | +1,57 |
| ZoomBench | 39,10 | 40,52 | +1,42 |
| GPQA-Diamond | 0,00 | 20,20 | +20,20 |
| MATH-500 | 0,00 | 12,00 | +12,00 |
| LiveCodeBench | 0,00 | 1,14 | +1,14 |
| Specialist Improved Avg (9 benchmarks) | 23,28 | 39,35 | +16,07 |

Nota: bajo el protocolo unificado de thinking usado por los modelos de 2 B, 4 B y 9 B de la misma familia, el Base de 0,8 B no cierra las etiquetas think en benchmarks de razonamiento. Tras fusionar, el cierre llega al 89,2 % en GSM8K. La model card no desglosa todos los resultados por benchmark en el extracto disponible.

## Requisitos de hardware

- VRAM aproximada: 1,75 GB en BF16; alrededor de 0,9-1,0 GB con GGUF Q8_0; en torno a 0,5-0,7 GB con Q4_K_M (incluyendo el proyector multimodal mmproj-F16.gguf, que añade unos cientos de MB).
- GPU recomendadas: RTX 4090, A100 o H100 para cargas de proceso, y cualquier GPU con más de 2 GB de VRAM para inferencia en BF16.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060, RTX 4070 y similares; también en equipos con iGPU moderna o incluso en Raspberry Pi 5 (por ejemplo, con llama.cpp y cuantización Q4_K_M).
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (a través de GGUF Q8_0/Q4_K_M), además de vLLM en su versión BF16 si el soporte de Qwen3.5 está disponible.
- Latencia y throughput: no se han publicado mediciones oficiales; el tamaño reducido hace esperable una inferencia en tens de milisegundos por token en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMBench-EN | MMMU | ARC-C | GSM8K | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8 B | no disponible | 81,50 | 38,67 | 72,27 | 46,10 | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (Base) | 0,8 B | no disponible | 62,70 | 22,33 | 43,43 | 0,00 | Apache-2.0 (según repo base) |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2 B | no disponible | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0,8 B | no disponible | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

La comparativa se limita a los miembros de la misma familia Uni-Merge y al Base de Qwen3.5-0.8B, porque los datos de modelos comparables de terceros no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo es de 0,8 B: su techo en razonamiento (GPQA-Diamond 20,20, MATH-500 12,00, LiveCodeBench 1,14) es muy bajo incluso tras la fusión; no es adecuado para tareas que requieran razonamiento complejo ni matemáticas avanzadas.
- Riesgo elevado de alucinación inherente a un modelo pequeño con conocimiento limitado; la fusión no aporta nueva información.
- La longitud de contexto no está especificada en la información proporcionada; los benchmarks con "16K" sugieren que se ha probado ese contexto, pero no hay confirmación oficial.
- Idiomas: la cobertura declarada es inglés, chino y multilingüe; el rendimiento en castellano no está cuantificado en la model card.
- La fusión puede introducir degradaciones débiles en materias concretas aunque los promedios suban (compensaciones entre especialistas); conviene validar el caso de uso antes de producción.
- El cierre de etiquetas think llega al 89,2 % en GSM8K, lo que implica que aún hay un 10,8 % de respuestas que no cierran correctamente el bloque de razonamiento.
- Licencia Apache-2.0 en el modelo y en todos los especialistas, por lo que el uso comercial está permitido con atribución; no obstante, conviene revisar las condiciones de cada repositorio base por si hubiera añadidos.
- Al ser una fusión de pesos sin reentrenamiento, la calidad depende de la alineación previa de cada especialista; su comportamiento en entradas fuera de dominio no está documentado.

## Enlaces

- Modelo: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Carpeta GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio de código: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
