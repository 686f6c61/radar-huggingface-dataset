# mradermacher/spoomplesmaxx-catbird-26B-A4B-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B-GGUF es la versión cuantizada en formato GGUF del modelo aimeri/spoomplesmaxx-catbird-26B-A4B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parámetros totales (aproximadamente 25,2 mil millones) y 4 mil millones de parámetros activos por token, según indica el sufijo A4B. El modelo base está etiquetado como gemma4 y moe, lo que sugiere que deriva de la familia Gemma de Google, aunque esta información no está confirmada en la documentación disponible.

La cuantización ha sido realizada por mradermacher, un conocido distribuidor de versiones GGUF de la comunidad, empleando cuantizaciones estáticas (quantize_version 2) sin versiones ponderadas con imatrix. El modelo está orientado a roleplay, escritura creativa y conversación, con formato de prompt ChatML, y lleva las etiquetas heretic y abliterated, lo que indica que ha sido modificado para eliminar mecanismos de rechazo o censura respecto al modelo original.

Es relevante por su tamaño contenido dentro de la categoría MoE (25B totales, 4B activos), que permite ejecución en hardware de consumo con cuantizaciones agresivas, y por su licencia Apache 2.0, que facilita uso comercial. No obstante, el repositorio no incluye información sobre benchmarks, datos de entrenamiento ni contexto máximo, y el modelo registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiquetada como gemma4 |
| Parametros totales | 25.233.142.046 (aprox. 25,2 B) |
| Parametros activos | 4 B (según sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; además mmproj Q8_0 y f16 para multimodal |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con 25,2 mil millones de parámetros totales y 4 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La etiqueta gemma4 sugiere una base derivada de la familia Gemma 4 de Google, y la etiqueta moe confirma la naturaleza dispersa de la arquitectura. El modelo ha sido sometido a un proceso de abliteration (etiqueta abliterated) y modificaciones de tipo heretic, orientadas a eliminar comportamientos de rechazo y alineamiento restrictivo, típicas en modelos de roleplay y escritura creativa sin censura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización realizada por mradermacher es estática (quantize_version 2) y no incluye versiones ponderadas con imatrix, que el autor indica que probablemente no estarán disponibles.

## Capacidades

- Generación de texto conversacional y creativo, con especial orientación a roleplay y escritura creativa según las etiquetas del repositorio.
- Soporte de formato de prompt ChatML para interacción multi-turno.
- Capacidades multimodales: el repositorio incluye archivos mmproj (Q8_0 y f16), lo que indica soporte de entrada de imágenes en el modelo base.
- Modelo abliterated: no aplica rechazos de contenido típicos de modelos alineados, lo que permite generar contenido que otros modelos bloquearían.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Roleplay conversacional: el modelo está entrenado y etiquetado específicamente para interpretación de personajes, con formato ChatML que facilita mantener contexto de conversación multi-turno y consistencia de personaje.
- Escritura creativa y narrativa: adecuado para generación de ficción, diálogos y desarrollo de tramas, gracias a su orientación declarada a creative-writing y su naturaleza abliterated que evita rechazos en temas sensibles.
- Generación de contenido sin restricciones de alineamiento: útil en investigación sobre comportamiento de modelos sin censura, estudios de sesgo o análisis de outputs en dominios donde los modelos alineados rechazan peticiones.
- Prototipado local en hardware de consumo: con cuantizaciones Q4_K_M (16,9 GB) o Q3_K_M (13,4 GB) puede ejecutarse en GPUs de consumo con 16-24 GB de VRAM, lo que permite experimentación sin infraestructura de servidor.
- Análisis de imágenes en local: los archivos mmproj permiten usar el modelo como modelo visión-lenguaje en entornos locales con llama.cpp, útil para descripción de imágenes o tareas multimodales sin conexión.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un espectro amplio de cuantizaciones (de Q2_K a Q8_0), lo que lo hace útil para estudiar la degradación de calidad según el nivel de compresión en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~10,7 GB; Q3_K_M ~13,4 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_M ~18-19 GB (no listado explícitamente, pero Q5_K_S es 18,1 GB); Q6_K ~22,7 GB; Q8_0 ~27,0 GB. Añadir ~0,9-1,3 GB si se usa el componente multimodal mmproj.
- GPU recomendadas: para Q8_0, una RTX 4090 (24 GB) queda justa y requeriría offloading parcial; para Q4_K_M, una RTX 4090 o RTX 3090 (24 GB) es suficiente. Para Q6_K se recomienda una A100 40 GB o similar. Para Q8_0 sin offloading, A100 40 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M o Q5_K_S; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) con Q3_K_M o Q4_K_S ajustando contexto; en GPUs de 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio indica endpoints_compatible, lo que sugiere compatibilidad con servidores de inferencia tipo TGI o vLLM si se convierte, aunque no se detalla.
- Latencia y throughput: no disponibles. Al ser MoE con 4B activos, el throughput debería ser superior al de un modelo denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-GGUF | 25,2 B | 4 B | no disponible | Apache 2.0 | GGUF | Roleplay, abliterated, multimodal |
| Mixtral 8x7B (GGUF) | 46,7 B | 12,9 B | 32k | Apache 2.0 | GGUF | MoE generalista, más pesado |
| Qwen2.5-14B (GGUF) | 14,7 B | denso | 128k | Apache 2.0 | GGUF | Denso, contexto largo, multilingüe |
| Gemma 2 27B (GGUF) | 27 B | denso | 8k | Gemma license | GGUF | Denso, base probable de la familia |

La comparación con Mixtral 8x7B es la más directa por tratarse de un MoE abierto con licencia Apache 2.0, aunque spoomplesmaxx-catbird tiene menos parámetros totales y activos. Frente a modelos densos como Qwen2.5-14B o Gemma 2 27B, la ventaja del MoE es el menor coste por token, pero la falta de datos de benchmarks impide comparar calidad de forma rigurosa. Los datos de contexto de los competidores son públicos; el de este modelo no está disponible.

## Limitaciones y advertencias

- El modelo está marcado como abliterated y heretic: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o dañino sin filtros. No es adecuado para aplicaciones orientadas al público sin moderación adicional.
- Riesgo elevado de alucinación: no hay datos de entrenamiento ni evaluaciones publicadas que permitan estimar su fiabilidad factual.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus modificaciones (abliteration) pueden conllevar implicaciones legales o de responsabilidad según la jurisdicción; conviene revisar la licencia del modelo base aimeri/spoomplesmaxx-catbird-26B-A4B.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación por la comunidad; la calidad no está contrastada.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio velocidad/calidad.
- No hay versiones ponderadas con imatrix, lo que puede reducir la calidad frente a cuantizaciones equivalentes de otros distribuidores.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/spoomplesmaxx-catbird-26B-A4B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#spoomplesmaxx-catbird-26B-A4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
