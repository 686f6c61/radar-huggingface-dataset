# mradermacher/Neuron-27B-i1-GGUF

## Resumen

Neuron-27B-i1-GGUF es una colección de cuantizaciones GGUF del modelo Sethblocks/Neuron-27B, publicada por mradermacher. El modelo original es un transformer denso de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors), orientado a conversación, roleplay, uso como agente y generación de código. Esta versión no es un modelo nuevo: es un empaquetado en formato GGUF con cuantizaciones ponderadas mediante imatrix, pensado para ejecución local con llama.cpp y derivados.

La relevancia de esta ficha está en el formato de despliegue: al tratarse de cuantizaciones GGUF, permite ejecutar un modelo de ~27B en hardware de consumo mediante tipos de cuantización que van desde Q2_K (unos 11,2 GB) hasta Q6_K. El autor incluye además el fichero imatrix, que permite generar cuantizaciones propias con la misma matriz de importancia.

La información publicada es escasa: la model card no detalla arquitectura interna, dataset de entrenamiento, longitud de contexto ni licencia. Todos esos datos se marcan como no disponibles en esta ficha, salvo los que se pueden inferir del repositorio (tamaño, formato, idioma declarado y etiquetas de uso).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer denso, inferido del tamaño y del formato de pesos; no confirmado en la model card) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K, además de fichero imatrix |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamaño del repositorio | 50,9 GB |
| Modelo base | Sethblocks/Neuron-27B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Sethblocks/Neuron-27B en la documentación proporcionada: no se especifica si es un transformer estándar, si emplea atención lineal, decodificación especulativa u otra innovación. El recuento de parámetros (~26,9B) y el formato de pesos en safetensors son compatibles con un transformer denso, pero esto es una inferencia y no un dato confirmado.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Las etiquetas de la model card (conversational, roleplay, agent, code) sugieren un ajuste orientado a diálogo y tareas de agente, pero no se detalla el proceso. La única información técnica concreta es la relativa al proceso de cuantización: mradermacher ha generado cuantizaciones ponderadas con imatrix (etiqueta i1), lo que implica el uso de una matriz de importancia para preservar los pesos más relevantes en los tipos de cuantización bajos.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational".
- Roleplay y diálogo de personaje, según la etiqueta "roleplay".
- Uso como agente, según la etiqueta "agent"; no se detalla si soporta tool calling o function calling de forma nativa.
- Generación de código, según la etiqueta "code"; no se especifica el rendimiento ni los lenguajes cubiertos.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito (thinking) ni etiquetas think.

## Casos de uso

- Asistente conversacional local: al estar disponible en GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo, gestionando diálogos multi-turno en inglés sin depender de servicios en la nube. Adecuado por su tamaño (~27B) y su orientación conversacional declarada.
- Roleplay y narrativa interactiva: las etiquetas del modelo indican ajuste para roleplay; se puede desplegar en aplicaciones de ficción interactiva o chatbots de personaje con cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y VRAM.
- Agente de automatización de tareas: la etiqueta "agent" sugiere uso en flujos multi-paso; se integraría en un orquestador que gestione llamadas a herramientas, aunque la ausencia de documentación sobre tool calling obliga a validar esta capacidad empíricamente antes de producción.
- Generación de código en local: para entornos con requisitos de privacidad, una cuantización Q4_K_M permite ejecutar el modelo en una GPU de consumo y generar fragmentos de código sin enviar datos a terceros.
- Prototipado e investigación: el fichero imatrix incluido permite a investigadores generar sus propias cuantizaciones con distintos tipos y evaluar el impacto en calidad, útil para estudiar el efecto de la cuantización en modelos de ~27B.
- Despliegue en hardware limitado: la cuantización i1-Q2_K (11,2 GB) permite ejecutar el modelo en GPUs con 12-16 GB de VRAM, aunque con pérdida de calidad; útil para pruebas y demos.
- Fine-tuning posterior sobre la base original: quien necesite ajustar el modelo puede partir de Sethblocks/Neuron-27B en safetensors y usar las cuantizaciones solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead. La cuantización i1-Q2_K ocupa 11,2 GB; Q4_K_M se sitúa en torno a 16-17 GB; Q5_K_M en torno a 19-20 GB; Q6_K en torno a 22-23 GB (estimaciones basadas en el tamaño del modelo y el tipo de cuantización; no confirmadas por el autor).
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090, A10G, L4) o superiores; para Q2_K, GPUs con 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 12-16 GB solo con cuantizaciones bajas (Q2_K, IQ2, IQ3).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). No se documenta compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Sethblocks/Neuron-27B antes de cualquier despliegue en producción.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está documentado.
- Sin datos de benchmarks: no hay evidencia publicada sobre calidad, alucinación o robustez.
- Las cuantizaciones bajas (Q2_K, IQ1, IQ2) degradan la calidad de forma notable; el propio autor advierte que IQ3_XXS es probablemente mejor que i1-Q2_K.
- La model card no documenta soporte de tool calling ni de razonamiento multi-paso, pese a la etiqueta "agent"; conviene validarlo antes de usarlo en pipelines de agentes.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica disponible para este modelo.
- Sesgos: no documentados; al ser un modelo entrenado principalmente en inglés, es probable que presente sesgos culturales y lingüísticos de ese dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Neuron-27B-i1-GGUF
- Modelo base: https://huggingface.co/Sethblocks/Neuron-27B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Neuron-27B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Neuron-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
