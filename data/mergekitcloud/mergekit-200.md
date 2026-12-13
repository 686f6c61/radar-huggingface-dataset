# MergekitCloud/mergekit-200

## Resumen

Mergekit-200 es un modelo de lenguaje de 8.030.261.248 parámetros (aproximadamente 8B) creado por el usuario MergekitCloud mediante la herramienta mergekit. No se trata de un modelo entrenado desde cero, sino de una fusión (merge) de dos modelos preexistentes de la familia Llama: THUDM/LongWriter-llama3.1-8b y mlabonne/NeuralDaredevil-8B-abliterated. El objetivo implícito de este tipo de fusiones es combinar las capacidades de escritura de contexto largo del primero con el comportamiento conversacional y sin censura del segundo.

El modelo se distribuye en formato safetensors y bfloat16, con un tamaño de repositorio de 16,1 GB, y es compatible con la librería transformers y con text-generation-inference. Es relevante como ejemplo de la práctica de merging comunitario: permite explorar combinaciones de comportamientos (long-context más conversación sin restricciones) sin coste de entrenamiento, aunque con garantías limitadas al no existir una model card descriptiva ni benchmarks publicados.

La información disponible es escasa: no hay licencia declarada, no se especifican idiomas soportados ni se documentan resultados de evaluación. Cualquier uso en producción debe tratarse con cautela y validarse empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1, derivada de los modelos base fusionados) |
| Parametros totales | 8.030.261.248 (aproximadamente 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada potencialmente de LongWriter-llama3.1-8b, sin confirmar) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión SLERP (Spherical Linear Interpolation) entre mlabonne/NeuralDaredevil-8B-abliterated (usado como base_model) y THUDM/LongWriter-llama3.1-8b. La configuración declara un parámetro `t` con forma de curva en V: `[0, 0.5, 1, 0.5, 0]`, lo que implica que las capas de entrada y salida se aproximan al modelo base (NeuralDaredevil-abliterated) mientras que las capas intermedias se interpolan hacia LongWriter. El comentario del YAML menciona "Hermes for input & output, WizardMath in the middle layers", una anotación genérica que no se corresponde literalmente con los modelos listados.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el merge no entrena: hereda los pesos de sus progenitores. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La arquitectura subyacente es la de Llama 3.1 (transformer decoder-only con RoPE y GQA), aunque no se confirma en la información proporcionada.

## Capacidades

- Generación de texto conversacional, heredada de NeuralDaredevil-8B-abliterated (variante sin censura).
- Escritura de contexto largo, potencialmente heredada de LongWriter-llama3.1-8b, sin confirmar empíricamente.
- Razonamiento y matemáticas: el comentario del YAML sugiere influencia de capas tipo WizardMath, pero no hay evidencia documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Experimentación con merging de modelos: sirve como caso de estudio para evaluar cómo la interpolación SLERP entre un modelo long-context y uno conversacional sin censura afecta al comportamiento final; útil para investigadores que estudian técnicas de model merging.
- Generación de textos largos en entornos controlados: si hereda la ventana de LongWriter, podría emplearse para redactar documentos extensos, aunque requiere validación previa de la longitud efectiva de contexto.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en entornos de investigación donde se necesita estudiar respuestas sin filtros, con las advertencias éticas y legales correspondientes.
- Base para fine-tuning específico: al ser un checkpoint de 8B en safetensors, puede servir como punto de partida para ajuste supervisado en dominios concretos.
- Evaluación comparativa de fusiones: útil para medir la degradación o mejora respecto a los modelos originales en tareas de razonamiento y escritura.
- Despliegue en pipelines de text-generation-inference: el tag `endpoints_compatible` sugiere compatibilidad con TGI, lo que facilita pruebas en infraestructura estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica para un modelo de 8B).
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones generales para 8B, no verificadas para este merge concreto).
- GPU recomendadas: A100 40GB, H100, L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) para bfloat16 con margen; RTX 4060 Ti 16 GB o superiores para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en bfloat16 y en GPUs de 8-16 GB con cuantización, siempre que se generen pesos cuantizados (no incluidos en el repo).
- Opciones de despliegue: transformers, text-generation-inference (tag `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mergekit-200 | 8,03B | no disponible | no disponible | Hugging Face | Merge SLERP de dos modelos Llama 8B |
| mlabonne/NeuralDaredevil-8B-abliterated | 8B | no disponible | no disponible | Hugging Face | Modelo base, variante abliterated |
| THUDM/LongWriter-llama3.1-8b | 8B | no disponible | no disponible | Hugging Face | Especializado en escritura de textos largos |
| Meta-Llama-3.1-8B | 8B | 128K (según model card oficial) | Llama 3.1 Community License | Hugging Face | Modelo original de referencia |

## Limitaciones y advertencias

- No hay licencia declarada: el uso comercial es incierto y debe verificarse con los términos de los modelos base (Llama 3.1 Community License y las condiciones de NeuralDaredevil y LongWriter).
- Al ser una fusión SLERP sin evaluación, el rendimiento puede degradarse respecto a los modelos originales en tareas específicas.
- La variante abliterated elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o dañino.
- Riesgo de alucinación no cuantificado; sin benchmarks no hay garantías de fiabilidad.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto efectiva no confirmada a pesar de la herencia de LongWriter.
- Sin datos de sesgos, seguridad ni evaluación de toxicidad.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MergekitCloud/mergekit-200
- Modelo base 1: https://huggingface.co/THUDM/LongWriter-llama3.1-8b
- Modelo base 2: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Herramienta mergekit: https://github.com/cg123/mergekit
- Referencia SLERP: https://en.wikipedia.org/wiki/Slerp
