# intel-ai/Hy4-MXFP8-AutoRound

## Resumen

Hy4 es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Tencent Hy, disenado para comprension conjunta de texto e imagen. El backbone de lenguaje cuenta con 770B parametros totales, de los cuales se activan 49B por token (mas 1,23B del codificador visual), distribuidos en 78 capas: una capa densa y 77 capas MoE con 256 expertos enrutados y 1 compartido por capa, activando los top-8 expertos por token. La variante aqui descrita, Hy4-MXFP8-AutoRound, es una cuantizacion en FP8 (formato MXFP8) publicada por intel-ai, lo que reduce el peso del repositorio a 810 GB frente a los pesos en precision original.

El modelo incorpora innovaciones arquitectonicas relevantes: atencion Gated DeepSeek Sparse Attention (Gated DSA) con IndexCache para reutilizacion de indices dispersos entre capas, conexiones residuales iHC (identity Hyper-Connections) con 4 flujos, y un borrador (drafter) DFly2 de 5 capas y 3,3B parametros integrado para decodificacion especulativa que reutiliza la cache KV y los indices dispersos del modelo principal. La longitud de contexto alcanza 1.048.576 tokens (1M).

Su relevancia actual radica en combinar contexto extremadamente largo, capacidades multimodales y un esquema MoE eficiente en computo por token, empaquetado en FP8 para facilitar el despliegue en infraestructura de inferencia. La licencia es la Tencent Hy License, de tipo "other", lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal con Gated DeepSeek Sparse Attention (MLA) e iHC |
| Parametros totales | 770B en el backbone de lenguaje (774.434.002.142 segun safetensors, incluyendo ViT y DFly2) |
| Parametros activos | 49B texto + 1,23B vision por token (top-8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP8 (FP8, AutoRound); existen pesos GGUF publicados por terceros (AngelSlim/Hy4-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (license: other) |
| Formato de pesos | safetensors (compressed-tensors), transformers |

## Arquitectura y entrenamiento

El backbone de lenguaje consta de 78 capas con tamano oculto 6.144 y vocabulario de 120.832 tokens. La primera capa usa una FFN densa (intermedio 18.432) y las 77 restantes son MoE con 256 expertos enrutados (intermedio 2.048) y un experto compartido, activando los top-8 por token. La atencion emplea Multi-head Latent Attention (MLA) con 64 cabezas, q_lora_rank 2.048 y kv_lora_rank 512, sobre la que se aplica Gated DeepSeek Sparse Attention: un indexador de 32 cabezas y dimension 128 selecciona los top-2.048 tokens de contexto, y IndexCache reutiliza esos indices dispersos entre capas para reducir coste. Las conexiones residuales usan iHC con 4 flujos residuales.

El codificador visual tiene 40 capas, tamano oculto 1.536, intermedio 6.144, 16 cabezas de atencion, parches de 16x16, embeddings posicionales de 128x128 y fusion de caracteristicas 2x2; un adaptador convierte las caracteristicas de imagen y fotogramas de video en tokens visuales. El drafter DFly2 (5 capas, 3,3B parametros) actua en paralelo para decodificacion especulativa de bajo coste constante en contexto largo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Comprension de texto e imagen (pipeline image-text-to-text), con soporte de resoluciones dinamicas y fotogramas de video.
- Razonamiento y generacion de texto en contexto largo de hasta 1M tokens.
- Generacion de codigo y tareas de agente, segun los benchmarks internos de codigo y agente citados en la model card.
- Vision y computer use (uso de interfaces y entornos visuales).
- Desarrollo frontend y de videojuegos.
- Flujos financieros y de oficina.
- Investigacion cientifica e I+D en IA.
- Asistente personal de horizonte largo (long-horizon personal assistant).
- Decodificacion especulativa integrada mediante DFly2 para acelerar la generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Computer use y automatizacion de interfaces: el modelo procesa capturas de pantalla junto con instrucciones de texto para operar aplicaciones, apoyandose en su codificador visual y en el contexto de 1M tokens para mantener el estado de sesiones largas.
- Desarrollo frontend y de videojuegos: genera y revisa codigo a partir de descripciones y mockups visuales, con la ventana de 1M tokens permitiendo incluir repositorios o especificaciones extensas en el prompt.
- Analisis de documentos financieros y flujos de oficina: ingesta de informes, tablas e imagenes escaneadas junto con texto para extraccion y sintesis, aprovechando la comprension multimodal y el contexto largo.
- Investigacion cientifica asistida: revision de articulos con figuras, tablas y ecuaciones, correlacionando contenido visual y textual en un unico contexto prolongado.
- Asistente personal de horizonte largo: gestion de tareas multi-paso y seguimiento de conversaciones extensas gracias a la ventana de 1M tokens y a la decodificacion especulativa de DFly2.
- Analisis de video: procesamiento de fotogramas convertidos a tokens visuales para resumir o responder preguntas sobre secuencias de video.
- Despliegue en infraestructura de inferencia FP8: la variante MXFP8-AutoRound reduce el peso a 810 GB, adecuada para servir el modelo en vLLM o SGLang con aceleracion de hardware compatible con FP8.

## Benchmarks y rendimiento

Resultados few-shot del modelo base (Hy4 Base) frente a alternativas, segun la model card:

| Categoria | Benchmark | Shots | Hy4 Base | Hy4 flash Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---:|---:|---:|---:|---:|---:|
| Conocimiento | MMLU | 5 | 91,6 | 88,7 | 87,5 | 89,7 | 91,1 |
| Conocimiento | MMLU-Pro | 5 | 73,9 | 71,1 | 65,8 | 68,6 | 73,4 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (HumanEval, GSM8K u otros) para la variante cuantizada MXFP8-AutoRound; los datos anteriores corresponden al modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio cuantizado en MXFP8 ocupa 810 GB, por lo que la inferencia requiere agregados de GPU con al menos ese orden de memoria (varias GPU de 80 GB o superior).
- GPU recomendadas: aceleradores con soporte FP8, como H100, H200 o B200; en A100 no hay soporte nativo FP8, lo que obligaria a otras rutas.
- GPU de consumo: no cabe en GPU consumer (RTX 4090, 24 GB) en esta variante; solo seria viable mediante cuantizaciones GGUF de terceros con calidad degradada.
- Opciones de despliegue: vLLM y SGLang segun la model card; tambien transformers. Existen pesos GGUF (AngelSlim/Hy4-GGUF) para llama.cpp u Ollama, no disponibles en la informacion para esta variante.
- Decodificacion especulativa: DFly2 integrado reduce latencia en contexto largo con coste constante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU (5-shot) | MMLU-Pro (5-shot) | Licencia |
|---|---|---|---|---|---|
| Hy4 (este, base) | 770B / 49B+1,23B | 1M | 91,6 | 73,9 | Tencent Hy License |
| Hy4 flash | no disponible | no disponible | 88,7 | 71,1 | Tencent Hy License (presumible) |
| Hy3 preview | no disponible | no disponible | 87,5 | 65,8 | no disponible |
| DeepSeek-V4-flash | no disponible | no disponible | 89,7 | 68,6 | no disponible |
| DeepSeek-V4-Pro | no disponible | no disponible | 91,1 | 73,4 | no disponible |

Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Tencent Hy License es de tipo "other" y condiciona el uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- La variante MXFP8-AutoRound introduce cuantizacion, con posible degradacion de calidad frente a los pesos en precision original; no se han publicado metricas de esa perdida.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se documentan tasas concretas.
- Idiomas soportados no especificados; el rendimiento fuera de los idiomas principales del entrenamiento no esta garantizado.
- Los benchmarks publicados corresponden al modelo base, no a esta cuantizacion.
- El peso de 810 GB y la arquitectura MoE implican requisitos de infraestructura elevados y coste de servicio significativo.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento en la informacion disponible.
- El soporte de tool calling no esta confirmado en la informacion proporcionada.

## Enlaces

- [Hugging Face: intel-ai/Hy4-MXFP8-AutoRound](https://huggingface.co/intel-ai/Hy4-MXFP8-AutoRound)
- [Hugging Face: tencent/Hy4](https://huggingface.co/tencent/Hy4)
- [Hugging Face: tencent/Hy4-FP8](https://huggingface.co/tencent/Hy4-FP8)
- [Licencia Tencent Hy](https://huggingface.co/tencent/Hy4-FP8/blob/main/LICENSE)
- [ModelScope: Tencent-Hunyuan/Hy4](https://modelscope.cn/models/Tencent-Hunyuan/Hy4)
- [AtomGit: tencent_hunyuan/Hy4](https://ai.gitcode.com/tencent_hunyuan/Hy4)
- [Web oficial](https://hy.tencent.ai/research/hy4)
- [GitHub: Tencent-Hunyuan/Hy4](https://github.com/Tencent-Hunyuan/Hy4)
- [GGUF: AngelSlim/Hy4-GGUF](https://huggingface.co/AngelSlim/Hy4-GGUF)
- [Paper Gated DeepSeek Sparse Attention](https://arxiv.org/abs/2512.02556)
- [Paper IndexCache](https://arxiv.org/abs/2603.12201)
- [Articulo sobre iHC](https://zhuanlan.zhihu.com/p/2010852389670908320)
