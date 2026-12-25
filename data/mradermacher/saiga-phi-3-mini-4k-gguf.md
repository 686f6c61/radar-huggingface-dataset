# mradermacher/saiga-phi-3-mini-4k-GGUF

## Resumen

`mradermacher/saiga-phi-3-mini-4k-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo `Slavator096/saiga-phi-3-mini-4k`, un fine-tune conversacional del modelo Phi-3-mini de Microsoft con ventana de contexto de 4K tokens. El modelo base tiene 3.821.079.552 parámetros (aproximadamente 3,8 mil millones) y está orientado a conversación en inglés.

El repositorio ofrece 12 cuantizaciones GGUF con tamaños que van desde 1,5 GB (Q2_K) hasta 7,7 GB (f16), lo que permite ejecutar el modelo en hardware de consumo muy variado, desde equipos con poca VRAM hasta GPUs de gama alta. La licencia declarada es CC-BY-4.0, lo que facilita su uso comercial con atribución.

Su relevancia práctica radica en que permite desplegar un modelo conversacional de tamaño pequeño en local mediante llama.cpp, Ollama o servidores compatibles con la API de endpoints, sin necesidad de GPUs de datacenter. No obstante, la información pública disponible es escasa: el repositorio no incluye datos de benchmarks, ni detalles de entrenamiento del fine-tune, ni documentación sobre el modelo base más allá de los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Phi-3-mini; detalles de configuración no disponibles) |
| Parámetros totales | 3.821.079.552 (~3,8 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (según el nombre del modelo, «4k») |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Phi-3-mini, un transformer denso de aproximadamente 3,8 mil millones de parámetros desarrollado originalmente por Microsoft. La model card del repositorio GGUF no proporciona detalles sobre la arquitectura interna (número de capas, dimensión de atención, tipo de atención) ni sobre el proceso de entrenamiento del fine-tune realizado por Slavator096.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO en el fine-tune. Las cuantizaciones son estáticas (no imatrix ni ponderadas), generadas con `convert_type: hf` y `output_tensor_quantised: 1` según los metadatos de la model card. El autor indica que las cuantizaciones ponderadas/imatrix no están disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento básico y respuesta a preguntas, heredado de las capacidades del modelo Phi-3-mini.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidades no verificadas con benchmarks en este repositorio).
- Soporte de conversación con formato de chat (etiqueta `conversational` en los metadatos).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes o visión: no disponibles en la información proporcionada (el modelo base Phi-3-mini estándar no incluye visión; la variante vision es un modelo distinto).
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- **Asistentes conversacionales locales en inglés**: el modelo puede gestionar diálogos multi-turno con hasta 4.096 tokens de contexto, ejecutándose en un portátil o estación de trabajo mediante llama.cpp u Ollama con cuantizaciones Q4_K_M (2,5 GB), lo que lo hace adecuado para prototipos de chatbots sin conexión.
- **Prototipado rápido de aplicaciones de chat**: gracias a la cuantización Q4_K_S (2,3 GB) y a la compatibilidad con endpoints, se puede desplegar en un servidor modesto para validar flujos conversacionales antes de migrar a modelos mayores.
- **Generación de texto en entornos con recursos limitados**: la cuantización Q2_K (1,5 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, útil para demos y pruebas de integración en CI.
- **Fine-tuning posterior sobre GGUF**: aunque el formato GGUF no es ideal para entrenamiento, el modelo base `Slavator096/saiga-phi-3-mini-4k` en formato transformers puede servir como punto de partida para ajustes adicionales en tareas conversacionales en inglés.
- **Evaluación comparativa de cuantizaciones**: el repositorio ofrece 12 variantes de cuantización, lo que permite medir el impacto de la compresión en perplejidad y calidad de respuesta para elegir el equilibrio adecuado en producción.
- **Integración en pipelines de generación aumentada (RAG)**: con 4K de contexto, el modelo puede utilizarse para responder preguntas sobre fragmentos de documentos cortos en inglés, siempre que el contexto recuperado quepa en la ventana disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 1,5 GB (Q2_K) y 7,7 GB (f16) solo para los pesos; hay que añadir overhead de contexto KV (aproximadamente 0,5-1 GB adicionales según la longitud de contexto y el backend).
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM puede ejecutar cuantizaciones Q3/Q4; una RTX 3060, RTX 4060 o superior ejecuta Q4_K_M con comodidad. Para f16 se recomienda una GPU con 10-12 GB o más (RTX 3080, RTX 4070 Ti, A10).
- **Cabe en GPU de consumo**: sí, en la mayoría de GPUs consumer modernas con 4 GB o más de VRAM usando cuantizaciones Q3-Q4; también es viable en CPU con llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de endpoints (por la etiqueta `endpoints_compatible`), y cualquier runtime que soporte GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos backends sería necesario usar el modelo base en formato transformers.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| saiga-phi-3-mini-4k-GGUF (este) | ~3,8 B | 4.096 | CC-BY-4.0 | GGUF | Fine-tune conversacional en inglés de Phi-3-mini |
| Phi-3-mini-4k-instruct (Microsoft) | ~3,8 B | 4.096 | MIT | Safetensors, GGUF (terceros) | Modelo original de Microsoft, ampliamente evaluado |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 | Apache 2.0 | Safetensors, GGUF | Mayor contexto y soporte multilingüe |
| Llama-3.2-3B-Instruct | ~3,2 B | 131.072 | Llama 3.2 Community License | Safetensors, GGUF | Contexto mucho mayor, licencia con restricciones |

La comparativa se basa en características públicas de los modelos citados; no hay datos de rendimiento del modelo de este repositorio para comparar empíricamente.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la información proporcionada; al ser un fine-tune de un modelo pequeño entrenado principalmente en inglés, es probable que herede sesgos del modelo base y del dataset de fine-tune, pero no hay documentación al respecto.
- **Riesgo de alucinación**: inherente a modelos de ~3,8 B parámetros; no se han publicado evaluaciones de fidelidad factual para este fine-tune.
- **Limitaciones de contexto e idioma**: ventana de solo 4.096 tokens y soporte exclusivo de inglés según los metadatos; no apto para tareas multilingües ni para documentos largos.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener la licencia en obras derivadas. Verificar que la licencia del modelo base (Phi-3-mini, MIT) sea compatible con la redistribución, lo cual en principio es así.
- **Caveats para producción**: las cuantizaciones son estáticas (sin imatrix), lo que puede degradar más la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) que las versiones ponderadas; se recomienda Q4_K_M o superior para producción. El repositorio tiene muy pocas descargas (69) y ningún «like», lo que sugiere poca validación comunitaria. No hay benchmarks publicados que avalen la calidad del fine-tune.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/saiga-phi-3-mini-4k-GGUF
- Modelo base: https://huggingface.co/Slavator096/saiga-phi-3-mini-4k
- Página de descargas del autor: https://hf.tst.eu/model#saiga-phi-3-mini-4k-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
