# mradermacher/abliterated-Qwen2.5-1.5B-full-GGUF

## Resumen

abliterated-Qwen2.5-1.5B-full es una variante del modelo Qwen2.5-1.5B-Instruct de Alibaba a la que se le ha aplicado la técnica de "abliteration", un procedimiento de edición de pesos que elimina la dirección de activación asociada al rechazo de peticiones, de modo que el modelo deja de mostrar el comportamiento de negativa aprendido durante el alineamiento. El resultado es un modelo "uncensored" que responde a prácticamente cualquier instrucción sin las negativas típicas de los modelos alineados.

Esta ficha documenta la versión cuantizada en formato GGUF publicada por mradermacher, un conocido generador de cuantizaciones para llama.cpp. El repositorio incluye 12 variantes de cuantización estática (desde Q2_K hasta f16) generadas a partir del modelo original en precisión completa, lo que permite ejecutar el modelo en hardware muy modesto, desde CPUs hasta GPUs de consumo.

Con 1.543.714.304 parámetros y una ventana de contexto heredada de la familia Qwen2.5, el modelo está pensado para despliegues ligeros, prototipado rápido y entornos donde el filtrado de contenido no es un requisito. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones éticas del abliteration deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens segun la familia base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de tipo grouped-query attention (GQA) y normalización RMSNorm, entrenado por Alibaba sobre un corpus multilingüe y posteriormente afinado con instrucciones y preferencias (RLHF/DPO) para alineamiento. Sobre esa base, el autor del modelo original (C4445654) aplicó abliteration: un procedimiento que identifica la dirección de activación responsable del comportamiento de rechazo y la proyecta fuera de los pesos de las capas relevantes, de modo que el modelo pierde la tendencia a negarse a responder.

La cuantización la realiza mradermacher con llama.cpp, generando cuantizaciones estáticas (no imatrix) a partir del modelo en precisión completa. No se dispone de información sobre el dataset exacto de abliteration, el número de tokens adicionales ni si hubo un reentrenamiento posterior; la model card solo indica que se trata de "static quants" del modelo base. No se documentan innovaciones técnicas adicionales más allá del propio procedimiento de abliteration.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas sencillos de matemáticas y lógica.
- Generación de código y explicación de fragmentos de código.
- Respuesta a instrucciones sin las negativas típicas de los modelos alineados (comportamiento "uncensored").
- Soporte de conversación en inglés y francés (idiomas declarados).
- Compatible con endpoints de inferencia estándar (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información proporcionada.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Prototipado rápido de chatbots: el modelo cabe en menos de 1 GB en Q4_K_M, por lo que se puede desplegar en un portátil o una Raspberry Pi para validar flujos conversacionales antes de escalar a modelos mayores.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa donde los filtros de contenido de los modelos alineados resultan limitantes.
- Investigación sobre alineamiento y seguridad: permite estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con la versión alineada original.
- Análisis de sesgos y robustez: al eliminar la capa de rechazo, se puede evaluar cómo responde el modelo a prompts sensibles y qué sesgos subyacen en los pesos.
- Inferencia en dispositivos de borde: con cuantizaciones Q2_K (0,8 GB) o Q3_K_S (0,9 GB) se puede ejecutar en CPUs modestas o GPUs integradas para tareas de generación de texto offline.
- Traducción y conversación en inglés y francés: el modelo declara soporte para ambos idiomas, adecuado para asistentes bilingües ligeros.
- Fine-tuning posterior sobre dominios específicos: al ser Apache 2.0 y pequeño, sirve como base para ajuste fino en tareas concretas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M (1,1 GB de archivo), 0,8 GB en Q2_K, 1,7 GB en Q8_0 y 3,2 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, GTX 1650 o superiores para Q4_K_M y Q5_K_M; A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 1,5 B, se espera una latencia muy baja en GPU y aceptable en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| abliterated-Qwen2.5-1.5B-full (este) | 1,54 B | no disponible (familia Qwen2.5: 32.768) | Apache 2.0 | Variante uncensored, cuantizaciones GGUF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | Modelo original alineado, con rechazo |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Alineado, licencia restrictiva para algunos usos |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 | Apache 2.0 | Alineado, contexto más corto |

## Limitaciones y advertencias

- El proceso de abliteration elimina el rechazo, pero no garantiza que el modelo sea seguro: puede generar contenido dañino, ilegal o sesgado sin filtro.
- Riesgo elevado de alucinación, acentuado por el tamaño reducido del modelo (1,5 B).
- El alineamiento original se ha visto alterado; el modelo puede degradarse en tareas que dependían de las negativas para mantener coherencia.
- Idiomas limitados a inglés y francés según la model card; el rendimiento en castellano no está garantizado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored conlleva responsabilidad legal y ética sobre el contenido generado.
- No se documentan evaluaciones de seguridad, sesgos ni robustez para esta variante.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- La fecha de creación del repositorio (2026-11-26) es posterior a la fecha actual; verificar la disponibilidad real antes de integrar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/abliterated-Qwen2.5-1.5B-full-GGUF
- Modelo base (abliterated): https://huggingface.co/C4445654/abliterated-Qwen2.5-1.5B-full
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/abliterated-Qwen2.5-1.5B-full-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#abliterated-Qwen2.5-1.5B-full-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
