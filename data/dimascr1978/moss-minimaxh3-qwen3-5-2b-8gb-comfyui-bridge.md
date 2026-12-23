# dimascr1978/MOSS-MiniMaxH3-Qwen3.5-2B-8GB-ComfyUI-Bridge

## Resumen

MOSS-MiniMaxH3-Qwen3.5-2B-8GB-ComfyUI-Bridge es un paquete de integración para ComfyUI publicado por el usuario dimascr1978 (bajo la marca NodeNinoLabs) que permite reutilizar un único text encoder de 2,12 GB (`Qwen3.5-2B-Uncensored-MOSS-TE-int-quality.safetensors`) para alimentar dos pipelines generativos distintos: MOSS-Image (generación de imágenes) y MiniMax-H3 / Eros-Max Turbo (generación de vídeo con audio sincronizado). El objetivo declarado es reducir el consumo de VRAM hasta hacer viable la inferencia en GPUs consumer de 8 GB (RTX 3060, 4060, 5050, 5060), frente a los 7,5–18 GB que ocupan los text encoders de 9B y 32B habituales en estos flujos.

El repositorio no contiene un modelo entrenado desde cero, sino un puente de pesos y loaders nativos de ComfyUI: un backbone `comfy-kitchen INT8 ConvRot-256` y un puente B2 de tipo `8-Tap (16384 → 4096) 4×SwiGLU` que proyecta las representaciones del encoder Qwen3.5-2B hacia los espacios latentes que esperan los modelos de imagen y vídeo. Incluye workflows de un clic y nodos personalizados para ComfyUI.

El proyecto es relevante porque demuestra una estrategia de compartición de text encoder entre dos modalidades (imagen y vídeo+audio) en hardware muy limitado, con métricas publicadas por el autor (~17,6 s por imagen 896×608 en 8 pasos y ~46 % de pico de VRAM en vídeo 480×704). Su adopción real es muy baja (0 descargas, 0 likes en el momento de la consulta) y la documentación técnica disponible es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente/proyección sobre text encoder Qwen3.5-2B; backbone `comfy-kitchen INT8 ConvRot-256` y puente B2 `8-Tap (16384 → 4096) 4×SwiGLU` |
| Parametros totales | No disponible (el text encoder base es Qwen3.5-2B; el repo ocupa 2,3 GB) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (backbone `comfy-kitchen INT8 ConvRot-256`); pesos del text encoder en safetensors "int-quality" |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`Qwen3.5-2B-Uncensored-MOSS-TE-int-quality.safetensors`, 2,12 GB) + workflows JSON y nodos ComfyUI en ZIP |

## Arquitectura y entrenamiento

El componente principal es un text encoder derivado de Qwen3.5-2B en su variante "Uncensored" (según la model card, basado en `HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive`), cuantizado a INT8 y con un tamaño de 2,12 GB (2,16 GB cargados en memoria, o 0 MB de VRAM si se descarga a CPU). Sobre él se aplica un puente B2 de tipo `8-Tap (16384 → 4096) 4×SwiGLU` que proyecta las representaciones del encoder hacia los espacios que consumen MOSS-Image y MiniMax-H3. El backbone se describe como `comfy-kitchen INT8 ConvRot-256`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco hay detalles sobre la metodología de cuantización más allá de la referencia a INT8 y al sufijo "int-quality" del archivo de pesos. La model card atribuye la cuantización y los pesos del puente B2 a NekoPatsu, la arquitectura de proyección MiniMax-H3 (`ComfyUI-Qwen3.5-H3`) a Alissonerdx, y los loaders nativos y workflows de 8 GB a NodeNinoLabs.

## Capacidades

- Generación de imágenes mediante MOSS-Image, con un text encoder compartido de 2,12 GB.
- Generación de vídeo con audio sincronizado mediante MiniMax-H3 / Eros-Max Turbo (workflow `10Eros_Max_8stepTurbo_v1.0_ref2va_w3_Micro`).
- Codificación de texto (text encoder) para prompts de imagen y vídeo, con soporte de proyección y LoRA opcional (`Apply Qwen3.5-H3 Projection & LoRA`).
- Ejecución en GPUs de 8 GB de VRAM con descarga del encoder a CPU (`device = cpu`).
- Compatibilidad con `--lowvram` de ComfyUI.
- Workflows de un clic en formato JSON arrastrables al lienzo de ComfyUI.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de imágenes en equipos con GPU de 8 GB: usar el workflow de MOSS-Image con el encoder en CPU permite generar imágenes 896×608 en 8 pasos en torno a 17,6 s sin thrashing de RAM/VRAM, según las cifras del autor en una RTX 5050.
- Generación de vídeo corto con audio sincronizado en hardware consumer: el workflow de MiniMax-H3 mantiene un pico de ~46 % de VRAM en una GPU de 8 GB a resoluciones 480×704 o 832×480 con 8 pasos, lo que hace viable la creación de clips en estaciones de trabajo modestas.
- Prototipado de pipelines multimodales en ComfyUI: al compartir un único text encoder entre imagen y vídeo, se evita cargar dos encoders de 9B/32B (7,5–18 GB) y se simplifica la gestión de memoria en flujos que alternan ambas modalidades.
- Integración en nodos personalizados de ComfyUI: los loaders nativos y el nodo `Apply Qwen3.5-H3 Projection & LoRA` permiten a desarrolladores de extensiones conectar el encoder a grafos propios sin reescribir la carga de pesos.
- Evaluación de cuantización INT8 en encoders de texto para difusión: el paquete sirve como banco de pruebas para medir el impacto de un encoder de 2,12 GB frente a alternativas de mayor tamaño en calidad y velocidad.
- Despliegue en entornos con VRAM muy restringida mediante `--lowvram` y descarga a CPU: útil en servidores compartidos o portátiles con GPUs de gama media donde no caben encoders de 9B o 32B.
- Reproducción de benchmarks de terceros: los workflows y las cifras publicadas (17,6 s por imagen, ~46 % de VRAM en vídeo) permiten replicar las mediciones en RTX 3060, 4060, 5050 o 5060.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son mediciones del autor en una RTX 5050 de 8 GB con 32 GB de RAM:

| Metrica | Valor |
|---|---|
| Tamano del text encoder compartido | 2,12 GB (2,16 GB cargado; 0 MB VRAM con descarga a CPU) |
| Comparativa con encoders 9B/32B | 7,5–18 GB |
| MOSS-Image v1.0 (896×608, 8 pasos) | ~17,6 s, sin thrashing de RAM/VRAM |
| MiniMax-H3 v2.0 (480×704 / 832×480, 8 pasos) | ~46 % de pico de VRAM en RTX 5050 8 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB es el objetivo declarado; el encoder puede descargarse a CPU (0 MB de VRAM) con `device = cpu`.
- GPUs recomendadas por el autor: RTX 3060, RTX 4060, RTX 5050 y RTX 5060 (todas de 8 GB).
- Cabe en GPU consumer: sí, en las tarjetas de 8 GB citadas; el pico medido en vídeo es de ~46 % de VRAM.
- RAM del sistema: 32 GB en el entorno de pruebas del autor.
- Opciones de despliegue: ComfyUI con loaders nativos, nodo `ComfyUI-Qwen3.5-H3` y flag `--lowvram`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~17,6 s por imagen 896×608 en 8 pasos (MOSS-Image) y generación de vídeo a 8 pasos en MiniMax-H3; no se especifica el tiempo total de vídeo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del encoder | VRAM objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-MiniMaxH3-Qwen3.5-2B-8GB-ComfyUI-Bridge | Puente ComfyUI (imagen + vídeo/audio) | 2,12 GB (Qwen3.5-2B INT8) | 8 GB | Apache 2.0 | Hugging Face (0 descargas) |
| Flujos ComfyUI con encoder 9B | Pipeline de difusión | 7,5–18 GB | >8 GB típicamente | Variable | Amplia |
| Flujos ComfyUI con encoder 32B | Pipeline de difusión | 7,5–18 GB | >8 GB típicamente | Variable | Amplia |

La comparativa se limita a las cifras de tamaño de encoder que cita el propio autor; no hay datos públicos de calidad, benchmarks ni adopción para establecer una comparación rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Proyecto con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni soporte.
- La model card no documenta el dataset de entrenamiento, el número de tokens ni el proceso de ajuste; la reproducibilidad es limitada.
- El encoder se etiqueta como "Uncensored": puede producir contenido sin los filtros habituales, con los riesgos legales y de seguridad que ello implica en producción.
- No se especifican idiomas soportados; el comportamiento multilingüe es desconocido.
- No hay benchmarks estandar publicados; las cifras de rendimiento son mediciones del autor en una única configuración (RTX 5050, 32 GB RAM).
- El paquete depende de nodos externos (`ComfyUI-Qwen3.5-H3`) y de pesos alojados en Civitai, no en el propio repositorio de Hugging Face; la disponibilidad de esos enlaces puede cambiar.
- Los pesos del text encoder no están incluidos en el repo de Hugging Face (2,3 GB de repo frente a 2,12 GB de encoder descargable aparte); hay que obtenerlos por separado.
- Licencia Apache 2.0 declarada, pero los componentes de terceros (encoder base, puente B2, nodos) pueden tener condiciones propias no detalladas.
- No se documenta soporte para tool calling, agentes ni otras capacidades de texto más allá de la codificación de prompts.

## Enlaces

- Hugging Face: https://huggingface.co/dimascr1978/MOSS-MiniMaxH3-Qwen3.5-2B-8GB-ComfyUI-Bridge
- Civitai (release con vídeos e imágenes de demo, según la model card): https://civitai.com
- Modelo base del encoder citado: HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (referencia en la model card, sin URL directa proporcionada)
- Nodo de proyección citado: ComfyUI-Qwen3.5-H3 (referencia en la model card, sin URL directa proporcionada)
