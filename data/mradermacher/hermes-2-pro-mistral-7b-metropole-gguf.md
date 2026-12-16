# mradermacher/hermes-2-pro-mistral-7b-metropole-GGUF

## Resumen

`mradermacher/hermes-2-pro-mistral-7b-metropole-GGUF` es una colección de cuantizaciones GGUF estáticas del modelo `kuhess/hermes-2-pro-mistral-7b-metropole`, un ajuste fino (SFT) de Hermes 2 Pro Mistral 7B. El modelo original deriva de Mistral 7B y ha sido entrenado con las librerías Unsloth y TRL, lo que lo sitúa en la familia de modelos conversacionales de 7.000 millones de parámetros orientados a instrucciones.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas listas para ejecutar en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF, con tamaños que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). El repositorio lo mantiene mradermacher, un conocido cuantizador de la comunidad, y el modelo base está publicado bajo licencia Apache 2.0.

El número de parámetros totales registrado en los metadatos del Hub es de 7.241.994.240 (aproximadamente 7,24 mil millones), coherente con la arquitectura Mistral 7B. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral 7B) |
| Parametros totales | 7.241.994.240 (7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Hermes 2 Pro Mistral 7B, que a su vez se construye sobre Mistral 7B, un transformer decoder-only con atención de ventana deslizante y atención agrupada por consultas (GQA). El ajuste se realizó mediante SFT (supervised fine-tuning) usando las librerías Unsloth y TRL, según las etiquetas del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución específica de este repositorio es la cuantización GGUF estática realizada por mradermacher, que convierte los pesos del modelo base a formatos optimizados para inferencia en CPU y GPU con llama.cpp. La model card indica que no se han publicado cuantizaciones ponderadas o imatrix por parte del autor en el momento de la publicación, aunque se pueden solicitar mediante una discusión comunitaria. No se documentan innovaciones técnicas adicionales específicas de este ajuste.

## Capacidades

- Generación de texto conversacional en inglés, orientada a instrucciones.
- Razonamiento y respuesta a preguntas de propósito general, heredados de la familia Hermes 2 Pro.
- Generación de código y matemáticas básicas, según las capacidades típicas de Hermes 2 Pro Mistral 7B (no verificadas en la información proporcionada).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque Hermes 2 Pro es conocido por soportarlo; se indica como no verificado en esta ficha.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse en un portátil o estación de trabajo con GPU de consumo usando la cuantización Q4_K_M (4,5 GB), gestionando conversaciones multi-turno sin depender de la nube.
- Prototipado de chatbots con llama.cpp u Ollama: las cuantizaciones GGUF permiten desplegar el modelo en entornos de desarrollo con una sola línea de comando, útil para validar flujos conversacionales antes de pasar a modelos mayores.
- Generación de texto en aplicaciones de escritorio: integración en herramientas locales (editores, asistentes de documentación) donde la privacidad y la ausencia de conexión a internet son requisitos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que permite medir el compromiso entre calidad y tamaño en un mismo modelo base.
- Fine-tuning posterior sobre el modelo cuantizado: no recomendado directamente sobre GGUF, pero el modelo base `kuhess/hermes-2-pro-mistral-7b-metropole` puede servir como punto de partida para ajustes adicionales en inglés.
- Servidores de inferencia compatibles con endpoints: las etiquetas `text-generation-inference` y `endpoints_compatible` sugieren compatibilidad con infraestructuras de despliegue estándar, aunque la cuantización GGUF requiere backends específicos como llama.cpp o vLLM con soporte GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): aproximadamente 3 GB para Q2_K, 4,5 GB para Q4_K_M (recomendada), 6 GB para Q6_K y 8 GB para Q8_0. La versión f16 requiere unos 15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para las variantes de mayor precisión; las cuantizaciones Q4 y Q5 caben en GPUs de 6-8 GB.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB (Q4_K_S) hasta una RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI requieren el modelo en formato transformers/safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hermes-2-pro-mistral-7b-metropole-GGUF (este) | 7,24 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas, solo inglés |
| Mistral 7B Instruct v0.2 | 7,24 B | 32 K (según documentación pública de Mistral) | Apache 2.0 | Safetensors, GGUF | Modelo base de referencia, multilingüe |
| Hermes 2 Pro Mistral 7B (original) | 7,24 B | 8 K (según documentación pública de NousResearch) | Apache 2.0 | Safetensors | Modelo base del ajuste, con soporte de function calling |
| Llama 3 8B Instruct | 8 B | 8 K | Llama 3 Community License | Safetensors, GGUF | Alternativa popular de tamaño similar, licencia más restrictiva |

Los datos de contexto de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Mistral 7B y de un ajuste SFT, es probable que herede sesgos del corpus de entrenamiento original, pero no se especifican.
- Riesgo de alucinación: no cuantificado; los modelos de 7 B suelen presentar alucinaciones en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el idioma declarado es únicamente inglés; no se dispone de la longitud de contexto oficial en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso en producción. No hay cuantizaciones imatrix o ponderadas publicadas por el autor. El modelo tiene pocas descargas (71) y ningún like, lo que sugiere una validación comunitaria limitada. La fecha de actualización del repositorio (2026-12-16) es posterior a la de creación (2024-12-30), lo que puede indicar mantenimiento reciente de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/hermes-2-pro-mistral-7b-metropole-GGUF
- Modelo base: https://huggingface.co/kuhess/hermes-2-pro-mistral-7b-metropole
- Página de descarga del cuantizador: https://hf.tst.eu/model#hermes-2-pro-mistral-7b-metropole-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
