# mradermacher/wind-edge-1.7-GGUF

## Resumen

wind-edge-1.7-GGUF es la colección de cuantizaciones en formato GGUF del modelo base Profundal/wind-edge-1.7, publicada por el usuario mradermacher. El modelo pertenece a la familia «wind» de north-ml (etiquetada también como «wind-edge» y asociada al sello «veyrian»), orientada a investigación en modelos de lenguaje conversacionales en inglés. El repositorio original tiene 204.896.256 parámetros según los metadatos del Hub, lo que sitúa al modelo en la categoría de modelos pequeños, aptos para ejecución local.

La relevancia de esta publicación radica en que facilita el despliegue del modelo en entornos con recursos limitados: ofrece 12 variantes de cuantización GGUF (desde Q2_K hasta f16) con tamaños de entre 0,2 GB y 0,5 GB, lo que permite ejecutarlo en CPU o en GPU de consumo mediante llama.cpp y herramientas compatibles. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales.

No se dispone de información detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos de evaluación del modelo base, ya que la model card del repositorio cuantizado solo documenta el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer, según librería transformers) |
| Parametros totales | 204.896.256 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en formato transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Profundal/wind-edge-1.7. Los metadatos del Hub indican que el modelo original se distribuye con la librería transformers y que la versión cuantizada se ha generado mediante conversión a GGUF con el script de cuantización de llama.cpp (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf). El número de parámetros (204,9 millones) es coherente con un transformer pequeño, pero no se especifican número de capas, dimensión oculta, mecanismo de atención ni vocabulario.

Tampoco hay información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio cuantizado se limita a documentar las variantes GGUF generadas y a remitir al modelo base para cualquier detalle adicional. Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación según el autor de la cuantización.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta «conversational» del repositorio.
- Modelo de lenguaje de propósito general orientado a investigación (etiquetas «research» y «generative-ai»).
- Ejecución local mediante GGUF en llama.cpp y herramientas compatibles.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Prototipado de chatbots conversacionales en inglés: el modelo puede desplegarse en local con llama.cpp usando las cuantizaciones Q4_K_M o Q5_K_M (0,2 GB) para iterar rápidamente sobre prompts y flujos conversacionales sin depender de APIs externas.
- Experimentación académica con modelos pequeños: con 204,9 millones de parámetros y licencia Apache 2.0, es adecuado para estudios de cuantización, análisis de degradación de calidad entre tipos de quant (Q2_K frente a Q8_0) y comparativas de eficiencia.
- Inferencia en dispositivos de borde: el tamaño de las cuantizaciones (0,2-0,3 GB) permite ejecutar el modelo en Raspberry Pi, portátiles sin GPU dedicada o móviles con llama.cpp, cubriendo tareas de generación de texto breve.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: al ser un modelo ligero y determinista en local, puede usarse como baseline en tests automatizados de calidad de respuestas conversacionales.
- Generación de texto asistida en aplicaciones de escritorio: mediante bindings de llama.cpp (por ejemplo, llama-cpp-python), el modelo puede incrustarse en herramientas ofimáticas o editores para autocompletado y resúmenes en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir el impacto de cada tipo de quant en perplejidad y velocidad para elegir el equilibrio adecuado en producción.
- Educación y demostraciones: su reducido tamaño facilita talleres y tutoriales sobre despliegue de LLM en local sin requerir hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB y 0,5 GB según la cuantización elegida (Q2_K a f16), más el overhead de la ventana de contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas son sobredimensionadas para su tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual e incluso en iGPU con memoria unificada.
- Cabe en CPU: sí, con las cuantizaciones Q4_K_M o Q5_K_M (0,2 GB) la inferencia en CPU es viable para uso interactivo.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa; requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa cuantitativa fiable. A continuación se comparan características estructurales con alternativas de tamaño similar (aproximadamente 200 millones de parámetros) ampliamente conocidas:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Idiomas |
|---|---|---|---|---|---|
| wind-edge-1.7 (este) | 204,9 M | no disponible | Apache 2.0 | Sí (12 quants) | en |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Sí | multilingüe |
| SmolLM2-135M | 135 M | 8.192 tokens | Apache 2.0 | Sí | en |
| Gemma 2 2B | 2,6 B | 8.192 tokens | Gemma Terms | Sí | multilingüe |

La comparativa se limita a parámetros, contexto, licencia y disponibilidad en GGUF; no hay datos de benchmarks para wind-edge-1.7 que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado presumiblemente en inglés, es esperable sesgo hacia contenidos y perspectivas anglófonas.
- Riesgo de alucinación: no cuantificado; los modelos de ~200 M de parámetros suelen presentar tasas elevadas de alucinación en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base es de terceros (Profundal) y conviene verificar su model card original por si añade condiciones.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S, Q4_K_M y Q8_0. No hay cuantizaciones ponderadas/imatrix disponibles, lo que limita la calidad máxima alcanzable en tamaños intermedios.
- El repositorio tiene 0 likes y unas 1.004 descargas en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La model card no documenta el pipeline de la tarea (pipeline: no disponible), por lo que la integración con transformers puede requerir configuración manual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/wind-edge-1.7-GGUF
- Modelo base: https://huggingface.co/Profundal/wind-edge-1.7
- Página de descargas del cuantizador: https://hf.tst.eu/model#wind-edge-1.7-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
