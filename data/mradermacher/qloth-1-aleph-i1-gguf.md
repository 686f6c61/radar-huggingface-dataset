# mradermacher/Qloth-1-Aleph-i1-GGUF

## Resumen

Qloth-1-Aleph-i1-GGUF es el repositorio de cuantizaciones GGUF, generadas con el método imatrix i1 por el usuario mradermacher, del modelo base twinfox-productions/Qloth-1-Aleph. El modelo original es un transformer de arquitectura MoE etiquetado como gemma4, con 25.233.142.046 parámetros totales según los metadatos del Hub, orientado a generación de texto conversacional con especial énfasis en japonés, código y razonamiento.

El repositorio ofrece un abanico muy amplio de cuantizaciones, desde i1-IQ1_S (8,4 GB) hasta i1-Q6_K (22,7 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. La relevancia práctica reside en que, por debajo de los 17 GB en las variantes i1-Q4_K_S e i1-Q4_K_M, el modelo puede ejecutarse en una única GPU de 24 GB o incluso en configuraciones con offload parcial a CPU.

La licencia declarada en el repositorio es Apache 2.0, aunque la model card enlaza la licencia de Gemma 4 de Google, lo que introduce una ambigüedad que conviene verificar antes de un uso comercial en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta gemma4; familia Gemma 4) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ja, en, multilingüe |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base Qloth-1-Aleph emplea una arquitectura MoE (mixture of experts) dentro de la familia Gemma 4, según las etiquetas del repositorio. Cuenta con 25.233.142.046 parámetros totales, aunque no se detalla el número de parámetros activos por token ni la configuración de expertos. Se desconoce la longitud de contexto nativa, el número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de alineación como RLHF o DPO.

Las cuantizaciones publicadas en este repositorio son de tipo i1 con imatrix, es decir, cuantizaciones ponderadas mediante una matriz de importancia calculada por mradermacher. Esto permite obtener variantes de baja precisión (IQ1, IQ2, IQ3) con pérdida de calidad más controlada que las cuantizaciones estáticas equivalentes. El repositorio incluye también el fichero imatrix.gguf (0,2 GB) para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional y de tipo chat, según la etiqueta "conversational".
- Razonamiento y code generation, según las etiquetas "reasoning" y "coding" del repositorio.
- Soporte multilingüe con especialización en japonés e inglés.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidad de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en japonés: el modelo está etiquetado como especializado en ja y en conversación, por lo que resulta adecuado para chats multi-turno destinados a usuarios japoneses.
- Generación y revisión de código: las etiquetas "coding" y "reasoning" indican que el modelo base está orientado a tareas de programación, utilizable para autocompletado, revisión o generación de tests.
- Asistente de desarrollo local en GPU de consumo: la variante i1-Q4_K_S (15,6 GB) o i1-Q4_K_M (16,9 GB) cabe en una GPU de 24 GB y permite ejecutar un modelo MoE de 25B sin servidores dedicados.
- Chatbots bilingües ja/en en producción autoalojada: el soporte multilingüe con japonés e inglés permite atender usuarios de ambos idiomas con un único modelo.
- Prototipado e investigación con hardware limitado: las variantes IQ2 (9,4–10,5 GB) e IQ3 (11,4–13,9 GB) permiten experimentar con un MoE de 25B en GPUs de 12–16 GB.
- Despliegue en entornos con restricciones de memoria mediante llama.cpp u Ollama, gracias al formato GGUF y a la amplia gama de tamaños disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: aproximadamente 8,4 GB en IQ1_S, 12–14 GB en IQ3, 15–17 GB en Q4_K y 22,7 GB en Q6_K. Hay que añadir la memoria para la ventana de contexto y el KV cache.
- Cabe en GPU de consumo: las variantes hasta Q4_K_M (16,9 GB) encajan en una RTX 3090/4090 de 24 GB; las variantes IQ2 e IQ3 pueden ejecutarse en GPUs de 12–16 GB.
- GPUs recomendadas: RTX 4090/3090 para cuantizaciones Q4, A100/H100 o GPUs de 40–80 GB para cuantizaciones Q5/Q6 y contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui y otros runtimes compatibles con GGUF. No se indica compatibilidad explícita con vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qloth-1-Aleph-i1-GGUF | 25.233.142.046 | no disponible | Apache 2.0 (¡verificar licencia Gemma 4!) | GGUF (i1) | MoE gemma4, foco ja/en, código y razonamiento |
| Qloth-1-Aleph (base) | 25.233.142.046 | no disponible | Apache 2.0 | safetensors/transformers | Modelo original sin cuantizar |
| Qloth-1-Aleph-GGUF (mradermacher) | 25.233.142.046 | no disponible | Apache 2.0 | GGUF (estático) | Cuantizaciones estáticas sin imatrix |

No se han proporcionado datos de otros modelos comparables de la misma categoría (MoE de ~25B) en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto; no se han publicado datos de benchmarks que permitan dimensionar el riesgo.
- Idiomas: aunque se declara soporte multilingüe, el foco principal es japonés e inglés; el rendimiento en español y otros idiomas no está documentado.
- Contexto: la longitud de contexto no está especificada en la información proporcionada, lo que dificulta planificar despliegues con prompts largos.
- Ambigüedad de licencia: la model card declara Apache 2.0 pero enlaza la licencia de Gemma 4 de Google. Conviene verificar cuál prevalece antes de uso comercial.
- Cuantizaciones de baja precisión: las variantes IQ1 e IQ2 están marcadas por el autor como de calidad reducida ("desperate", "very low quality"); no usar en producción sin validación.
- Parámetros activos desconocidos: al ser MoE, el coste de inferencia real depende de los parámetros activos por token, dato que no se ha publicado.
- Compatibilidad: no se ha confirmado compatibilidad con vLLM o TGI en el repositorio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qloth-1-Aleph-i1-GGUF
- Modelo base: https://huggingface.co/twinfox-productions/Qloth-1-Aleph
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qloth-1-Aleph-GGUF
- Página de overview del modelo: https://hf.tst.eu/model#Qloth-1-Aleph-i1-GGUF
- Licencia Gemma 4 (enlazada en la model card): https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ / peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
