# mradermacher/Ling-3.0-tiny-Uncensored-GGUF

## Resumen

Ling-3.0-tiny-Uncensored-GGUF es un repositorio de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo hletrd/Ling-3.0-tiny-Uncensored. Se trata de una variante "uncensored" (abliterated) de un modelo de la familia Ling 3.0, con arquitectura híbrida `bailing_hybrid` y mezcla de expertos (MoE), según las etiquetas del repositorio. El modelo base tiene aproximadamente 7.893 millones de parámetros totales en pesos completos, y este repositorio ofrece versiones cuantizadas desde Q2_K hasta f16 para su uso en entornos con recursos limitados.

El interés de esta ficha radica en que permite ejecutar un modelo MoE híbrido de ~7,9B parámetros en GPU de consumo mediante cuantizaciones de 3,1 GB a 8,5 GB, con licencia MIT y compatibilidad con endpoints. El repositorio acumula 1.159 descargas y 2 "likes" en el momento de la consulta, y está orientado a uso conversacional en inglés. No se dispone de información detallada sobre el entrenamiento, la longitud de contexto ni los parámetros activos del MoE en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | híbrida `bailing_hybrid` con mezcla de expertos (MoE) |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (también hay quants ponderados/imatrix en repositorio separado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en bfloat16 en el modelo base |
| Tamano del repositorio | 70,0 GB |
| Modelo base | hletrd/Ling-3.0-tiny-Uncensored |
| Variante | abliterated / uncensored |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura híbrida denominada `bailing_hybrid` con mezcla de expertos (MoE), según las etiquetas de la model card. El modelo base está almacenado en bfloat16 y procede de hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin censura) del modelo Ling 3.0 tiny. No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal.

El repositorio actual es únicamente un conjunto de cuantizaciones GGUF generadas por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, convertidas desde el formato Hugging Face (`convert_type: hf`). Se ofrecen quants estáticos y, por separado, quants ponderados/imatrix en otro repositorio del mismo autor. No hay información sobre el proceso de abliteration ni sobre el entrenamiento original.

## Capacidades

- Generación de texto conversacional en inglés, orientada a uso de chat multi-turno.
- Modelo de tipo MoE con arquitectura híbrida, lo que en principio permite un coste de inferencia menor que un modelo denso del mismo tamaño total, aunque no se especifican los parámetros activos.
- Variante "uncensored" (abliterated): el modelo base ha sido modificado para reducir los rechazos de contenido, lo que puede ser relevante para aplicaciones que requieren respuestas sin filtros editoriales.
- Compatibilidad con endpoints (`endpoints_compatible` según las etiquetas del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.

## Casos de uso

- Chat conversacional local en inglés: el modelo puede ejecutarse en GPU de consumo con cuantizaciones Q4_K_M (4,9 GB) o Q5_K_M (5,7 GB), adecuado para asistentes personales o prototipos de chatbot sin depender de API externas.
- Investigación sobre modelos abliterated: útil para estudiar el efecto de la eliminación de mecanismos de rechazo en modelos MoE híbridos, comparando respuestas frente al modelo base sin modificar.
- Evaluación de cuantizaciones GGUF: el repositorio ofrece 12 niveles de cuantización (de Q2_K a f16), lo que permite medir el compromiso entre tamaño, calidad y velocidad en un modelo MoE híbrido de ~7,9B parámetros.
- Despliegue en entornos con VRAM limitada: con Q2_K (3,1 GB) o Q3_K_S (3,6 GB) puede ejecutarse en GPUs de 4-6 GB, aunque con pérdida de calidad; Q4_K_S (4,7 GB) es la opción recomendada por el autor para equilibrio velocidad/calidad.
- Generación de texto en pipelines de transformers: al ser compatible con la librería `transformers` y con endpoints, puede integrarse en flujos existentes de inferencia en Python.
- Experimentación con arquitecturas híbridas MoE: como ejemplo práctico de modelo `bailing_hybrid` cuantizado, útil para benchmarking de motores de inferencia como llama.cpp u Ollama que soporten GGUF.
- Aplicaciones que requieren menor tasa de rechazo: en escenarios de generación creativa o análisis de contenido sensible donde un modelo censurado bloquearía respuestas, la variante abliterated puede ser preferible, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,7 GB; Q4_K_M ~4,9 GB; Q5_K_S ~5,6 GB; Q5_K_M ~5,7 GB; Q6_K ~6,6 GB; Q8_0 ~8,5 GB; f16 ~15,9 GB (más overhead de contexto y KV cache).
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, Q4_K_M cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 2080); Q8_0 requiere ~10-12 GB (RTX 3080 12 GB, RTX 4070 Ti); f16 requiere ~18-20 GB (RTX 4090, A5000) o más.
- Cabe en GPU de consumo: sí, con cuantizaciones Q2_K a Q6_K en GPUs de 6-8 GB; Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; también puede usarse el modelo base en transformers con `bailing_hybrid`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros activos que permitan una comparativa cuantitativa fiable con alternativas de la misma categoría. A modo orientativo, se compara con modelos MoE de tamaño total similar:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-GGUF | ~7,9B (MoE híbrido) | no disponible | MIT | GGUF | Variante abliterated, solo inglés |
| Alternativas MoE ~7-8B | no disponible | no disponible | variable | GGUF/safetensors | No se dispone de datos comparativos en la información proporcionada |

No disponible: comparativa detallada con modelos concretos (por ejemplo, Mixtral, Qwen MoE u otros) al no haberse proporcionado resultados de benchmarks ni especificaciones de parámetros activos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser una variante abliterated, es esperable una menor aplicación de filtros de seguridad, lo que puede aumentar la probabilidad de respuestas inapropiadas o dañinas.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que permitan estimarlo.
- Limitaciones de contexto o idioma: solo se declara inglés (`en`); la longitud de contexto no está disponible, por lo que no se puede garantizar el soporte de conversaciones largas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; sin embargo, el modelo base es una variante abliterated y el usuario debe evaluar el cumplimiento normativo en su jurisdicción.
- Caveats para producción: no hay información sobre parámetros activos del MoE, contexto máximo ni calidad por cuantización más allá de las notas del autor (Q3_K_M marcado como "lower quality", Q4_K_S/Q4_K_M como "fast, recommended", Q8_0 como "fast, best quality"). El repositorio ocupa 70 GB, lo que implica descargas grandes si se quieren todas las cuantizaciones. La fecha de creación (2026-12-12) y la escasa tracción (2 likes) sugieren un modelo poco validado por la comunidad.
- Al ser una cuantización de terceros, la calidad final depende del proceso de cuantización y del modelo base; no hay garantía de que el comportamiento coincida con el modelo original en bfloat16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Ling-3.0-tiny-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
