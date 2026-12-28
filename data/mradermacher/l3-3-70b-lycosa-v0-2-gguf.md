# mradermacher/L3.3-70B-Lycosa-v0.2-GGUF

## Resumen

L3.3-70B-Lycosa-v0.2-GGUF es la version cuantizada en formato GGUF del modelo L3.3-70B-Lycosa-v0.2, un merge de 70.553.706.560 parametros construido con mergekit sobre la base Llama 3.3 y publicado por el usuario divinetaco. Las cuantizaciones estaticas han sido generadas por mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF para llama.cpp.

El modelo esta etiquetado como conversacional, de uso general y orientado a contenido para adultos (not-for-all-audiences, nsfw), con soporte unicamente para ingles. Al derivar de Llama 3.3 hereda la licencia llama3.3, lo que condiciona su uso comercial.

Su relevancia practica radica en que permite ejecutar un modelo de 70B en hardware con VRAM limitada gracias a las cuantizaciones GGUF disponibles, desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), e incluye variantes compatibles con endpoints y con el ecosistema de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos con mergekit sobre Llama 3.3; detalles internos no disponibles) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (los pesos completos del modelo base estan en formato transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit a partir de modelos basados en Llama 3.3, segun las etiquetas de la model card (mergekit, merge, base_model:divinetaco/L3.3-70B-Lycosa-v0.2). No se especifica el numero de modelos combinados, la tecnica de merge (linear, SLERP, TIES, DARE, etc.) ni los datasets o procesos de entrenamiento.

No se detalla el regimen de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas como decodificacion especulativa o attention lineal. La model card del recolector se limita a describir la cuantizacion estatica de los pesos del modelo original mediante convert_type hf y quantize_version 2, sin informacion adicional sobre el entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (pipeline conversacional declarado en las etiquetas).
- Contenido para adultos, tanto general como explicito (etiquetas nsfw y not-for-all-audiences).
- Razonamiento y conocimiento general heredados de la base Llama 3.3, si bien no se documenta ninguna evaluacion especifica tras el merge.
- Soporte de tool calling, function calling, capacidades de agente y modo de razonamiento con etiquetas think: no documentado en la informacion disponible.
- Capacidades de vision, audio o multimodalidad: no disponibles.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Generacion de texto en ingles desplegada en llama.cpp: las variantes Q4_K_S y Q4_K_M estan marcadas como rapidas y recomendadas, lo que permite servir un modelo de 70B en una estacion de trabajo con 48 GB de VRAM o en Mac con memoria unificada.
- Chat conversacional con contenido para adultos: el modelo esta explicitamente etiquetado como nsfw, por lo que encaja en plataformas de roleplay o ficcion interactiva para adultos en ingles que requieran modelos locales.
- Prototipos de investigadores: sirve para estudiar el comportamiento de merges de 70B cuantizados en distintos niveles (Q2_K a Q8_0) y comparar el impacto de la cuantizacion en la calidad.
- Inferencia local en entornos con privacidad de datos: al ejecutarse en GGUF con llama.cpp, los datos no salen de la maquina, lo que resulta util para experimentacion con contenido sensible.
- Evaluacion de calidad post-merge: comparar las salidas del modelo mergeado con el Llama 3.3 base antes de adoptarlo en produccion, dado que el autor no aporta benchmarks.
- Herramientas de generacion creativa en ingles: relatos, guiones o dialogos, aprovechando el orientacion conversacional y la ausencia de restricciones explicitas de contenido.
- Integracion en pipelines compatibles con endpoints: la etiqueta endpoints_compatible indica que puede exponerse a traves de servidores de inferencia compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano del fichero GGUF, con margen adicional para cache KV y contexto (no documentado):
  - Q2_K: 26,5 GB de fichero; ~28-32 GB de VRAM recomendados.
  - Q3_K_S: 31,0 GB; Q3_K_M: 34,4 GB; Q3_K_L: 37,2 GB.
  - IQ4_XS: 38,4 GB; Q4_K_S: 40,4 GB; Q4_K_M: 42,6 GB.
  - Q5_K_S: 48,8 GB; Q5_K_M: 50,0 GB.
  - Q6_K: 58,0 GB (en dos partes).
  - Q8_0: 75,1 GB (en dos partes).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para Q6_K y Q8_0; dos RTX 4090 (24 GB cada una) o RTX 5090 32 GB para Q2_K y Q3; configuraciones multi-GPU de 48 GB con Q4_K_M.
- En una GPU consumer individual: solo las cuantizaciones mas bajas (Q2_K, ~26,5 GB) caben en una tarjeta de 32 GB (RTX 5090); en una RTX 4090 de 24 GB no cabe ninguna variante sin descarga de capas a RAM o CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints (etiqueta endpoints_compatible); vLLM y TGI no son compatibles de forma directa con GGUF sin conversion.
- Latencia y throughput: no disponible. Los ficheros Q6_K y Q8_0 estan divididos en dos partes (part1of2/part2of2) y requieren concatenacion o carga multi-parte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|---|
| L3.3-70B-Lycosa-v0.2-GGUF (este) | 70,6 B | No disponible | Ingles | llama3.3 | GGUF | No disponible |
| Llama 3.3 70B Instruct (base oficial) | 70 B | No disponible | Multilingue | llama3.3 | Safetensors, GGUF | Publicados por Meta (no verificados aqui) |
| L3.3-70B-Lycosa-v0.2-i1-GGUF (imatrix) | 70,6 B | No disponible | Ingles | llama3.3 | GGUF | No disponible |
| Otros merges Llama 3.3 70B de la comunidad | 70 B | No disponible | Variable | llama3.3 | GGUF | No disponible |

En ausencia de resultados de benchmarks para este modelo, no es posible comparar su rendimiento con el Llama 3.3 base ni con otras alternativas. La principal diferencia verificable es el sesgo tematico (nsfw) y el mayor numero de variantes de cuantizacion frente al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge sobre Llama 3.3 hereda los sesgos de su base, pero tambien los efectos derivados de la fusion y de la cuantizacion, que pueden degradar el razonamiento en las variantes de menor precision (Q2_K, Q3_K).
- Riesgo de alucinacion: no cuantificado; los merges comunitarios no suelen someterse a evaluaciones de veracidad.
- Limitacion de idioma: el modelo solo esta declarado para ingles; el uso en castellano no esta soportado ni evaluado.
- Contexto: la longitud de contexto efectiva no esta documentada, lo que impide recomendar el modelo para tareas de contexto largo.
- Licencia: llama3.3, con restricciones de uso comercial y de distribucion; es necesario revisar la licencia de Llama 3.3 antes de cualquier despliegue en produccion.
- Contenido para adultos: las etiquetas nsfw y not-for-all-audiences implican que el modelo puede generar contenido explicito; requiere moderacion si se expone a usuarios.
- Compatibilidad de inferencia: al ser un GGUF, vLLM y TGI no lo soportan de forma nativa; las variantes Q6_K y Q8_0 estan partidas en dos ficheros, lo que complica la descarga y carga directa.
- Fiabilidad de la cuantizacion: las cuantizaciones IQ-imatrix, consideradas de mayor calidad para el mismo tamano, se publican en un repositorio separado; las de este repositorio son estaticas.
- Documentacion escasa: no hay benchmarks, datos de entrenamiento, pipeline declarado ni informacion sobre el proceso de merge.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/L3.3-70B-Lycosa-v0.2-GGUF
- Modelo base: https://huggingface.co/divinetaco/L3.3-70B-Lycosa-v0.2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/L3.3-70B-Lycosa-v0.2-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#L3.3-70B-Lycosa-v0.2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
