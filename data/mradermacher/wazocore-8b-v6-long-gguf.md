# mradermacher/WazoCore-8B-v6-long-GGUF

## Resumen

WazoCore-8B-v6-long es un modelo de lenguaje de 8.153.141.312 parametros (aproximadamente 8,15 mil millones) especializado en traduccion y procesamiento de lenguas africanas de bajos recursos: yoruba (yo), hausa (ha) e igbo (ig), ademas de ingles (en). El modelo original fue desarrollado por el usuario mkbadeniyi, y esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, orientada a su despliegue con llama.cpp y entornos compatibles con GGUF.

La relevancia del modelo radica en su enfoque en lenguas de bajos recursos, un nicho habitualmente desatendido por los grandes modelos multilingues. Incorpora tecnicas de expansion de vocabulario y tokenizacion BPE adaptada, con etiquetas que lo vinculan a la familia Llama 3. El repositorio GGUF ocupa 73,0 GB e incluye 12 variantes de cuantizacion, desde Q2_K (3,4 GB) hasta f16 (16,4 GB), lo que permite desplegarlo en hardware muy diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3, segun etiquetas del repositorio) |
| Parametros totales | 8.153.141.312 (aproximadamente 8,15 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Yoruba (yo), hausa (ha), igbo (ig), ingles (en) |
| Licencia | n-atlas-open-source-research-and-innovation-license (etiquetada como "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base es mkbadeniyi/WazoCore-8B-v6-long, un transformer denso de aproximadamente 8,15 mil millones de parametros asociado a la familia Llama 3 segun las etiquetas del repositorio. Destaca por incorporar expansion de vocabulario y un tokenizador BPE adaptado a las lenguas objetivo (yoruba, hausa e igbo), una tecnica habitual para mejorar la eficiencia de tokenizacion en lenguas de bajos recursos, donde los tokenizadores estandar fragmentan en exceso las palabras.

El dataset referenciado en la model card es google/smol. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La version aqui descrita es una cuantizacion estatica generada por mradermacher a partir del modelo base; existe tambien una variante con cuantizaciones ponderadas/imatrix (i1).

## Capacidades

- Traduccion entre yoruba, hausa, igbo e ingles (pipeline declarado: translation).
- Generacion de texto conversacional en los cuatro idiomas soportados (etiqueta conversational).
- Procesamiento de lenguas africanas de bajos recursos gracias a la expansion de vocabulario y tokenizacion BPE adaptada.
- Inferencia en formato GGUF mediante llama.cpp y entornos compatibles (endpoints_compatible).
- Compatibilidad con la libreria transformers para el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica de documentos oficiales y administrativos entre ingles y yoruba, hausa o igbo: el modelo esta especializado en estas combinaciones linguisticas y su tokenizador adaptado reduce la fragmentacion de palabras, lo que mejora la fidelidad en textos formales.
- Atencion ciudadana multilingue en Nigeria: despliegue en servicios publicos para responder consultas en las tres lenguas locales principales, con el modelo operando en modo conversacional.
- Localizacion de contenido digital: traduccion de interfaces, articulos y material educativo al yoruba, hausa o igbo, aprovechando la cuantizacion Q4_K_M (5,1 GB) para servidores modestos.
- Investigacion en procesamiento de lenguas de bajos recursos: uso del modelo como linea base para experimentos de traduccion y evaluacion de tecnicas de expansion de vocabulario.
- Sistemas de mensajeria y chatbots en comunidades locales: inferencia con llama.cpp en hardware de consumo gracias a las cuantizaciones de 3,4 a 5,9 GB.
- Generacion de subtitulos y transcripciones traducidas para medios en lenguas nigerianas, integrando el modelo en pipelines de procesamiento de texto.
- Prototipado rapido de aplicaciones de traduccion mediante endpoints compatibles con GGUF en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 4 GB para Q2_K (3,4 GB de pesos), 5-6 GB para Q4_K_S/Q4_K_M (4,9-5,1 GB), 7-8 GB para Q6_K (6,8 GB), 9-10 GB para Q8_0 (8,8 GB) y 17-18 GB para f16 (16,4 GB), sumando margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 en consumer para Q4_K_M; RTX 4090 o A100/H100 para Q8_0 y f16 con contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas usando Q4_K_S/Q4_K_M; en tarjetas de 4 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y otros entornos compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WazoCore-8B-v6-long-GGUF | 8,15 B | No disponible | yo, ha, ig, en | n-atlas-open-source-research-and-innovation-license | GGUF |
| Llama 3 8B | 8 B | No disponible en esta ficha | Multilingue (incluye en) | Llama 3 Community License | safetensors, GGUF |
| Modelos especializados en lenguas africanas de 7-8 B | No disponible | No disponible | Variable | Variable | Variable |

La comparativa con alternativas concretas especializadas en lenguas africanas no esta disponible en la informacion proporcionada. Frente a Llama 3 8B, WazoCore-8B-v6-long se distingue por la expansion de vocabulario y tokenizacion BPE adaptada a yoruba, hausa e igbo, mientras que Llama 3 8B no esta especificamente optimizado para estas lenguas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; los modelos entrenados en lenguas de bajos recursos suelen reflejar los sesgos de los corpus disponibles.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 8 B especializado en traduccion, la fidelidad en textos largos o tecnicos debe validarse.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte linguistico se limita a yoruba, hausa, igbo e ingles.
- Restricciones de licencia: la licencia n-atlas-open-source-research-and-innovation-license esta etiquetada como "other"; es necesario revisar sus terminos antes de cualquier uso comercial.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; se recomienda Q4_K_S, Q4_K_M o superiores para produccion. La version GGUF es una cuantizacion de terceros (mradermacher) del modelo base, no el modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WazoCore-8B-v6-long-GGUF
- Modelo base: https://huggingface.co/mkbadeniyi/WazoCore-8B-v6-long
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/WazoCore-8B-v6-long-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#WazoCore-8B-v6-long-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
