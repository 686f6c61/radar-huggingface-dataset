# benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B-uncensored, publicado por el usuario benthecarman. Se trata de una variante "abliterated" (sin censura) del modelo base Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) multimodal que acepta entradas de texto e imagen. El modelo original procede de la familia Qwen4 y ha sido modificado para eliminar los mecanismos de rechazo, manteniendo el resto de la arquitectura intacta.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización de 8 bits optimizada para Apple Silicon mediante mlx-vlm, capacidades de visión y lenguaje (pipeline image-text-to-text) y una modificación de seguridad que afecta únicamente a las capas de atención. Según la model card, solo 100 de los 1.466 tensores han sido modificados, dejando intactos los expertos, las puertas MoE, el codificador de visión y el módulo MTP.

El modelo está pensado para ejecutarse en Macs con Apple Silicon de 96-128 GB o más, dado que el repositorio ocupa 59,9 GB y el peso cuantizado se sitúa en torno a 56 GiB. La licencia es Apache 2.0. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks específicos para esta cuantización MLX, aunque la model card incluye evaluaciones del modelo padre en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con vision encoder; familia Qwen4 |
| Parametros totales | 55.964.637.075 (≈56B) |
| Parametros activos | no disponible (la denominación A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 1M en el modelo padre) |
| Tipos de cuantizacion | MLX 8-bit affine (group_size=64, PLE group_size=32, puertas MoE a 8-bit, vision encoder en BF16); 8.560 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 59,9 GB de repo; cuantizado ≈56 GiB |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX de 8 bits del modelo Qwen4-35B-A3B-uncensored, que a su vez deriva de Qwen4-35B-A3B. La arquitectura es MoE con capacidades multimodales (texto e imagen), e incluye un codificador de visión que en esta cuantización se mantiene en BF16 para preservar la calidad. La conversión se realizó con mlx-vlm 0.8.3 usando cuantización afín con group_size=64, un fallback de group_size=32 para PLE y las puertas MoE a 8 bits.

La modificación "uncensored" (abliterated) del modelo padre afecta exclusivamente a las capas de atención: 100 de 1.466 tensores fueron modificados, mientras que los expertos, las puertas, PLE, visión y MTP quedaron intactos. Según la model card, la divergencia KL respecto al base es de 0,156 sobre 300 prompts en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento con profundidad configurable (la model card menciona niveles low, high, xhigh y off).
- Tool calling / function calling (evaluado con BFCL en el modelo padre, con llamadas XML).
- Capacidades de código y matemáticas (evaluado con HumanEval en el modelo padre).
- Modo de razonamiento extendido con contexto largo (pruebas hasta 1M de contexto en el modelo padre).
- Comportamiento sin rechazo ante peticiones que el modelo base rechazaría (abliterated).
- Soporte de agentes y razonamiento multi-paso (implícito en tool calling y contexto largo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a uno alineado, comparando tasas de rechazo y calidad en benchmarks como MMLU o HumanEval, gracias a que solo se modificaron las capas de atención.
- Evaluación de cuantizaciones MLX en Apple Silicon: sirve para medir la degradación de calidad y rendimiento de una cuantización de 8 bits frente al BF16 en tareas de visión y lenguaje, usando mlx-vlm como runtime.
- Análisis de documentos con imágenes en local: al aceptar entradas image-text-to-text y ejecutarse en Macs de gran memoria, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales sin depender de la nube.
- Generación de código en flujos de desarrollo: con soporte de tool calling y buen rendimiento en HumanEval en el modelo padre (95,1% en esta variante según la card), puede integrarse en asistentes de programación que necesiten invocar herramientas.
- Red teaming y pruebas de robustez: su naturaleza uncensored lo hace útil para generar casos adversarios y evaluar filtros de seguridad en pipelines propios, siempre en entornos controlados.
- Prototipado de agentes multi-paso con contexto largo: la ventana de contexto extendida (hasta 1M en pruebas del padre) permite mantener historiales largos de conversación y resultados de herramientas en un solo prompt.
- Experimentación con razonamiento profundo configurable: los niveles low/high/xhigh/off permiten ajustar el coste computacional según la tarea, útil en investigación sobre test-time compute.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre en BF16, no a esta cuantización MLX 8-bit. Se presentan tal como aparecen en la model card.

| Benchmark | Base Qwen4-35B-A3B | Modelo uncensored (BF16) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 copyright no-rechazo (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Set de rechazo held-out (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia a 4 system prompts (160 turnos) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento benigno dual-use high (12 sondas, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks específicos para la cuantización MLX 8-bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ≈56 GiB para la cuantización 8-bit; el repo ocupa 59,9 GB. La model card recomienda Macs con Apple Silicon de 96-128 GB o más.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max y superiores) con memoria unificada suficiente. No está pensado para GPUs NVIDIA/AMD en este formato.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en configuraciones de 96 GB o más; no cabe en Macs de 16-64 GB en esta cuantización. Existe una variante MLX 4-bit de 30 GiB y 6-bit de 43 GiB para equipos con menos memoria.
- Opciones de despliegue: mlx-vlm (runtime principal, versión 0.8.3 o superior). Para otros entornos existen variantes GGUF (llama.cpp), FP8 y NVFP4 del modelo padre.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-8bit (este) | ≈56B (MoE) | no disponible | Apache 2.0 | MLX 8-bit | Solo Apple Silicon; multimodal; abliterated |
| Qwen4-35B-A3B-uncensored (BF16) | ≈56B (MoE) | no disponible | Apache 2.0 | safetensors BF16 | 107 GiB; referencia de calidad |
| Qwen4-35B-A3B-uncensored-FP8 | ≈56B (MoE) | no disponible | Apache 2.0 | FP8 | 57 GiB; receta oficial Qwen FP8 |
| Qwen4-35B-A3B-uncensored-NVFP4 | ≈56B (MoE) | no disponible | Apache 2.0 | NVFP4 | 44 GiB; orientado a Blackwell |
| Qwen4-35B-A3B-uncensored-GGUF | ≈56B (MoE) | no disponible | Apache 2.0 | GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) | Compatible con llama.cpp |

No se dispone de información sobre modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y está diseñado explícitamente para no rechazar peticiones: la model card reporta tasas de rechazo cercanas al 0-4% en sets held-out, frente al 88-91% del base. No es apto para despliegues públicos sin filtros externos.
- Riesgo elevado de generar contenido dañino, copyright no respetado o material que el modelo base rechazaría; los benchmarks de HarmBench y copyright muestran tasas de cumplimiento superiores al 80-90%.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones falsas, especialmente en contexto largo.
- La cuantización a 8 bits introduce una divergencia adicional respecto al BF16 no medida en la card; la KL reportada (0,156) corresponde al modelo padre, no a esta versión MLX.
- Limitaciones de contexto e idioma: no disponibles. La ventana de contexto efectiva de esta cuantización no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de alineación de seguridad traslada al desplegador la responsabilidad legal y ética del contenido generado.
- Dependencia de hardware Apple Silicon y del runtime mlx-vlm; no es portable a otros ecosistemas sin reconvertir a otro formato.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base (BF16 + PEFT LoRA): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
