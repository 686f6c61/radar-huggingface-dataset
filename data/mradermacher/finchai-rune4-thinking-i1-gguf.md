# mradermacher/FinchAI-Rune4-Thinking-i1-GGUF

## Resumen

FinchAI-Rune4-Thinking-i1-GGUF es una cuantizacion GGUF del modelo FinchAI-Rune4-Thinking, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos open source para inferencia local. El modelo original lo desarrolla el autor identificado como whcl412 y esta etiquetado como un modelo de la familia qwen3.5 orientado a razonamiento, tool calling y uso como asistente local. El repositorio contiene unicamente pesos cuantizados en formato GGUF con tecnicas i1 (imatrix) y static, no los pesos originales en precision completa.

El modelo base cuenta con 4.205.751.296 parametros segun los datos de safetensors, lo que lo situa en la categoria de modelos de aproximadamente 4B, un tamano adecuado para ejecucion en GPU de consumo. La model card indica que se trata de un modelo de vision, con ficheros mmproj (si existen) alojados en el repositorio estatico complementario. Los idiomas declarados son chino (zh) e ingles (en).

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de razonamiento y agentes en hardware modesto, con un abanico amplio de cuantizaciones que van desde 1,6 GB (IQ1_S) hasta 3,6 GB (Q6_K), lo que permite ajustar el equilibrio entre calidad y recursos. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5; presumiblemente transformer, sin confirmar) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones static en repositorio separado |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Las etiquetas indican que pertenece a la familia qwen3.5, lo que sugiere una arquitectura transformer con soporte para tool calling y modo de razonamiento, pero no se confirma el tipo exacto (denso o MoE), el numero de capas, la dimension oculta ni el mecanismo de atencion. El recuento de parametros de 4,2B apunta a un modelo denso de tamano compacto.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. La model card unicamente menciona las etiquetas reasoning, tool-calling, agent y local-assistant, lo que indica que el modelo fue afinado para tareas de razonamiento multi-paso y uso de herramientas, pero sin especificar la metodologia. La cuantizacion i1 utiliza ficheros imatrix generados a partir de datos de calibracion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun la etiqueta reasoning.
- Soporte de tool calling / function calling, segun la etiqueta tool-calling.
- Uso como agente en flujos multi-paso, segun la etiqueta agent.
- Orientado a asistente local (local-assistant), pensado para despliegue en hardware propio.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision; los ficheros mmproj, si existen, estarian en el repositorio estatico.
- Multilingue limitado a chino e ingles.
- Modo de razonamiento (thinking), coherente con el sufijo Thinking del nombre y las etiquetas; la model card no detalla el formato de las etiquetas think.

## Casos de uso

- Asistente local de escritorio: el modelo, con 4,2B parametros y cuantizaciones de 2,7-3,2 GB, puede ejecutarse en un portatil con GPU integrada o CPU mediante llama.cpp u Ollama, ofreciendo un asistente conversacional sin conexion.
- Automatizacion de agentes con tool calling: al soportar function calling, puede integrarse en pipelines que consulten APIs, bases de datos o sistemas de ficheros, encadenando llamadas en varios pasos.
- Razonamiento sobre documentos en chino e ingles: su soporte bilingue permite resumir, clasificar y extraer informacion de textos en ambos idiomas en entornos locales.
- Prototipado rapido de aplicaciones de IA: la licencia Apache 2.0 y el tamano reducido facilitan experimentar en entornos de desarrollo sin costes de API.
- Procesamiento de imagenes en local: si se dispone del fichero mmproj del repositorio estatico, puede realizar tareas de descripcion o extraccion de informacion de imagenes en un equipo personal.
- Educacion e investigacion: util para estudiar el comportamiento de modelos de razonamiento compactos y comparar el efecto de distintas cuantizaciones i1 sobre la calidad.
- Despliegue en edge o entornos con recursos limitados: las variantes IQ2 e IQ3 (1,7-2,3 GB) permiten ejecucion en dispositivos con poca memoria, a costa de menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Las variantes IQ1_S e IQ1_M ocupan unos 1,6 GB; IQ2 en torno a 1,7-1,9 GB; IQ3 entre 2,1 y 2,3 GB; Q4 entre 2,7 y 2,9 GB; Q5 entre 3,1 y 3,2 GB; Q6_K 3,6 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4 y Q5 con contexto moderado; RTX 3060, RTX 4060, RTX 4070 o superiores son adecuadas. Para Q6_K se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas, e incluso en CPU con llama.cpp para las variantes mas pequenas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y endpoints_compatible segun las etiquetas.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FinchAI-Rune4-Thinking-i1-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF | Razonamiento, tool calling, vision, zh/en |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Mayor capacidad, requiere mas VRAM |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | 9B | no disponible | no disponible | GGUF | Tamano intermedio, sin censura |

La comparativa se limita a modelos del mismo publicador de cuantizaciones, ya que no se dispone de datos de rendimiento del modelo base ni de alternativas directas de 4B con las mismas capacidades en la informacion proporcionada. No se dispone de resultados de benchmarks para comparar calidad.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fiabilidad.
- El soporte de idiomas se limita a chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no esta especificada, lo que impide planificar casos de uso con ventanas largas.
- Las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte que IQ1 es "for the desperate" y Q2_K_S es de "very low quality".
- Aunque la licencia es Apache 2.0, conviene verificar que el modelo base respeta dicha licencia y que no impone restricciones adicionales.
- Al ser una cuantizacion de terceros, no existe garantia de fidelidad respecto al modelo original; para produccion se recomienda validar con el modelo base en precision completa.
- La model card no documenta el formato exacto de las etiquetas think ni las plantillas de chat, lo que puede requerir ajustes en el runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/FinchAI-Rune4-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/whcl412/FinchAI-Rune4-Thinking
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/FinchAI-Rune4-Thinking-GGUF
- Pagina de descargas del publicador: https://hf.tst.eu/model#FinchAI-Rune4-Thinking-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- Referencia sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
