# mradermacher/Neuron-27B-i1-GGUF

## Resumen

Neuron-27B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo Sethblocks/Neuron-27B, publicada por el usuario mradermacher, especializado en la generación de cuantizaciones con imatrix para la comunidad de inferencia local. El modelo base es un transformer denso de aproximadamente 26.900 millones de parámetros (26,9 B), orientado a conversación, roleplay, uso como agente y generación de código, según las etiquetas de la model card. Esta versión no es un modelo nuevo, sino una distribución de pesos cuantizados pensada para ejecutarse con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) en hardware de consumo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27 B en equipos con 16-24 GB de VRAM o incluso en configuraciones con menos memoria usando cuantizaciones agresivas, manteniendo buena parte de la calidad del original gracias al uso de matrices de importancia (imatrix). El repositorio incluye 23 variantes de cuantización que van desde IQ1_S (7,8 GB) hasta Q6_K (22,2 GB), además del fichero imatrix para generar cuantizaciones propias.

Cabe señalar que la información publicada es escasa: no se detallan la arquitectura interna del modelo base, la longitud de contexto, la licencia ni los datos de entrenamiento. Esta ficha refleja únicamente lo que consta en la información disponible y marca como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 305,8 GB (todas las variantes) |
| Modelo base | Sethblocks/Neuron-27B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base Sethblocks/Neuron-27B más allá de que se trata de un transformer denso de 26,9 B de parámetros. La model card del repositorio de cuantizaciones no incluye detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención, tipo de tokenizador ni innovaciones técnicas como decodificación especulativa o atención lineal.

Tampoco se documentan los datos de entrenamiento: no consta el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. Las etiquetas de la model card apuntan a un uso conversacional, de roleplay, de agente y de código, lo que sugiere un ajuste orientado a instrucciones y diálogo, pero no se aportan evidencias técnicas al respecto.

La contribución técnica de este repositorio es la cuantización: mradermacher ha generado las variantes i1 (cuantización con matrices de importancia) a partir del modelo en formato Hugging Face (convert_type: hf), con output_tensor_quantised activado. El fichero imatrix incluido (0,1 GB) permite a otros usuarios generar sus propias cuantizaciones con la misma matriz de importancia, lo que mejora la calidad respecto a cuantizaciones estáticas de tamaño equivalente.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational", por lo que está pensado para diálogo multi-turno.
- Roleplay: etiqueta explícita "roleplay", orientada a personajes y narrativa interactiva.
- Uso como agente: etiqueta "agent", lo que sugiere capacidad para seguir instrucciones en flujos de varios pasos, aunque no se documenta soporte formal de tool calling.
- Generación de código: etiqueta "code", orientada a tareas de programación, sin benchmarks publicados que lo respalden.
- Multilingüismo: limitado al inglés según el campo language de la model card; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio, modo thinking ni function calling estructurado.

## Casos de uso

- Asistente conversacional local: desplegar la cuantización Q4_K_M (16,8 GB) con llama.cpp u Ollama para un chatbot de escritorio en inglés que funcione sin conexión y sin enviar datos a la nube, aprovechando el ajuste conversacional del modelo base.
- Roleplay y narrativa interactiva: usar la variante Q5_K_M (19,4 GB) en LM Studio o KoboldCpp para sesiones de escritura creativa con personajes, donde el ajuste específico de roleplay del modelo base aporta coherencia de personaje a lo largo de la conversación.
- Generación de código en local: emplear IQ4_XS (15,4 GB) en un flujo de autocompletado o generación de fragmentos con llama.cpp, adecuado para entornos donde no se permite enviar código a APIs externas.
- Prototipado de agentes: usar Q4_K_S (15,7 GB) como motor de razonamiento en un pipeline de agente sencillo con llamadas a herramientas orquestadas externamente, dado que el modelo está etiquetado como "agent" aunque no se documente tool calling nativo.
- Evaluación de calidad frente a cuantización: comparar las variantes IQ3_S (12,7 GB) y Q4_K_M (16,8 GB) sobre el mismo conjunto de prompts para medir la degradación por cuantización antes de fijar una variante en producción.
- Generación de cuantizaciones propias: descargar el fichero imatrix (0,1 GB) y generar variantes a medida con llama.cpp para ajustar el equilibrio tamaño/calidad a un hardware concreto.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante Q6_K (22,2 GB) cabe en una RTX 3090 o 4090 con contexto moderado, ofreciendo una calidad prácticamente equivalente al modelo sin cuantizar según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y caché KV):
  - IQ1_S (7,8 GB): apta para GPU de 8-10 GB o CPU con 16 GB de RAM.
  - IQ2_M (10,5 GB): GPU de 12 GB (RTX 3060 12 GB, RTX 4070).
  - IQ3_S (12,7 GB): GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4080).
  - IQ4_XS (15,4 GB) y Q4_K_S (15,7 GB): GPU de 16-20 GB; en 16 GB requiere contexto reducido.
  - Q4_K_M (16,8 GB): GPU de 20-24 GB o RTX 4090 con contexto moderado.
  - Q5_K_M (19,4 GB): GPU de 24 GB (RTX 3090, RTX 4090, A10G).
  - Q6_K (22,2 GB): GPU de 24 GB con contexto corto; A100 40 GB o H100 para contexto amplio.
- GPU recomendadas: RTX 4090/3090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB u H100 para Q6_K con contexto largo; RTX 3060 12 GB para IQ2_M.
- Cabe en GPU de consumo: sí, desde IQ1_S hasta Q6_K según el modelo de GPU; las variantes Q4_K_M y Q5_K_M son las más equilibradas para 24 GB.
- Opciones de despliegue: llama.cpp (referencia para GGUF), Ollama, LM Studio, KoboldCpp, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la vía natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles; dependen de la GPU, la variante y la longitud de contexto. Como referencia orientativa, un modelo denso de 27 B en Q4_K_M en una RTX 4090 suele moverse en decenas de tokens por segundo, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neuron-27B (i1-GGUF) | 26,9 B | No disponible | No disponible | GGUF (23 variantes) | Foco en conversacion, roleplay, agente y codigo |
| Modelo base Sethblocks/Neuron-27B | 26,9 B | No disponible | No disponible | safetensors | Referencia sin cuantizar |
| Cuantizaciones estaticas Neuron-27B-GGUF | 26,9 B | No disponible | No disponible | GGUF | Mismo modelo sin imatrix, menor calidad a igual tamano |

No se dispone de información suficiente para comparar con modelos de otros autores de la misma categoría (por ejemplo, otras familias de 27 B orientadas a conversación) sin inventar datos. La comparación directa más fiable es frente al modelo base y frente a las cuantizaciones estáticas del mismo autor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Sethblocks/Neuron-27B antes de desplegarlo en producción.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: no se publica la longitud de contexto del modelo base, lo que impide planificar aplicaciones con ventanas largas.
- Alucinación: no hay evaluaciones publicadas de fidelidad; como todo modelo generativo, puede producir información falsa, especialmente en tareas factuales.
- Sesgos: no se documentan análisis de sesgos ni de seguridad; se desconoce el filtrado del dataset de entrenamiento.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (7,8-10,5 GB) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "para desesperados" y Q2_K_S es de "calidad muy baja".
- Tool calling: aunque la etiqueta "agent" está presente, no se documenta soporte formal de function calling estructurado; la integración con herramientas debe orquestarse externamente.
- Repositorio de gran tamaño: 305,8 GB en total; conviene descargar solo la variante necesaria para evitar consumo de disco y ancho de banda.
- Fecha de creación futura en los metadatos (2026-12-04): conviene tratar las fechas del repositorio con cautela.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Neuron-27B-i1-GGUF
- Modelo base: https://huggingface.co/Sethblocks/Neuron-27B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Neuron-27B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Neuron-27B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de tipos de cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
