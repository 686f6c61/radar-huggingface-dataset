# mradermacher/Voidspark-26B-A4B-GGUF

## Resumen

Voidspark-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Voidspark-26B-A4B, un merge de tipo MoE (26.000 millones de parametros totales y unos 4.000 millones activos, segun la nomenclatura A4B) orientado a escritura creativa y conversacion en ingles. El modelo base es armstrong64/Voidspark-26B-A4B y estas cuantizaciones las publica mradermacher, un autor habitual en el ecosistema de ficheros GGUF para llama.cpp y derivados.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 26B de arquitectura dispersa en hardware de consumo mediante cuantizaciones de entre 10,9 GB (Q2_K) y 27,7 GB (Q8_0), con puntos intermedios como Q4_K_S (16,0 GB) o Q6_K (23,3 GB). Al estar etiquetado como merge basado en gemma4 con cabeza no atada ("untied-head") y estar especializado en escritura creativa, apunta a un caso de uso concreto de generacion de texto literario y narrativa conversacional.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del repositorio: no hay informacion publicada sobre benchmarks, licencia ni datos de entrenamiento, lo que limita la evaluacion rigurosa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (merge generado con mergekit; familia etiquetada como gemma4, cabeza no atada) |
| Parametros totales | 25.971.339.550 (aprox. 26B) |
| Parametros activos | Aprox. 4B (segun la nomenclatura "A4B"; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16 (segun etiquetas internas de la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers) |

## Arquitectura y entrenamiento

El modelo es un merge producido con mergekit a partir de modelos de la familia etiquetada como gemma4, con una arquitectura de mezcla de expertos de aproximadamente 26B de parametros totales y 4B activos. La etiqueta "untied-head" indica que la matriz del head de salida (LM head) no comparte pesos con los embeddings de entrada, un detalle relevante porque reduce la presion sobre la calidad de la representacion en la capa final, aunque no se especifica el impacto en tamano o rendimiento.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion de los datos, ni sobre si se aplicaron etapas de RLHF, DPO u otros ajustes por preferencias. Al tratarse de un merge de modelos existentes, el entrenamiento real corresponde a los modelos de origen, cuyos detalles no se recogen en la model card de esta publicacion.

## Capacidades

- Generacion de texto en ingles con enfoque declarado en escritura creativa (narrativa, ficcion, prosa).
- Conversacion multi-turno: el repositorio esta etiquetado como "conversational".
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible" en el Hub).
- Arquitectura MoE: activa aproximadamente 4B de 26B parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.
- Soporte de cuantizacion en multiples niveles, desde Q2_K hasta Q8_0, para adaptar calidad y memoria.
- No hay informacion disponible sobre tool calling, function calling, razonamiento multi-paso, capacidades de agentes, vision, audio o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Escritura creativa asistida: el modelo esta explicitamente etiquetado para creative-writing; se usaria para generar relatos, dialogos y continuaciones narrativas en ingles con decodificacion controlada por temperatura y top-p.
- Generacion de ficcion interactiva y juegos de texto: la combinacion de "conversational" y escritura creativa permite mantener personajes y tramas coherentes en sesiones de roleplay, con la cuantizacion Q4_K_S como compromiso entre calidad y velocidad.
- Prototipado de chatbots narrativos en local: al caber en una GPU de consumo en Q4_K_S (16,0 GB), se puede desplegar con llama.cpp u Ollama sin depender de servicios en la nube.
- Generacion de borradores de contenido largo en ingles: como asistente de redaccion de articulos, guiones o newsletters, siempre con revision humana por el riesgo de alucinacion.
- Investigacion sobre merges y arquitecturas MoE: el modelo sirve como caso de estudio para comparar el comportamiento de mezclas de expertos de 26B/4B activos frente a modelos densos equivalentes.
- Evaluacion comparativa de cuantizaciones: el rango de cuantizaciones disponible (Q2_K a Q8_0) permite medir en un mismo modelo la degradacion de perplejidad y calidad al reducir bits por peso.
- Inferencia en entornos con memoria limitada: la variante Q2_K (10,9 GB) permite ejecutar el modelo en estaciones de trabajo con 12-16 GB de VRAM o en CPU con memoria suficiente, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, mas overhead de contexto y cache KV):
  - Q2_K: 10,9 GB de pesos; requiere aproximadamente 12-14 GB de VRAM.
  - Q3_K_S: 12,6 GB; aproximadamente 14-16 GB de VRAM.
  - Q3_K_M: 13,7 GB; aproximadamente 15-17 GB de VRAM.
  - Q4_K_S: 16,0 GB; aproximadamente 18-20 GB de VRAM.
  - Q6_K: 23,3 GB; aproximadamente 25-27 GB de VRAM.
  - Q8_0: 27,7 GB; aproximadamente 30-32 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S y Q6_K con contexto moderado; A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 3090 (24 GB) para Q4_K_S y Q6_K.
- Cabe en GPU de consumo: si, en Q2_K, Q3_K_S y Q4_K_S en tarjetas de 16-24 GB (RTX 4060 Ti 16 GB, RTX 4090, RTX 3090); Q8_0 queda fuera de GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de memoria suficiente.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas; el calculo dependeria del hardware, la cuantizacion y la longitud de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voidspark-26B-A4B-GGUF | 26B totales / 4B activos | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| armstrong64/Voidspark-26B-A4B (base) | 26B totales / 4B activos | No disponible | No disponible | No disponible | Pesos transformers en Hugging Face |
| Otras cuantizaciones de mradermacher (familia gemma) | Variable | No disponible | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada; al ser un merge de modelos de origen no documentados, los sesgos heredados son desconocidos.
- Riesgo de alucinacion: no cuantificado; en tareas de escritura creativa es esperable cierto grado de invencion, que debe controlarse en usos factuales.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; no se indica longitud de contexto maxima, lo que impide garantizar sesiones largas.
- Restricciones de licencia: la licencia no esta disponible en los metadatos; no debe asumirse uso comercial permitido sin verificarla en el modelo base armstrong64/Voidspark-26B-A4B o en los modelos de origen del merge.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K_M suelen degradar la calidad; la model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S (rapida) y Q8_0 (mejor calidad). Las variantes IQ y ponderadas por imatrix no estaban disponibles en el momento de publicar la ficha.
- Trazabilidad: al ser un merge, el comportamiento final depende de los modelos de origen; no hay documentacion de evaluacion ni de seguridad en esta publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Voidspark-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Pagina de descargas de cuantizaciones (mradermacher): https://hf.tst.eu/model#Voidspark-26B-A4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
