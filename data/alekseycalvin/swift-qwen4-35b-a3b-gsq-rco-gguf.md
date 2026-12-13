# AlekseyCalvin/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Swift Qwen4-35B-A3B es un modelo derivado de Qwen4-35B-A3B, desarrollado por UkisAI, que se presenta como una variante "reasoning-efficient": reduce el numero de tokens de razonamiento empleados (un 54,2 % menos en mediana y un 48,2 % menos en media sobre Terminal-Bench 2.1) manteniendo o mejorando el rendimiento del modelo base en tareas de codigo, matematicas, seguimiento de instrucciones y agentes. La ficha que nos ocupa, publicada por AlekseyCalvin, es una cuantizacion GGUF de precisión mixta (GSQ-RCO) de ese modelo, pensada para su uso con llama.cpp.

El modelo base es un transformer con arquitectura MoE y atención hibrida (segun la model card, "hybrid-attention MoE"), con un total de 20.480.458.752 parametros reales declarados en safetensors, pese a la denominacion comercial "35B-A3B" (35B totales, 3B activos). El repositorio GGUF ocupa 130,4 GB, lo que indica que incluye multiples niveles de cuantizacion. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de post-entrenamiento orientada a reducir el "overthinking" sin premiar directamente la brevedad; por otro, ofrece una via practica de despliegue en llama.cpp mediante cuantizacion mixta por tensor basada en los tensores GSQ-RCO de ISTA-DASLab. La informacion disponible sobre idiomas, formatos de cuantizacion concretos y benchmarks del GGUF es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención hibrida (hybrid-attention MoE) |
| Parametros totales | 20.480.458.752 (dato real declarado en safetensors); denominacion comercial 35B |
| Parametros activos | 3B (según la denominacion "A3B"); no se detalla el desglose de expertos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta (GSQ-RCO); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors disponible en el modelo base |
| Pipeline | image-text-to-text (entrada imagen + texto) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (a su vez derivado de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atención hibrida, según la model card. El post-entrenamiento de UkisAI se apoya en dos tecnicas descritas en sendos articulos (arXiv:2608.07935 y arXiv:2611.11901): destilacion on-policy contextual y "adaptive entropy-sparing". La idea central es identificar tokens de alta entropia asociados a sobrepensamiento patologico y penalizarlos sin recompensar directamente la longitud de razonamiento, de modo que la reduccion de tokens sea un efecto colateral de eliminar razonamiento superfluo y no un objetivo impuesto.

Ademas, se introduce una destilacion on-policy con modulos desacoplados adaptada a la arquitectura hibrida de Qwen4: en los bloques enrutados MoE/MLP se fuerza una reduccion agresiva de tokens y se busca ganancia en matematicas y codigo, mientras que las capas de atención se anclan con KL respecto al modelo base para preservar la precisión en tareas agenticas de horizonte largo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO especifico. La cuantizacion GSQ-RCO reutiliza las asignaciones por tensor y los tensores GSQ-RCO sin modificar de la release de ISTA-DASLab.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento.
- Codigo y matematicas: mejoras declaradas de +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026 frente al base.
- Razonamiento agentico y uso de terminal: +7,0 pp en Terminal-Bench 2.1 y +1,2 pp en DeepSWE v1.1.
- Entrada multimodal image-text-to-text según el pipeline declarado (no se detalla el alcance exacto de vision).
- Seguimiento de instrucciones: la model card menciona mejoras en instruction following, sin cifras concretas.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Despliegue en llama.cpp mediante GGUF.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta evaluado en Terminal-Bench 2.1 y mejora al base en tareas de terminal, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y encadenan pasos multi-turno.
- Generacion de codigo en produccion: con +7,1 pp en LiveCodeBench, es adecuado para asistentes de codigo integrados en IDE o pipelines de CI/CD que requieran razonamiento compacto y menor coste por consulta.
- Razonamiento matematico asistido: la mejora en AIME 2026 y la reduccion de tokens permiten usarlo en tutores o verificadores de problemas donde el coste por token de pensamiento importa.
- Agentes de ingenieria de software: DeepSWE v1.1 mide tareas de desarrollo reales; el modelo sirve para resolver issues, proponer parches y navegar repositorios con contexto largo.
- Despliegue local con llama.cpp: al estar en GGUF de precisión mixta, permite inferencia en estaciones de trabajo sin infraestructura de servidores GPU dedicada.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text habilita tareas de extraccion o respuesta sobre capturas, diagramas o documentos escaneados, siempre que se confirme el soporte de vision.
- Reduccion de costes en pipelines de razonamiento: al usar un 48,2 % menos de tokens de media, es util en servicios de alto volumen donde el coste por token de salida domina la factura.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo base (Swift Qwen4-35B-A3B frente a Qwen4-35B-A3B). Las puntuaciones single-turn son medias de cinco semillas (0-4). No se aportan cifras absolutas, solo deltas.

| Benchmark | Cambio frente al base | Reduccion de tokens de pensamiento |
|---|---|---|
| Terminal-Bench 2.1 | +7,0 pp | 54,2 % (mediana) / 48,2 % (media) |
| LiveCodeBench | +7,1 pp | no disponible por benchmark |
| AIME 2026 | +1,3 pp | no disponible por benchmark |
| DeepSWE v1.1 | +1,2 pp | no disponible por benchmark |

No se han publicado resultados de benchmarks especificos de esta cuantizacion GGUF en la informacion disponible. Tampoco se ofrecen puntuaciones absolutas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio GGUF ocupa 130,4 GB e incluye varios niveles de cuantizacion; el nivel mas bajo determina el requisito real, que no se detalla.
- Con 20,48 mil millones de parametros totales y 3B activos, la inferencia es sensible al ancho de banda de memoria; una cuantizacion de 4 bits situaria los pesos en torno a 10-12 GB, pero este dato es una estimacion y no procede de la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria esperar viabilidad en GPU de consumo de gama alta con cuantizaciones bajas, pero no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado; depende del nivel de cuantizacion elegido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF). No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B (GSQ-RCO GGUF, esta ficha) | 20,48B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Razonamiento eficiente, +7,0 pp en Terminal-Bench 2.1 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Referencia de comparacion del autor; sin reduccion de tokens |
| ISTA-DASLab GSQ-RCO GGUF | no disponible | no disponible | no disponible | GGUF | Origen de los tensores GSQ-RCO reutilizados |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Los benchmarks proceden del autor del modelo base y no han sido verificados de forma independiente en esta ficha; solo se publican deltas, no puntuaciones absolutas.
- No hay resultados de benchmarks para esta cuantizacion GGUF concreta: la cuantizacion puede degradar el rendimiento respecto al modelo en safetensors.
- La reduccion de tokens de razonamiento puede aumentar el riesgo de respuestas precipitadas en tareas que requieren cadenas de pensamiento largas; conviene validar en el dominio propio.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza un rendimiento adecuado en castellano.
- Sesgos conocidos no documentados.
- El pipeline image-text-to-text sugiere vision, pero no se detalla el alcance ni las limitaciones del componente multimodal.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B y de los tensores GSQ-RCO de ISTA-DASLab.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/AlekseyCalvin/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Swift Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Version safetensors del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF GSQ-RCO de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tensores GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de UkisAI: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Referencias adicionales citadas en tags: arxiv:2604.18556, arxiv:2605.00649
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/LICENSE-APACHE-2.0
