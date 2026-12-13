# mradermacher/EVA-Hamanasu-Magnum-QwQ-32B-GGUF

## Resumen

EVA-Hamanasu-Magnum-QwQ-32B-GGUF es la versión cuantizada en formato GGUF del modelo fusionado EVA-Hamanasu-Magnum-QwQ-32B, publicado por el usuario ThijsL202 y empaquetado por mradermacher, un conocido generador de cuantizaciones para el ecosistema llama.cpp. Se trata de un merge de modelos (fusion mediante mergekit) que combina componentes de la familia QwQ de Qwen con otros modelos, dando lugar a un transformer denso de aproximadamente 32.760 millones de parámetros.

El modelo está pensado para inferencia local y en entornos con recursos limitados, ya que las cuantizaciones GGUF permiten ejecutarlo desde 12,4 GB (Q2_K) hasta 34,9 GB (Q8_0). Su nombre indica que hereda el modo de razonamiento de la familia QwQ, aunque no se ha publicado documentación técnica detallada sobre la composición exacta del merge, los datos de entrenamiento ni el proceso de alineación.

La relevancia de esta ficha radica en que permite evaluar rápidamente un modelo de razonamiento de 32B en formato GGUF, con opciones de cuantización bien definidas y compatibles con llama.cpp, Ollama y otros motores de inferencia locales. No obstante, la ausencia de benchmarks publicados y de información sobre licencia limita su uso en producción sin una validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo fusionado con mergekit; arquitectura base no detallada) |
| Parametros totales | 32.763.876.352 (≈32,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de modelos (merge) realizada con mergekit, según las etiquetas del repositorio. El modelo base es ThijsL202/EVA-Hamanasu-Magnum-QwQ-32B, del cual no se detalla la composición del merge ni los modelos de origen. Por el nombre se deduce la incorporación de componentes de la familia QwQ de Qwen, orientada al razonamiento, pero no se dispone de información verificable sobre la proporción de cada componente ni sobre la técnica de fusión empleada (por ejemplo, SLERP, TIES o DARE).

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino adicional tras el merge. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información disponible se limita al empaquetado GGUF y a las cuantizaciones generadas por mradermacher.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y orientado a diálogo multi-turno.
- Razonamiento: el nombre incluye "QwQ", lo que sugiere herencia del modo de razonamiento de la familia QwQ, con etiquetas think para cadenas de pensamiento.
- Capacidades de código y matemáticas: no verificadas ni documentadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (visión, audio, thinking mode explícito): no disponible.

## Casos de uso

- Asistencia conversacional local: el modelo puede desplegarse con llama.cpp u Ollama para gestionar conversaciones multi-turno en inglés, aprovechando su tamaño de 32B para mantener coherencia en diálogos largos, aunque el contexto máximo no está documentado.
- Prototipado de razonamiento en estación de trabajo: con cuantizaciones Q4_K_M (20 GB) o Q5_K_M (23,4 GB), puede ejecutarse en GPUs de consumo alto (RTX 4090 con 24 GB) para experimentar con cadenas de razonamiento sin depender de la nube.
- Evaluación comparativa de merges: útil para investigadores que quieran medir el efecto de fusiones con componentes QwQ frente al modelo original, usando las distintas cuantizaciones para aislar el impacto de la precisión.
- Generación de texto en pipelines offline: al ser GGUF, se integra en flujos batch sin conexión para tareas de redacción, resumen o reescritura en inglés.
- Sustituto de modelos propietarios en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que resulta adecuado para prototipos con información sensible.
- Base para ajuste fino posterior: el modelo base en safetensors (ThijsL202/EVA-Hamanasu-Magnum-QwQ-32B) puede servir como punto de partida para fine-tuning con LoRA, aunque la licencia no está clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~12,4 GB (Q2_K) hasta ~34,9 GB (Q8_0); se recomienda al menos Q4_K_M (~20 GB) para un equilibrio razonable calidad/velocidad.
- GPU recomendadas: A100 40/80 GB, H100 para Q8_0 y contextos largos; RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF; también es posible usar vLLM con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EVA-Hamanasu-Magnum-QwQ-32B-GGUF | 32,8B | no disponible | no disponible | GGUF | Merge con componente QwQ, cuantizaciones de mradermacher |
| QwQ-32B (Qwen) | 32,8B | 32.768 tokens (aprox.) | Apache 2.0 | safetensors, GGUF | Modelo oficial de razonamiento de Qwen, con benchmarks publicados |
| Qwen2.5-32B-Instruct | 32,8B | 128K tokens | Apache 2.0 | safetensors, GGUF | Modelo instructivo generalista de Qwen, ampliamente evaluado |
| DeepSeek-R1-Distill-Qwen-32B | 32,8B | 128K tokens | MIT | safetensors, GGUF | Destilado de razonamiento con benchmarks publicados |

La comparativa se basa en el tamaño y la categoría (32B orientado a razonamiento); los datos de contexto y licencia de los modelos alternativos corresponden a sus fichas oficiales, mientras que para el modelo evaluado no están disponibles.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a los modelos de origen, por lo que la calidad del merge es incierta.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Idioma limitado al inglés: no se ha documentado soporte para castellano u otros idiomas.
- Riesgo de alucinación: al ser un modelo fusionado sin documentación de alineación, la fiabilidad factual no está garantizada.
- Contexto desconocido: no se ha publicado la longitud máxima de contexto, lo que dificulta planificar cargas de trabajo con documentos largos.
- Sesgos: no se han documentado evaluaciones de sesgo; al derivar de modelos de origen no especificados, pueden heredarse sesgos de estos.
- Modelo de nicho con pocas descargas (68) y un solo like: la comunidad no lo ha validado de forma significativa.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EVA-Hamanasu-Magnum-QwQ-32B-GGUF
- Modelo base: https://huggingface.co/ThijsL202/EVA-Hamanasu-Magnum-QwQ-32B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/EVA-Hamanasu-Magnum-QwQ-32B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#EVA-Hamanasu-Magnum-QwQ-32B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
