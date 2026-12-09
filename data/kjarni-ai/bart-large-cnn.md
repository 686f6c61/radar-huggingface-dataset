# kjarni-ai/bart-large-cnn

## Resumen

`kjarni-ai/bart-large-cnn` es una redistribución sin cambios del modelo `facebook/bart-large-cnn` de Facebook AI, publicada por kjarni-ai para que pueda ejecutarse localmente a través de la librería Kjarni. El modelo original es un transformer encoder-decoder de tipo BART especializado en resumen extractivo-abstraactivo de texto periodístico en inglés, afinado sobre el dataset CNN/DailyMail. Esta versión no modifica pesos ni tokenizador: se limita a ofrecer los pesos en formato safetensors empaquetados para el runtime nativo de Kjarni.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de resumen ampliamente utilizado y con licencia MIT, lo que lo hace apto para uso comercial sin restricciones adicionales. Por otro, ilustra una tendencia creciente: la distribución de modelos clásicos de NLP a través de runtimes nativos (Rust, C++, C#, Go) que eliminan la dependencia de Python, PyTorch u ONNX Runtime, reduciendo el peso del despliegue en producción.

El modelo cuenta con 406.290.432 parámetros totales (unos 406 M) y un tamaño de repositorio de 1,6 GB. Está pensado exclusivamente para inglés y para la tarea de resumen de noticias, no como modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, seq2seq) |
| Parametros totales | 406.290.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (límite estándar de BART; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | summarization |
| Modelo base | facebook/bart-large-cnn |
| Libreria | kjarni |
| Tamano del repo | 1,6 GB |
| Dataset de ajuste | cnn_dailymail |

## Arquitectura y entrenamiento

BART es un transformer encoder-decoder con arquitectura seq2seq, preentrenado con un objetivo de denoising (corrupción y reconstrucción de texto) y afinado posteriormente para resumen abstractivo sobre el dataset CNN/DailyMail. El modelo `bart-large-cnn` original fue desarrollado por Facebook AI y descrito en el paper arXiv:1910.13461 ("BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension"). Esta redistribución de kjarni-ai mantiene los pesos íntegros del modelo base y no aporta entrenamiento adicional ni cambios en la arquitectura.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición completa del dataset más allá de CNN/DailyMail, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que el modelo es "unchanged" respecto a `facebook/bart-large-cnn`, por lo que las características técnicas son las del modelo original.

## Capacidades

- Generación de resúmenes abstractivos de texto periodístico en inglés.
- Procesamiento de artículos de noticias de longitud moderada (hasta el límite de contexto del modelo).
- Ejecución local sin dependencias de Python, PyTorch, ONNX Runtime ni servidor, gracias al runtime nativo de Kjarni.
- Disponibilidad de API en múltiples lenguajes: línea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Resumen automático de noticias en redacciones: el modelo puede condensar artículos periodísticos en inglés en pocas frases, integrándose en un pipeline editorial para generar sumarios previos a la revisión humana.
- Generación de resúmenes en aplicaciones de lectura: agregadores de noticias o lectores RSS pueden usar el modelo para mostrar un resumen de cada artículo antes de que el usuario decida abrirlo.
- Procesamiento por lotes de boletines y comunicados: empresas con documentación en inglés pueden resumir comunicados de prensa o boletines internos de forma local, sin enviar datos a servicios en la nube.
- Integración en aplicaciones de escritorio o móviles nativas: al ejecutarse a través de librerías nativas (Rust, C++, C#, Go), el modelo puede embeberse en aplicaciones sin runtime de Python, reduciendo el tamaño del despliegue.
- Moderación y triaje de contenido: resumir grandes volúmenes de texto entrante para que revisores humanos puedan priorizar qué leer completo.
- Investigación en NLP: servir como línea base reproducible para experimentos de resumen abstractivo, al estar disponible con licencia MIT y pesos en safetensors.
- Generación de metadatos y descripciones cortas: a partir de un texto largo en inglés, producir un titular o descripción breve para catálogos, bases de datos documentales o sistemas de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de kjarni-ai no incluye métricas de ROUGE ni comparaciones cuantitativas. El modelo base `facebook/bart-large-cnn` cuenta con resultados publicados en su model card original (no reproducidos aquí por no estar en la información proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 406 M parámetros; en fp32 ocupa aproximadamente 1,6 GB de pesos, por lo que la inferencia requiere del orden de 2-4 GB de VRAM según el lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: el modelo está empaquetado para el runtime Kjarni (línea de comandos, Python, Rust, C#, C++, Go). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/bart-large-cnn | 406 M | 1024 (BART estándar) | MIT | Hugging Face (runtime Kjarni) | Redistribución sin cambios de facebook/bart-large-cnn |
| facebook/bart-large-cnn | 406 M | 1024 | MIT | Hugging Face (transformers) | Modelo original, requiere PyTorch/transformers |
| google/pegasus-cnn_dailymail | ~568 M | 1024 | Apache 2.0 | Hugging Face | Alternativa especializada en resumen, resultados ROUGE competitivos en CNN/DailyMail |
| facebook/bart-base | ~139 M | 1024 | MIT | Hugging Face | Versión más pequeña de BART, menor calidad de resumen pero menor coste computacional |

La comparativa se limita a modelos de la misma categoría (resumen abstractivo en inglés). No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas de ROUGE entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre CNN/DailyMail, el modelo hereda los sesgos presentes en noticias en inglés de medios occidentales; puede reflejar estereotipos de género, raza o nacionalidad presentes en el corpus.
- Riesgo de alucinación: como modelo generativo seq2seq, puede introducir información no presente en el texto original, especialmente en artículos largos o con estructuras atípicas.
- Limitaciones de contexto: la ventana de contexto de BART es de 1024 tokens; artículos más largos deben truncarse o dividirse, lo que puede degradar la calidad del resumen.
- Limitaciones de idioma: el modelo solo soporta inglés; no debe usarse con textos en castellano u otros idiomas sin un ajuste previo.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones adicionales, pero el usuario debe verificar las condiciones del modelo base original y del dataset CNN/DailyMail si redistribuye derivados.
- Caveat para producción: la model card no documenta el comportamiento en dominios distintos al periodístico (texto técnico, legal, médico), por lo que su uso fuera de noticias requiere validación empírica.
- Dependencia del runtime Kjarni: el modelo está empaquetado para esa librería; fuera de ella, debe usarse el modelo base `facebook/bart-large-cnn` con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/bart-large-cnn
- Modelo base: https://huggingface.co/facebook/bart-large-cnn
- Paper BART: https://arxiv.org/abs/1910.13461
- Sitio de Kjarni: https://kjarni.ai
- Repositorio Kjarni (GitHub): https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Documentación de instalación de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Paquete Python Kjarni: https://pypi.org/project/kjarni/
- Paquete Go Kjarni: https://github.com/kjarni-ai/kjarni-go
