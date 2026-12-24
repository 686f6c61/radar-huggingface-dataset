# m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp4

## Resumen

Apertus v1.5 8B text MLX (MXFP4) es una conversión cuantizada a MXFP4 en formato MLX de la rama de texto del modelo suizo Apertus v1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). La conversión la mantiene el usuario de Hugging Face m1rkocasu y está pensada para ejecutar el modelo localmente en Apple silicon mediante LM Studio, mlx-lm u oMLX. Resuelve el problema de desplegar un modelo multilingüe open source de 8B parámetros en equipos con memoria unificada limitada: los pesos ocupan aproximadamente 4,0 GiB, lo que permite ejecutarlo en Macs de 16 GB o incluso de 8 GB con contextos reducidos.

Se trata de un modelo de generación de texto y conversación con 8.053.338.240 parámetros declarados, contexto de hasta 262.144 tokens y licencia Apache 2.0. La conversión incorpora decodificación calibrada y mantiene el modo de deliberación (etiquetas think) habilitado por defecto, con la opción de desactivarlo cuando se pasan herramientas. El repositorio tiene 17,1 GB y 184 descargas en el momento de la ficha.

Es relevante ahora porque ofrece una alternativa soberana y permisiva para desarrollo de agentes e inferencia local en Mac, con soporte de razonamiento, matemáticas e instrucciones verificable mediante los informes de evaluación publicados por la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Apertus, no se detalla en la información disponible) |
| Parámetros totales | 8.053.338.240 (8053338240, según model card) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantización | MXFP4 (4 bits), calibrada; formato MLX |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (MXFP4, ~4,0 GiB de pesos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base, salvo su pertenencia a la familia Apertus (Swiss AI Initiative) y que esta conversión es una cuantización MXFP4 en formato MLX de la rama de texto de Apertus v1.5 8B. La conversión se describe como calibrada, es decir, los parámetros de cuantización se ajustan para minimizar la pérdida de precisión respecto al modelo en punto flotante. Los detalles de entrenamiento del modelo base —número de tokens, composición del conjunto de datos, uso de RLHF o DPO— no están disponibles en la información proporcionada; la model card enlaza al artículo arXiv 2610.15542, que presumiblemente los documenta.

La innovación destacable de esta build es su orientación a Apple silicon: integración con mlx-lm, LM Studio y oMLX, plantilla de chat con modo de deliberación habilitado por defecto y desactivado automáticamente al pasar herramientas, siguiendo la recomendación del proyecto original. El repositorio tiene una variante multimodal separada para visión y audio.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking opcional (etiquetas think) y respuesta directa sin pensamiento.
- Matemáticas, con evaluación declarada en GSM8K en modo 8-shot CoT.
- Seguimiento de instrucciones complejas, evaluado con IFBench en modo con y sin razonamiento.
- Soporte multilingüe (el proyecto original se etiqueta `multilingual`, aunque la lista de idiomas no está disponible).
- Soporte de tool calling y function calling, con el modo de deliberación desactivado automáticamente al pasar herramientas.
- Uso en agentes y flujos de varios pasos gracias a la ventana de hasta 262.144 tokens.
- Ejecución local en Apple silicon (LM Studio, mlx-lm, oMLX).
- Solo texto: esta build no procesa imágenes ni audio.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede atender conversaciones de varias vueltas y mantener contexto amplio, integrándose en LM Studio para consultas sobre código sin salir del portátil y sin conexión a internet.
- Agentes con herramientas: el soporte de function calling permite conectarlo a APIs internas (búsqueda, calendario, bases de datos) y desactivar el modo de deliberación cuando sea necesario reducir latencia.
- Procesamiento de documentos largos en local: con hasta 262.144 tokens de contexto se pueden resumir o consultar documentos extensos en equipos con 16 GB de memoria unificada, ajustando el contexto en LM Studio a 16K–32K para mantener baja la memoria del KV cache en uso cotidiano.
- Razonamiento matemático asistido: el rendimiento declarado en GSM8K (78,32 en 8-shot CoT) lo hace adecuado para resolver problemas aritméticos y de razonamiento paso a paso en herramientas de productividad locales.
- Investigación académica en entornos universitarios: al ser Apache 2.0 y proceder de una iniciativa europea, resulta adecuado para experimentos de investigación sin restricciones de redistribución ni de uso comercial.
- Prototipado de pipelines de evaluación e investigación: los informes de evaluación incluidos en el repositorio permiten reproducir IFBench y GPQA para comparar métricas de cuantización frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor de la conversión (no verificados) en los informes de evaluación MLX del repositorio:

| Benchmark | Configuración | Métrica | Valor |
|---|---|---|---|
| IFBench (non-thinking) | Prompt-level loose | prompt_level_loose_acc | 40,33 |
| IFBench (thinking) | Prompt-level loose | prompt_level_loose_acc | 44,67 |
| GPQA Main | 0-shot CoT | exact_match | 29,24 |
| GSM8K | 8-shot CoT | exact_match | 78,32 |

No se han publicado en la información disponible resultados comparativos verificados frente a otros modelos, ni datos de MMLU ni HumanEval.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan aproximadamente 4,0 GiB; funciona con comodidad en Macs Apple silicon de 16 GB y cabe en Macs de 8 GB con contextos cortos.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante mlx-lm, LM Studio u oMLX. No está pensada para GPUs NVIDIA ni AMD.
- Consumer GPU: no aplica en GPUs dedicadas; el formato MLX es específico de Apple silicon.
- Despliegue: LM Studio (runtime MLX), mlx-lm y oMLX; se carga buscando el repositorio por nombre en LM Studio.
- Memoria de contexto: se recomienda configurar 16K–32K tokens en LM Studio para mantener bajo el consumo del KV cache en uso diario, aunque el modelo admite hasta 262.144 tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Apertus v1.5 8B text MLX (MXFP4) | 8,05B | 262.144 | Apache 2.0 | Hugging Face (LM Studio, mlx-lm, oMLX) | IFBench 40,33 / 44,67; GPQA 29,24; GSM8K 78,32 |
| swiss-ai/Apertus-v1.5-8B | 8B (base) | 262.144 | Apache 2.0 | Hugging Face | No disponible en esta ficha |
| m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4 (multimodal) | 8B | no disponible | Apache 2.0 | Hugging Face | No disponible en esta ficha |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada; la comparación se limita a las variantes del propio proyecto Apertus, de las que solo esta build tiene benchmarks declarados en la ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; como todo modelo entrenado con datos web, se recomienda auditar sesgos antes de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en la información disponible; el modo de deliberación puede reducir errores en tareas de razonamiento pero aumenta la latencia y el consumo de contexto.
- Limitaciones de contexto: aunque el máximo es de 262.144 tokens, en equipos con poca memoria unificada conviene limitarlo a 16K–32K; la precisión en el extremo del contexto no está documentada.
- Limitaciones de idioma: la etiqueta es `multilingual`, pero no se especifica la lista de idiomas ni el nivel de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; aun así, conviene revisar los términos del modelo base y del proyecto Swiss AI Initiative.
- Solo texto: esta build no admite visión ni audio; para esas capacidades existe una variante multimodal separada.
- Los benchmarks son declarados por el autor de la conversión y no están verificados; reflejan el rendimiento de la versión cuantizada MXFP4, no del modelo base en alta precisión.
- LM Studio no expone todavía un interruptor de razonamiento para la arquitectura `apertus`; para respuestas sin thinking hay que recurrir a otras opciones de configuración.
- Al ser una conversión comunitaria independiente (aunque listada en la guía oficial de MLX), no cuenta con el mismo nivel de mantenimiento que el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Variante multimodal MLX MXFP4: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4
- Artículo arXiv: https://arxiv.org/abs/2610.15542
- Proyecto Apertus: https://apertus-ai.org/
- Guía oficial MLX: https://apertus-ai.org/docs/guides/mlx/
- Sección LM Studio de la guía: https://apertus-ai.org/docs/guides/mlx/#lm-studio
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- LM Studio: https://lmstudio.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
