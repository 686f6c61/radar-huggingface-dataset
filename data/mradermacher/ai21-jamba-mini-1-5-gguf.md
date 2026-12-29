# mradermacher/AI21-Jamba-Mini-1.5-GGUF

## Resumen

AI21-Jamba-Mini-1.5 es un modelo de lenguaje de arquitectura hibrida Mamba-Transformer con mezcla de expertos (MoE), desarrollado por AI21 Labs. Este repositorio concreto, publicado por mradermacher, ofrece versiones cuantizadas en formato GGUF del modelo original, pensadas para su ejecucion en local con herramientas como llama.cpp u Ollama. El modelo completo cuenta con 51.570.323.328 parametros segun los metadatos del Hub y esta disenado para tareas conversacionales y de generacion de texto en nueve idiomas: ingles, frances, aleman, neerlandes, espanol, portugues, italiano, arabe y hebreo.

La relevancia de esta publicacion radica en que facilita el acceso a un modelo MoE hibrido de gran tamano en entornos con hardware limitado, ofreciendo cuantizaciones desde Q2_K (18,8 GB) hasta Q8_0 (54,9 GB en dos partes). Al estar basado en AI21-Jamba-Mini-1.5, hereda las capacidades del modelo original de AI21 Labs, aunque este repositorio se centra exclusivamente en la distribucion de pesos cuantizados.

La ficha se centra en la informacion disponible en el repositorio y en los metadatos proporcionados; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-Transformer con mezcla de expertos (MoE) |
| Parametros totales | 51.570.323.328 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, fr, de, nl, es, pt, it, ar, he |
| Licencia | jamba-open-model-license (other) |
| Formato de pesos | GGUF (repo base en transformers) |

## Arquitectura y entrenamiento

El modelo base AI21-Jamba-Mini-1.5 emplea una arquitectura hibrida que combina capas Mamba (modelo de espacio de estados) con capas Transformer y una mezcla de expertos (MoE). Esta combinacion busca reducir el coste computacional en contextos largos respecto a un Transformer puro, manteniendo la capacidad de modelado del lenguaje. Los tags del repositorio confirman explicitamente las etiquetas mamba, jamba y moe.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales del modelo original mas alla de la propia arquitectura hibrida MoE. El repositorio de mradermacher no aporta informacion de entrenamiento: es unicamente una conversion a GGUF del modelo ai21labs/AI21-Jamba-Mini-1.5.

## Capacidades

- Generacion de texto conversacional en nueve idiomas (en, fr, de, nl, es, pt, it, ar, he).
- Razonamiento y generacion de codigo: capacidades propias del modelo base, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: si, con soporte declarado para nueve idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local mediante GGUF con llama.cpp u Ollama.

## Casos de uso

- Asistente conversacional multilingue en local: el modelo soporta nueve idiomas y puede desplegarse con cuantizaciones Q4_K_M (31,3 GB) en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, evitando el envio de datos a la nube.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen del entorno, lo que resulta adecuado para sectores regulados.
- Prototipado de aplicaciones de chat: las cuantizaciones Q2_K (18,8 GB) y Q3_K_S (22,4 GB) permiten probar el modelo en GPUs consumer de gama alta o en memoria unificada de Apple Silicon.
- Procesamiento de documentos en espanol y otros idiomas europeos: el soporte declarado de es, fr, de, nl, pt, it lo hace util para tareas de resumen o extraccion en corpus multilingues.
- Evaluacion comparativa de arquitecturas hibridas Mamba-MoE: investigadores pueden medir el rendimiento de una arquitectura hibrida frente a Transformers puros usando las cuantizaciones disponibles.
- Servicio de inferencia autoalojado: mediante endpoints compatibles (el repo incluye la etiqueta endpoints_compatible), puede integrarse en servidores propios para aplicaciones de generacion de texto.
- Experimentacion con cuantizacion: la disponibilidad de once variantes de cuantizacion permite estudiar el compromiso entre calidad y tamano en un modelo MoE hibrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~18,8 GB; Q3_K_S ~22,4 GB; Q4_K_M ~31,3 GB; Q5_K_M ~36,7 GB; Q6_K ~42,4 GB; Q8_0 ~54,9 GB (en dos partes). A estos valores hay que sumar el overhead de contexto KV y buffers de ejecucion.
- GPU recomendadas: para Q4_K_M y superiores, GPUs de 48 GB o configuraciones multi-GPU (A100 80 GB, H100, A6000, RTX A6000). Para cuantizaciones Q2_K/Q3_K_S, GPUs de 24 GB pueden ser insuficientes si el overhead de contexto es alto, por lo que se recomienda validar en cada caso.
- Cabe en consumer GPU: las cuantizaciones mas bajas (Q2_K, 18,8 GB) pueden caber en GPUs de 24 GB (RTX 3090/4090) con contexto reducido; las cuantizaciones Q4 y superiores requieren GPUs profesionales o memoria unificada de Apple Silicon de gran capacidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo base es compatible con transformers y la etiqueta endpoints_compatible sugiere soporte en endpoints tipo TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI21-Jamba-Mini-1.5 (GGUF, este repo) | 51,57 mil millones | no disponible | jamba-open-model-license | GGUF en Hugging Face |
| AI21-Jamba-Mini-1.5 (original) | 51,57 mil millones | no disponible | jamba-open-model-license | Pesos en transformers |
| Alternativas de tamano similar (MoE hibridos) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan metricas especificas en la informacion disponible.
- Limitaciones de contexto o idioma: el contexto maximo no esta indicado; el soporte multilingue se limita a los nueve idiomas declarados (en, fr, de, nl, es, pt, it, ar, he).
- Restricciones de licencia: la licencia es jamba-open-model-license (etiqueta "other"), por lo que es imprescindible revisar el texto completo en el enlace de licencia del modelo base antes de cualquier uso comercial.
- Cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- El repositorio Q8_0 esta dividido en dos partes (part1of2, part2of2) y requiere concatenacion previa al uso.
- Este repositorio es una cuantizacion de terceros (mradermacher), no la publicacion oficial de AI21 Labs; para detalles de arquitectura y entrenamiento conviene consultar el modelo base.
- El tamano del repositorio es de 349,5 GB, lo que exige planificar el almacenamiento antes de descargar todas las variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AI21-Jamba-Mini-1.5-GGUF
- Modelo base: https://huggingface.co/ai21labs/AI21-Jamba-Mini-1.5
- Licencia del modelo base: https://huggingface.co/ai21labs/AI21-Jamba-Mini-1.5/blob/main/LICENSE.txt
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/AI21-Jamba-Mini-1.5-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#AI21-Jamba-Mini-1.5-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
