# mradermacher/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF es la versión cuantizada en formato GGUF del modelo SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved, un merge de la familia Qwen 3.5 (etiqueta qwen3_5) orientado a roleplay, contenido para adultos y conversación sin restricciones de alineación. El trabajo de cuantización lo firma mradermacher, un publicador habitual de GGUF en Hugging Face, y ofrece una batería completa de cuantizaciones estáticas desde Q2_K hasta Q8_0, además de un proyector multimodal (mmproj) en Q8_0 y f16, lo que indica que el modelo base incorpora capacidades de visión.

El modelo cuenta con 27.320.697.856 parámetros totales (aproximadamente 27,3 mil millones), lo que lo sitúa en la franja de modelos densos de tamaño medio-grande. Incorpora las etiquetas "heretic", "abliterated", "decensored" y "ara" (abliteration con rechazo de alineación), señales de que el merge ha sido procesado para eliminar los mecanismos de rechazo del modelo original. La licencia declarada es Apache 2.0, aunque el contenido está marcado como not-for-all-audiences.

La relevancia de esta ficha es doble: por un lado, documenta una opción práctica para desplegar un modelo de 27B en hardware de consumo mediante cuantización GGUF; por otro, advierte de que se trata de un modelo sin filtros de seguridad, con implicaciones legales y éticas que deben considerarse antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.5, según etiqueta qwen3_5); detalles internos no disponibles |
| Parámetros totales | 27.320.697.856 (≈27,3 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamaño del repositorio | 192,3 GB |
| Etiquetas destacadas | roleplay, nsfw, erp, adult, heretic, uncensored, decensored, abliterated, ara, mtp, merge |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de la etiqueta qwen3_5, que sugiere una base derivada de la familia Qwen 3.5. El modelo es un merge, es decir, una combinación de pesos de varios modelos, y ha sido sometido a técnicas de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) y decensoring, según indican las etiquetas heretic, abliterated y ara. El sufijo "Native-MTP-Preserved" sugiere la preservación de un mecanismo de predicción multi-token (multi-token prediction) nativo del modelo base, aunque no se detalla su implementación.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La presencia de un proyector multimodal (mmproj) indica que el modelo base incorpora un codificador visual, pero no se especifican los detalles del mismo.

## Capacidades

- Generación de texto conversacional en inglés, con orientación explícita a roleplay y escenarios de contenido adulto.
- Capacidades multimodales: la presencia de archivos mmproj confirma soporte de entrada de imágenes (visión), aunque no se detalla la resolución ni el formato admitido.
- Conversación multi-turno sin mecanismos de rechazo, gracias al proceso de abliteration y decensoring.
- Soporte de etiquetas think (modo de razonamiento) presumiblemente heredado de la base Qwen 3.5, aunque no se confirma en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de audio.

## Casos de uso

- Roleplay conversacional: el modelo está afinado para mantener personajes y escenarios narrativos extensos, con la ventaja de que las cuantizaciones Q4_K_M (17,1 GB) permiten ejecutarlo en GPUs de consumo con 24 GB de VRAM.
- Generación de ficción para adultos: la eliminación de filtros de rechazo permite generar narrativa explícita sin bloqueos, algo útil para autores que trabajan en géneros maduros y necesitan un asistente sin restricciones morales impuestas.
- Investigación sobre alineación y seguridad: útil como caso de estudio de modelos abliterated para analizar qué comportamientos emergen al eliminar la dirección de rechazo, comparando respuestas con el modelo base original.
- Prototipado de chatbots sin censura: para entornos controlados donde se requiere un asistente que no rechace peticiones legales pero socialmente sensibles (por ejemplo, discusión de temas médicos o legales explícitos).
- Procesamiento de imágenes con descripción libre: gracias al proyector multimodal, puede emplearse para generar descripciones detalladas de imágenes sin las restricciones habituales sobre contenido sensible.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_S (15,9 GB) cabe en una RTX 4090 o RTX 3090, lo que permite ejecutar el modelo de forma totalmente offline y privada mediante llama.cpp u Ollama.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece desde Q2_K hasta Q8_0, lo que lo convierte en un banco de pruebas para medir la degradación de calidad en modelos de 27B según el nivel de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,3 GB
  - Q4_K_M: ~17,1 GB (recomendada por el autor)
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~22,5 GB
  - Q8_0: ~29,1 GB
  - Proyector multimodal adicional: 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPUs recomendadas:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M, Q5_K_M y Q6_K con margen ajustado.
  - RTX 4080 / 4070 Ti (16 GB): IQ4_XS o Q4_K_S, con posible offload parcial a CPU.
  - A100 40 GB / H100: Q8_0 sin problemas y margen para contexto largo.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 16 GB o más con cuantizaciones Q4 o inferiores; en 12 GB requeriría offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Orientación | Disponibilidad |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved (este) | 27,3 B | No disponible | Apache 2.0 | Roleplay/NSFW sin censura | GGUF y safetensors |
| Modelos Qwen 3.5 base (sin abliteration) | ~27 B (presumible) | No disponible | Apache 2.0 | Uso general | safetensors y GGUF |
| Otros merges abliterated de la familia Qwen | Variable | Variable | Variable | Roleplay/NSFW | GGUF mayoritariamente |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y orientación de uso.

## Limitaciones y advertencias

- Modelo sin alineación: las técnicas de abliteration y decensoring eliminan los mecanismos de rechazo, por lo que puede generar contenido explícito, ofensivo o dañino sin filtros.
- Contenido para adultos: el modelo está marcado como not-for-all-audiences; no es apto para menores ni para entornos laborales sin control.
- Riesgo elevado de alucinación: al tratarse de un merge sin benchmarks publicados, no hay garantías sobre la fidelidad factual de sus respuestas.
- Idioma limitado al inglés: no se documenta soporte de castellano ni de otros idiomas, por lo que su uso en español produciría resultados degradados.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el contenido generado puede infringir normativas locales sobre material explícito o difamación; la responsabilidad recae en el desplegador.
- Contexto desconocido: no se especifica la longitud de ventana, lo que impide planificar aplicaciones que dependan de contexto largo.
- Sin garantías de calidad: al ser un merge artesanal sin evaluación publicada, su rendimiento en tareas de razonamiento, código o matemáticas es incierto.
- El proyector multimodal añade complejidad al despliegue y consume VRAM adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Modelo base: https://huggingface.co/SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
