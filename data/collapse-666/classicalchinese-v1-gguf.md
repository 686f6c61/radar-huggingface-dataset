# collapse-666/ClassicalChinese-v1-GGUF

## Resumen
ClassicalChinese-v1-GGUF es la distribución en formato GGUF de ClassicalChinese-V1, un modelo conversacional en chino clásico (文言文) desarrollado por el usuario collapse-666. El modelo está diseñado para responder preguntas breves, definiciones y diálogos cotidianos en chino clásico, con soporte tanto de chino tradicional como simplificado. Su tamaño reducido (74,86 millones de parámetros) y su enfoque en un único dominio lingüístico lo hacen adecuado para despliegues ligeros en local.

La ficha publicada en Hugging Face contiene cuatro archivos GGUF (QNVFP4, Q4_K_M, Q8_0 y F32) con pesos derivados de una versión safetensors y código de Transformers alojada en el repositorio collapse-python/ClassicalChinese-V1. La arquitectura base está relacionada con "Muse-Glimmer", según las etiquetas del modelo, aunque la model card no proporciona detalles técnicos sobre la arquitectura, los datos de entrenamiento ni la longitud de contexto.

El modelo se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos comerciales derivados. Por su carácter de modelo pequeño y de carácter, no está orientado a razonamiento complejo ni a conocimiento moderno, tal como advierte su propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "Muse-Glimmer" en el repo; modelo a nivel de carácter según la model card) |
| Parametros totales | 74.861.568 |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama-server emplea `-c 512`) |
| Tipos de cuantizacion | QNVFP4 (QAT), Q4_K_M, Q8_0, F32 |
| Idiomas soportados | zh (chino clásico, tradicional y simplificado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (y safetensors en el repositorio base ClassicalChinese-V1) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo más allá de una referencia en las etiquetas a "Muse-Glimmer". La model card lo describe como un modelo pequeño a nivel de carácter ("小型字符級模型"), lo que implica una tokenización por carácter y un entrenamiento orientado al dominio del chino clásico. Los pesos base están publicados en safetensors con código de Transformers personalizado en el repositorio collapse-python/ClassicalChinese-V1.

El repositorio GGUF incluye una variante NVFP4 con QAT (quantization-aware training), lo que sugiere que al menos parte del proceso de cuantización se realizó con conciencia de cuantización. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card indica que el GGUF incorpora una plantilla de chat que añade automáticamente la instrucción "以繁體文言答。" y formatea las entradas como `問：{contenido}\n` y las respuestas con el prefijo `答：`.

## Capacidades
- Generación de texto conversacional en chino clásico (文言文), con soporte de chino tradicional y simplificado.
- Respuesta a preguntas breves de tipo definición y diálogo cotidiano en registro clásico.
- Uso mediante inferencia GGUF con llama.cpp y llama-server, con plantilla de chat embebida en el archivo.
- Compatibilidad con endpoints (`endpoints_compatible` según las etiquetas del Hub).
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible según la información proporcionada.
- Capacidades multilingües fuera del chino: no disponibles (el campo de idiomas solo declara zh).
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso
- Respuestas breves en chino clásico para aplicaciones educativas: el modelo puede generar definiciones y explicaciones cortas en 文言文 a partir de la plantilla de chat embebida, lo que encaja con su diseño de modelo conversacional a nivel de carácter y con un contexto de trabajo reducido (por ejemplo, `-c 512`).
- Asistente de escritura estilizada: dado un tema cotidiano, el modelo produce respuestas en registro clásico; es adecuado como componente ligero dentro de herramientas de edición que requieran generar o complementar frases en chino clásico.
- Despliegue local en portátil o dispositivos con poca memoria: con pesos Q4_K_M (46,04 MiB) y Q8_0 (76,49 MiB), puede ejecutarse con llama-server en un portátil, útil para demos o laboratorios docentes.
- Filtro o normalizador de registro lingüístico en pipelines educativos: el modelo puede etiquetarse como generador de texto en chino clásico para ejercicios de conversión de registro, integrándose en flujos que requieran respuestas acotadas y cortas.
- Prototipado de chatbots temáticos sobre cultura clásica china: gracias a la compatibilidad con endpoints y a la plantilla de chat, puede integrarse como microservicio detrás de una capa de enrutamiento en aplicaciones de preguntas frecuentes.
- Generación de ejemplos sintéticos en chino clásico: puede emplearse para producir pares pregunta-respuesta en registro clásico como datos de aumento para entrenamiento o evaluación de modelos mayores.
- Evaluación de cuantizaciones: al ofrecer las variantes QNVFP4, Q4_K_M, Q8_0 y F32 del mismo modelo, sirve como caso de estudio para comparar calidad y tamaño entre esquemas de cuantización en modelos pequeños.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 46 MiB (Q4_K_M), 76 MiB (Q8_0), 83 MiB (QNVFP4) y 227 MiB (F32) solo para pesos; hay que sumar estado de KV y buffers de contexto, no cuantificados en la información disponible.
- GPU recomendadas: cualquier GPU compatible con llama.cpp; por tamaño, cabe incluso en GPUs integradas o consumer de gama baja; no se dispone de referencias a A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en prácticamente cualquiera con capacidad para ejecutar llama.cpp; también puede ejecutarse en CPU.
- Opciones de despliegue: llama-server (ejemplo incluido en la model card con `-m`, `--jinja`, `-ngl 99`, `-c 512`, `--temp 0.10`, `--top-p 0.90`, `--top-k 40`, `--repeat-penalty 1.10`, `--repeat-last-n 128`); otras herramientas compatibles con GGUF no se detallan en la información提供的.
- Compatibilidad con endpoints: sí, según la etiqueta `endpoints_compatible` del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de modelos directamente comparables en la información proporcionada. A modo orientativo, se citan alternativas genéricas de la misma categoría de modelos pequeños de dominio chino y cuantización GGUF, aunque sus datos proceden del conocimiento general y no de la información de esta búsqueda.

| Modelo | Parametros | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| ClassicalChinese-v1-GGUF | 74,86 M | no disponible (ejemplo `-c 512`) | AGPL-3.0 | GGUF (+ safetensors en base) | Modelo de dominio en chino clásico |
| Qwen2.5-0.5B-Instruct (GGUF) | ~0,5 B | hasta 32k | Apache-2.0 | GGUF, safetensors | Modelo generalista chino/inglés, contexto amplio |
| Yi-6B-Chat (GGUF) | ~6 B | 4k | Apache-2.0 | GGUF, safetensors | Modelo generalista chino, mayor capacidad general |
| Bloom-560m (GGUF) | ~0,56 B | 2k | Apache-2.0 | GGUF, safetensors | Multilingüe generalista de pequeño tamaño |

En la comparativa anterior, solo la primera fila está respaldada por los datos de la ficha; las demás figuran como referencia general. No hay solapamiento claro de benchmark ni de licencia con el modelo estudiado, por lo que la comparación debe tomarse con cautela.

## Limitaciones y advertencias
- Modelo a nivel de carácter y de tamaño muy reducido (74,86 M de parámetros): la propia model card advierte de que no garantiza conocimiento moderno, razonamiento largo ni precisión histórica.
- Las entradas en chino vernáculo o fuera del chino clásico pueden producir respuestas inestables, según la model card.
- No se han publicado benchmarks (MMLU, HumanEval, GSM8K, C-Eval, etc.), por lo que no se puede cuantificar su rendimiento frente a alternativas.
- Licencia AGPL-3.0: impone obligaciones copyleft sobre software derivado distribuido o expuesto como servicio; conviene revisar la implicación antes de integrarlo en productos comerciales cerrados.
- Idiomas soportados limitados al chino (zh); no se declara soporte multilingüe.
- La longitud de contexto efectiva no está documentada; el ejemplo de uso emplea `-c 512`, lo que sugiere contextos cortos.
- Riesgo de alucinación inherente a modelos pequeños, sin datos que permitan estimar su magnitud.
- La model card no documenta sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos específicos.
- El repo tiene pocas descargas (174) y 1 like, y no hay evidencia de mantenimiento continuado.

## Enlaces
- Hugging Face (repositorio GGUF): https://huggingface.co/collapse-666/ClassicalChinese-v1-GGUF
- Repositorio base safetensors y código de Transformers: https://huggingface.co/collapse-python/ClassicalChinese-V1
- Ningún otro enlace (paper, blog, demo o repo externo) está disponible en la información proporcionada.
