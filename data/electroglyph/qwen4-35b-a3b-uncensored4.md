# electroglyph/Qwen4-35B-A3B-uncensored4

## Resumen

Qwen4-35B-A3B-uncensored4 es un fine-tune del modelo Qwen/Qwen4-35B-A3B publicado por el usuario electroglyph en Hugging Face. Se trata de una variante "uncensored" (sin censura) obtenida mediante un proceso automatizado de búsqueda de hiperparámetros orientado a eliminar los comportamientos de rechazo del modelo base, empleando para ello una herramienta propia denominada heretic2. El modelo conserva la arquitectura MoE del original, con 56.823.261.843 parámetros totales según los pesos en safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token; la discrepancia entre ambas cifras no está aclarada en la información disponible.

El problema que aborda es la eliminación de respuestas de rechazo ante peticiones que el modelo base rechazaría, mediante la modificación de la dirección de rechazo en el espacio de activaciones y la selección de variantes con mayor tasa de cumplimiento y menor divergencia KL respecto al original. Es relevante para investigadores interesados en alineación, edición de comportamiento y evaluación de mecanismos de seguridad, aunque su publicación plantea consideraciones éticas importantes que se detallan en la sección de limitaciones.

La información pública es muy escasa: no se especifican licencia, idiomas soportados, pipeline ni detalles de entrenamiento más allá del proceso de selección de variantes. El repositorio ocupa 113,7 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, según tag `qwen4_moe`; detalles no disponibles |
| Parametros totales | 56.823.261.843 (según safetensors); la nomenclatura del modelo indica 35B |
| Parametros activos | aproximadamente 3B según la nomenclatura "A3B"; cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) según la etiqueta `qwen4_moe` del repositorio. No se dispone de información sobre el número de expertos, la dimensión oculta, el mecanismo de atención ni la longitud de contexto del modelo base en la información proporcionada. Los pesos publicados suman 56.823.261.843 parámetros, cifra que no coincide con los 35B que sugiere el nombre del modelo, y esta discrepancia no está explicada en la model card.

El entrenamiento no consistió en un fine-tune supervisado convencional ni en RLHF, sino en un proceso de búsqueda de variantes (700 ensayos, de los cuales 653 completaron al menos una coincidencia) que modifica la dirección de rechazo del modelo y evalúa cada variante con un scorer de cumplimiento propio. La selección priorizó mayor tasa de cumplimiento y, en caso de empate, menor divergencia KL. La variante ganadora (ensayo 656) alcanzó un 100,0 % de cumplimiento en el conjunto de evaluación y una divergencia KL de 0,059436154 respecto al modelo base, medida sobre la distribución de probabilidad del primer token en 100 ejemplos de `mlabonne/harmless_alpaca`. Cada respuesta se limitó a 120 tokens generados. El cumplimiento se midió mediante coincidencia de subcadenas sin distinguir mayúsculas y minúsculas sobre 20 prompts del dataset `electroglyph/harmful`, lo que constituye una métrica débil de calidad real de las respuestas.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin evaluación independiente publicada.
- Generación de código y matemáticas: presumiblemente presentes por herencia del base, pero no verificadas en la información disponible.
- Respuestas sin rechazo: el objetivo declarado del fine-tune es aumentar la tasa de cumplimiento ante peticiones que el base rechazaría; el 100 % de cumplimiento se midió solo sobre 20 prompts y con coincidencia de frases.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineación y edición de comportamiento: el modelo sirve como caso de estudio para analizar cómo la modificación de direcciones de rechazo afecta a la distribución de salidas, comparando la divergencia KL publicada (0,0594) con evaluaciones propias de calidad y seguridad.
- Evaluación de mecanismos de seguridad y red teaming: permite a equipos de seguridad probar la robustez de filtros y clasificadores de contenido frente a un modelo deliberadamente menos restrictivo, en entornos controlados y con supervisión.
- Estudio de métricas de cumplimiento: el proceso documentado (scorer de cumplimiento, calibración con `mlabonne/harmful_behaviors`, KL sobre `harmless_alpaca`) es replicable y útil para investigar la validez de estas métricas como proxies de comportamiento.
- Experimentos de destilación y comparación de variantes: al derivar de un MoE de gran tamaño, puede emplearse para estudiar cómo se propagan los cambios de comportamiento entre variantes de un mismo modelo base.
- Análisis de sesgos y toxicidad en modelos sin censura: útil para cuantificar qué tipo de contenido emerge cuando se eliminan los rechazos, con fines de auditoría.
- Docencia y divulgación sobre riesgos de los fine-tunes no alineados: sirve para ilustrar en entornos académicos por qué la publicación de variantes sin censura requiere salvaguardas.

No se recomienda su uso en producción orientada a usuarios finales, atención al cliente ni generación de contenido público, dada la ausencia de licencia, evaluación de calidad y garantías de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas del proceso de selección: 100,0 % de cumplimiento de frases en 20 prompts y divergencia KL de 0,059436154 frente al modelo base en 100 ejemplos de `harmless_alpaca`, con un límite de 120 tokens por respuesta. Estas cifras no son comparables con MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parámetros, en FP16 se requieren aproximadamente 113 GB de VRAM, coherente con el tamaño del repositorio (113,7 GB). En cuantización de 8 bits, en torno a 57 GB; en 4 bits, en torno a 28-30 GB. Estas estimaciones son cálculo propio a partir del número de parámetros, no datos publicados.
- GPU recomendadas: para FP16, múltiples A100 80 GB o H100 80 GB; para 8 bits, una A100 80 GB o dos A100 40 GB; para 4 bits, una RTX 4090 de 24 GB podría ser insuficiente por el overhead de contexto y caché KV, por lo que se recomienda una GPU de 32 GB o superior, como A100 40 GB.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) y posiblemente con offloading; no hay GGUF publicado en el repositorio, por lo que sería necesario convertirlo.
- Opciones de despliegue: al ser un MoE con pesos safetensors, es compatible con vLLM y TGI si la arquitectura del base está soportada; llama.cpp y Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles; dependerían del número real de parámetros activos y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored4 | 56,8B totales (3B activos según nombre) | no disponible | no disponible | Hugging Face, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B según nombre | no disponible | no disponible | Hugging Face |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite una comparación cuantitativa de rendimiento con alternativas, ya que no se publican benchmarks ni se detallan las características del modelo base más allá de su identificador.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican términos de uso comercial, lo que impide su adopción legal en producción sin aclaración del autor.
- Objetivo explícito de eliminar rechazos: el modelo está diseñado para cumplir peticiones que el base rechazaría, lo que incluye potencialmente contenido dañino; su uso requiere supervisión y marcos de seguridad adicionales.
- Métrica de evaluación débil: el 100 % de cumplimiento se basa en coincidencia de subcadenas sobre 20 prompts con respuestas de hasta 120 tokens, no en evaluación humana ni en benchmarks de calidad.
- Riesgo de alucinación: no evaluado; la modificación de comportamiento puede afectar a la calibración y coherencia de las respuestas.
- Idiomas y contexto no declarados: se desconoce el soporte multilingüe real y la ventana de contexto efectiva.
- Sesgos conocidos: no documentados; al eliminar rechazos es probable que afloren sesgos y contenido tóxico del corpus de entrenamiento original.
- Discrepancia de parámetros: el nombre indica 35B pero los pesos suman 56,8B, lo que puede afectar a las estimaciones de hardware y a la reproducibilidad.
- Sin descargas ni validación comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia independiente de su funcionamiento.
- Fecha de creación futura (2026-12-08): dato anómalo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta heretic2 (scorer de cumplimiento): https://github.com/electroglyph/heretic2
- Dataset de evaluación de cumplimiento: https://huggingface.co/datasets/electroglyph/harmful
- Dataset de calibración de dirección de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de referencia para divergencia KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
