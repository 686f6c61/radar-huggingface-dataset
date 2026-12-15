# mradermacher/YamshadowInex12_Percival_01Shadow-GGUF

## Resumen

YamshadowInex12_Percival_01Shadow-GGUF es la colección de cuantizaciones en formato GGUF publicada por mradermacher a partir del modelo base MaziyarPanahi/YamshadowInex12_Percival_01Shadow, un modelo de lenguaje de tipo merge (fusión de pesos) con aproximadamente 7.240 millones de parámetros. El modelo está orientado a generación de texto en inglés y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas estáticas (desde Q2_K hasta f16) que permiten ejecutar un modelo de 7B en hardware de consumo, algo inviable con los pesos originales en precisión completa. El repositorio pesa 63,9 GB en total, aunque cada archivo individual ocupa entre 2,8 GB (Q2_K) y 14,6 GB (f16). No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo merge basado en transformers) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24B) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en Safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el proceso de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los metadatos indican que el modelo es un merge (fusión de pesos) del modelo MaziyarPanahi/YamshadowInex12_Percival_01Shadow, pero no se detalla qué modelos se fusionaron ni con qué método (por ejemplo, SLERP, TIES o DARE).

La contribución técnica de esta publicación es exclusivamente la cuantización en formato GGUF mediante herramientas estándar del ecosistema llama.cpp. El autor indica que las cuantizaciones ponderadas o con imatrix no están disponibles en el momento de la publicación. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal u otras.

## Capacidades

- Generación de texto en inglés.
- Modelo de propósito general basado en transformers, apto para tareas de continuación de texto y generación condicionada.
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Compatible con text-generation-inference según las etiquetas del repositorio.

## Casos de uso

- Generación de texto en inglés en local: el modelo puede ejecutarse en equipos de consumo mediante las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), lo que permite prototipado y experimentación sin GPU de datacenter.
- Chatbots y asistentes conversacionales en inglés: al ser un modelo de 7B con licencia Apache 2.0, puede integrarse en aplicaciones de atención al cliente o asistentes internos sin coste de licencia, siempre que la longitud de contexto del modelo base sea suficiente para el caso de uso (dato no disponible).
- Experimentación con merges de modelos: investigadores interesados en evaluar el efecto de fusiones de pesos pueden usar estas cuantizaciones para comparar rápidamente el rendimiento del merge frente a los modelos originales.
- Inferencia en CPU: las cuantizaciones Q2_K a Q4_K permiten ejecutar el modelo en CPU con llama.cpp, útil para entornos sin GPU o para pruebas de concepto.
- Despliegue con text-generation-inference: las etiquetas del repositorio indican compatibilidad con TGI, lo que facilita servir el modelo en infraestructura estándar de Hugging Face.
- Fines educativos y de investigación: el modelo sirve como ejemplo práctico de cuantización GGUF y de flujo de trabajo con llama.cpp y Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): aproximadamente 2,8 GB para Q2_K, 4,0-4,5 GB para IQ4_XS/Q4_K_M, 5,2 GB para Q5_K_M, 6,0 GB para Q6_K, 7,8 GB para Q8_0 y 14,6 GB para f16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (por ejemplo, RTX 3060, RTX 4060, RTX 4070); para Q8_0 se recomienda una GPU de 8-12 GB (RTX 3080, RTX 4080); para f16 se necesita una GPU de 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores en GPUs con 6 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (según etiquetas), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre sus resultados para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia de categoría, modelos de 7B con licencia permisiva y cuantizaciones GGUF similares incluyen Mistral 7B y Llama 3 8B, pero no se han proporcionado datos de rendimiento de este modelo que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| YamshadowInex12_Percival_01Shadow | 7,24B | no disponible | Apache 2.0 | Sí |
| Mistral 7B | 7,3B | no disponible en esta ficha | Apache 2.0 | Sí |
| Llama 3 8B | 8B | no disponible en esta ficha | Llama 3 | Sí |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge sin documentación de entrenamiento, no se puede evaluar la composición del dataset ni los sesgos potenciales.
- Riesgo de alucinación: no evaluado; al no haber benchmarks publicados, no se puede estimar su fiabilidad.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base es un merge cuyos componentes originales no están documentados, lo que puede introducir obligaciones adicionales no declaradas.
- Caveats para producción: la ausencia de benchmarks, de documentación de entrenamiento y de contexto conocido hace desaconsejable su uso en producción sin una evaluación previa propia. Las cuantizaciones Q3_K_M y Q2_K tienen calidad reducida según el propio autor.
- El repositorio tiene 175 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_Percival_01Shadow-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Percival_01Shadow
- Página de descargas del autor: https://hf.tst.eu/model#YamshadowInex12_Percival_01Shadow-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
