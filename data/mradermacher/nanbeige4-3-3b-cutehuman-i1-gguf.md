# mradermacher/Nanbeige4.3-3B-CuteHuman-i1-GGUF

## Resumen

Nanbeige4.3-3B-CuteHuman-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo wesjos/Nanbeige4.3-3B-CuteHuman, un modelo de 3B parámetros afinado mediante SFT para conversación con un estilo "humano y adorable" y cadena de pensamiento explícita. La cuantización la firma mradermacher, un autor conocido por publicar versiones imatrix/weighted de modelos populares para su uso con llama.cpp y herramientas derivadas.

El modelo base emplea una arquitectura de transformer con bucles (looped transformer), una variante que reutiliza capas en lugar de apilarlas linealmente, lo que permite más profundidad efectiva con menos parámetros. El modelo está orientado a conversación en inglés y chino, y su licencia Apache 2.0 facilita el uso comercial.

Esta ficha se centra en la versión GGUF cuantizada, que incluye 27 variantes de cuantización desde IQ1_S (1,3 GB) hasta Q6_K (3,5 GB), pensadas para ejecución local en hardware de consumo. Con 2.586 descargas y 0 likes en el momento de la consulta, es un modelo de nicho con tracción moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con capas reutilizadas) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B-CuteHuman emplea una arquitectura de "looped transformer": en lugar de apilar N capas distintas, reutiliza un bloque de capas en múltiples iteraciones, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Los tags de la model card indican que el modelo fue ajustado mediante SFT (supervised fine-tuning) con un objetivo de conversación "cute" y "human-like", y que produce cadena de pensamiento explícita.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni de innovaciones técnicas adicionales más allá de la arquitectura looped y el SFT. El proceso de cuantización de mradermacher utiliza imatrix (importance matrix) para ponderar los tensores según su importancia, lo que suele mejorar la calidad de cuantizaciones de baja precisión frente a las estáticas.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Cadena de pensamiento explícita (chain-of-thought) durante la generación.
- Estilo de respuesta "cute" y "human-like", orientado a conversación natural.
- Ajuste mediante SFT para diálogo multi-turno.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.
- No se ha documentado modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Chatbot conversacional local en inglés o chino: el modelo puede ejecutarse en un portátil o mini-PC con la cuantización Q4_K_M (2,7 GB) y ofrecer respuestas con estilo humano y cadena de pensamiento, adecuado para asistentes personales sin conexión.
- Prototipado rápido de agentes conversacionales: gracias a su tamaño reducido (4,17B) y a la disponibilidad de cuantizaciones desde 1,3 GB, se puede desplegar en entornos de desarrollo con recursos limitados para iterar sobre prompts y flujos de diálogo.
- Generación de personajes y roleplay: el ajuste SFT "cute" y "human-like" lo hace adecuado para aplicaciones de entretenimiento, juegos conversacionales o asistentes con personalidad definida.
- Evaluación de arquitecturas looped transformer: investigadores que quieran estudiar el comportamiento de transformers con capas reutilizadas pueden usar esta versión GGUF para experimentos de inferencia local sin necesidad de GPU de gama alta.
- Educación y demostraciones de cuantización: la colección de 27 variantes permite comparar calidad y tamaño entre cuantizaciones (desde IQ1_S hasta Q6_K) en un mismo modelo, útil para enseñar el impacto de la cuantización.
- Inferencia en dispositivos de borde: con cuantizaciones IQ2/IQ3 (1,5-2,4 GB) el modelo cabe en Raspberry Pi 5 con 8 GB de RAM o en móviles de gama alta mediante llama.cpp, para asistentes offline de bajo consumo.
- Traducción y conversación bilingüe inglés-chino: el soporte declarado de ambos idiomas permite usarlo en tareas de diálogo y paráfrasis entre estos dos idiomas, aunque no se han publicado benchmarks de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - IQ1_S (1,3 GB): ~1,5 GB de VRAM/RAM.
  - IQ2_M (1,8 GB): ~2 GB.
  - Q3_K_M (2,3 GB): ~2,5 GB.
  - Q4_K_M (2,7 GB): ~3 GB.
  - Q5_K_M (3,1 GB): ~3,5 GB.
  - Q6_K (3,5 GB): ~4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4/Q5; para Q6_K se recomienda 6 GB o más. En GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamaño y no aprovecha su capacidad.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con 4 GB de VRAM o más; también en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman-i1-GGUF | 4,17B | no disponible | Apache 2.0 | GGUF (27 cuantizaciones) | Looped transformer, SFT conversacional, en/zh |
| Qwen2.5-3B-Instruct | 3,09B | 32K | Apache 2.0 | safetensors, GGUF | Modelo generalista con benchmarks públicos |
| Llama-3.2-3B-Instruct | 3,21B | 128K | Llama 3.2 Community | safetensors, GGUF | Contexto largo, ecosistema amplio |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Fuerte en razonamiento y código |

La comparativa se basa en datos públicos de los modelos alternativos; para Nanbeige4.3-3B-CuteHuman no se dispone de benchmarks que permitan una comparación cuantitativa de rendimiento. La principal diferencia es la arquitectura looped transformer y el ajuste conversacional específico, frente a los modelos generalistas de Qwen, Meta y Microsoft.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos; al ser un modelo ajustado para estilo "cute", puede reforzar estereotipos de género o de personalidad en las respuestas.
- Riesgo de alucinación: al ser un modelo de 3B parámetros, la tasa de alucinación es previsiblemente alta en tareas factuales; no se han publicado evaluaciones.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; no hay soporte documentado de español ni de otros idiomas. La longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base es de terceros (wesjos) y conviene verificar la licencia del modelo original.
- Caveats para producción: las cuantizaciones IQ1/IQ2 (1,3-1,8 GB) degradan notablemente la calidad según la propia model card ("for the desperate", "very low quality"); para producción se recomienda Q4_K_M o superior. El modelo no tiene benchmarks públicos, por lo que su idoneidad en producción no está validada empíricamente.
- La model card no documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Nanbeige4.3-3B-CuteHuman-i1-GGUF
- Modelo base: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-CuteHuman-GGUF
- Página de overview del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-CuteHuman-i1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
