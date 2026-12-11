# mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored es un modelo de lenguaje multimodal (texto e imagen) derivado de la familia Qwen4, concretamente de la variante MoE de 35B con aproximadamente 3B de parámetros activos por token. La versión original fue publicada por el usuario master-is-six y esta ficha describe la cuantización en formato GGUF realizada por mradermacher, un conocido compilador de cuantizaciones para llama.cpp. El modelo está orientado a la generación de prompts para modelos de imagen, ingeniería de prompts y tareas conversacionales multimodales, y ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, dando lugar a una variante "uncensored" con comportamiento de cero rechazo.

La relevancia de esta ficha radica en que combina tres tendencias actuales: arquitecturas MoE eficientes en inferencia, modelos multimodales orientados a la generación de prompts visuales, y variantes sin censura para investigación sobre alineación y seguridad. El repositorio ocupa 678 GB e incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite desplegar el modelo en hardware muy diverso.

La información disponible es limitada: la model card del cuantizador es fundamentalmente una tabla de ficheros y no detalla arquitectura interna, datos de entrenamiento ni benchmarks. Los datos de parámetros totales (55.518.065.792) provienen de los safetensors del modelo base, lo que sugiere que la denominación "35B-A3B" del nombre comercial no coincide con el recuento real de parámetros, un detalle importante a tener en cuenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal (VLM) |
| Parámetros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parámetros activos | aproximadamente 3B (según denominación A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1, con imatrix) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), identificado en los tags como `qwen4_moe` y `qwen4-35b-a3b`. La nomenclatura "35B-A3B" indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 55.518.065.792 parámetros, una discrepancia que conviene verificar contra la model card del autor original. Se trata de un modelo multimodal (VLM) que acepta entradas de imagen además de texto, orientado a la generación de prompts para modelos text-to-image.

El proceso de cuantización empleado por mradermacher es de tipo "i1" (imatrix), que utiliza un fichero de importancia de matrices para ponderar la cuantización y mejorar la calidad respecto a cuantizaciones estáticas equivalentes. El modelo ha sido sometido a "abliteration", una técnica de modificación de pesos para eliminar el comportamiento de rechazo, dando lugar a una variante "uncensored" con modo dual y cero rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación y optimización de prompts para modelos de imagen (image-prompt engineering).
- Procesamiento multimodal: entrada de imágenes junto con texto (VLM).
- Ingeniería de prompts y refinamiento iterativo de instrucciones.
- Comportamiento "uncensored" con cero rechazo (zero-refusal) y modo dual.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se ha confirmado soporte de tool calling ni de razonamiento agéntico multi-paso en la información disponible.
- No se ha confirmado modo thinking ni capacidades de audio.

## Casos de uso

- Generación de prompts para modelos text-to-image: el modelo puede transformar descripciones vagas del usuario en prompts detallados y estructurados para modelos como Stable Diffusion o Flux, aprovechando su especialización declarada en image-prompt.
- Refinamiento iterativo de prompts visuales: en un flujo de trabajo de diseño, el modelo puede recibir una imagen de referencia y generar variaciones del prompt que reproduzcan el estilo, la composición o la iluminación.
- Asistencia a equipos de marketing y contenido visual: traducción de briefs creativos en inglés o chino a prompts técnicos listos para producir, reduciendo el ciclo de prueba y error.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar respuestas frente a versiones alineadas.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 (21-28 GB) puede ejecutarse en GPUs con 24 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipado sin infraestructura cloud.
- Análisis de imágenes con descripción textual: al ser un VLM, puede describir imágenes, extraer texto o generar metadatos en inglés y chino para pipelines de catalogación.
- Experimentación con arquitecturas MoE eficientes: su ratio de parámetros activos (aproximadamente 3B de 35B-55B) lo hace útil para medir latencia y throughput en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 20 GB (i1-IQ1_S, 19,9 GB) hasta aproximadamente 40 GB (i1-Q5_K_S, 40,2 GB); las cuantizaciones intermedias IQ3/IQ4 rondan 26-36 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas (Q5_K_M, Q6_K); RTX 4090 (24 GB) para IQ2/IQ3; RTX 3090 (24 GB) para IQ2/IQ3.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones IQ2_M, IQ3_XS, IQ3_S o IQ3_M (21-28 GB), asumiendo offloading parcial o contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; los ficheros mmproj para la parte visual están en el repositorio estático (mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF).
- Latencia y throughput estimados: no disponibles. Al ser MoE con aproximadamente 3B activos, se espera un throughput superior al de un modelo denso de tamaño equivalente, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (i1-GGUF) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | MoE multimodal, uncensored, orientado a image-prompt |
| Qwen2.5-VL-32B | 32B densos | 128K (según versión) | Apache 2.0 | safetensors, GGUF | VLM generalista, alineado |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE de texto, sin visión |
| Llama 3.2 Vision 11B | 11B densos | 128K | Llama 3.2 Community | safetensors, GGUF | VLM compacto, alineado |

La comparación es orientativa: no se dispone de benchmarks del modelo analizado que permitan una confrontación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o inseguro; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parámetros (55,5B), lo que puede afectar a las estimaciones de memoria y a la planificación de infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero el autor original y el cuantizador no ofrecen garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones con requisitos de moderación.
- El tamaño del repositorio (678 GB) y la multitud de cuantizaciones exigen verificar la integridad de los ficheros descargados; los ficheros mmproj para visión están en un repositorio separado.
- No hay información sobre la longitud de contexto efectiva, lo que impide garantizar conversaciones largas o documentos extensos.
- El modelo base no ha sido auditado de forma independiente según la información disponible; conviene realizar pruebas propias antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face (cuantización i1-GGUF): https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Repositorio estático (cuantizaciones estáticas y mmproj): https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Página de descargas del cuantizador: https://hf.tst.eu/model#Prompt-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
