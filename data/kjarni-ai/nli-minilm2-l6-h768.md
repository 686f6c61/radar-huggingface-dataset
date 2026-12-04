# kjarni-ai/nli-MiniLM2-L6-H768

## Resumen

nli-MiniLM2-L6-H768 es un cross-encoder de inferencia de lenguaje natural (NLI) desarrollado originalmente por el equipo de sentence-transformers, destilado de RoBERTa-large y entrenado sobre los corpus SNLI y MultiNLI. Este repositorio concreto, publicado por kjarni-ai, no modifica el modelo: aloja una copia byte a byte de los pesos safetensors, la configuración y el tokenizer del checkpoint original `cross-encoder/nli-MiniLM2-L6-H768` (revision `b95119ce93d3e065de6214e38cd4a97b0f2f2c6d`) para su uso con la librería nativa Kjarni.

El modelo resuelve una tarea acotada pero muy util: clasificación zero-shot de texto en inglés. Dado un texto y un conjunto de etiquetas definidas en tiempo de ejecución, el modelo formula cada etiqueta como una hipótesis ("This example is <label>.") y puntúa la relación de implicación entre el texto y cada hipótesis. No requiere entrenamiento adicional ni ajuste fino para nuevas categorías.

Su relevancia practica radica en el binario de despliegue: Kjarni ejecuta el modelo desde una única librería nativa, sin runtime de Python, PyTorch, ONNX Runtime ni servidor, con un peso de aproximadamente 330 MB que se descarga en el primer uso. Con 82.121.221 parámetros, es un modelo pequeno orientado a inferencia en CPU y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (MiniLMv2, 6 capas, dimension oculta 768), destilado de RoBERTa-large |
| Parametros totales | 82.121.221 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada; el modelo base cross-encoder opera con pares de secuencias, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye pesos safetensors; se excluyen las copias ONNX y OpenVINO) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLMv2 con 6 capas y dimension oculta de 768, destilado de RoBERTa-large. A diferencia de un bi-encoder (que codifica cada frase por separado), el cross-encoder procesa conjuntamente el par (premisa, hipótesis) y produce una puntuación de relación entre ambos. La cabeza de clasificación distingue tres clases: entailment (implicación), contradiction (contradicción) y neutral.

El entrenamiento se realizó sobre los datasets SNLI y MultiNLI, según indica la model card, que remite a la model card original para los detalles de datos y evaluación. La model card de este repositorio no aporta información adicional sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo fases de RLHF o DPO; esos datos deben consultarse en el repositorio original. La innovación destacable no está en el modelo, sino en el empaquetado: la misma arquitectura y pesos se ofrecen a través de enlaces nativos para Rust, Python, C#, C++ y Go, con resultados que según el autor coinciden con el pipeline `zero-shot-classification` de transformers hasta cuatro decimales.

## Capacidades

- Clasificación zero-shot de texto en inglés en etiquetas arbitrarias definidas en tiempo de ejecución.
- Clasificación multi-etiqueta (multi-label), donde cada etiqueta se evalúa de forma independiente para textos que abordan varios temas.
- Personalización de la plantilla de hipótesis mediante el parámetro `--hypothesis` (por ejemplo, "This review is about {}.").
- Puntuaciones normalizadas que suman uno en modo single-label, con etiqueta ganadora y score por clase.
- Inferencia local sin dependencias de Python, PyTorch, ONNX Runtime ni servidor, a través de la librería Kjarni.
- Enlaces para línea de comandos, Rust, Python, C#, C++23 y Go.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni visión; es exclusivamente un clasificador NLI.

## Casos de uso

- Triaje de tickets de soporte: clasificar mensajes de clientes en categorías como envío, tallaje, precio o calidad sin entrenar un modelo especifico, usando las etiquetas que se definan en la llamada.
- Moderación y enrutado de reseñas: asignar reseñas de producto a etiquetas temáticas y derivarlas al equipo correspondiente, con soporte multi-etiqueta para reseñas que cubren varios aspectos.
- Clasificación de correo entrante: etiquetar mensajes en categorías operativas (facturación, incidencia, consulta) en un pipeline local sin enviar datos a un servicio externo.
- Análisis de encuestas abiertas: agrupar respuestas de texto libre en categorías predefinidas para su posterior análisis cuantitativo, ajustando la plantilla de hipótesis al dominio.
- Enrutado en agentes y RAG: usar el clasificador como primer paso para decidir qué herramienta o flujo activar según la intención detectada en la consulta del usuario.
- Despliegue en entornos sin Python: integrar la clasificación en aplicaciones Rust, C++, Go o C# mediante la librería nativa Kjarni, sin necesidad de montar un stack de Python en producción.
- Filtrado previo en pipelines de datos: separar documentos o mensajes relevantes de ruido antes de pasarlos a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `cross-encoder/nli-MiniLM2-L6-H768` para los datos de evaluación, pero no reproduce cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82,1 millones de parámetros en safetensors y un repo de 0,3 GB, la huella en memoria es reducida y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas; por tamano, cualquier GPU con al menos unos pocos GB de memoria libre es suficiente. El modelo está pensado para ejecución local, incluyendo CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (por ejemplo, series RTX 30xx/40xx) e incluso en CPU.
- Opciones de despliegue: librería nativa Kjarni (CLI, Rust, Python, C#, C++23, Go). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo no es un modelo generativo y esos servidores no son el cauce habitual para un cross-encoder NLI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/nli-MiniLM2-L6-H768 | 82,1 M | no disponible | Clasificación zero-shot (NLI cross-encoder) | Apache 2.0 | Hugging Face, empaquetado Kjarni |
| cross-encoder/nli-MiniLM2-L6-H768 | 82,1 M (idénticos) | no disponible | Clasificación zero-shot (NLI cross-encoder) | Apache 2.0 | Hugging Face, transformers |
| cross-encoder/nli-deberta-v3-base | no disponible | no disponible | Clasificación zero-shot (NLI cross-encoder) | no disponible | Hugging Face, transformers |

La diferencia principal frente al checkpoint original es el empaquetado: mismos pesos, misma licencia y mismos resultados, pero con enlaces nativos sin Python. Frente a alternativas como DeBERTa, el modelo MiniLM ofrece un tamano mucho menor a costa de capacidad, si bien no se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- Es un clasificador NLI, no un modelo generativo: no produce texto, no razona en varios pasos y no soporta tool calling.
- La calidad depende fuertemente de la formulación de las etiquetas y de la plantilla de hipótesis; etiquetas ambiguas o solapadas degradan la clasificación.
- Riesgo de sesgos heredados de SNLI y MultiNLI, incluyendo sesgos de género, culturales y de dominio; no se documentan evaluaciones de sesgo en este repositorio.
- Puede asignar puntuaciones altas a etiquetas incorrectas cuando el texto está fuera de la distribución de entrenamiento (alucinación de clasificación).
- La licencia Apache 2.0 permite uso comercial, pero el autor aclara que Kjarni y este alojamiento no están afiliados ni respaldados por el equipo de sentence-transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria independiente.
- La fecha de creación indicada (2026-12-04) debe tratarse con cautela como metadato del repositorio.
- No se incluyen copias ONNX ni OpenVINO, por lo que el despliegue fuera de Kjarni requiere convertir los pesos safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/nli-MiniLM2-L6-H768
- Modelo base original: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Documentación de Kjarni: https://kjarni.ai
- Script de instalación de Kjarni: https://kjarni.ai/install.sh
- Repositorio Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
