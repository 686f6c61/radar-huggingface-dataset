# mradermacher/Sundance-E2B-it-qat-i1-GGUF

## Resumen

Sundance-E2B-it-qat-i1-GGUF es un conjunto de cuantizaciones GGUF del modelo Sundance-E2B-it-qat, publicado por mradermacher bajo su metodología de cuantización con matriz de importancia (imatrix) de tipo "i1". El modelo original, desarrollado por alphawolfdev, está orientado a escritura creativa y roleplay, con etiquetas que señalan una ambientación "frontier" y "19th-century", y se basa en lo que la model card identifica como "gemma4". El repositorio declara compatibilidad con la arquitectura de Gemma y el sufijo E2B sugiere una variante de 2B efectivos sobre el checkpoint base de Alphawolfdev. Los pesos completos publicados en el Hub suman 4.628.569.635 parámetros (4,63 mil millones).

El modelo resuelve un caso de uso muy concreto: asistencia conversacional con estilo narrativo, roleplay de personajes y escritura creativa ambientada en el siglo XIX, con soporte declarado de inglés y español. La relevancia actual radica en la disponibilidad de GGUF cuantizados en un rango muy amplio de calidades (desde IQ1_S de 2,4 GB hasta Q4_1 de 3,6 GB), lo que permite ejecutarlo en equipos modestos o consumer GPUs, algo inusual en un modelo de 4,6B de parámetros entrenado con QAT (quantization-aware training). El repositorio acumula 1.855 descargas desde su creación el 25 de diciembre de 2026.

Este ficha evalúa el repositorio GGUF de mradermacher, no el checkpoint original; todas las características heredadas del modelo base se atribuyen a la model card del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma (etiqueta "gemma4" en la model card); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (metadatos de pesos del Hub) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M (más fichero imatrix) |
| Idiomas soportados | Inglés (en) y español (es), según la model card |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); pesos originales en formato transformers/HF |
| Entrenamiento | QAT (quantization-aware training) según el nombre del modelo base `Sundance-E2B-it-qat` |
| Tamano del repo | 62,3 GB |
| Metodo de cuantizacion | Imatrix "i1" de mradermacher (weighted/imatrix) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura del modelo original: se limita a declarar `base_model: alphawolfdev/Sundance-E2B-it-qat`, la librería `transformers` y la etiqueta `gemma4`, lo que indica que el checkpoint base sigue la arquitectura Gemma. El sufijo `E2B` sugiere una variante de eficiencia de 2B de parámetros efectivos, pero el conteo real de pesos completos reportado por el Hub es de 4,63B, por lo que no fue posible verificar si se trata de destilación, poda o una configuración híbrida. El sufijo `-it` indica entreneamiento de instrucciones (instruction-tuned) y `-qat` que el modelo base se entrenó con quantización consciente (quantization-aware training).

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO o similares. La model card únicamente incluye etiquetas temáticas ("creative-writing", "roleplay", "frontier", "19th-century", "nsfw", "conversational") y notas de cuantización del propio mradermacher (método imatrix `i1`, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`). La innovación técnica destacable de este repositorio es, por tanto, la cadena de cuantización: se parte del checkpoint QAT original, se genera una matriz de importancia específica y se ofrecen 20+ variantes GGUF ordenadas por tamaño, con recomendaciones explícitas del autor (por ejemplo, IQ4_XS preferido sobre IQ4_NL; Q4_K_M como opción rápida recomendada).

## Capacidades

- Generación de texto con orientación a escritura creativa y narrativa ("creative-writing", "roleplay").
- Conversaciones multi-turno orientadas a roleplay y personajes, con ambientación histórica del siglo XIX ("frontier", "19th-century").
- Soporte multilingüe declarado para inglés y español.
- Capacidad de seguir instrucciones (sufijo `it` en el nombre del modelo base).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Generación de contenido para adultos (etiqueta "nsfw" y "not-for-all-audiences").
- Compatibilidad con la librería `transformers` (cuando se usa el checkpoint original en formato HF, no los GGUF).
- No se declara soporte de tool calling, function calling, visión, audio, modo de razonamiento (thinking) ni agentes; no disponible.

## Casos de uso

- Roleplay de personajes históricos o de frontera: el modelo está entrenado específicamente con etiquetas de "frontier" y "19th-century", lo que lo hace adecuado para bots de personaje con voz narrativa de época dentro de una aplicación de chat interactivo.
- Escritura creativa asistida: un escritor puede usar el modelo con prompts de continuación o reescritura de escenas con estilo decimonónico, aprovechando su fine-tuning para mantener registro y vocabulario de época.
- Generación de narrativa interactiva en juegos de texto: integrado detrás de un motor de juego basado en turnos, el modelo puede encarnar NPCs y responder a acciones del jugador manteniendo coherencia de personaje.
- Despliegue local en portátiles con GPU modesta: las variantes IQ1_S (2,4 GB) hasta Q4_K_M (3,5 GB) caben en GPUs de 4–8 GB de VRAM, lo que permite ejecutar el modelo en RTX 3050, GTX 1660 o Apple Silicon con 8 GB unificados.
- Fine-tuning adicional en nichos de escritura: al estar ya orientado a escritura creativa y disponer de checkpoint QAT, sirve como base para afinar estilos o autores concretos con datasets pequeños.
- Experimentación en investigación de cuantización: el repositorio ofrece 20+ variantes de cuantización con matriz de importancia sobre el mismo modelo base, lo que lo convierte en un banco de pruebas útil para comparar calidad percibida entre IQ1/IQ2/IQ3/IQ4 y Q_K en una tarea subjetiva como la escritura creativa.
- Aplicaciones de chat con contenido para adultos: la etiqueta "not-for-all-audiences" indica que puede emplearse en plataformas que permitan contenido NSFW, con la debida moderación y aviso legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no reporta MMLU, HumanEval, GSM8K ni métricas de calidad de generación creativa (por ejemplo, win rates de emparejamientos). El único dato de rendimiento ofrecido por el autor son los tamaños de fichero por variante de cuantización (entre 2,4 GB y 3,6 GB) y advertencias cualitativas sobre calidad (por ejemplo, IQ1_S "for the desperate", Q2_K_S "very low quality", Q4_K_M "fast, recommended").

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2,7 GB (IQ1_S, 2,4 GB de fichero más overhead de contexto) y 4,2 GB (Q4_1, 3,6 GB de fichero más overhead) según la variante elegida.
- GPU recomendadas: cualquier GPU consumer con 4–8 GB de VRAM es suficiente (RTX 3050 6–8 GB, RTX 3060, RTX 4060, GTX 1660 Super); para Q4_K_M conviene 6 GB o más. En GPUs de datacenter (A100, H100) es trivial, aunque innecesario.
- Cabe en consumer GPU: sí, en todas las variantes hasta Q4_1 con 6–8 GB de VRAM. IQ2 e IQ1 permiten ejecución incluso en iGPUs y Apple Silicon con 4–8 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp (habitual en roleplay) y servidores compatibles con OpenAI usando llama-server. No se proporcionan instrucciones específicas para vLLM o TGI con GGUF en la model card.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la variante y la longitud de contexto. No se han publicado medidas.
- Tamaño de contexto: no disponible. La variante QAT de Gemma podría soportar contextos de 8K o superior, pero no se confirma en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Orientacion | Disponibilidad |
|---|---|---|---|---|---|---|
| Sundance-E2B-it-qat-i1-GGUF (este) | 4,63B | No disponible | No disponible | en, es | Creative writing / roleplay 19th century | GGUF via HF |
| Modelo base alphawolfdev/Sundance-E2B-it-qat | No disponible | No disponible | No disponible | en, es | Creative writing / roleplay | HF (transformers) |
| Alternativas de roleplay GGUF (p. ej. variantes de Llama/Gemma fine-tuned) | No disponible | No disponible | No disponible | No disponible | Roleplay / creative | No disponible |

No hay en la información proporcionada datos de modelos comparables concretos con los que establecer una comparativa cuantitativa (parámetros, contexto, benchmarks). La única comparación posible dentro del propio repositorio es entre variantes:

| Variante | Tamano (GB) | Nota del autor |
|---|---|---|
| IQ1_S | 2,4 | "for the desperate" |
| IQ2_XXS | 2,5 | — |
| IQ3_XS | 3,2 | — |
| Q4_K_S | 3,5 | "optimal size/speed/quality" |
| Q4_K_M | 3,5 | "fast, recommended" |
| Q4_1 | 3,6 | — |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar con alphawolfdev antes de integrar el modelo en productos.
- Etiquetas "nsfw" y "not-for-all-audiences": el modelo puede generar contenido para adultos; requiere moderación en producción y encaja mal en aplicaciones con políticas de contenido.
- Sin datos de benchmarks ni de evaluación de sesgos: no se ha publicado nada sobre la calidad objetiva ni sobre sesgos sociales, de género o culturales del modelo.
- Contexto no documentado: al no indicarse longitud de contexto, no es seguro añadir el modelo a pipelines que requieran ventanas largas sin validarlo previamente.
- Cobertura idiomática limitada a inglés y español declarados; el rendimiento real en español no está cuantificado.
- Riesgo de alucinación: habitual en modelos pequeños; el foco en escritura creativa y roleplay puede agravar ese riesgo en tareas factuales. No se recomienda para QA factual, código, matemáticas o razonamiento complejo.
- El repositorio de mradermacher es una cuantización comunitaria sobre el modelo de alphawolfdev: la calidad y trazabilidad de los datos de entrenamiento originales no están verificadas en la documentación.
- Variantes muy agresivas (IQ1, IQ2, Q2_K_S) degradan notablemente la coherencia según las propias notas del autor; para uso real, la recomendación del repo es Q4_K_S o Q4_K_M.
- Tamaño total del repo (62,3 GB): descargar todas las variantes consume una cantidad significativa de disco; descargar solo la variante deseada.
- Sin soporte declarado de tool calling ni integración de agentes: no apto para pipelines complejos sin envoltorio adicional.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Sundance-E2B-it-qat-i1-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Sundance-E2B-it-qat-GGUF
- Pagina de descarga del autor (overview): https://hf.tst.eu/model#Sundance-E2B-it-qat-i1-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones por ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Sitio del autor (mradermacher): https://www.nethype.de/
