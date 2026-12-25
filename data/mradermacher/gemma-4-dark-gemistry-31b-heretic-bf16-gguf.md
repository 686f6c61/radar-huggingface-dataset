# mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF

## Resumen

Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF es la publicación de cuantizaciones GGUF estáticas, realizada por mradermacher, del modelo petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16. Se trata de un merge de 31B de parámetros derivado de la familia Gemma 4, afinado para escritura creativa, roleplay y conversación, y marcado como uncensored, decensored y abliterated, lo que indica que se han atenuado los mecanismos de rechazo del modelo original.

El modelo resuelve el problema de ejecutar localmente un modelo de 31B en hardware de consumo o en servidores modestos mediante cuantizaciones GGUF de 12,5 GB a 34,2 GB, cubriendo desde Q2_K hasta Q8_0. Es relevante porque ofrece una alternativa sin filtros orientada a generación literaria y conversación de personaje, reproducible mediante mergekit y con licencia Apache 2.0 declarada en el repositorio.

El repositorio pesa 221,1 GB por incluir múltiples cuantizaciones, y el modelo base cuenta con 32.106.631.740 parámetros en sus metadatos. No se dispone de información pública sobre arquitectura interna, ventana de contexto ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Gemma 4, transformer según nomenclatura del modelo base; detalle no confirmado en la información proporcionada) |
| Parametros totales | 32.106.631.740 (aprox. 31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 e IQ4_XS (listados de cuantizaciones presentes en el repo; también existe una variante i1 con cuantizaciones ponderadas/imatrix) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base en bf16 en el repositorio petra312) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna. Los metadatos identifican el modelo como un merge generado con mergekit (tags: merge, mergekit, reproducible), derivado de Gemma 4 y con etiquetas heretic, decensored y abliterated, lo que indica un proceso de modificado de pesos destinado a reducir la tasa de rechazos ante peticiones sensibles. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO.

La variante publicada por mradermacher es una cuantización estática de los pesos bf16 del modelo base petra312, con detección automática del tipo de conversión (convert_type: hf) y tensores cuantizados (output_tensor_quantised: 1). Se indica que existe una versión con cuantizaciones ponderadas e imatrix en un repositorio i1 separado.

## Capacidades

- Generación de texto conversacional de formato largo, orientada a escritura creativa y roleplay.
- Conversación multi-turno, con etiqueta conversational en los metadatos.
- Modelo etiquetado como uncensored, decensored y abliterated, con menor propensión a rechazar peticiones.
- Contenido NSFW: el repositorio está marcado como not-for-all-audiences, con fines de ficción y conversación adulta.
- Soporte monolingüe en inglés (language: en).
- Compatible con endpoints (tag endpoints_compatible).
- No hay información en la documentación sobre soporte de tool calling, function calling, razonamiento en modo thinking, visión, audio, matemáticas avanzadas ni código.

## Casos de uso

- Escritura creativa de ficción: generación de capítulos, diálogos y descripciones con continuidad de estilo en textos largos, aprovechando que el modelo está afinado específicamente para creative writing.
- Roleplay conversacional: chatbots de personaje con personalidad estable y sin cortes de rechazo, gracias a las modificaciones abliterated y decensored.
- Prototipado narrativo para videojuegos y novelas visuales: generación de líneas de diálogo y variaciones de ramas narrativas en pipelines locales.
- Generación de contenido adulto y NSFW: el modelo está marcado como not-for-all-audiences y destinado a este tipo de aplicaciones; requiere cumplimiento normativo del operador.
- Experimentación de investigación sobre merge de modelos: el repositorio documenta mergekit y reproducible, lo que permite reproducir el pipeline de fusión y comparar resultados con otros merges de la misma base.
- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (19,6 GB) y Q4_K_S (18,7 GB) caben en GPUs de 24 GB como RTX 4090 o RTX 3090, permitiendo ejecutar el modelo sin servicios externos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece hasta 10 variantes GGUF para medir la degradación de calidad entre Q2_K y Q8_0 en tareas literarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, según la cuantización (tamaño del archivo GGUF sin contar KV cache):
  - Q2_K: 12,5 GB.
  - Q3_K_S: 14,5 GB.
  - Q3_K_M: 16,0 GB.
  - Q3_K_L: 17,3 GB.
  - Q4_K_S: 18,7 GB (marcado como fast, recommended).
  - Q4_K_M: 19,6 GB (marcado como fast, recommended).
  - Q5_K_S: 22,4 GB.
  - Q5_K_M: 22,9 GB.
  - Q6_K: 26,5 GB (very good quality).
  - Q8_0: 34,2 GB (fast, best quality).
- GPU recomendadas:
  - Consumer con 12 GB: imposible a partir de Q2_K sin offload parcial a RAM o swap.
  - Consumer con 16 GB (RTX 5060 Ti 16 GB, RTX 4060 Ti 16 GB): Q2_K apurado, Q3_K_S con offload.
  - Consumer con 24 GB (RTX 3090, RTX 4090): Q4_K_S y Q4_K_M completos con margen para KV cache; Q5_K_S/Q5_K_M con contexto corto.
  - Consumer con 32 GB (RTX 5090): Q6_K y Q8_0 con margen.
  - Profesional: A100 40 GB, A100 80 GB, H100 80 GB para Q8_0 con contexto amplio y mayor throughput.
- Opciones de despliegue:
  - llama.cpp con los archivos GGUF.
  - Ollama, LM Studio y otros clientes basados en llama.cpp.
  - vLLM y TGI: la librería declarada en el repo es transformers, pero la cuantización GGUF puede no ser compatible de forma nativa con vLLM en todas las versiones; consultar la documentación de la herramienta.
  - El repositorio base en bf16 (petra312) es la opción adecuada para frameworks de alto rendimiento con GPU profesional.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF (este modelo) | 32.106.631.740 | No disponible | Apache 2.0 | GGUF (10+ cuantizaciones) | Hugging Face, mradermacher |
| petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16 (base) | 32.106.631.740 | No disponible | Apache 2.0 (según metadatos) | bf16 | Hugging Face, petra312 |
| mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF | 32.106.631.740 | No disponible | Apache 2.0 | GGUF con imatrix | Hugging Face, mradermacher |
| Otros modelos de la misma categoría (creatividad/roleplay 30B) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; los modelos abliterated suelen conservar sesgos del modelo base y, además, pueden generar contenido más extremo por la reducción de filtros.
- Riesgo de alucinación: no cuantificado; el uso en escritura creativa y roleplay asume contenido ficticio y no debe tratarse como fuente factual.
- Idioma: solo inglés (en), sin soporte declarado de español ni de otros idiomas.
- Restricción de contenido: el repositorio está marcado como not-for-all-audiences y contiene contenido NSFW; su despliegue exige controles de acceso y cumplimiento normativo del operador.
- Licencia: Apache 2.0 declarada, pero la modificación abliterated puede implicar riesgos legales o de uso responsable según la jurisdicción; conviene revisar las condiciones de la familia Gemma base si el operador las invoca.
- Calidad de las cuantizaciones: los tamaños reducidos (Q2_K y Q3_K_S) pueden degradar la coherencia narrativa y la fidelidad de estilo; las recomendaciones del autor sugieren Q4_K_S/Q4_K_M como equilibrio.
- No hay datos de benchmarks: no se puede evaluar el rendimiento frente a modelos alternativos con métricas públicas.
- Repositorio de 221,1 GB: requiere gestión de almacenamiento y ancho de banda si se descargan todas las cuantizaciones.
- Contexto no documentado: no se especifica la ventana máxima; conviene verificar en el repositorio base antes de usarlo para conversaciones o textos muy largos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay señales de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF
- Modelo base: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16
- Versión i1 imatrix: https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Gemma-4-Dark-Gemistry-31B-heretic-bf16-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio del patrocinador (nethype GmbH): https://www.nethype.de/
