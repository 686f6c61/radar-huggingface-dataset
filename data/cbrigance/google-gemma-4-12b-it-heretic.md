# cbrigance/google-gemma-4-12B-it-heretic

## Resumen

`cbrigance/google-gemma-4-12B-it-heretic` es una variante "abliterated" (también etiquetada como "heretic") del modelo `google/gemma-4-12b-it`, publicada por el usuario cbrigance en Hugging Face. Se trata de un ajuste de pesos derivado del modelo instructivo oficial de Google, cuyo objetivo declarado es eliminar total o parcialmente los mecanismos de rechazo y alineación de seguridad del modelo original, de modo que responda a peticiones que el modelo base rechazaría por defecto. El resultado es un modelo de 11.959.730.176 parámetros (aproximadamente 12B) con pipeline de generación de texto y modalidad image-text-to-text.

El modelo conserva la arquitectura y el tokenizador del Gemma 4 12B instructivo, pero sustituye los pesos por una versión modificada mediante técnicas de abliteración: intervenciones sobre las direcciones de activación asociadas al comportamiento de rechazo, típicamente mediante edición de pesos en las capas de atención y MLP. El repositorio ocupa 24,0 GB en safetensors, lo que sugiere pesos en precisión bf16/fp16 sin cuantizar.

Es relevante ahora porque ejemplifica una práctica creciente en la comunidad open source: la publicación de derivados que eliminan salvaguardas de modelos comerciales o de pesos abiertos. Aunque la licencia declarada es Apache 2.0, el acceso está restringido (gated) y el modelo lleva la etiqueta `not-for-all-audiences`, lo que refleja la sensibilidad de su contenido. La información técnica disponible en la model card es muy limitada: no se detallan datos de entrenamiento, benchmarks ni metodología exacta de abliteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, tipo `gemma4_unified`) |
| Parametros totales | 11.959.730.176 (≈12B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16/fp16 es cuantizable a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 24,0 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `google/gemma-4-12b-it`, es decir, un transformer decoder-only de la familia Gemma 4 con capacidad multimodal image-text-to-text (el tag `gemma4_unified` y la pipeline `image-text-to-text` así lo indican). No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto nativa en la información proporcionada.

El proceso de "abliteración" consiste en identificar las direcciones de activación que median el comportamiento de rechazo y proyectar los pesos fuera de ellas, sin reentrenamiento supervisado completo. La model card no especifica la metodología exacta, el conjunto de datos utilizado para calcular las direcciones de rechazo, ni si hubo ajuste fino posterior. Tampoco se documentan datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). No hay información sobre innovaciones técnicas adicionales más allá de la modificación de pesos.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instructivo Gemma 4 12B.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), lo que permite preguntas sobre imágenes.
- Respuesta a peticiones que el modelo base rechazaría por sus filtros de seguridad (comportamiento "uncensored" o "heretic").
- Razonamiento multi-turno y conversacional, presumiblemente con soporte de contexto largo (no confirmado en la información).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo "thinking" o etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente qué comportamientos se eliminan al abliterar un modelo instructivo, comparando respuestas con el Gemma 4 12B original en conjuntos de prompts sensibles.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación y clasificadores de contenido que deben detectar respuestas no filtradas generadas por modelos derivados.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría, en un entorno controlado y con revisión humana.
- Análisis de sesgos y toxicidad: al eliminar los rechazos, el modelo expone de forma más directa los sesgos latentes aprendidos durante el preentrenamiento, lo que facilita su auditoría.
- Pruebas de pipelines multimodales: al conservar la capacidad image-text-to-text, sirve para validar flujos de visión-lenguaje en los que se necesite un modelo sin capa de rechazo.
- Desarrollo de sistemas de Red Teaming: integración en plataformas que generan prompts adversarios y respuestas de referencia para entrenar clasificadores de seguridad.
- Experimentación con cuantización y despliegue: al ser un safetensors de 12B, permite probar técnicas de cuantización (GGUF, AWQ) y comparar degradación de calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache (típicamente 28-32 GB para contexto moderado).
- VRAM estimada en cuantización 8-bit: ~12-14 GB; en 4-bit (GGUF Q4_K_M o AWQ): ~7-9 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16; RTX 4090 (24 GB) para bf16 justo o cuantización 8-bit; RTX 3090/4080 para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 8-bit o 4-bit; en RTX 4060 Ti 16 GB con 4-bit.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama (previa conversión a GGUF), SGLang.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| cbrigance/google-gemma-4-12B-it-heretic | ≈12B | no disponible | apache-2.0 | Gated | Derivado abliterado de Gemma 4 12B it |
| google/gemma-4-12b-it (base) | ≈12B | no disponible | Gemma license (no apache en origen) | Gated | Modelo oficial con alineación intacta |
| Otras variantes abliterated de la familia Gemma | variable | variable | variable | variable | Publicadas por la comunidad con metodologías similares |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar rechazos de seguridad; puede generar contenido dañino, ofensivo o ilegal. No debe desplegarse en producción orientada a usuarios sin moderación externa.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas, agravado por la falta de benchmarks publicados.
- La abliteración puede degradar capacidades generales (razonamiento, código, matemáticas) respecto al modelo base; no hay evaluaciones que lo cuantifiquen.
- Idiomas soportados: solo inglés según la etiqueta; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 declarada, pero el acceso es restringido (gated) y el modelo lleva la etiqueta `not-for-all-audiences`; conviene revisar las condiciones de uso y la licencia del modelo base Gemma de Google, que puede imponer restricciones adicionales.
- La model card no documenta metodología de abliteración, datos de calibración ni evaluación de daños; la reproducibilidad es limitada.
- Solo 4 descargas y 0 likes en el momento de la consulta: modelo de muy baja adopción y sin validación comunitaria.
- No se confirma soporte de tool calling, agentes ni contexto largo; asumir estas capacidades sería especulativo.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/google-gemma-4-12B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Paper de referencia citado en tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
