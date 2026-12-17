# mradermacher/ThoxRole-125M-GGUF

## Resumen

ThoxRole-125M-GGUF es la version cuantizada en formato GGUF del modelo ThoxRole-125M, desarrollado por Thox-ai y convertida por mradermacher. Se trata de un modelo de lenguaje de 123,5 millones de parametros, etiquetado por sus autores como orientado a dispositivos locales y entornos edge (tags "on-device", "edge", "local-first"), con licencia Apache 2.0 y soporte exclusivo para ingles.

El modelo base esta pensado para ejecutarse en hardware modesto, incluyendo dispositivos de consumo y entornos embebidos, gracias a su tamano reducido. Esta version GGUF facilita su despliegue con herramientas como llama.cpp u Ollama, ofreciendo cuantizaciones desde Q2_K hasta f16, con pesos que ocupan entre 0,2 y 0,3 GB.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo de nicho para inferencia local en ingles, con requisitos de hardware minimos. No obstante, la informacion publica disponible es muy limitada: no se detallan arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 123.587.328 (aprox. 125M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Thox-ai/ThoxRole-125M en la documentacion disponible. Los metadatos del Hub indican que es un modelo de transformers con 123.587.328 parametros, pero no se especifica si emplea un transformer estandar, atencion lineal u otra variante.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card de esta version GGUF es una plantilla generica de cuantizacion de mradermacher y no aporta detalles sobre el entrenamiento del modelo original.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Inferencia local en dispositivos edge y hardware de consumo, segun los tags del modelo ("on-device", "edge", "local-first").
- Compatibilidad con el ecosistema GGUF: llama.cpp, Ollama y otras herramientas que consumen este formato.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades multimodales.

## Casos de uso

- Prototipado local de asistentes de texto en ingles: el modelo puede ejecutarse en un portatil o mini-PC sin GPU dedicada gracias a sus 125M de parametros y cuantizaciones de ~0,2 GB, lo que permite iterar rapidamente en desarrollos de NLP.
- Clasificacion y etiquetado de texto en pipelines embebidos: su tamano minimo lo hace apto para tareas de procesamiento de lenguaje en dispositivos con recursos limitados, como Raspberry Pi o sistemas IoT.
- Generacion de respuestas cortas en aplicaciones offline: en escenarios sin conexion a internet, el modelo puede servir como generador de texto basico para formularios, plantillas o mensajes predefinidos.
- Educacion y experimentacion con modelos de lenguaje: util para investigadores que quieran estudiar el comportamiento de modelos pequenos en formato GGUF y comparar cuantizaciones sin requerir infraestructura cloud.
- Pruebas de integracion con Ollama y llama.cpp: sirve como banco de pruebas para validar pipelines de despliegue local antes de escalar a modelos mayores.
- Filtrado o preprocesamiento de texto en aplicaciones de bajo consumo: puede emplearse para tareas auxiliares (resumenes muy breves, reformulacion simple) en sistemas donde un modelo mayor seria inviable por latencia o memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 y 0,3 GB segun cuantizacion (Q2_K a f16), mas el overhead del runtime (llama.cpp u Ollama), tipicamente inferior a 1 GB en total.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o GPUs integradas, y en CPUs modernas con pocos GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card menciona explicitamente Ollama entre los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas como SmolLM-135M, Qwen2.5-0.5B o Gemma-2B. Se indica "no disponible" para la comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| ThoxRole-125M | 123,6M | no disponible | Apache 2.0 | Si |
| SmolLM-135M | 135M | no disponible en esta ficha | Apache 2.0 | Si (comunidad) |
| Qwen2.5-0.5B | 0,5B | no disponible en esta ficha | Apache 2.0 | Si (comunidad) |

Nota: los datos de los modelos comparados no provienen de la informacion proporcionada para esta ficha y se incluyen solo como referencia de categoria; verificar en sus respectivas model cards.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Tamano muy reducido (125M), lo que implica baja calidad en tareas complejas de razonamiento, codigo o matematicas.
- Riesgo elevado de alucinacion y de respuestas incoherentes en contextos largos o prompts complejos.
- No se documenta la longitud de contexto; asumir contextos cortos por el tipo de modelo.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), no hay informacion sobre los datos de entrenamiento del modelo base, lo que puede plantear dudas sobre procedencia de datos.
- La model card de esta version GGUF es generica y no aporta garantias de calidad; se recomienda validar el modelo en el caso de uso concreto antes de produccion.
- No hay benchmarks publicados que respalden el rendimiento del modelo.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/ThoxRole-125M-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxRole-125M
- Version i1 (quants ponderados/imatrix): https://huggingface.co/mradermacher/ThoxRole-125M-i1-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#ThoxRole-125M-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
