# mradermacher/YuriCore-9B-i1-GGUF

## Resumen

YuriCore-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo YuriCore-9B, desarrollado originalmente por Yuri-OS y cuantizado por mradermacher. Se trata de un modelo de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) orientado a roleplay, acompañamiento conversacional (companion), razonamiento y uso de herramientas (function calling y tool use). La model card lo etiqueta como basado en la familia Qwen3.5, lo que sitúa su arquitectura en la estela de los transformers densos de Qwen con capacidades de razonamiento.

El modelo ha sido afinado mediante SFT (supervised fine-tuning) sobre el modelo base Yuri-OS/YuriCore-9B, y esta versión concreta proporciona cuantizaciones con imatrix (i1) generadas por mradermacher, lo que permite ejecutar el modelo en hardware de consumo con pérdidas de calidad controladas. El repositorio incluye hasta 22 variantes de cuantización entre Q2_K e IQ1_S hasta Q6_K, con tamaños que van desde 4,1 GB hasta 7,7 GB.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 9B especializado en conversación y agentes en entornos locales, con licencia Apache 2.0 y compatibilidad con endpoints. No obstante, la información pública disponible sobre el modelo base es muy limitada: no se detallan datos de entrenamiento, benchmarks ni longitud de contexto, por lo que muchos apartados de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, segun tags de la model card) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas de fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repo | 81,9 GB |
| Modelo base | Yuri-OS/YuriCore-9B |
| Cuantizador | mradermacher |
| Descargas | 2.228 |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Yuri-OS/YuriCore-9B. Los tags indican que pertenece a la familia Qwen3.5, lo que sugiere un transformer denso con atención estándar y posiblemente mecanismos de razonamiento explícito (el tag "reasoning" aparece en la model card). El número de parámetros (9,2 B) es consistente con un modelo denso de esa escala, no con una arquitectura MoE.

En cuanto al entrenamiento, la model card menciona únicamente que se aplicó SFT (supervised fine-tuning). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Esta versión GGUF es una cuantización del modelo base, generada con imatrix para mejorar la calidad de las cuantizaciones de baja precisión, según la metodología habitual de mradermacher.

## Capacidades

- Generación de texto conversacional orientada a roleplay y acompañamiento (companion), segun los tags del modelo.
- Razonamiento (tag "reasoning"): el modelo está etiquetado como capacitado para tareas de razonamiento, aunque no se detallan modos de pensamiento explícitos.
- Function calling y tool use: la model card incluye los tags "function-calling" y "tool-use", lo que indica soporte para invocación de herramientas.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de visión: la model card indica "This is a vision model", y señala que los ficheros mmproj (si existen) estarían en el repositorio estático; no se confirma la disponibilidad efectiva de mmproj.
- Multilingüe: limitado a inglés segun el campo language.
- No se documentan capacidades de audio ni otros modos.

## Casos de uso

- Roleplay y acompañamiento conversacional: el modelo está específicamente afinado para mantener personajes y conversaciones multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento, chatbots de personajes o asistentes con personalidad definida.
- Asistentes conversacionales locales: al estar disponible en GGUF con cuantizaciones desde 4,1 GB, puede desplegarse en un portátil o estación de trabajo para asistentes de escritorio sin conexión, usando llama.cpp u Ollama.
- Agentes con tool calling: gracias a los tags de function-calling y tool-use, puede integrarse en pipelines de agentes que necesiten invocar APIs, consultar bases de datos o ejecutar acciones estructuradas.
- Prototipado de razonamiento paso a paso: el tag "reasoning" sugiere que puede emplearse para tareas que requieran cadenas de razonamiento, como resolución de problemas o planificación, en entornos de investigación.
- Generación de contenido creativo en inglés: dado su enfoque en roleplay y conversación, puede usarse para generar narrativa, diálogos o guiones en inglés.
- Evaluación de cuantizaciones: el repositorio ofrece un abanico amplio de cuantizaciones i1, lo que permite a investigadores comparar la degradación de calidad entre Q2_K e Q6_K en tareas conversacionales.
- Despliegue en entornos con recursos limitados: las variantes IQ3_S (4,6 GB) o Q4_K_M (5,9 GB) permiten ejecutar el modelo en GPUs de consumo de 8-12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB (i1-Q2_K) hasta 7,7 GB (i1-Q6_K) solo para los pesos; hay que añadir el espacio para el contexto KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 son suficientes; para Q6_K, se recomienda 8-10 GB de VRAM libre. En el ámbito profesional, A100 o H100 no son necesarias para un modelo de 9B, pero pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 8 GB o más de VRAM usando cuantizaciones IQ3_S o Q4_K_S; las variantes Q2_K e IQ3_XXS caben en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con endpoints (el tag "endpoints_compatible" sugiere compatibilidad con APIs tipo OpenAI). No se documenta soporte explícito para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. A continuación se ofrece una comparación estructural basada únicamente en los datos disponibles de este modelo, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YuriCore-9B-i1-GGUF | 9,2 B | no disponible | Apache 2.0 | GGUF | Roleplay, companion, tool use; solo ingles |
| Alternativas de 7-9B (p. ej. Qwen, Llama) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No disponible para una comparativa cuantitativa con modelos concretos.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para inglés; su uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo de roleplay y companion, puede reproducir estereotipos presentes en los datos de conversación.
- Alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, existe riesgo de alucinación, especialmente en tareas de razonamiento o tool use.
- Contexto: se desconoce la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no documentadas en esta ficha; conviene revisar la licencia del modelo original Yuri-OS/YuriCore-9B.
- Visión: aunque la model card afirma que es un modelo de visión, no se confirma que los ficheros mmproj estén disponibles; el uso multimodal podría no funcionar.
- Producción: la falta de benchmarks y de documentación sobre el entrenamiento hace arriesgado su despliegue en producción sin evaluaciones propias.
- Cuantizaciones de baja precisión (Q2_K, IQ1_S) pueden degradar notablemente la calidad conversacional y de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/YuriCore-9B-i1-GGUF
- Modelo base: https://huggingface.co/Yuri-OS/YuriCore-9B
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/YuriCore-9B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#YuriCore-9B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
