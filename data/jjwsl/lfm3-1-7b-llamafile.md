# jjwsl/lfm3-1.7b-llamafile

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Liquid AI, disenado para tareas de texto como seguimiento de instrucciones, resolución de problemas matemáticos y llamada a herramientas. Este repositorio concreto, `jjwsl/lfm3-1.7b-llamafile`, es una compilación no oficial de un solo archivo que empaqueta el modelo en cuantización Q8_0 (GGUF) junto con el runtime llamafile 0.10.7 de Mozilla, permitiendo su ejecución local sin instalación de dependencias adicionales.

El paquete es relevante porque combina modelo y motor de inferencia en un único ejecutable multiplataforma (Windows y Linux x86-64) con soporte para GPU NVIDIA (CUDA) y Vulkan, lo que simplifica el despliegue en entornos de escritorio. El modelo base declara una ventana de contexto de 256K tokens (entrada más salida), aunque el bundle usa por defecto 8.192 tokens. La licencia es la LFM Open License 1.0, que no es una licencia open source estándar y debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; no se detalla en la información proporcionada) |
| Parametros totales | 1.7B |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (entrada + salida); valor por defecto del bundle: 8.192 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF empaquetado en llamafile (ejecutable único) |
| Tamano del repo | 2.4 GB |
| Tamano del bundle | 2.213.698.773 bytes (~2,06 GiB) |
| Runtime incluido | llamafile 0.10.7 (Mozilla) |
| Backends GPU | CUDA (NVIDIA), Vulkan (AMD/Intel), CPU |
| Plataformas | Windows (DLLs embebidas), Linux x86-64, WSL Ubuntu |
| Temperatura recomendada | 0.1 |
| Top-k recomendado | 50 |
| Repetition penalty recomendado | 1.1 |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base LFM3-1.7B (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens vistos, uso de RLHF o DPO). Lo que sí se indica es que Liquid AI publica un informe técnico (LFM3 Technical Report, arXiv 2612.00514v1) del que proceden las puntuaciones de benchmarks citadas en la model card.

El elemento técnico destacable de este repositorio no es el modelo en sí, sino el empaquetado: un único archivo llamafile que contiene pesos Q8_0, runtime y bibliotecas GPU para Windows y Linux x86-64. El runtime permite descarga completa de capas a GPU con `-ngl 999`, selección automática de backend (`--gpu auto`) con fallback a CPU, y modo servidor local con API compatible con OpenAI (`/v1/chat/completions`). La model card advierte de que el CLI puede imprimir un bloque de razonamiento (etiquetas think) antes de la respuesta final, por lo que conviene reservar suficientes tokens de salida para ambos.

## Capacidades

- Generación de texto en inglés (idiomas adicionales no confirmados).
- Seguimiento de instrucciones detalladas (IFEval 96.7 según el informe técnico de Liquid AI).
- Resolución de problemas matemáticos verbales (GSM8K 93.9).
- Conocimiento y razonamiento general (MMLU-Pro 67.3).
- Llamada a funciones / tool calling (BFCL v4 71.4).
- Tareas de contexto largo (RULER 65.6 a 128K).
- Modo de razonamiento con etiquetas think antes de la respuesta final.
- Servidor local con API estilo OpenAI para integración programática.
- Ejecución en CPU, GPU NVIDIA (CUDA) y GPU Vulkan (AMD/Intel).
- No incluye capacidades de visión ni audio (el paquete es solo texto; para multimodalidad la model card remite a LFM3-Omni-2B).

## Casos de uso

- Asistente local de escritorio sin conexión: el bundle llamafile se ejecuta como un único ejecutable en Windows o Linux, sin instalar Python ni dependencias, adecuado para entornos con requisitos de privacidad o sin acceso a internet.
- Automatización de tareas matemáticas y de cálculo: con GSM8K 93.9 y temperatura recomendada de 0.1, el modelo es adecuado para resolver problemas verbales y cálculos encadenados en flujos internos.
- Integración en pipelines con tool calling: BFCL v4 de 71.4 permite usar el modelo como planificador que invoca funciones externas mediante la API local `/v1/chat/completions`.
- Prototipado rápido de aplicaciones de chat: el modo `--server` expone una API compatible con OpenAI en loopback, lo que permite sustituir un endpoint remoto por uno local durante el desarrollo.
- Procesamiento de documentos largos: la ventana de 256K tokens (si se configura por encima del valor por defecto de 8.192) permite resumir o consultar documentos extensos, aunque el rendimiento a 128K en RULER es de 65.6.
- Despliegue en equipos con GPU AMD o Intel: el backend Vulkan permite acelerar la inferencia en hardware sin CUDA; la model card reporta una verificación en Windows 11 con AMD Radeon 8060S descargando 25/25 capas.
- Entornos educativos y de investigación: la distribución en un solo archivo facilita reproducir experimentos y comparar resultados en máquinas heterogéneas.

## Benchmarks y rendimiento

Los datos proceden de la Tabla 50 del LFM3 Technical Report citada en la model card. Corresponden a los modelos de referencia de Liquid AI, no a los bundles Q8_0, que no fueron re-evaluados por el autor del repositorio.

| Benchmark | Que mide | LFM3-1.7B | LFM3-Omni-2B |
|---|---|---:|---:|
| IFEval | Seguimiento de instrucciones | 96.7 | 82.1 |
| GSM8K | Problemas matemáticos verbales | 93.9 | 78.5 |
| MMLU-Pro | Conocimiento y razonamiento | 67.3 | 41.9 |
| BFCL v4 | Llamada a funciones | 71.4 | 40.2 |
| RULER | Tareas de contexto largo | 65.6 a 128K | 75.1 a 32K |

Advertencia de la propia model card: las ejecuciones de RULER usaron longitudes de contexto distintas (128K frente a 32K), por lo que no permiten establecer qué modelo rinde mejor a igual longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle Q8_0 ocupa unos 2,06 GiB en disco; con descarga completa de capas (`-ngl 999`) se requiere VRAM suficiente para pesos más caché KV. La model card no da cifras exactas de VRAM; indica reducir `-ngl` o el tamaño de contexto si la memoria es limitada.
- GPU recomendadas: no se especifican modelos concretos. Se soportan GPU NVIDIA vía CUDA y GPU AMD/Intel vía Vulkan.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (1.7B en Q8_0); la model card reporta una prueba con AMD Radeon 8060S (GPU integrada) descargando 25/25 capas por Vulkan.
- Opciones de despliegue: llamafile (CLI y servidor local con API estilo OpenAI), con backends CUDA, Vulkan o CPU. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que el servidor local pasó seis comprobaciones HTTP cortas con un slot y contexto de 8.192 tokens.
- Modo CPU: disponible con `--gpu disable`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B (este bundle) | 1.7B | 256K (8.192 por defecto en el bundle) | IFEval 96.7, GSM8K 93.9, MMLU-Pro 67.3, BFCL v4 71.4 | lfm-open-license-1.0 | Llamafile Q8_0 (ejecutable único) |
| LFM3-Omni-2B | 2B | no disponible (RULER evaluado a 32K) | IFEval 82.1, GSM8K 78.5, MMLU-Pro 41.9, BFCL v4 40.2 | no disponible | no disponible (modelo multimodal de Liquid AI) |

La model card solo compara con LFM3-Omni-2B, que es la alternativa multimodal de la misma familia. No se proporcionan datos de otros modelos comparables de 1-2B parámetros, por lo que no se incluyen.

## Limitaciones y advertencias

- Licencia: LFM Open License 1.0, etiquetada como "other". No es una licencia open source estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- Paquete no oficial: el repositorio es una compilación independiente de Liquid AI y Mozilla; no está respaldado por los autores del modelo ni del runtime.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de 1.7B, conviene validar salidas en tareas críticas.
- Contexto: aunque el modelo base declara 256K, el bundle usa 8.192 tokens por defecto; RULER a 128K es 65.6, inferior a otros benchmarks del mismo modelo.
- Idiomas: no se especifican; la model card y los ejemplos están en inglés.
- Modo de razonamiento: el CLI puede emitir un bloque con etiquetas think antes de la respuesta; hay que reservar tokens de salida suficientes para ambos.
- Seguridad del servidor local: la model card advierte de que el comando de servidor no establece API key y que el runtime informa de sandboxing desactivado en modo GPU; debe mantenerse en loopback.
- Verificación de integridad: se recomienda comprobar el hash SHA-256 del bundle antes de ejecutarlo (el valor está en la model card).
- Rendimiento en Q8_0: los benchmarks citados corresponden a los modelos de referencia, no al bundle cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjwsl/lfm3-1.7b-llamafile
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF oficial de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Licencia LFM Open License 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/blob/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LICENSE
- LFM3 Technical Report: https://arxiv.org/html/2612.00514v1
- Release de llamafile 0.10.7: https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Binarios de llamafile 0.10.7 en Hugging Face: https://huggingface.co/mozilla-ai/llamafile_0.10/tree/63665790973b3c12a799a450b1b9570be72f1eba
