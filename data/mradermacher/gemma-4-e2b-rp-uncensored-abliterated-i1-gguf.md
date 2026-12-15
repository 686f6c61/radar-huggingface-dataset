# mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF (formato i1, generadas con imatrix) del modelo master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, una variante de Gemma 4 E2B afinada para roleplay y escritura creativa y sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo (zero-refusal). El repositorio lo mantiene mradermacher, que publica las cuantizaciones estáticas e imatrix del modelo base.

El modelo base pertenece a la familia Gemma 4 (etiqueta gemma-4-e2b), con aproximadamente 4.628 millones de parámetros según los metadatos del Hub, y está marcado como multimodal (vision y audio) y orientado a edge-ai. La cuantización GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF, con tamaños que van de 3,1 GB (i1-Q2_K) a 3,9 GB (i1-Q6_K).

Es relevante por combinar un modelo pequeño multimodal con un ajuste de roleplay sin censura y un formato de despliegue muy ligero. No obstante, se trata de una variante de la comunidad (no oficial de Google) y no hay información pública en la model card sobre datos de entrenamiento, benchmarks ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: gemma4, gemma-4-e2b, omni, multimodal) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la model card proporcionada. Las etiquetas indican que el modelo base pertenece a la familia Gemma 4 (gemma-4-e2b), con capacidad multimodal (visión y audio, etiquetas "omni", "multimodal", "vision", "audio") y orientada a edge-ai. Los metadatos del Hub indican 4.628.569.635 parámetros totales.

El modelo base ha sido afinado para roleplay y escritura creativa (etiquetas "roleplay", "creative-writing", "sillytavern") y posteriormente "abliterado" para reducir los rechazos (etiquetas "uncensored", "abliterated", "abliteration", "zero-refusal"). No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Las cuantizaciones i1 de este repositorio se generaron con imatrix (fichero imatrix incluido) y se ofrecen como alternativa de mayor calidad frente a las cuantizaciones estáticas publicadas en el repositorio hermano.

## Capacidades

- Generación de texto y conversación multi-turno orientada a roleplay y escritura creativa.
- Capacidades multimodales según las etiquetas del modelo base: visión y audio (etiqueta "omni", "multimodal", "vision", "audio"). No se detallan las tareas concretas soportadas.
- Comportamiento "zero-refusal" / sin censura en el modelo base, por el proceso de abliteration.
- Soporte multilingüe limitado a inglés y chino según la model card.
- Compatibilidad con herramientas de inferencia GGUF (llama.cpp, Ollama y servidores compatibles), etiqueta "endpoints_compatible".
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Roleplay conversacional en local: el modelo está afinado específicamente para roleplay y escritura creativa, y las cuantizaciones de 3-4 GB permiten ejecutarlo en un portátil o un PC de consumo con llama.cpp u Ollama, manteniendo conversaciones multi-turno sin depender de la nube.
- Integración en frontends de roleplay (SillyTavern): la etiqueta "sillytavern" indica que el modelo base está pensado para este tipo de clientes; las cuantizaciones GGUF se cargan directamente en el backend de inferencia del frontend.
- Generación de ficción y escritura creativa sin filtros: el ajuste "uncensored/zero-refusal" permite explorar narrativas con temáticas que los modelos alineados rechazan, útil para autores que necesitan borradores sin bloqueos.
- Prototipado de asistentes multimodales en edge: las etiquetas de visión y audio sugieren uso en dispositivos con recursos limitados para tareas de descripción de imagen o transcripción, aunque no se documentan las capacidades exactas.
- Investigación sobre abliteration y alineación: el modelo es un caso de estudio de cómo el proceso de abliteration afecta al comportamiento de rechazo en un modelo pequeño, útil para comparar con el Gemma 4 E2B original.
- Evaluación de cuantizaciones imatrix: el repositorio incluye el fichero imatrix y múltiples niveles (Q2 a Q6), lo que permite medir el impacto de la cuantización en calidad y velocidad en un modelo de ~4,6B parámetros.
- Despliegue en entornos sin GPU: las cuantizaciones Q3/Q4 de ~3,2-3,5 GB pueden ejecutarse en CPU con llama.cpp para pruebas y demos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB (i1-Q2_K) hasta 3,9 GB (i1-Q6_K) solo para los pesos; hay que sumar el contexto KV y, si se usa visión, los ficheros mmproj del repositorio estático.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) puede ejecutar las cuantizaciones Q4/Q5 con contexto moderado; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más con cuantizaciones Q3/Q4; las cuantizaciones Q5/Q6 requieren 8 GB o más para dejar margen al contexto.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (etiqueta "endpoints_compatible"); los ficheros mmproj para visión están en el repositorio estático https://huggingface.co/mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF (este) | ~4,63B | no disponible | apache-2.0 | Cuantizaciones GGUF imatrix de un Gemma 4 E2B abliterado para roleplay |
| master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated | ~4,63B | no disponible | apache-2.0 | Modelo base en safetensors del que derivan estas cuantizaciones |
| mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF | ~4,63B | no disponible | apache-2.0 | Cuantizaciones estáticas del mismo modelo, incluye mmproj para visión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o inapropiado; no es apto para producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados para este modelo.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- Es una variante de la comunidad (master-is-six), no un modelo oficial de Google; la licencia apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones de uso del Gemma 4 original.
- Las cuantizaciones de baja precisión (Q2, Q3) degradan la calidad; para roleplay se recomienda Q4_K_M o superior.
- El repositorio ocupa 50,0 GB por incluir todas las cuantizaciones; hay que descargar solo el fichero deseado.
- No se documenta soporte de tool calling ni de agentes; no asumir capacidades de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
