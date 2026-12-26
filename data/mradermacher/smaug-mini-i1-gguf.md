# mradermacher/Smaug-Mini-i1-GGUF

## Resumen

Smaug-Mini-i1-GGUF es la colección de cuantizaciones GGUF del modelo abacusai/Smaug-Mini, publicada por mradermacher el 23 de diciembre de 2026. El modelo original lo desarrolla Abacus.AI y está etiquetado en el Hub como "agentic" y "smaug", lo que indica un enfoque hacia tareas de agentes y conversación multi-turno en inglés.

El repo pesa 311,1 GB e incluye 24 variantes de cuantización (desde i1-IQ1_S de 7,9 GB hasta i1-Q6_K de 22,6 GB), más el fichero imatrix usado para generarlas. Los metadatos del Hub indican 27.320.697.856 parámetros en los pesos completos (≈27,3B), sin indicar si es un modelo denso o MoE ni parámetros activos. La model card advierte explícitamente de que Smaug-Mini es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático de cuantizaciones (mradermacher/Smaug-Mini-GGUF), no en este repo i1.

Es relevante ahora porque ofrece versiones de baja precisión (Q4_K_M de 17,1 GB, Q4_K_S de 16,0 GB) que permiten ejecutar un modelo de 27B con capacidades de agente y multimodalidad en hardware de consumo mediante llama.cpp, sin esperar a cuantizaciones oficiales del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base abacusai/Smaug-Mini; etiquetado como agentic y vision) |
| Parametros totales | 27.320.697.856 (≈27,3B segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); modelo base abacusai/Smaug-Mini en formato original no especificado |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas, contexto de entrenamiento) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas. Los tags del Hub indican transformers, agentic, smaug y abacusai, y la model card de la cuantizacion senala que el modelo es de vision y que los ficheros mmproj, si existen, residen en el repositorio estatico mradermacher/Smaug-Mini-GGUF.

La aportacion de este repositorio es exclusivamente la cuantizacion con i-matrix (imatrix) generada por mradermacher, que produce variantes i1 con mejor calidad por bit en rangos bajos (IQ2, IQ3, IQ4) que las cuantizaciones estaticas. El repo incluye el fichero imatrix.gguf (0,1 GB) para crear cuantizaciones propias.

## Capacidades

- Generacion de texto conversacional: etiquetado como "conversational" y "agentic" en el Hub.
- Uso en agentes: los tags agentic y smaug apuntan a flujos multi-paso y agentes conversacionales, aunque no se documentan capacidades concretas de tool calling o function calling.
- Vision: la model card indica que el modelo base es un modelo de vision; los ficheros mmproj, si existen, estan en el repositorio estatico.
- Ingles como unico idioma declarado (language: en).
- Capacidades de razonamiento, codigo, matematicas, audio o modo thinking: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes conversacionales multi-turno en ingles: los tags agentic y smaug sugieren un uso orientado a flujos de agente; la variante Q4_K_M (17,1 GB) permite desplegarlo en una RTX 4090 para prototipado de agentes. La longitud de contexto no esta documentada, por lo que el diseno debe validarse en produccion.
- Inferencia local en hardware de consumo: la version i1-Q4_K_S (16,0 GB) o i1-IQ4_XS (15,7 GB) cabe en GPUs de 24 GB ejecutando llama.cpp, util para entornos sin acceso a nube.
- Procesamiento visual: si el usuario dispone de los mmproj del repositorio estatico, el modelo puede utilizarse para tareas de comprension de imagen, aunque las capacidades concretas no estan documentadas.
- Entornos de investigacion con presupuesto de VRAM reducido: las variantes IQ2 (9,1-10,7 GB) y IQ3 (11,8-13,8 GB) permiten experimentar con un modelo de 27B en GPUs de 12-16 GB, asumiendo perdida de calidad.
- Cuantizacion propia: el fichero imatrix.gguf (0,1 GB) permite a desarrolladores generar cuantizaciones GGUF personalizadas con las herramientas de llama.cpp para ajustar el equilibrio tamano-calidad.
- Generacion de texto en ingles en pipelines CI/CD: el formato GGUF es compatible con llama.cpp y Ollama, lo que facilita su inclusion en scripts y flujos de validacion automatizada, aunque sin datos de latencia publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas margen para cache KV y activaciones. Q4_K_M (17,1 GB) requiere en torno a 18-20 GB; Q4_K_S (16,0 GB) en torno a 17-19 GB; Q6_K (22,6 GB) en torno a 24-26 GB; las variantes IQ2 (9,1-10,7 GB) en torno a 10-12 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para las variantes Q5/Q6 y contexto largo; RTX 4090 (24 GB) para Q4_K_M, Q4_1, Q5_K_S con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (Q4_K_M, Q4_1), RTX 4080 (16 GB, Q4_K_S o IQ4_XS justo) y GPUs de 12 GB con variantes IQ2/IQ3.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), con endpoints compatibles indicados en los tags del Hub. vLLM y TGI no estan documentados para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado datos de modelos comparables en la informacion disponible. La unica comparacion posible es con las cuantizaciones estaticas del mismo modelo en mradermacher/Smaug-Mini-GGUF, donde las variantes i1 del presente repositorio suelen ofrecer mejor calidad por bit en IQ2/IQ3/IQ4.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Mini-i1-GGUF (este) | ≈27,3B | no disponible | apache-2.0 | GGUF (i1, imatrix) | Hugging Face |
| Smaug-Mini-GGUF (estaticas) | ≈27,3B | no disponible | apache-2.0 | GGUF (estaticas + mmproj) | Hugging Face |
| abacusai/Smaug-Mini | ≈27,3B | no disponible | apache-2.0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: el campo language del modelo base es en, sin soporte multilingue documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- Las variantes IQ1 e IQ2 tienen calidad muy degradada segun la propia model card ("for the desperate", "very low quality"), no recomendadas para produccion.
- Licencia apache-2.0 del modelo base, apta para uso comercial, pero se debe verificar en abacusai/Smaug-Mini los terminos concretos.
- Vision incompleta en este repo: si se necesita multimodalidad, los mmproj deben descargarse del repositorio estatico mradermacher/Smaug-Mini-GGUF, no de este.
- Faltan especificaciones clave (contexto, arquitectura, parametros activos, capacidades de tool calling), lo que limita la planificacion de despliegue en produccion.
- El repo ocupa 311,1 GB en total; no es necesario descargarlo completo, basta con el fichero de la variante elegida.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Smaug-Mini-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Smaug-Mini-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Mini
- Pagina de overview de mradermacher para este modelo: https://hf.tst.eu/model#Smaug-Mini-i1-GGUF
- Peticiones y FAQ de cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
