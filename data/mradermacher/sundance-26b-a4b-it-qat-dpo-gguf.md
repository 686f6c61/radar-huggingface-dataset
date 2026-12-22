# mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es la versión cuantizada en formato GGUF del modelo Sundance-26B-A4B-it-qat-DPO, un modelo de lenguaje de aproximadamente 25.230 millones de parámetros publicado por el usuario alphawolfdev y cuantizado por mradermacher. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con unos 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, aunque este dato no está confirmado en la documentación disponible. El modelo está orientado a escritura creativa, roleplay y conversación, con etiquetas que apuntan a un estilo narrativo del siglo XIX y a contenido NSFW.

La relevancia de esta ficha radica en que ofrece una distribución práctica del modelo en múltiples niveles de cuantización GGUF (desde Q2_K hasta Q4_K_M), lo que permite ejecutarlo en hardware de consumo con llama.cpp y herramientas compatibles. El repositorio incluye además suplementos multimodales (mmproj), lo que indica capacidades de visión, aunque la model card no detalla su funcionamiento. La licencia no está especificada, lo que supone un riesgo importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE; etiqueta "gemma4") |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | No disponible (el sufijo "A4B" sugiere ~4 mil millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles y espanol (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion de alphawolfdev/Sundance-26B-A4B-it-qat-DPO) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. El sufijo "A4B" en el nombre y la referencia a "gemma4" en las etiquetas sugieren una arquitectura de mezcla de expertos inspirada en la familia Gemma, con aproximadamente 25.200 millones de parámetros totales y alrededor de 4.000 millones activos por token, pero estos datos no están confirmados en la documentación. El sufijo "qat-DPO" indica que el modelo base fue sometido a entrenamiento con cuantización consciente (QAT) y a optimización por preferencias directas (DPO), lo que sugiere un ajuste fino orientado a alineación conversacional tras el preentrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas específicas. La presencia de archivos mmproj en el repositorio indica que el modelo base incorpora un componente multimodal (probablemente visión), aunque la model card no describe su arquitectura ni su entrenamiento.

## Capacidades

- Generación de texto conversacional y creativo, con énfasis en escritura creativa y roleplay.
- Estilo narrativo asociado al siglo XIX, según las etiquetas del repositorio.
- Capacidades multimodales (visión) inferidas por la presencia de archivos mmproj, aunque no documentadas.
- Soporte multilingüe limitado a inglés y español, según la model card.
- Contenido NSFW permitido según las etiquetas del modelo.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la documentación.

## Casos de uso

- Escritura creativa y generación narrativa: el modelo está etiquetado específicamente para creative-writing y un estilo del siglo XIX, por lo que es adecuado para generar relatos, diálogos y prosa con un registro literario concreto. Su tamaño de ~25.000 millones de parámetros permite matices estilísticos que modelos más pequeños no alcanzan.
- Roleplay conversacional: las etiquetas roleplay y conversational indican que el ajuste DPO se orientó a mantener personajes y turnos de conversación coherentes, útil en aplicaciones de entretenimiento interactivo.
- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090 o en configuraciones con memoria unificada, facilitando experimentación sin infraestructura de servidor.
- Evaluación de modelos multimodal en local: los archivos mmproj permiten probar capacidades de visión con llama.cpp en entornos sin conexión, útil para investigación sobre modelos multimodales cuantizados.
- Generación de contenido en español: al declarar soporte de inglés y español, puede emplearse en tareas de redacción y conversación en castellano, aunque sin benchmarks que confirmen su calidad relativa.
- Investigación sobre cuantización QAT: al tratarse de un modelo entrenado con QAT y distribuido en múltiples niveles de cuantización, sirve para estudiar la degradación de calidad entre Q2_K y Q4_K_M en un modelo de ~25.000 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB. Añadir ~0,9-1,3 GB si se usa el suplemento multimodal mmproj, más el espacio para la caché KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con margen; RTX 3090 (24 GB) equivalente; A100/H100 para despliegue en servidor con mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB con cuantizaciones Q3 o IQ4_XS (con margen ajustado) y en GPUs de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | ~25,2 mil millones (activos no disponibles) | No disponible | No disponible | GGUF | Cuantizado por mradermacher; orientado a creative writing y roleplay |
| Modelos MoE de ~25-30B con ~3-4B activos (p. ej. familia Gemma 3/4) | ~25-30 mil millones | No disponible | No disponible | Safetensors, GGUF | Alternativas de la misma categoría; datos concretos no disponibles en esta ficha |
| Modelos densos de ~24-27B | ~24-27 mil millones | No disponible | Variable | Safetensors, GGUF | Mayor coste de inferencia por token al activar todos los parámetros |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución; es un riesgo crítico para producción.
- Contenido NSFW: el modelo está etiquetado como not-for-all-audiences y nsfw, por lo que puede generar contenido inapropiado sin filtros adicionales.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fiabilidad factual.
- Sesgos conocidos: no disponibles; el entrenamiento con datos de estilo del siglo XIX puede introducir sesgos históricos y de registro.
- Limitaciones de idioma: solo inglés y español declarados; el rendimiento en español no está evaluado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas.
- Arquitectura y capacidades multimodales no confirmadas: los detalles de MoE y visión son inferencias a partir de nombres y archivos, no datos verificados.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_S o Q4_K_M para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-DPO-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
