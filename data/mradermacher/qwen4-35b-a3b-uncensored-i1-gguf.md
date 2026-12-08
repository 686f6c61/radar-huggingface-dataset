# mradermacher/Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo kitaniai/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin censura) de la familia Qwen4. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, aunque el dato real de safetensors del repositorio asciende a 56.376.690.560 parametros totales, lo que sugiere que la nomenclatura "35B-A3B" no coincide exactamente con el conteo efectivo del checkpoint subyacente.

El modelo base ha sido modificado mediante tecnicas de "abliteration", un proceso que elimina o atenua los mecanismos de rechazo aprendidos por el modelo original, de modo que responde a practicamente cualquier peticion sin las salvaguardas conversacionales habituales. La model card menciona ademas que se trata de un modelo con capacidad de vision, cuyos ficheros mmproj se distribuyen en el repositorio estatico complementario.

Esta ficha describe especificamente el repositorio de cuantizaciones i1 (imatrix) publicado por mradermacher, que ofrece desde Q2_K hasta Q6_K en formatos K-quant e IQ-quant, con tamanos que van de 25,7 GB a 51,8 GB. Es relevante para quienes necesitan ejecutar localmente un modelo de gran tamano con contexto conversacional y capacidad multimodal en hardware de gama alta, aceptando el compromiso de calidad que implica la cuantizacion y las implicaciones eticas de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); el nombre indica 35B |
| Parametros activos | aproximadamente 3B segun el sufijo A3B; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); versiones estaticas en repositorio aparte |
| Idiomas soportados | ingles (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado de 0,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura del nombre: "35B-A3B" sugiere un transformer con mezcla de expertos en el que se activan aproximadamente 3.000 millones de parametros por token sobre un total nominal de 35.000 millones. No obstante, el recuento real de pesos safetensors (56.376.690.560) es notablemente superior, lo que puede deberse a parametros no activos, embeddings, cabezas multimodales u otros componentes no contabilizados en la etiqueta comercial. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento.

El rasgo tecnico diferencial es el proceso de "abliteration" aplicado por kitaniai sobre el modelo Qwen4 original: se elimina la direccion de rechazo en el espacio de activaciones para que el modelo no se niegue a responder. La cuantizacion i1 de mradermacher utiliza ficheros imatrix (importance matrix) para preservar mejor la calidad en tasas de bits bajas, y ofrece tanto K-quants clasicos como IQ-quants, estos ultimos generalmente preferibles a igual tamano segun las notas del autor. La model card indica que el modelo base es multimodal (vision), con ficheros mmproj en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Respuesta sin rechazos ante practicamente cualquier peticion, incluido contenido que los modelos alineados convencionalmente declinarian.
- Capacidad de vision segun la model card (ficheros mmproj en el repositorio estatico), aunque no se detallan tareas concretas.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, pero esperable en un modelo de esta familia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingue: la model card solo declara ingles; no se confirman otros idiomas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin salvaguardas conversacionales, comparando respuestas frente a la version original de Qwen4 para analizar que capacidades y sesgos afloran al eliminar el rechazo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el autor necesita un modelo que no imponga filtros editoriales, ejecutado localmente con llama.cpp u Ollama.
- Despliegue local en estaciones de trabajo de gama alta: con la cuantizacion i1-Q4_K_M (36,7 GB) el modelo cabe en GPUs con 48 GB de VRAM o en configuraciones multi-GPU, permitiendo inferencia privada sin dependencia de API.
- Procesamiento de documentos con componente visual: si se carga el mmproj correspondiente, puede emplearse para tareas de descripcion de imagenes o extraccion de informacion de capturas, siempre que se valide la calidad de la cuantizacion.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye fichero imatrix y multiples variantes, lo que lo convierte en un banco de pruebas para comparar perplejidad y calidad entre IQ-quants y K-quants a distintos tamanos.
- Fine-tuning o destilacion sobre una base sin censura: util como punto de partida para proyectos de investigacion que requieran un modelo base permisivo, aunque el formato GGUF no es el ideal para entrenamiento y habria que recurrir al modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 26 GB (i1-Q2_K) y 52 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 36,7 GB y la i1-Q4_K_S 35,3 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB o configuraciones multi-GPU (2x RTX 4090 24 GB) para las cuantizaciones medias y altas.
- Cabe en consumer GPU: la RTX 4090 (24 GB) no admite ninguna variante completa; seria necesario repartir capas en RAM (offload) o usar dos GPUs. La i1-Q2_K (25,7 GB) queda al limite y requeriria offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-i1-GGUF (este) | 56,4B (nominal 35B-A3B) | no disponible | Apache 2.0 | GGUF i1 | Variante abliterated, vision, cuantizaciones imatrix |
| Qwen4-35B-A3B-Uncensored (base) | 56,4B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, capacidad completa |
| Qwen4-35B-A3B-Uncensored-GGUF (estatico) | 56,4B | no disponible | Apache 2.0 | GGUF estatico | Mismas cuantizaciones sin imatrix, posiblemente menor calidad a igual tamano |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo elevado de alucinacion: no hay datos sobre alineamiento ni evaluaciones que cuantifiquen la fiabilidad factual.
- La cuantizacion introduce perdida de calidad, especialmente en las variantes Q2 y Q3; las notas del autor advierten que IQ3_XXS o IQ3_XS suelen ser mejores que sus equivalentes K-quant a igual tamano.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativa local; la responsabilidad recae en el desplegador.
- El recuento real de parametros (56,4B) difiere del nominal (35B), lo que puede afectar a las estimaciones de memoria y a la planificacion de hardware.
- No hay informacion sobre la longitud de contexto real ni sobre el soporte de tool calling, lo que limita su uso en pipelines de agentes sin validacion previa.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de likes sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
