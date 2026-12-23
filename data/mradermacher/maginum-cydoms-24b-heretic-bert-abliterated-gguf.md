# mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated, un modelo de lenguaje conversacional de aproximadamente 23.570 millones de parametros derivado de un proceso de "abliteration" (eliminacion de mecanismos de rechazo) y entrenamiento con datasets etiquetados como "harmful" y "harmless". El autor de esta recopilacion de cuantizaciones es mradermacher, conocido por publicar versiones GGUF de modelos open source para su uso en entornos con llama.cpp y herramientas compatibles.

El modelo base esta etiquetado con los terminos "heretic" y "abliterated", lo que indica que ha sido modificado para reducir las negativas de seguridad del modelo original, un enfoque que prioriza la utilidad sin restricciones sobre las salvaguardas alineadas. Se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~24B parametros en hardware de consumo gracias a las cuantizaciones GGUF disponibles (desde Q2_K de 9,0 GB hasta Q8_0), aunque con las advertencias importantes derivadas de su naturaleza "abliterated" y de la escasa documentacion tecnica disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 23.572.444.160 (~23,57B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 78,3 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base. Los metadatos indican que el modelo original se publico con la libreria `transformers`, lo que sugiere una arquitectura transformer convencional de tipo decoder-only, pero no se especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto. El tamano de 23,57B parametros es coherente con un modelo denso de la familia de 24B.

El proceso de entrenamiento documentado en la model card se limita a la lista de datasets utilizados: `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`, `heretic-org/Semantic-Harmless` y `heretic-org/Semantic-Harmful`. Estos datasets sugieren un entrenamiento de tipo "abliteration" o "heretic" en el que se contrastan comportamientos daninos y benignos para eliminar o reducir los mecanismos de rechazo del modelo base. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno (el modelo esta etiquetado como `conversational`).
- Razonamiento general y generacion de codigo: capacidad esperable por el tamano y la naturaleza del modelo base, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento extendido (thinking mode): no documentado.
- Vision, audio u otras modalidades: no disponibles.
- Comportamiento "abliterated": el modelo ha sido modificado para reducir negativas de seguridad, lo que constituye su rasgo diferencial respecto al modelo base.

## Casos de uso

- Investigacion sobre alineacion y seguridad en LLM: el modelo sirve como objeto de estudio para analizar como el proceso de abliteration afecta a los mecanismos de rechazo, comparando sus respuestas con las del modelo base no modificado.
- Entornos de generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o contenido narrativo donde el autor necesita un modelo que no aplique filtros de contenido, ejecutado localmente via GGUF en llama.cpp.
- Evaluacion de tecnicas de cuantizacion: las multiples variantes GGUF (Q2_K a Q8_0) permiten comparar la perdida de calidad frente al modelo en precision completa, util para investigacion de compresion.
- Prototipado de asistentes conversacionales en ingles en hardware de consumo: con la cuantizacion Q4_K_S (13,6 GB) el modelo puede ejecutarse en GPUs de 16-24 GB de VRAM, adecuado para pruebas de concepto locales.
- Analisis de sesgos y comportamiento en condiciones controladas: investigadores que necesitan un modelo sin salvaguardas para estudiar la generacion de contenido danino en un entorno aislado y con fines de auditoria.
- Despliegue en pipelines de inferencia local con llama.cpp u Ollama: al estar en formato GGUF, se integra en herramientas de inferencia local sin necesidad de infraestructura cloud, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K (~9,0 GB), Q3_K_S/M/L (~10-12 GB), Q4_K_S (~13,6 GB), Q4_K_M (~15 GB), Q5_K_S/M (~17-18 GB), Q6_K (~20 GB), Q8_0 (~25 GB), x-f16 (~48 GB). Los valores de Q3, Q5, Q6, Q8 y x-f16 son estimaciones basadas en el tamano tipico de estos formatos para un modelo de 23,57B parametros; solo Q2_K (9,0 GB) y Q4_K_S (13,6 GB) aparecen con tamano explicito en la model card.
- GPU recomendadas: para Q4_K_S, GPU con 16-24 GB de VRAM (RTX 4080, RTX 4090, A5000). Para Q8_0, A100 40GB o H100. Para Q2_K, GPU de 12 GB (RTX 3060 12GB, RTX 4070).
- Cabe en GPU de consumo: si, en configuraciones Q2_K a Q4_K_S con GPUs de 12-24 GB; las cuantizaciones superiores requieren GPUs profesionales o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se indica compatibilidad con vLLM o TGI para el formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF | 23,57B | no disponible | Apache 2.0 | GGUF (mradermacher) | Abliterated, solo ingles |
| Modelo base hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated | 23,57B | no disponible | Apache 2.0 | transformers (pesos completos) | Version sin cuantizar |
| Mistral-24B (referencia de categoria) | ~24B | no disponible | Apache 2.0 | GGUF y safetensors | Modelo denso de referencia; no confirmado como equivalente directo |
| Gemma 2 27B | 27B | 8K | Gemma Terms | GGUF y safetensors | Mayor tamano y contexto documentado, licencia mas restrictiva |

La comparativa con modelos de la misma categoria es limitada porque no se dispone de datos de rendimiento ni de contexto del modelo evaluado. Los modelos listados como referencia son aproximaciones de categoria; no se ha confirmado que compartan arquitectura o proposito con el modelo evaluado.

## Limitaciones y advertencias

- Naturaleza "abliterated": el modelo ha sido modificado para reducir los mecanismos de rechazo, lo que implica un mayor riesgo de generar contenido danino, sesgado o inapropiado sin las salvaguardas habituales. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Sesgos conocidos: no documentados, pero esperables en un modelo entrenado con datasets de comportamiento danino/benigno sin informacion sobre su composicion detallada.
- Riesgo de alucinacion: no cuantificado; como cualquier LLM de ~24B, existe riesgo de generar informacion falsa con apariencia de veracidad.
- Limitacion de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden conllevar implicaciones legales o eticas que el usuario debe evaluar; no hay clausulas adicionales documentadas.
- Documentacion tecnica escasa: no se especifican arquitectura, datos de entrenamiento, contexto ni benchmarks, lo que dificulta la evaluacion rigurosa en produccion.
- Cuantizaciones no ponderadas: la model card indica que las cuantizaciones weighted/imatrix no estan disponibles por el momento, solo las estaticas.
- Repo de 78,3 GB: el espacio de almacenamiento necesario para descargar todas las cuantizaciones es elevado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF
- Modelo base: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
