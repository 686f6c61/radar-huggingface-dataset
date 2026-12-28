# claaat/multilingual-e5-base-onnx-int8

## Resumen

`claaat/multilingual-e5-base-onnx-int8` es una versión cuantizada a int8 y exportada a ONNX del modelo de embeddings multilingüe `intfloat/multilingual-e5-base`. Lo publica el usuario claaat como artefacto listo para `transformers.js` y para inferencia en CPU sin GPU, orientado a búsqueda semántica, recuperación de información y pipelines RAG. Convierte cada texto en un vector de 768 dimensiones normalizado y funciona con textos de hasta 512 tokens.

El modelo resuelve el problema de desplegar búsqueda semántica multilingüe en entornos con recursos limitados: según la model card, es 2,8 veces más rápido que el original en CPU y conserva aproximadamente el 99 % de la calidad de búsqueda del modelo base, frente al 94 % del archivo int8 de Xenova. El repositorio ocupa 0,4 GB (frente a los 1.112 MB del original según el autor), lo que facilita incluirlo en servicios, contenedores o aplicaciones de navegador.

Es relevante porque el modelo base es un pilar habitual de infraestructuras RAG en 18 idiomas (entre ellos español, inglés, chino, árabe, hindi y japonés) y esta variante elimina la dependencia de PyTorch y de GPU para la fase de indexado y consulta, manteniendo la licencia MIT del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (encoder) exportado a ONNX |
| Parametros totales | no disponible (el modelo base multilingual-e5-base tiene ~278 M; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | 18: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (con `tokenizer.json` y configuracion de transformers.js) |

Datos adicionales del repositorio: dimension del embedding de 768, pooling por media con normalización L2, tamaño del repo de 0,4 GB, pipeline `sentence-similarity` y librería `transformers.js`.

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder transformer de la familia XLM-RoBERTa, el mismo que utiliza `intfloat/multilingual-e5-base`. El proceso de este repositorio no es un reentrenamiento, sino una conversión: cuantización a int8 de los pesos y exportación a ONNX para ejecución con ONNX Runtime en CPU. La model card indica que se mantiene el 99 % de la calidad de búsqueda del original, mientras que el archivo int8 de Xenova conserva el 94 %.

El entrenamiento original del modelo base (número de tokens, composición del dataset y si hubo ajuste con datos supervisados) no se detalla en la información proporcionada. Sí se documenta un requisito de uso heredado del modelo base: los textos deben ir prefijados con `query: ` para las consultas y `passage: ` para los documentos, ya que el modelo fue entrenado con esos prefijos y los autores advierten de que los resultados empeoran sin ellos. El pooling es la media de los tokens enmascarados, seguida de normalización L2, tal como se muestra en el ejemplo de Python puro con `onnxruntime`.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica entre frases y documentos.
- Recuperación de información y búsqueda semántica multilingüe en 18 idiomas, con consultas y documentos en idiomas distintos.
- Indexado para RAG: producción de vectores para bases de datos vectoriales y motores de búsqueda semántica.
- Ejecución en CPU sin GPU mediante ONNX Runtime, con soporte en Python, JavaScript (`transformers.js`) y Rust/otros clientes de ONNX.
- Integración directa con Sentence Transformers (backend ONNX), FastEmbed, LangChain y LlamaIndex, según los ejemplos de la model card.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de extracción de características y similitud de frases.

## Casos de uso

- Búsqueda semántica en aplicaciones web sin GPU: el modelo indexa documentos y resuelve consultas en CPU con un repositorio de 342 MB, lo que permite desplegar búsqueda por significado en servidores modestos o contenedores pequeños.
- Recuperación en pipelines RAG: se usa como embedder de documentos (`passage: `) y de preguntas (`query: `) para alimentar un almacén vectorial en LangChain o LlamaIndex, con 512 tokens por fragmento.
- Atención al cliente multilingüe: permite recuperar artículos de ayuda o respuestas frecuentes cuando la consulta del usuario y la base de conocimiento están en idiomas distintos, gracias a los 18 idiomas soportados.
- Detección de duplicados y agrupación de contenido: se calculan embeddings de noticias, tickets o reseñas y se agrupan por similitud coseno para deduplicar o clasificar sin etiquetas.
- Búsqueda en navegador o en cliente: al estar exportado a ONNX y pensado para `transformers.js`, puede ejecutarse en entornos JavaScript (por ejemplo, extensiones o aplicaciones de escritorio) sin enviar datos a un servidor.
- Filtrado previo en sistemas de recomendación o moderación: se comparan textos candidatos con descripciones o prototipos y se ordenan por similitud para reducir el conjunto antes de una fase más costosa.
- Evaluación de similitud entre pares de frases en tareas de control de calidad de traducciones o de coherencia de respuestas, usando la similitud coseno de los embeddings normalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta cifras relativas al modelo base: 2,8 veces más rápido en CPU que `intfloat/multilingual-e5-base`, retención del 99 % de la calidad de búsqueda del original y del 94 % en el caso del archivo int8 de Xenova. No se indican valores absolutos de MMLU, MTEB, HumanEval ni de otras evaluaciones.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU con ONNX Runtime.
- Memoria aproximada en CPU: el archivo int8 pesa unos 342 MB según la model card; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no aplica para el caso de uso principal; puede ejecutarse en GPU mediante ONNX Runtime con los proveedores correspondientes, aunque no se documentan requisitos concretos.
- Cabe en cualquier equipo con CPU moderna y en GPUs de consumo, pero el diseño objetivo es la inferencia en CPU.
- Opciones de despliegue: `transformers.js`, ONNX Runtime en Python puro, Sentence Transformers con `backend="onnx"` (versión 5.7 a <6), FastEmbed, LangChain y LlamaIndex.
- Latencia y throughput: no se publican cifras absolutas; solo la comparación relativa de 2,8 veces la velocidad del original en CPU.
- Nota de dependencias: la model card indica que Sentence Transformers 6 no se instala junto con su parte ONNX a fecha de diciembre de 2026, y que con la versión 6 deben usarse FastEmbed o el ejemplo de Python con `onnxruntime`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/multilingual-e5-base-onnx-int8 | no disponible (base ~278 M, no confirmado) | 512 tokens | 99 % de la calidad del original; 2,8x más rápido en CPU | MIT | Hugging Face, ONNX int8, 342 MB |
| intfloat/multilingual-e5-base | no disponible en la informacion | 512 tokens | Referencia; calidad 100 % | MIT (según se indica en el repo base) | Hugging Face, safetensors, 1.112 MB |
| Xenova int8 (variante de multilingual-e5-base) | no disponible | 512 tokens | 94 % de la calidad del original según la model card | no disponible | Hugging Face, ONNX int8 |

## Limitaciones y advertencias

- Solo procesa textos de hasta 512 tokens; los documentos más largos deben dividirse en fragmentos, lo que puede perder contexto entre fragmentos.
- Es un modelo de embeddings, no un generador: no responde preguntas ni produce texto, solo vectores de similitud.
- El resultado depende del prefijado obligatorio `query: ` y `passage: `; sin estos prefijos, la calidad empeora según los autores del modelo base.
- Al estar cuantizado a int8, puede haber una pérdida de precisión pequeña respecto al original (la model card indica que retiene el 99 % de la calidad, pero no detalla en qué tareas).
- La cuantización y exportación a ONNX no han sido validadas por los autores originales del modelo base; la responsabilidad del artefacto recae en el publicador claaat.
- No se publican sesgos conocidos ni evaluaciones de seguridad en la información disponible; al tratarse de un modelo multilingüe entrenado con datos web, son esperables sesgos de los corpus de origen.
- Riesgo de alucinación no aplica en el sentido generativo, pero la búsqueda semántica puede devolver coincidencias poco relevantes si los fragmentos son demasiado cortos o ambiguos.
- Restricciones de licencia: MIT, permisiva para uso comercial, siempre que se conserven los avisos de copyright correspondientes.
- Caveat de producción: fijar versiones de dependencias (Sentence Transformers 5.7 a <6 y transformers <4.58 según la model card) para evitar incompatibilidades con el soporte ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/multilingual-e5-base-onnx-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Preguntas frecuentes del modelo base: https://huggingface.co/intfloat/multilingual-e5-base#faq
- Artículo referenciado en los tags: https://arxiv.org/abs/2402.05672
