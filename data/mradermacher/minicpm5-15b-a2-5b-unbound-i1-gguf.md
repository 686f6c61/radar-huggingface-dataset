# mradermacher/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound-i1-GGUF es una colección de cuantizaciones GGUF del modelo MiniCPM5-15B-A2.5B-Unbound, publicada por el usuario mradermacher a partir del modelo base de nokeepai. El modelo original es un transformer de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según indica el propio nombre del repositorio. Está orientado a generación de código, razonamiento, escritura creativa y conversación multilingüe en inglés y chino, con etiquetas think para modos de razonamiento explícito.

La relevancia de esta publicación radica en que ofrece cuantizaciones con calibración imatrix (denominadas i1), que suelen preservar mejor la perplejidad que las cuantizaciones estáticas de tamaño equivalente. Esto permite ejecutar un modelo MoE de 15B en hardware de consumo con cuantizaciones de 4 a 6 bits, manteniendo un coste computacional por token propio de un modelo de ~2,5B activos. El modelo se distribuye bajo licencia Apache 2.0 y en formato GGUF, compatible con llama.cpp, Ollama y otros motores de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parámetros totales | 15.002.556.640 |
| Parámetros activos | ~2.500 millones (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1/imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, con 15.002.556.640 parámetros totales y alrededor de 2.500 millones activos por token. La model card del repositorio cuantizado no proporciona detalles sobre el número de expertos, el ratio de activación, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. El nombre "Unbound" y las etiquetas "uncensored" sugieren un ajuste orientado a reducir rechazos y restricciones de contenido, pero no se documenta el procedimiento exacto.

La innovación técnica destacable de esta publicación concreta es el uso de cuantizaciones i1 con calibración imatrix, generadas con herramientas de llama.cpp. Este método pondera los tensores según su importancia estadística, lo que suele reducir la degradación de calidad en cuantizaciones agresivas (IQ2, IQ3) respecto a las cuantizaciones estáticas. El repositorio incluye además el fichero imatrix (0,3 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas (etiqueta "multilingual").
- Razonamiento con modo de pensamiento explícito (etiquetas think).
- Generación de código y asistencia en programación (etiqueta "coding").
- Escritura creativa y conversación (etiqueta "creative-writing", "conversational").
- Ajuste "uncensored"/"unbound" orientado a menor tasa de rechazos.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de programación local: el modelo puede generar y revisar código en inglés y chino ejecutándose en una GPU de consumo con cuantizaciones Q4_K_M o Q5_K_M, aprovechando que solo ~2,5B parámetros están activos por token para mantener latencia baja.
- Razonamiento multi-paso en local: el modo think permite descomponer problemas de matemáticas o lógica en pasos intermedios, útil para prototipos de agentes sin depender de APIs en la nube.
- Escritura creativa sin filtros: la orientación "uncensored" lo hace adecuado para proyectos de ficción o guiones donde se requiere menor tasa de rechazos, siempre bajo responsabilidad del desarrollador.
- Chat multilingüe inglés-chino: para aplicaciones de atención al cliente o soporte técnico en mercados bilingües, con la ventaja de un único modelo desplegado en local.
- Evaluación de cuantizaciones: el fichero imatrix y el conjunto de cuantizaciones permiten comparar calidad frente a tamaño en pipelines de investigación sobre compresión de modelos MoE.
- Despliegue en entornos con privacidad estricta: al ejecutarse con llama.cpp u Ollama en hardware propio, los datos no salen del entorno, adecuado para prototipado de asistentes internos.
- Generación de documentación técnica: combinando generación de texto y código, puede redactar READMEs y comentarios de código a partir de fragmentos fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: según el tamaño de cuantización, aproximadamente 4-5 GB en IQ2/IQ3, 7-9 GB en Q4_K_M, 10-11 GB en Q5_K_M y 12-13 GB en Q6_K (estimación basada en 15B parámetros y el tamaño del repo de 5,7 GB, que no incluye todas las cuantizaciones).
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q5/Q6 con contexto amplio; RTX 4070/4080 (12-16 GB) para Q4_K_M; GPUs de 8 GB solo con cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando cuantizaciones bajas o medias.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; también es posible usar el modelo base en transformers con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~2,5B activos, se espera un throughput superior al de un modelo denso de 15B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (este) | 15B totales / ~2,5B activos | No disponible | Apache 2.0 | GGUF, safetensors | MoE, uncensored, i1/imatrix |
| Modelo base nokeepai/MiniCPM5-15B-A2.5B-Unbound | 15B totales / ~2,5B activos | No disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| MiniCPM5-15B-A2.5B-Unbound-GGUF (mradermacher, estático) | 15B totales / ~2,5B activos | No disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas sin imatrix |
| Otros MoE de ~15B (p. ej. Qwen MoE) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el ajuste "uncensored" puede aumentar la probabilidad de contenido sensible o inapropiado.
- Riesgo de alucinación: no cuantificado; como todo modelo de lenguaje, puede generar información falsa, especialmente en modo de razonamiento sin verificación.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se declara pero solo se confirman inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "uncensored" traslada al desarrollador la responsabilidad sobre el contenido generado y su conformidad regulatoria.
- Caveats para producción: las cuantizaciones IQ2/IQ3 pueden degradar notablemente el razonamiento y la generación de código; se recomienda Q4_K_M o superior para tareas críticas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- El modelo base pertenece a nokeepai y no se documentan en esta ficha los detalles de su entrenamiento ni de su alineamiento.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
