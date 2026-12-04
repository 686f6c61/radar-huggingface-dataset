# 3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated

## Resumen

Ornith-1.5-35B-A3B-3MPER0RR-abliterated es un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de la familia Ornith 1.5, en concreto de la variante ya "abliterated" publicada por huihui-ai. El autor de esta ficha, 3MPER0RR, aplica un proceso de abliteración en varias rondas sobre ese modelo base y publica los pesos resultantes en Hugging Face bajo licencia MIT. El modelo conserva la arquitectura qwen3_5_moe declarada en las etiquetas del repositorio, con 35.107.181.936 parámetros totales según los safetensors, y una designación "A3B" que sugiere del orden de 3.000 millones de parámetros activos por token, aunque el dato exacto no se detalla en la información disponible.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de gran tamaño con activación dispersa, pensado para despliegues de inferencia eficientes en relación coste/calidad. Por otro, ejemplifica la práctica de la abliteración, una técnica de modificación de pesos que busca eliminar la dirección de rechazo aprendida durante el alineamiento, lo que cambia sustancialmente el perfil de comportamiento del modelo y sus implicaciones de seguridad. El repositorio declara compatibilidad con text-generation-inference y endpoints_compatible, lo que facilita su despliegue en infraestructura estándar de serving.

La información pública es escasa: la model card es mínima, no se declaran idiomas soportados ni se publican resultados de benchmarks. Esta ficha se limita por tanto a los datos verificables del repositorio y a las inferencias razonables a partir de la arquitectura declarada, marcando explícitamente como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, etiqueta qwen3_5_moe |
| Parametros totales | 35.107.181.936 |
| Parametros activos | No disponible con cifra exacta; la denominacion "A3B" sugiere del orden de 3.000 millones activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; al ser safetensors en bf16/fp16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 70,2 GB |
| Modalidad declarada | image-text-to-text y text-generation (etiquetas); la model card indica text-only |
| Modelo base | huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated |
| Descargas / likes | 366 / 0 |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5_moe, es decir, un transformer con capas de mezcla de expertos dispersas. Con 35.100 millones de parámetros totales y una designación A3B, el modelo activa una fracción pequeña de los expertos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El repositorio no documenta el número de expertos, el número de expertos activados por token, la dimensión oculta, el número de capas ni el mecanismo de enrutamiento, por lo que estos detalles quedan como no disponibles.

El entrenamiento original del modelo Ornith 1.5 y su alineamiento no están descritos en la información proporcionada. Lo que sí documenta el autor es el proceso de post-entrenamiento aplicado: una abliteración en varias rondas sobre el modelo base de huihui-ai. La abliteración consiste en identificar la dirección en el espacio de activaciones asociada al comportamiento de rechazo y proyectar los pesos para eliminarla, de modo que el modelo deja de negarse a responder a ciertas peticiones. Al aplicarse en varias rondas, el proceso busca una eliminación más profunda de esa dirección, a costa de un mayor riesgo de degradación de capacidades generales. No se especifican los datasets, el número de tokens ni si hubo una fase posterior de recuperación de capacidades tras la abliteración.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational del repositorio.
- Razonamiento y generación de código: capacidades esperables en un modelo de esta familia y tamaño, aunque no verificadas con benchmarks en la información disponible.
- Procesamiento de imagen y texto: la etiqueta image-text-to-text sugiere un componente multimodal, en contradicción con la model card, que indica text-only; la discrepancia no está resuelta por el autor.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no documentado; no se declaran idiomas.
- Modo de razonamiento extendido (etiquetas think): no documentado para esta variante.
- Comportamiento sin rechazo: la abliteración elimina total o parcialmente las negativas aprendidas durante el alineamiento, lo que constituye la capacidad diferencial de esta variante.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para medir el efecto de la abliteración en la tasa de rechazos, la calidad de las respuestas y la degradación de capacidades frente al modelo base sin modificar.
- Generación creativa sin restricciones de contenido: para ficción, guiones o narrativa que requieran tratar temas sensibles sin que el modelo se niegue, en entornos controlados y con revisión humana posterior.
- Red teaming y evaluación de filtros: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderación en pipelines propios.
- Asistencia conversacional de dominio interno: con 35.000 millones de parámetros totales y activación dispersa, puede atender conversaciones multi-turno en despliegues self-hosted donde la licencia MIT evita restricciones de uso comercial.
- Generación de código en herramientas internas: integrable vía text-generation-inference en asistentes de programación de uso interno, siempre que se valide la calidad real del modelo en tareas de código, no documentada.
- Extracción y transformación de texto a escala: tareas de resumen, reescritura y estructuración de documentos por lotes, aprovechando la eficiencia de inferencia de la arquitectura MoE frente a un denso de 35B.
- Base para fine-tuning posterior: al publicarse en safetensors con licencia MIT, puede servir como punto de partida para ajustes específicos de dominio, teniendo en cuenta que parte de un modelo ya abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16: aproximadamente 70 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 80 GB o más, lo que encaja en una A100 80 GB, H100 80 GB o H200.
- Cuantización a 8 bits: del orden de 35-40 GB de pesos, viable en una A100 40 GB o en dos RTX 4090 de 24 GB con tensor parallelism.
- Cuantización a 4 bits: del orden de 18-22 GB de pesos, potencialmente viable en una RTX 4090 de 24 GB, con margen ajustado para contexto largo.
- GPU consumer: una sola RTX 4090 o RTX 5090 puede alojar el modelo solo en cuantización de 4 bits; configuraciones de 2x24 GB son más holgadas. En GPUs de 16 GB o menos no cabe sin offloading a RAM.
- Despliegue: text-generation-inference (declarado compatible), transformers con accelerate, vLLM y llama.cpp/GGUF previa conversión, ya que el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles; al ser MoE con unos 3.000 millones de parámetros activos, el throughput por token debería aproximarse al de un modelo denso de ese orden, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-3MPER0RR-abliterated | 35,1B totales, ~3B activos (segun denominacion) | No disponible | MIT | Variante abliterated en varias rondas |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35,1B totales | No disponible | No disponible | Modelo base directo de esta variante |
| Ornith 1.5 35B-A3B (original) | 35,1B totales | No disponible | No disponible | Modelo sin abliterar; referencia para medir el efecto del proceso |
| Qwen3-30B-A3B | ~30B totales, ~3B activos | 32K-128K segun variante | Apache 2.0 | Alternativa MoE de tamano y activacion comparables, ampliamente evaluada |

La comparación con Qwen3-30B-A3B es la más pertinente por tamaño y régimen de activación, aunque la información disponible no permite contrastar rendimiento real entre ambos. El modelo original Ornith 1.5 y su variante de huihui-ai son las referencias naturales para evaluar el coste de la abliteración.

## Limitaciones y advertencias

- La abliteración elimina o atenúa el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sexualmente explícito; no es un modelo apto para aplicaciones de cara al público sin filtros externos.
- El proceso de abliteración en varias rondas puede degradar capacidades generales (razonamiento, coherencia, seguimiento de instrucciones); no hay evaluaciones publicadas que cuantifiquen esa pérdida.
- Riesgo de alucinación no medido y probablemente comparable al de otros modelos de su tamaño; sin benchmarks no puede acotarse.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto y no debe asumirse.
- Longitud de contexto no documentada; planificar despliegues con contexto corto hasta verificarlo empíricamente.
- Discrepancia entre la etiqueta image-text-to-text y la model card, que indica text-only; no asumir capacidades de visión sin comprobarlas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre el cumplimiento legal del contenido que genere; la responsabilidad recae en el desplegador.
- Modelo con 0 likes y 366 descargas en el momento de la consulta: sin validación comunitaria significativa, conviene tratarlo como experimental.
- El repositorio ocupa 70,2 GB y solo incluye safetensors; no hay versiones cuantizadas oficiales, por lo que la conversión a GGUF o AWQ corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Ornith-1.5-35B-A3B-3MPER0RR-abliterated
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Perfil del autor: https://huggingface.co/3MPER0RR
