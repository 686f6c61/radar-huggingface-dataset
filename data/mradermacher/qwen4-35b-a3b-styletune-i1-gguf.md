# mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF

## Resumen

Qwen4-35B-A3B-StyleTune-i1-GGUF es una cuantizacion en formato GGUF del modelo Gryphe/Qwen4-35B-A3B-StyleTune, un fine-tune orientado a conversacion, rol e instrucciones con un "style tune" adicional. El trabajo de cuantizacion lo realiza mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, usando cuantizacion con imatrix (matriz de importancia) para preservar la calidad en tasas de compresion agresivas. El modelo base pertenece a la familia Qwen4 con una arquitectura MoE (Mixture of Experts) de 35B de parametros totales y aproximadamente 3B activos por token, segun indica el nombre "35B-A3B".

El resultado es un artefacto practico para inferencia local: un unico fichero GGUF que puede cargarse en llama.cpp, Ollama o cualquier runtime compatible, reduciendo los requisitos de memoria frente al modelo original en precision completa. Con 56.376.690.560 parametros reales reportados en safetensors, el modelo es mas grande de lo que sugiere el nombre comercial, lo que condiciona fuertemente el hardware necesario.

La relevancia de esta ficha radica en que permite evaluar rapidamente si este cuantizado encaja en un despliegue concreto: es un modelo de rol y escritura creativa afinado sobre una base Qwen4, con licencia Apache 2.0, lo que facilita su uso comercial, pero con un tamano que lo aleja de GPUs de consumo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun nomenclatura "A3B" |
| Parametros totales | 56.376.690.560 (dato real en safetensors); nombre comercial 35B |
| Parametros activos | aproximadamente 3B (segun "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_XS, IQ4_NL (small-IQ4_NL); fichero imatrix incluido |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), tal como refleja el sufijo "A3B" (aproximadamente 3B parametros activos por token sobre un total nominal de 35B). El fine-tune StyleTune parte de una base Qwen4 y se orienta a conversacion, instrucciones, roleplay y escritura creativa, segun las etiquetas de la model card. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la cuantizacion con imatrix: se calcula una matriz de importancia a partir de datos de calibracion y se usa para ponderar la cuantizacion, lo que mejora la perplejidad frente a cuantizaciones estaticas del mismo tamano. El repositorio incluye el fichero imatrix (0,5 GB) para que terceros puedan generar sus propias cuantizaciones. La model card indica ademas que el modelo base es multimodal (vision), y que los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional multi-turno con enfasis en estilo y tono (style-tune).
- Instrucciones y seguimiento de prompts en ingles.
- Escritura creativa: relatos, dialogos y ficcion.
- Roleplay y personificacion de personajes.
- Capacidad multimodal de vision heredada del modelo base (los ficheros mmproj estarian en el repositorio estatico).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Roleplay y compania conversacional: el fine-tune StyleTune esta disenado para mantener personajes y tono a lo largo de conversaciones largas; se desplegaria con llama.cpp u Ollama cargando el GGUF y gestionando el historial en el cliente.
- Escritura creativa asistida: generacion de relatos, dialogos y borradores narrativos donde el ajuste de estilo del modelo aporta coherencia tonal frente a una base generica.
- Prototipado de chatbots con personalidad: equipos que necesitan un asistente con voz propia para demos o productos internos, usando la licencia Apache 2.0 para evitar fricciones legales.
- Investigacion sobre fine-tuning y cuantizacion: el repositorio incluye imatrix y multiples niveles de cuantizacion, lo que permite estudiar la degradacion de calidad por tasa de compresion en un MoE grande.
- Inferencia local en estaciones de trabajo con GPU de 48 GB o mas: al ser un GGUF, se puede servir con llama.cpp o vLLM (soporte GGUF) sin necesidad de infraestructura de entrenamiento.
- Evaluacion comparativa de cuantizaciones: usar las variantes i1-Q2_K, IQ3_XXS y Q4_K_M para medir perplejidad y calidad subjetiva en tareas de escritura, aprovechando el fichero imatrix incluido.
- Generacion de contenido en ingles para blogs o guiones: el modelo esta limitado al ingles, por lo que encaja en flujos editoriales en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero i1-Q2_K ocupa 25,7 GB; las cuantizaciones de mayor calidad (Q4_K_M, Q5_K_M, Q6_K) seran sustancialmente mayores, aunque no se dispone de sus tamanos exactos en la informacion proporcionada.
- GPU recomendadas: para la cuantizacion Q2_K, una GPU de 32 GB (A100 40 GB, RTX A6000, L40S) o una RTX 5090 de 32 GB; para cuantizaciones de 4 bits o superiores, se necesita una A100 80 GB o H100 80 GB, o repartir el modelo entre varias GPUs.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) ni siquiera en la cuantizacion mas agresiva disponible; requeriria offloading a RAM del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el autor remite a las instrucciones de TheBloke para el manejo de ficheros multi-parte.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StyleTune-i1-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion imatrix de un fine-tune de rol y estilo |
| Gryphe/Qwen4-35B-A3B-StyleTune (base) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, mismo fine-tune |
| mradermacher/Qwen4-35B-A3B-StyleTune-GGUF (estatico) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix, mismo modelo base |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas degradara la calidad.
- Al ser un fine-tune orientado a rol y escritura creativa, puede producir contenido inventado o poco fiable en tareas factuales; riesgo de alucinacion elevado en dominios tecnicos.
- No hay informacion publicada sobre sesgos; al entrenarse sobre datos web y de ficcion, es probable que herede sesgos de esos corpus.
- La licencia Apache 2.0 permite uso comercial, pero el fine-tune puede arrastrar restricciones de los datos de entrenamiento no documentadas en la model card.
- El tamano real (56,4B parametros) supera ampliamente lo que sugiere el nombre "35B", lo que complica el despliegue en hardware de consumo.
- La cuantizacion Q2_K incluida en el repositorio es de baja calidad; el propio autor recomienda IQ3_XXS en su lugar.
- No se dispone de datos sobre tool calling, agentes ni contexto maximo, por lo que no debe asumirse su soporte en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF
- Modelo base: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-StyleTune-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
