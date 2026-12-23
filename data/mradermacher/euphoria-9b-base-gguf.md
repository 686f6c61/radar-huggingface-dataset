# mradermacher/Euphoria-9B-Base-GGUF

## Resumen

Euphoria-9B-Base-GGUF es la version cuantizada en formato GGUF de Euphoria-9B-Base, un modelo de lenguaje de 8.953.803.264 parametros (~8,95 B) desarrollado por ProjectEuphoria y especializado en escritura creativa mediante entrenamiento continuado (continued pretraining). La cuantizacion la realiza mradermacher, que publica un conjunto de ficheros GGUF listos para su uso en motores de inferencia local como llama.cpp u Ollama.

El modelo parte de un checkpoint base denominado Euphoria-9B-Base y se ha entrenado con el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M, orientado a generacion de texto creativo en ingles. Su relevancia radica en ofrecer una alternativa de ~9 B parametros enfocada especificamente a escritura, con cuantizaciones que van desde 4,0 GB (Q2_K) hasta 18,0 GB (f16), lo que permite ejecutarlo en GPUs de consumo.

Al tratarse de un modelo base cuantizado por un tercero, la informacion publicada se limita a los metadatos de la model card y a la lista de cuantizaciones; no se documentan datos de arquitectura interna, contexto, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo base; detalles internos no publicados) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y mmproj Q8_0 / f16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |
| Tamano del repo | 83,5 GB |
| Modelo base | ProjectEuphoria/Euphoria-9B-Base |
| Dataset de entrenamiento | ProjectEuphoria/Euphoria-Writing-Corpus-70M |
| Descargas / likes | 1.736 descargas / 0 likes |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones de atencion, mecanismo de atencion o si emplea alguna innovacion como atencion lineal o decodificacion especulativa). Los metadatos indican que es un modelo base (base_model: ProjectEuphoria/Euphoria-9B-Base) con 8.953.803.264 parametros y que se ha sometido a continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M, un dataset orientado a escritura creativa.

No consta informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La model card de esta cuantizacion es una plantilla generada por mradermacher que solo documenta el proceso de cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) y la lista de ficheros GGUF disponibles, incluidos suplementos multimodales mmproj (Q8_0 y f16), lo que sugiere que el modelo base podria tener componentes multimodales, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de texto en ingles, con especializacion en escritura creativa (tag creative-writing).
- Capacidad conversacional (tag conversational en los metadatos del Hub).
- Posible soporte multimodal por la presencia de ficheros mmproj (multi-modal supplement) en Q8_0 y f16, aunque no se especifica que modalidades cubre.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, matematicas ni codigo.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo se ha entrenado con un corpus especifico de escritura creativa, por lo que es adecuado para continuar relatos, generar dialogos y producir borradores literarios en ingles.
- Asistencia a escritores y guionistas: puede usarse como motor de autocompletado o generacion de variantes de escenas y descripciones, ejecutandose en local con cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB).
- Prototipado de aplicaciones de escritura creativa: integrable via llama.cpp, Ollama o servidores compatibles con GGUF para construir demos de generacion de texto sin depender de APIs externas.
- Experimentacion academica con continued pretraining: al ser un modelo base, sirve como punto de partida para fine-tuning en dominios literarios o de escritura en ingles.
- Generacion de contenido en entornos con restricciones de privacidad: al poder ejecutarse en local (incluso en GPUs de consumo con Q4_K_S de 5,5 GB), permite procesar textos sin enviarlos a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en calidad y velocidad para tareas de escritura.
- Posible uso multimodal experimental: los ficheros mmproj permitirian, si el modelo base lo soporta, combinaciones de texto e imagen, aunque esta capacidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache):
  - Q2_K: ~4,0 GB
  - Q3_K_S: ~4,4 GB
  - Q3_K_M: ~4,8 GB
  - Q3_K_L: ~5,1 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_S: ~5,5 GB
  - Q4_K_M: ~5,8 GB
  - Q5_K_S: ~6,4 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
  - Suplementos mmproj: ~0,7 GB (Q8_0) y ~1,0 GB (f16)
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_S y Q4_K_M (~5,5-5,8 GB) encajan en GPUs de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) dejando margen para el contexto; Q5 y Q6 requieren 8-10 GB; Q8_0 y f16 requieren GPUs de 12-24 GB (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q5_K_M en GPUs de 8 GB o superiores; Q6_K en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto del modelo, por lo que la comparativa cuantitativa no es posible. A modo orientativo por tamano (~9 B parametros, licencia no disponible):

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Euphoria-9B-Base-GGUF | ~8,95 B | no disponible | no disponible | GGUF |
| Alternativas de ~9 B | no disponible | no disponible | no disponible | no disponible |

No se indican modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base: al ser un checkpoint base (no instruido ni alineado), no cabe esperar comportamiento de asistente ni seguimiento fiable de instrucciones; requiere prompting de continuacion o fine-tuning.
- Solo ingles: el campo language indica exclusivamente en, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base ProjectEuphoria/Euphoria-9B-Base antes de usarlo en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; en tareas factuales el riesgo es alto al no haber datos de alineacion.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S o Q4_K_M como "fast, recommended".
- Contexto desconocido: no se publica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Suplementos mmproj: su presencia sugiere componentes multimodales, pero no se documenta su funcionamiento ni requisitos; deben tratarse como experimentales.
- Sin benchmarks: no hay evidencia publicada de rendimiento que permita comparar con otros modelos de ~9 B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Euphoria-9B-Base-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Euphoria-9B-Base-i1-GGUF
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#Euphoria-9B-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
