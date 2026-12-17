# junwon25/qwen2.5-1.5b-nlp-intro-b

## Resumen

`junwon25/qwen2.5-1.5b-nlp-intro-b` es un ajuste fino (fine-tune) del modelo instructivo `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba Qwen, publicado por el usuario junwon25. El modelo se ha obtenido aplicando LoRA (Low-Rank Adaptation) sobre el modelo base y fusionando posteriormente los adaptadores en los pesos finales, segun indica el propio autor en la model card. Se trata de un trabajo academico: un proyecto de fin de asignatura de "Introduccion al procesamiento de lenguaje natural" (NLP introductorio), segun la descripcion en coreano.

La ficha del repositorio no aporta informacion sobre el dataset de entrenamiento, hiperparametros, numero de pasos ni evaluaciones. La unica informacion tecnica disponible es la herencia del modelo base: arquitectura transformer tipo Qwen2.5, aproximadamente 1.500 millones de parametros y una ventana de contexto de 32.768 tokens (segun las especificaciones publicas de Qwen2.5-1.5B-Instruct). El modelo esta etiquetado con el idioma coreano (`ko`) y licencia Apache 2.0.

Su relevancia es limitada: se trata de un modelo experimental con cero descargas y cero "likes" en el momento de la consulta, orientado a un ejercicio docente y no a uso en produccion. Resulta util principalmente como ejemplo de flujo de trabajo LoRA + merge sobre Qwen2.5 y como base para experimentos academicos en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (heredado del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la ficha; compatible con cuantizacion estandar de safetensors (fp16, int8, 4-bit) al derivar de Qwen2.5 |
| Idiomas soportados | coreano (`ko` segun la etiqueta del repositorio); el modelo base soporta multiples idiomas, pero el fine-tune se declara solo en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de Hugging Face; no se especifica en la ficha) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por ventana deslizante (sliding window attention) y atencion completa alternada, normalizacion RMSNorm y activacion SwiGLU, con embeddings de tokens de tipo RoPE. El modelo base fue entrenado por Alibaba Qwen sobre un corpus multilingue de gran escala (los detalles exactos de composicion no se reproducen en la ficha proporcionada) y posteriormente alineado mediante tecnicas de instruction tuning y preferencia (RLHF/DPO, segun la documentacion publica de Qwen2.5).

El ajuste especifico de este repositorio se realizo con LoRA sobre el modelo base y posterior fusion de los adaptadores, segun la model card. No se especifican en la informacion disponible el dataset utilizado, el rango de LoRA, la tasa de aprendizaje, el numero de pasos ni si se empleo algun esquema de evaluacion. Tampoco se documentan innovaciones tecnicas adicionales respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos (capacidades del modelo base).
- Soporte de tool calling / function calling: el modelo base Qwen2.5-Instruct lo soporta; no se confirma que el fine-tune lo conserve intacto.
- Soporte de conversaciones multi-turno con rol de asistente.
- Capacidad multilingue limitada por el ajuste: la ficha declara solo coreano, aunque el modelo base soporta varios idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Proyecto academico y aprendizaje de LoRA: el modelo sirve como referencia para estudiantes que quieran reproducir un flujo de fine-tuning con LoRA y fusion de adaptadores sobre Qwen2.5-1.5B-Instruct.
- Experimentos de NLP en coreano: util para tareas de generacion o clasificacion en coreano dentro de un entorno de investigacion docente, siempre que se valide su calidad con un conjunto de evaluacion propio.
- Prototipado rapido en local: al tratarse de un modelo de 1.5B, puede ejecutarse en una GPU de consumo (por ejemplo, RTX 3060 o superior) para pruebas de concepto.
- Comparacion de tecnicas de ajuste: puede emplearse como punto de partida para comparar LoRA con otros metodos (QLoRA, full fine-tuning) sobre el mismo modelo base.
- Generacion de texto asistida en coreano para tareas de bajo riesgo (borradores, resumenes internos), con revision humana obligatoria.
- Docencia y evaluacion de riesgos: util para ilustrar en clase los riesgos de publicar modelos sin evaluacion ni documentacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K ni similares) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3-4 GB para los pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto).
- VRAM estimada en cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): aproximadamente 1-1.5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 3060, RTX 4060, T4); para cuantizacion 4-bit puede ejecutarse en GPUs de 2-3 GB o incluso en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en la mayoria de RTX serie 30/40 y en GPUs integradas con suficiente memoria compartida para cuantizacion 4-bit.
- Opciones de despliegue: transformers (Hugging Face), vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 1.5B, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| junwon25/qwen2.5-1.5b-nlp-intro-b | ~1.5B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune LoRA academico en coreano, sin evaluacion publicada |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluacion publicada y soporte multilingue |
| Qwen/Qwen2.5-1.5B | 1.5B | 32.768 | Apache 2.0 | Hugging Face | Version base (no instruct) del mismo modelo |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar, con restricciones de licencia para uso comercial |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento del fine-tune para comparar numericamente con las alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, hiperparametros y evaluacion: no es posible verificar la calidad ni el comportamiento del modelo.
- Riesgo elevado de alucinacion y de degradacion respecto al modelo base, ya que el fine-tune no ha sido evaluado publicamente.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no se pueden identificar sesgos especificos.
- Cobertura idiomatica limitada: la ficha declara solo coreano; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior al del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay conflicto conocido; aun asi, conviene revisar la licencia del modelo base y de los datos de entrenamiento no documentados.
- Caveat para produccion: no se recomienda su uso en produccion sin una evaluacion exhaustiva previa; el repositorio tiene cero descargas y cero "likes", lo que sugiere que no ha sido validado por la comunidad.
- El modelo se publico como proyecto academico; no hay mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/junwon25/qwen2.5-1.5b-nlp-intro-b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5 (Qwen2.5 Technical Report): https://arxiv.org/abs/2412.15115
