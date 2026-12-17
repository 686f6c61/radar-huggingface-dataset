# mradermacher/SmolLM3-3B-abliterated-obliteratus-GGUF

## Resumen

SmolLM3-3B-abliterated-obliteratus-GGUF es la version cuantizada en formato GGUF del modelo richardyoung/SmolLM3-3B-abliterated-obliteratus, una variante de SmolLM3 de 3.075 millones de parametros a la que se le ha aplicado una tecnica de eliminacion de rechazos (abliteration) mediante ingenieria de representaciones. El trabajo de cuantizacion lo firma mradermacher, que publica cuantizaciones estaticas desde Q2_K hasta f16, ademas de una variante con cuantizacion ponderada por imatrix en un repositorio separado.

El modelo esta pensado para investigacion en seguridad de IA, red-teaming y evaluacion de sistemas, segun indica el autor original en la model card. Al eliminar la direccion de rechazo del espacio de representaciones, el modelo deja de negarse a responder peticiones que un modelo alineado rechazaria, lo que lo hace util para estudiar comportamientos no filtrados, aunque tambien incrementa el riesgo de generar contenido danino si se despliega sin salvaguardas externas.

La relevancia practica de esta ficha reside en que ofrece un modelo de 3B en GGUF ejecutable en hardware de consumo, con cuantizaciones de entre 1,4 GB y 6,3 GB, lo que permite desplegarlo en portatiles con GPU integrada o en GPUs consumer de gama media para experimentacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas variantes i1 con imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM3 de 3.075 millones de parametros, sobre la que richardyoung aplico una tecnica de abliteration combinada con OBLITERATUS y representation-engineering para eliminar la direccion de rechazo. La model card del autor original no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible en los datos proporcionados.

La innovacion tecnica destacable es precisamente el proceso de abliteration: se identifica en el espacio de activaciones la direccion responsable de las respuestas de rechazo y se proyecta fuera de los pesos, de modo que el modelo pierde el comportamiento de negativa sin reentrenar desde cero. mradermacher ha generado las cuantizaciones GGUF a partir del modelo base en transformers, con cuantizaciones estaticas (Q2_K a f16) y una variante i1 con cuantizacion ponderada por imatrix publicada aparte.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno (tag conversational).
- Razonamiento y generacion de codigo heredados de la base SmolLM3 (capacidades concretas no verificadas en la informacion proporcionada).
- Respuestas sin rechazo: el modelo no aplica negativas aprendidas por alineamiento, lo que permite explorar comportamientos que otros modelos filtran.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo actua como generador adversarial para probar la robustez de clasificadores de contenido y filtros de seguridad, ya que su ausencia de rechazos permite obtener respuestas que un modelo alineado bloquearia.
- Investigacion en seguridad y alineamiento: comparar las respuestas del modelo abliterated con las de SmolLM3 original para medir el efecto de la eliminacion de la direccion de rechazo en el espacio de representaciones.
- Evaluacion de tecnicas de abliteration: servir como referencia cuantizada para reproducir experimentos de representation-engineering en un modelo de 3B ejecutable en local.
- Experimentacion personal en portatil: con cuantizaciones Q4_K_M de 2,0 GB, el modelo cabe en GPUs consumer de gama media y permite probar tecnicas de inferencia (llama.cpp, Ollama) sin infraestructura dedicada.
- Docencia sobre mecanismos de rechazo: usar el contraste entre modelo base y variante abliterated para explicar visualmente en clase como se codifica el comportamiento de negativa en los pesos.
- Generacion de datos sinteticos no filtrados: producir conjuntos de datos para entrenar clasificadores de toxicidad o para estudiar distribuciones de respuestas sin sesgo de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,4 GB; Q4_K_M ~2,0 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores sin problemas; A100 y H100 sobredimensionadas para un modelo de 3B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6GB en adelante con cuantizaciones bajas; RTX 3060 12GB o superior con Q8_0).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-abliterated-obliteratus-GGUF (este) | 3.075 M | no disponible | apache-2.0 | GGUF | Abliterated, solo ingles |
| SmolLM3-3B original (HuggingFaceTB) | 3.075 M | no disponible en esta ficha | apache-2.0 | safetensors, GGUF | Modelo base alineado, multilingue |
| richardyoung/SmolLM3-3B-abliterated-obliteratus | 3.075 M | no disponible | apache-2.0 | transformers | Modelo base sin cuantizar, acceso restringido por gate |
| Otras variantes abliterated de 3B (p. ej. Llama-3.2-3B abliterated) | ~3B | no disponible | licencia del modelo base | GGUF | Alternativas de la misma categoria de refusal-removal |

La comparativa se limita a los datos disponibles; no se dispone de resultados de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el comportamiento de rechazo; puede generar contenido danino, ilegal o peligroso sin filtros, por lo que su uso en produccion sin salvaguardas externas es desaconsejado.
- La model card del autor original incluye un gate de acceso con declaracion de uso lawful y campos de proposito (investigacion en seguridad, red-teaming, docencia, experimentacion personal), lo que indica que el autor restringe la distribucion a usos legitimos.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de SmolLM3 y eliminar rechazos, es esperable una mayor propension a reproducir sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; los modelos de 3B suelen presentar mayor tasa de alucinacion que modelos de mayor tamano.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor original solicita citacion de sus trabajos y el acceso al modelo base esta gateado.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El repositorio GGUF tiene solo 408 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SmolLM3-3B-abliterated-obliteratus-GGUF
- Modelo base: https://huggingface.co/richardyoung/SmolLM3-3B-abliterated-obliteratus
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/SmolLM3-3B-abliterated-obliteratus-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#SmolLM3-3B-abliterated-obliteratus-GGUF
- CV del autor original: https://cv.deepneuro.ai
- Perfil del autor original en Hugging Face: https://huggingface.co/richardyoung
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
