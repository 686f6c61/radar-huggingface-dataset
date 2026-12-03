# mradermacher/Luth-2-0.8B-abliterated-i1-GGUF

## Resumen

Luth-2-0.8B-abliterated-i1-GGUF es una colección de cuantizaciones GGUF, generadas con imatrix, del modelo Luth-2-0.8B-abliterated de LeVraiCNL. El autor de las cuantizaciones es mradermacher, un conocido distribuidor de versiones GGUF para llama.cpp. El modelo base es un transformer de aproximadamente 752 millones de parámetros (0,8B), orientado a conversación en francés y diseñado para despliegue en el edge, según las etiquetas de la model card.

La relevancia de esta ficha reside en que ofrece una vía práctica para ejecutar un modelo conversacional francés de pequeño tamaño en hardware modesto, incluyendo CPU y GPUs de consumo, gracias a las cuantizaciones de 1 a 6 bits. El sufijo "abliterated" indica que el modelo base ha sido modificado para eliminar o atenuar los mecanismos de rechazo (refusal), lo que cambia sustancialmente su comportamiento en producción y exige advertencias específicas.

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card original no está incluida en la información proporcionada y la del cuantizador se limita a metadatos técnicos de las cuantizaciones. Por tanto, varios apartados de esta ficha indican "no disponible" de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, según etiqueta "qwen"; detalles no disponibles) |
| Parametros totales | 752.393.024 (≈0,75B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 11,1 GB (incluye todas las cuantizaciones) |
| Rango de tamano de cuantizacion | 0,4 GB (IQ1_S) a 0,7 GB (Q6_K) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta "qwen", que sugiere una arquitectura transformer de la familia Qwen adaptada o destilada al francés. El modelo tiene 752.393.024 parámetros, lo que lo sitúa en la categoría de modelos pequeños (sub-1B) aptos para inferencia en dispositivos con recursos limitados. No se dispone de información sobre número de capas, dimensión oculta, número de cabezas de atención ni tipo de atención (full, sliding window, etc.).

En cuanto al entrenamiento, los metadatos indican que el modelo base se entrenó con los datasets kurakurai/Luth-2-Post-Training-SFT y kurakurai/Luth-2-Post-Training-RL, lo que sugiere una fase de ajuste supervisado (SFT) seguida de una fase de aprendizaje por refuerzo (RL). No se especifica el volumen de tokens, la composición del corpus ni los detalles del proceso de RL (RLHF, DPO u otro). El término "abliterated" indica que el modelo ha sido sometido a una técnica de ablación de direcciones de rechazo, que modifica los pesos para reducir la probabilidad de respuestas negativas o evasivas ante ciertas peticiones. Esta técnica no está documentada en la información proporcionada.

## Capacidades

- Generación de texto conversacional en francés, con etiqueta explícita "conversational" en los metadatos.
- Razonamiento y respuesta multi-turno, aunque sin datos públicos sobre calidad o límites de contexto.
- Capacidad multilingüe limitada: el único idioma declarado es el francés.
- No se confirma soporte de tool calling ni function calling en la información disponible.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma modo de razonamiento explícito (thinking mode) ni etiquetas think.
- La model card del cuantizador menciona "This is a vision model", pero no se aportan ficheros mmproj ni detalles; la etiqueta "vision" no aparece en los metadatos del modelo base, por lo que esta afirmación debe tratarse con cautela y no está confirmada.
- El carácter "abliterated" implica que el modelo puede responder a peticiones que los modelos alineados rechazarían, lo que constituye una capacidad diferencial pero también un riesgo.

## Casos de uso

- Asistente conversacional en francés para aplicaciones de chat ligero: el modelo puede gestionar diálogos multi-turno en francés con un consumo de memoria muy bajo (0,4-0,7 GB según cuantización), lo que permite desplegarlo en servidores pequeños o incluso en dispositivos de borde.
- Prototipado rápido de chatbots en francés: gracias a su tamaño reducido y a la disponibilidad de cuantizaciones GGUF, se puede integrar en llama.cpp u Ollama en cuestión de minutos para validar flujos conversacionales antes de escalar a modelos mayores.
- Inferencia en CPU para entornos sin GPU: las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) caben en menos de 1 GB de RAM y permiten ejecución en portátiles convencionales, útil para demos offline o entornos air-gapped.
- Filtrado y clasificación de texto en francés: aunque no está documentado como clasificador, un modelo conversacional pequeño puede adaptarse mediante prompting para tareas de etiquetado o extracción de información en corpus franceses.
- Investigación sobre alineación y seguridad: la variante "abliterated" es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparar respuestas frente a la versión alineada y analizar sesgos y riesgos en modelos pequeños.
- Despliegue en aplicaciones de borde con requisitos de privacidad: al ejecutarse localmente en hardware de consumo, permite procesar conversaciones en francés sin enviar datos a servicios en la nube, adecuado para prototipos con datos sensibles.
- Generación de texto creativo y asistencia de escritura en francés: el modelo puede emplearse para borradores, reescritura o generación de ideas, aunque la calidad esperable es limitada por su tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas, y no se dispone de la model card del modelo base para consultar dichos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB y 1 GB según cuantización (IQ1_S ≈ 0,4 GB de fichero; Q6_K ≈ 0,7 GB de fichero; el uso real de memoria incluye overhead del contexto y del runtime, típicamente 0,3-0,8 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo modernas e incluso en iGPUs y CPUs.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que se requeriría el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Por el tamaño (sub-1B) y las cuantizaciones de 4 bits, se espera una latencia muy baja en CPU moderna y throughput alto en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Luth-2-0.8B-abliterated (esta ficha) | 0,75B | no disponible | fr | Apache 2.0 | GGUF, safetensors | Variante abliterated, cuantizaciones imatrix |
| Qwen2.5-0.5B | 0,49B | 32K (según documentación pública de Qwen) | multilingüe | Apache 2.0 | safetensors, GGUF | Modelo base de referencia de la familia Qwen; contexto y benchmarks públicos |
| Qwen2.5-1.5B | 1,54B | 32K (según documentación pública de Qwen) | multilingüe | Apache 2.0 | safetensors, GGUF | Mayor tamaño y capacidades, con benchmarks publicados |
| SmolLM2-1.7B | 1,7B | 8K (según documentación pública) | inglés principalmente | Apache 2.0 | safetensors, GGUF | Alternativa pequeña con benchmarks públicos |

Nota: los datos de Qwen2.5 y SmolLM2 provienen de conocimiento público general y no de la información proporcionada en esta ficha; se incluyen solo como referencia orientativa. No se dispone de comparaciones directas de rendimiento entre Luth-2 y estos modelos.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para francés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- La variante "abliterated" elimina o atenúa los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o inseguro. No es recomendable para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación elevado por el tamaño reducido del modelo (0,75B), especialmente en tareas de conocimiento factual, matemáticas o razonamiento complejo.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide garantizar conversaciones largas o documentos extensos.
- La licencia Apache 2.0 permite uso comercial, pero el carácter abliterated puede implicar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- La afirmación de la model card del cuantizador sobre que es un "vision model" no está respaldada por los metadatos del modelo base ni por ficheros mmproj en el repositorio; debe tratarse como no confirmada.
- No hay benchmarks publicados, por lo que la calidad real del modelo en tareas concretas es desconocida y requiere evaluación propia antes de producción.
- El repositorio incluye 24 cuantizaciones distintas; conviene seleccionar IQ4_XS o Q4_K_M para un equilibrio razonable entre calidad y tamaño, y evitar las cuantizaciones de 1-2 bits salvo para pruebas.
- El modelo base tiene 752 millones de parámetros, no 0,8B exactos; el nombre comercial redondea al alza.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Luth-2-0.8B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/LeVraiCNL/Luth-2-0.8B-abliterated
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/Luth-2-0.8B-abliterated-GGUF
- Página de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#Luth-2-0.8B-abliterated-i1-GGUF
- Dataset de SFT: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-SFT
- Dataset de RL: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-RL
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265
- Gráfica comparativa de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
