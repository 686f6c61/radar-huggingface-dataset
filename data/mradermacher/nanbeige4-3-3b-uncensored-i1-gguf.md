# mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B-Uncensored, publicada por el usuario mradermacher. El modelo original, desarrollado por master-is-six, es una variante "abliterated" (sin censura) del Nanbeige4.3-3B, un transformer de 3.000 millones de parametros con arquitectura de tipo "looped transformer" y una ventana de contexto declarada de 512k tokens, orientado a despliegue en dispositivos de borde (edge-ai).

La relevancia de esta ficha radica en dos factores. Primero, el modelo base emplea una arquitectura poco comun (looped transformer) que reutiliza bloques de atencion en bucle, lo que puede mejorar la eficiencia computacional frente a un transformer convencional del mismo tamano. Segundo, la variante "uncensored" ha sido sometida a un proceso de abliteration que elimina los mecanismos de rechazo, lo que la hace adecuada para investigacion sobre alineamiento y para aplicaciones donde el filtrado de contenido resulta contraproducente, pero tambien conlleva riesgos importantes de uso.

Esta publicacion concreta no contiene los pesos completos en safetensors, sino exclusivamente cuantizaciones GGUF generadas con imatrix (importancia matricial), pensadas para su uso con llama.cpp y herramientas compatibles. El repositorio tiene un tamano declarado de 0.0 GB y, en el momento de la consulta, no registra descargas ni likes, lo que sugiere una publicacion muy reciente o de escasa difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con reutilizacion de bloques en bucle) |
| Parametros totales | 3B (segun nombre y tags); el campo safetensors del repo indica 1.421.266, dato no coherente con el nombre y probablemente correspondiente a los tensores del archivo imatrix |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512k tokens (declarado en tags) |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base esta en transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3.000 millones de parametros con una arquitectura descrita como "looped transformer", en la que los bloques de atencion y feed-forward se reutilizan en varios ciclos. Esta aproximacion busca aumentar la profundidad efectiva de la red sin incrementar proporcionalmente el numero de parametros, lo que resulta atractivo para despliegue en dispositivos con recursos limitados. La ventana de contexto declarada de 512k tokens es notablemente amplia para un modelo de este tamano, aunque no se dispone de informacion sobre la tecnica exacta de extension de contexto empleada (RoPE scaling, atencion lineal u otras).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento en el modelo original. La variante "Uncensored" ha sido sometida a abliteration, un proceso que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo con comportamiento "zero-refusal" y "dual-mode-uncensored" segun los tags del autor. Esta publicacion de mradermacher se limita a generar cuantizaciones GGUF ponderadas con imatrix a partir de los pesos del modelo base, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de multiples pasos y conversacion multi-turno gracias a la ventana de contexto extendida (512k tokens declarados).
- Comportamiento sin censura ("zero-refusal"): el modelo no aplica rechazos por defecto ante peticiones sensibles, segun los tags del autor.
- Modo dual ("dual-mode-uncensored"): segun la nomenclatura del autor, el modelo puede operar en dos modos de comportamiento, aunque no se detalla su funcionamiento.
- Adecuado para despliegue en edge-ai por su tamano reducido (3B) y su disponibilidad en cuantizaciones de baja precision (hasta IQ1_M).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparandolo con la version original no abliterated.
- Despliegue en dispositivos de borde: con 3B parametros y cuantizaciones desde IQ1_M, el modelo puede ejecutarse en moviles, Raspberry Pi o mini-PC sin GPU dedicada, usando llama.cpp u Ollama.
- Procesamiento de documentos largos en ingles o chino: la ventana de 512k tokens permite resumir o extraer informacion de contratos, informes o libros completos en una sola pasada, aunque la calidad en contextos extremos debe validarse empiricamente.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido editorial donde los rechazos del modelo base resultan indeseables, siempre con supervision humana y cumplimiento legal.
- Prototipado rapido de asistentes conversacionales: su tamano reducido permite iterar rapidamente en local antes de escalar a modelos mayores, con coste de hardware minimo.
- Traduccion y asistencia bilingue ingles-chino: aunque no esta especializado en traduccion, el soporte nativo de ambos idiomas lo hace util para tareas de reescritura, resumen o adaptacion de contenido entre estas dos lenguas.
- Analisis de logs o codigo en entornos aislados: al poder ejecutarse totalmente offline en GGUF, es adecuado para procesar datos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (3B parametros): aproximadamente 2-3 GB en Q4_K_M, 4-5 GB en Q6_K, 6-7 GB en Q8 equivalente, y menos de 1,5 GB en cuantizaciones IQ1/IQ2.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para cuantizaciones altas con contexto largo; A100/H100 no son necesarias para un modelo de este tamano y solo se justificarian para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; tambien en CPU pura mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa, un modelo de 3B en Q4 puede alcanzar decenas de tokens por segundo en GPU de consumo y entre 5 y 15 tokens por segundo en CPU moderna, pero estos valores no han sido medidos para esta publicacion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (esta ficha) | 3B | 512k (declarado) | Apache 2.0 | GGUF (i1) | Looped transformer, abliterated, en/zh |
| Qwen2.5-3B | 3B | 32k (128k en variantes) | Apache 2.0 (mayoria) | safetensors, GGUF | Transformer convencional, multilingue amplio |
| Llama-3.2-3B | 3B | 128k | Llama 3.2 Community License | safetensors, GGUF | Transformer convencional, en/fr/de/es entre otros |
| Phi-3-mini | 3.8B | 128k | MIT | safetensors, GGUF | Transformer convencional, orientado a razonamiento |

La comparativa se basa en caracteristicas publicas de estos modelos; no se dispone de resultados de benchmarks del Nanbeige4.3-3B-Uncensored que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que el rendimiento real es desconocido y debe validarse antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo de 3B, la tasa de alucinacion en tareas factuales o de razonamiento complejo es previsiblemente alta; no se han publicado evaluaciones al respecto.
- Comportamiento sin censura: la abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o inexacto sin advertencia. Es responsabilidad del desplegador implementar filtros externos y cumplir la legislacion aplicable.
- Idiomas limitados: solo ingles y chino; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Contexto de 512k no verificado: la ventana declarada es muy superior a la de modelos comparables del mismo tamano; la calidad de atencion en contextos extremos no ha sido validada y podria degradarse.
- Datos incoherentes en el repo: el campo de parametros safetensors (1.421.266) no coincide con el nombre del modelo (3B), lo que sugiere que dicho campo corresponde al archivo imatrix y no a los pesos del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la variante uncensored podrian estar sujetos a las condiciones del modelo original de Nanbeige; conviene verificar la cadena de licencias antes de un despliegue comercial.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Formato exclusivamente GGUF: no se incluyen pesos en safetensors en esta publicacion, lo que limita el uso con frameworks que no soporten GGUF (por ejemplo, entrenamiento o fine-tuning con transformers).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
