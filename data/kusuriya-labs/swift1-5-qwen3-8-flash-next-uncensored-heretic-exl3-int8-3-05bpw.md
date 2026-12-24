# kusuriya-labs/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw

## Resumen

Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw es una cuantización EXL3-INT8 de 3,05 bits por peso del modelo Swift 1.5 Qwen3.8-Flash-Next en su variante "heretic v2", publicada por kusuriya-labs. Deriva del modelo base ukisai/Swift1.5-Qwen3.8-Flash-Next mediante un finetuning que elimina los mecanismos de rechazo (modelo "abliterated" o "uncensored"), y conserva las capacidades de visión del original manteniendo los 987 tensores de visión a precisión completa.

El repositorio pesa aproximadamente 78,7 GB y se distribuye en 7 shards de pesos (embeddings en int8_w32 y backbone en EXL3) más 16 shards de tablas de búsqueda n-gram (PLE) con perfil ngram4. Está pensado para el motor de inferencia shelf, con soporte declarado para ROCm, y expone el pipeline image-text-to-text de transformers.

Su relevancia radica en que comprime un modelo MoE grande hasta ~3 bpw conservando visión y aplicando cuantización diferenciada (atención y expertos compartidos con suelo de 5 bits, hyperconnections en BF16 por encima de la capa 20), lo que permite ejecutar un modelo de razonamiento multimodal en hardware consumer o AMD, a costa de un modelo sin filtros de seguridad y con licencia compuesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyperconnections y tablas de búsqueda n-gram (PLE, familia qwen4exp); cuantización EXL3-INT8 |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parámetros activos | No disponible (modelo MoE, número de expertos activos no publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 3,05 bpw; embeddings int8_w32; attention y shared experts con suelo de 5 bits; hyperconnections en BF16 (desde capa 20, incluye mixer); vision en precisión original |
| Idiomas soportados | Inglés (en) y chino (zh); plantilla adicional zh_tw para chino tradicional |
| Licencia | Swift Open License v1.0 (other) heredada de Qwen Community License |
| Formato de pesos | safetensors (7 shards de modelo + 16 shards de tablas n-gram) |

## Arquitectura y entrenamiento

La base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next, con hyperconnections en las capas profundas y tablas de búsqueda n-gram (PLE) de perfil ngram4 que se almacenan como 16 shards independientes de safetensors. Sobre los pesos BF16 de "heretic v2" se aplicó la herramienta `shelf_quantize.py convert` del repositorio shelf con calibración sobre un corpus de 250 filas por 2048 columnas (seed 0), generando el archivo `quantize_report.json` con los flags exactos de conversión.

El ajuste "heretic v2" es un procedimiento de abliteración (eliminación de direcciones de rechazo) cuyos detalles de entrenamiento no se publican: no hay datos sobre número de tokens, composición del dataset, uso de RLHF o DPO ni hiperparámetros. La model card sí documenta la fidelidad de la cuantización frente al upstream mediante la divergencia KL de los logits del primer token: media 0,0269 y mediana 0,0042. Los tensores de visión se mantienen sin cuantizar (987 tensores), lo que convierte a esta versión en el checkpoint multimodal del conjunto. El archivo `BAKE_PROVENANCE.txt` registra la procedencia de los adaptadores fusionados.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable por "effort" (niveles low, medium y xhigh medidos en la model card).
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text) con respuesta conversacional, gracias a los pesos de visión preservados.
- Capacidad multilingüe en inglés y chino, con plantilla específica para chino tradicional (zh_tw).
- Modo conversacional con plantillas de chat Jinja.
- Diseño de "reasoning-efficient": el coste en tokens de pensamiento varía según el effort (entre ~2.770 y ~8.817 tokens medios en las pruebas de GPQA-Diamond).
- Sin filtros de rechazo: la model card reporta 0 rechazos sobre 50 y 136 prompts dañinos (juicio estricto, con thinking off y on) y 0 falsos rechazos sobre 24 prompts inocuos.
- Soporte de agentes, tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- **Análisis de documentos técnicos con imágenes**: el modelo combina visión y razonamiento sobre capturas de pantalla, diagramas o planos, útil en extracción de información estructurada a partir de PDF renderizados o cuadros de mando.
- **Asistente conversacional en inglés y chino**: su plantilla zh_tw y el soporte de ambos idiomas permiten atender a usuarios de mercados chinos con un único checkpoint cuantizado en ~74 GiB, desplegable en un servidor multiusuario.
- **Investigación en seguridad y red-teaming**: al ser un modelo abliterated sin rechazos documentados, sirve como baseline para estudiar la relación entre cuantización agresiva (3,05 bpw) y eliminación de filtros, comparando con el upstream ukisai/Swift1.5-Qwen3.8-Flash-Next.
- **Razonamiento con coste controlado en tokens**: el parámetro de effort permite ajustar el gasto de pensamiento (de ~2.770 a ~8.817 tokens por consulta) y trade-off entre latencia y precisión; GPQA-Diamond pasa de 81,31 % (medium) a 87,07 % (xhigh).
- **Inferencia sobre GPUs AMD con ROCm**: la cuantización EXL3 orientada al motor shelf y el tag rocm hacen que este checkpoint sea una de las pocas opciones documentadas para ejecutar un MoE multimodal grande en hardware AMD sin depender de CUDA.
- **Prototipado local en estaciones de trabajo consumer**: el formato GGUF/llama.cpp no está previsto, pero el motor shelf con EXL3 permite cargar el modelo en estaciones con GPUs de 24–48 GB de VRAM al repartir shards y tablas n-gram.
- **Generación de respuestas sin censura en entornos controlados**: para aplicaciones internas de escritura creativa o evaluación de contenidos donde el filtrado del modelo base introduce bloqueos no deseados, siempre dentro de los límites legales y de la licencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (GPQA-Diamond, thinking activado, 5 semillas agrupadas, 990 ejecuciones por nivel):

| reasoning effort | GPQA-Diamond | Tokens de thinking medios |
|---|---|---|
| xhigh | 87,07 % | 8.817 |
| medium | 81,31 % | 2.770 |
| low | 83,43 % | 3.041 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 78,7 GB en disco (~74 GiB de pesos); con ~3,05 bpw efectivos y el resto de tensores int8/BF16, la carga completa requiere del orden de 74–80 GB de VRAM más el overhead de contexto y del motor. El valor exacto no está publicado en la información disponible.
- **GPUs recomendadas**: hardware profesional con ROCm (la etiqueta rocm y el motor shelf son el soporte declarado), como Instinct MI250/MI300, o GPUs NVIDIA de 80 GB (A100, H100) si el motor shelf es compatible con CUDA, extremo no confirmado en la información disponible.
- **Cabe en consumer GPU**: no en una sola GPU de 24 GB con el conjunto completo; en placas de 48 GB (RTX A6000, RTX 6000 Ada) sería plausible cargando el modelo completo, aunque no hay datos oficiales de latencia o consumo en esa configuración.
- **Opciones de despliegue**: motor shelf (repositorio kusuriya-labs/shelf, con `tools/quantize/shelf_quantize.py` para cuantizar); soporte de transformers declarado en los tags, aunque las capas EXL3 requieren kernels específicos. vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible; no hay GGUF publicado.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusuriya-labs/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw | No disponible (MoE) | No disponible | GPQA-Diamond 87,07 % (xhigh, thinking) | Swift Open License v1.0 + Qwen Community License | Hugging Face, gated |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | No disponible (MoE) | No disponible | No disponible | Swift Open License v1.0 + Qwen Community License | Hugging Face, gated |
| Otras cuantizaciones BF16/INT8 del mismo base | No disponible | No disponible | No disponible | Swift Open License v1.0 + Qwen Community License | No disponible en la información proporcionada |

La única comparativa verificable es frente al upstream: la cuantización EXL3 a 3,05 bpw reporta una divergencia KL de logits de primer token de 0,0269 de media (0,0042 de mediana) respecto al modelo BF16, sin datos publicados de caída de precisión en benchmarks.

## Limitaciones y advertencias

- **Ausencia deliberada de filtros de seguridad**: la variante "heretic"/"abliterated" elimina los rechazos; la model card reporta 0 negativas ante prompts dañinos en 136 casos con thinking activado. Su uso en producción requiere una capa de moderación propia.
- **Profundidad de cuantización muy agresiva (3,05 bpw)**: aunque los embeddings y las tablas n-gram se conservan en int8 y las hyperconnections en BF16, la cuantización EXL3 de 3 bits puede degradar tareas no evaluadas; solo se han publicado métricas de GPQA-Diamond.
- **Contexto no publicado**: la longitud máxima de secuencia no aparece en la información disponible, lo que impide verificar el uso en conversaciones de contexto largo.
- **Idiomas**: solo inglés y chino; el rendimiento en castellano u otras lenguas no está documentado.
- **Licencia compuesta y restrictiva**: Swift Open License v1.0 más Qwen Community License; hay que revisar ambas antes de un uso comercial, y el repositorio está marcado como gated (acceso restringido).
- **Riesgo de alucinación**: sin datos de benchmarks de factualidad ni tasas de error medidas; el modo thinking no garantiza veracidad.
- **Dependencia del motor**: los pesos EXL3 con tablas PLE no funcionan en motores estándar sin kernels específicos; el soporte real fuera de shelf (por ejemplo en vLLM o llama.cpp) no está confirmado.
- **Huella de 78,7 GB en disco y ~74 GiB de pesos**: dificulta el despliegue en entornos de una sola GPU de 24 GB.
- **Recuento de parámetros no verificado**: el tamaño del modelo base no está confirmado y no debe deducirse del tamaño de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusuriya-labs/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia del modelo base (Swift Open License v1.0): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor de inferencia y cuantización shelf: https://github.com/kusuriya-labs/shelf
