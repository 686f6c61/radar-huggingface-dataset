# mradermacher/Faqih-R1-14B-Islamic-AI-GGUF

## Resumen

Faqih-R1-14B-Islamic-AI es un modelo de lenguaje de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) afinado para dominio islamico, publicado originalmente por el usuario hozifa1 en Hugging Face. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF realizada por mradermacher, un conocido generador de cuantizaciones de la comunidad, que distribuye el modelo en once variantes de cuantizacion estatica (desde Q2_K hasta Q8_0) para facilitar su ejecucion en hardware de consumo.

El modelo base se construye sobre la arquitectura Qwen2, segun las etiquetas de la model card, y esta disenado para generacion de texto conversacional en ingles, con especializacion en contenido religioso islamico. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque el autor original no ha publicado informacion detallada sobre el proceso de entrenamiento, los datos utilizados ni los benchmarks.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores acceder a un modelo de 14B especializado en un dominio concreto en formato GGUF, listo para desplegar con llama.cpp, Ollama o herramientas compatibles, sin necesidad de GPUs de datacenter. No obstante, la ausencia de documentacion tecnica del modelo base limita seriamente cualquier evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun etiquetas de la model card) |
| Parametros totales | 14.770.033.664 (aproximadamente 14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original presumiblemente en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, segun las etiquetas declaradas en la model card. El modelo fue afinado mediante la libreria Unsloth, lo que sugiere un proceso de fine-tuning eficiente en memoria, probablemente con LoRA o QLoRA, aunque no se especifica el metodo exacto ni el numero de tokens de entrenamiento.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, la presencia de fases de RLHF o DPO, ni innovaciones tecnicas especificas. La model card del repositorio cuantizado es puramente operativa (generada por mradermacher) y no incluye detalles del autor original. Las cuantizaciones son estaticas, sin variantes ponderadas por imatrix, lo que implica una calidad ligeramente inferior en los niveles bajos (Q2, Q3) en comparacion con cuantizaciones imatrix equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre tematica islamica.
- Fine-tuning de dominio: presumiblemente entrenado para responder sobre fiqh, historia islamica, teologia y practicas religiosas, aunque no hay documentacion que lo confirme.
- Formato conversacional (etiqueta `conversational` en Hugging Face), lo que sugiere soporte de plantillas de chat.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de arabe u otros idiomas a pesar del dominio islamico.

## Casos de uso

- Asistente conversacional de tematica islamica: el modelo puede gestionar dialogos multi-turno sobre cuestiones religiosas basicas en ingles, aprovechando su fine-tuning de dominio para respuestas mas contextualizadas que un modelo generalista del mismo tamano.
- Despliegue en hardware de consumo: con las variantes Q4_K_M (9,1 GB) o Q5_K_M (10,6 GB) puede ejecutarse en GPUs de consumo con 12-16 GB de VRAM, lo que facilita prototipos locales sin infraestructura cloud.
- Investigacion sobre fine-tuning de dominio: util como caso de estudio de como un modelo Qwen2 de 14B se adapta a un nicho concreto mediante Unsloth, para comparar con adaptaciones similares en otros dominios.
- Generacion de contenido educativo: redaccion de material divulgativo introductorio sobre historia y practicas islamicas en ingles, siempre con revision humana dado el riesgo de alucinacion en materia religiosa.
- Base para experimentos de RAG: al estar en GGUF y ser compatible con llama.cpp, puede integrarse en pipelines de recuperacion aumentada que anclen las respuestas a fuentes verificadas, mitigando las alucinaciones.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes, lo que permite medir el impacto de la cuantizacion en la calidad de las respuestas para este dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 6 GB (Q2_K, 5,9 GB de archivo) hasta aproximadamente 16 GB (Q8_0, 15,8 GB). Para Q4_K_M se recomiendan al menos 10-11 GB de VRAM considerando el contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4080, 4070 Ti Super o 3090 (16-24 GB) para Q5_K_M y Q6_K; RTX 4070, 4060 Ti 16 GB o similares para Q4_K_M.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 12 GB o mas para cuantizaciones Q4; con 8 GB solo caben Q2_K y Q3_K_S con contexto limitado, o bien ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Tambien puede usarse con text-generation-inference si se convierte a safetensors, aunque el formato nativo del repositorio es GGUF.
- Latencia y throughput: no disponibles. Dependen en gran medida del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Faqih-R1-14B-Islamic-AI (GGUF) | 14,8B | no disponible | Apache 2.0 | GGUF | Fine-tuning islamico, sin benchmarks publicados |
| Qwen2-14B (base) | 14,8B | no disponible en la informacion | Apache 2.0 | safetensors, GGUF | Modelo generalista original; misma arquitectura |
| Mistral-Nemo-12B | 12B | 128K (segun su model card publica) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamano similar con contexto documentado |
| Gemma-2-9B | 9B | 8K (segun su model card publica) | Gemma license | safetensors, GGUF | Menor, con licencia mas restrictiva |

La comparativa es limitada porque no hay datos de rendimiento del modelo evaluado. Frente a los generalistas, la ventaja teorica es la especializacion de dominio; la desventaja es la falta de documentacion y de evaluaciones publicadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion del proceso de entrenamiento: imposible evaluar objetivamente la calidad o comparar con alternativas.
- Riesgo elevado de alucinacion en materia religiosa: un modelo de 14B afinado sin datos verificables puede generar respuestas teologicamente incorrectas con aparente seguridad. No debe usarse como fuente de autoridad religiosa.
- Sesgos desconocidos: no se documenta la composicion del dataset ni los sesgos potenciales (escuela juridica, corriente teologica, sesgo geografico o cultural).
- Soporte limitado de idiomas: solo se declara ingles, lo que es una limitacion importante para un modelo de dominio islamico, donde el arabe seria esperable.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que complica el diseno de aplicaciones con documentos largos.
- Cuantizaciones estaticas sin imatrix: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Licencia Apache 2.0 permite uso comercial, pero el autor original no ofrece garantias ni soporte; la responsabilidad legal y etica del despliegue recae en el integrador.
- El repositorio pesa 102 GB en total; descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Faqih-R1-14B-Islamic-AI-GGUF
- Modelo base: https://huggingface.co/hozifa1/Faqih-R1-14B-Islamic-AI
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Faqih-R1-14B-Islamic-AI-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
