# AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP

## Resumen

AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP es una conversión cuantizada del modelo Qwen4-35B-A3B (Qwen) realizada por AutomatosX, optimizada para ejecutarse en Apple Silicon mediante el framework MLX. El checkpoint parte del modelo base en BF16 oficial y aplica cuantización MXFP8 (8,69 bits por parámetro en los pesos principales) con una escala compartida por cada 32 pesos, empaquetando 541 módulos en formato nativo MLX. El repositorio ocupa 62,5 GB e incluye un sidecar MTP (multi-token prediction) de 31 tensores que coinciden byte a byte con la fuente.

El modelo es de arquitectura Mixture-of-Experts (MoE) con 55.964.637.075 parámetros totales según los safetensors, aunque la nomenclatura "35B-A3B" del modelo base sugiere 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token. Conserva la torre de visión del modelo original (333 tensores BF16 verificados tras la transformación de layout), lo que le permite generar texto e interpretar imágenes. La licencia es Apache 2.0.

Su relevancia actual reside en que permite ejecutar localmente en hardware Apple Silicon un modelo multimodal MoE de gran tamaño con cuantización de 8 bits nativa, decodificación especulativa (DFlash2) y predicción multi-token, algo que normalmente requiere GPUs de centro de datos. No obstante, el autor lo etiqueta explícitamente como "development release" y advierte de que velocidad, precisión en tareas, calidad en contexto largo y ejecución nativa de MTP no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con MTP (multi-token prediction); formato MLX |
| Parametros totales | 55.964.637.075 (55,96 B) |
| Parametros activos | aproximadamente 3 B (según nomenclatura "A3B" del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (8,69 bits por parámetro en pesos principales, una escala por cada 32 pesos); tensores de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 62,5 GB de repositorio; requiere mlx-vlm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidad multimodal (image-text-to-text), desarrollado por Qwen. Esta conversión no entrena el modelo: transforma los pesos BF16 oficiales (revisión fijada `849378c8db0d4537b7c6731738147378729d8920`) a formato MLX. Los pesos principales se empaquetan en MXFP8 con cuantización de bloque (una escala por cada 32 pesos) en 541 módulos; los 31 tensores MTP nativos se preservan sin alteración y los 333 tensores de visión BF16 se transforman al layout MLX conservando sus valores.

La innovación técnica del checkpoint es la integración con AX Engine (runtime MLX de AutomatosX), que ofrece una ruta de generación de texto greedy con DFlash2, un mecanismo de decodificación especulativa que usa un drafter BF16 separado (RadixArk) junto con el embedding y la cabeza de salida del modelo objetivo. En las pruebas del autor, el verificador aceptó 34 de 39 propuestas a lo largo de 9 rondas en tres prompts cortos, produciendo IDs de token idénticos a la generación directa. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni procesos de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat con plantilla de prompt (`apply_chat_template`).
- Comprensión de imágenes (image-text-to-text): en la prueba del autor identificó correctamente un "7" impreso en una imagen.
- Razonamiento aritmético básico (respondió 42 a 6×7 en la prueba de humo).
- Modo de pensamiento opcional (`enable_thinking`), desactivable en la plantilla de chat.
- Decodificación especulativa DFlash2 en AX Engine (ruta solo texto, greedy).
- Predicción multi-token (MTP) mediante tensores sidecar nativos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el checkpoint está diseñado para ejecutarse con mlx-vlm en hardware Apple, permitiendo un asistente conversacional multimodal sin conexión a servicios en la nube.
- Análisis de imágenes en local: interpretación de capturas, documentos escaneados o fotografías directamente desde un Mac, gracias a la torre de visión conservada en BF16.
- Prototipado de pipelines multimodales: desarrolladores que necesiten validar flujos image-text-to-text antes de desplegar en infraestructura GPU pueden usar este checkpoint como banco de pruebas en MLX.
- Investigación en cuantización y decodificación especulativa: el repositorio incluye resultados por prompt de DFlash2 y un recibo de humo de publicación, útiles para estudiar el comportamiento de la verificación especulativa sobre un MoE cuantizado.
- Evaluación de MTP y MoE en hardware de consumo: sirve para medir experimentalmente el rendimiento de un MoE de ~56 B parámetros en memoria unificada de Apple Silicon, aunque el autor no publica cifras de velocidad.
- Desarrollo de runtimes alternativos: el formato MXFP8 con escalas por bloque de 32 pesos y la separación de tensores MTP facilitan la integración en otros motores MLX o la comparación con implementaciones nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye comprobaciones cualitativas en Apple M2 Ultra:

| Comprobacion | Resultado |
|---|---|
| Generacion directa con MLX-VLM | Respondio 42 a una multiplicacion e identifico un 7 impreso en una imagen |
| AX Engine frente a MLX-VLM | 9 de 10 prompts con teacher forcing dentro de tolerancia de 0,5 nats |
| AX Engine directo frente a DFlash2 | IDs de token identicos en tres prompts cortos; verificador acepto 34 de 39 propuestas en 9 rondas |

El propio autor indica que velocidad, precisión en tareas, calidad en contexto largo y ejecución nativa de MTP no se han medido.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 62,5 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada; con menos memoria no cabe el checkpoint completo en MXFP8.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Max/M4 Max con 64 GB o más). No está pensado para GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada amplia. No cabe en GPUs de consumo NVIDIA de 24 GB.
- Opciones de despliegue: mlx-vlm (revisión concreta del fork de Neywa-Labs indicada en la model card) y AX Engine (runtime MLX propio) para la ruta DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP | 55,96 B (MoE, ~3 B activos) | no disponible | Apache 2.0 | Hugging Face, MLX | Cuantizado MXFP8, multimodal, MTP, DFlash2 |
| Qwen4-35B-A3B (base) | 35 B (MoE, ~3 B activos) | no disponible | Apache 2.0 | Hugging Face | Pesos BF16 oficiales, sin cuantizar |
| Otros checkpoints MLX de Qwen4 | no disponible | no disponible | Apache 2.0 | Hugging Face | No se dispone de datos verificados en la información proporcionada |

La comparación con alternativas de la misma categoría (otros MoE multimodales cuantizados para Apple Silicon) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento de desarrollo: el autor lo califica explícitamente como "development release"; no debe asumirse estabilidad para producción.
- Sin mediciones de rendimiento: velocidad, precisión en tareas, calidad en contexto largo y ejecución nativa de MTP no se han evaluado.
- Dependencia de forks: requiere una revisión concreta de mlx-vlm (fork de Neywa-Labs) y de AX Engine; la compatibilidad con versiones futuras no está garantizada.
- DFlash2 es solo texto y greedy: la ruta de decodificación especulativa no cubre generación multimodal ni sampling.
- Requisito de memoria elevado: 62,5 GB de pesos implican Macs de gama alta; no es desplegable en GPUs de consumo convencionales.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al derivar de Qwen4, hereda los del modelo base, no evaluados aquí.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter RadixArk, que se descarga por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime DFlash2 para AX Engine (MLX): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime
- Fork de mlx-vlm usado: https://github.com/Neywa-Labs/mlx-vlm
- Resultados DFlash2 por prompt: ./axquant_dflash2_check.json (en el repositorio)
- Recibo de humo de publicación: ./axquant_publication_smoke.json (en el repositorio)
