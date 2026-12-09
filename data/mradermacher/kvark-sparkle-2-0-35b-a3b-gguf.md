# mradermacher/Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Egzakta, distribuido en formato GGUF por mradermacher. El nombre indica una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en inferencia: activa una fraccion pequena de sus pesos en cada paso, reduciendo el coste computacional frente a un modelo denso del mismo tamano. Los tags de la model card lo etiquetan como orientado a razonamiento (reasoning, efficient-reasoning), con soporte de multi-token prediction (mtp) y asociado a la familia Qwen4.

El repositorio de mradermacher ofrece cuantizaciones estaticas en formato GGUF (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y un suplemento multimodal (mmproj) en Q8_0 y f16, lo que sugiere capacidades de vision en el modelo base. El modelo base es Egzakta/Kvark-Sparkle-2.0-35B-A3B y la licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

Es relevante para desarrolladores que necesitan desplegar un modelo de razonamiento con huella de memoria moderada en hardware de consumo o servidores con una sola GPU, gracias a la combinacion de parametros activos reducidos y cuantizaciones de 25 a 60 GB. La informacion publica disponible es limitada: la model card del repositorio GGUF es una plantilla generica de cuantizacion sin detalles de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre); cifra no confirmada en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de una arquitectura MoE (tag moe) con prediccion multi-token (tag mtp) y vinculada a la familia Qwen4 (tag qwen4). El numero de parametros totales reportado por los safetensors del modelo base es de 56.376.690.560, superior a los 35B que sugiere el nombre comercial; esta discrepancia no queda aclarada en la documentacion publica. El sufijo A3B indica del orden de 3.000 millones de parametros activos por token, aunque no se especifica el numero de expertos, el numero de expertos activos por token ni la dimension de las capas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas mas alla de las mencionadas en los tags (reasoning, efficient-reasoning, mtp). La presencia de un fichero mmproj en las cuantizaciones indica que el modelo base incorpora un codificador multimodal, presumiblemente para entrada de imagenes, pero no se detalla su arquitectura ni los datos de entrenamiento visual.

## Capacidades

- Generacion de texto conversacional (tag conversational) en ingles.
- Razonamiento explicito orientado a eficiencia (tags reasoning y efficient-reasoning); la model card no describe el formato exacto de las etiquetas think.
- Prediccion multi-token (mtp), que puede acelerar la decodificacion en implementaciones compatibles.
- Entrada multimodal: la presencia de ficheros mmproj sugiere soporte de vision, aunque no se detalla en la model card.
- Inferencia eficiente por activacion dispersa de expertos (MoE con aproximadamente 3B parametros activos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Razonamiento asistido en entornos con una sola GPU: al activar solo unos 3B de parametros por token, el modelo puede ejecutarse en cuantizacion Q4_K_M (36,7 GB) en GPUs de 48 GB o en configuraciones multi-GPU de consumo, sirviendo para tareas de analisis y respuesta razonada.
- Despliegue local en estaciones de trabajo: con Q4_K_S (35,3 GB) o IQ4_XS (31,8 GB) el modelo cabe en una RTX 4090 de 24 GB solo si se reparte entre GPU y CPU mediante llama.cpp u Ollama, lo que permite prototipado sin infraestructura en la nube.
- Procesamiento de documentos con imagen: el suplemento mmproj (0,7-1,0 GB) habilita entrada visual, util para extraer informacion de capturas, diagramas o formularios en pipelines internos.
- Generacion de codigo y explicaciones tecnicas: el enfasis en razonamiento y la eficiencia de inferencia lo hacen adecuado para asistentes de programacion en local, aunque no se han publicado evaluaciones de HumanEval que lo confirmen.
- Chat multi-turno en ingles: el tag conversational y el formato GGUF permiten integrarlo en interfaces tipo chat con llama.cpp u Ollama para atencion interna o soporte en ingles.
- Investigacion sobre eficiencia MoE: al ser una cuantizacion estatica de un modelo MoE con MTP, sirve para estudiar el equilibrio calidad/velocidad entre Q2_K (25,7 GB) y Q8_0 (60,4 GB) en diferentes hardware.
- Experimentacion con decodificacion especulativa: el soporte de multi-token prediction puede aprovecharse en motores de inferencia que implementen MTP para reducir latencia, aunque no se dispone de cifras de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): Q2_K 25,7 GB; Q3_K_S 27,9 GB; IQ4_XS 31,8 GB; Q4_K_M 36,7 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Hay que anadir overhead de contexto y cache KV, no cuantificado en la informacion disponible.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; A100 40 GB o dos RTX 4090 para Q4_K_M; RTX 4090 24 GB solo con reparto GPU/CPU o cuantizaciones parciales.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) unicamente con offload parcial a CPU para Q3/Q4; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben Q3 y Q4 completos.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si la arquitectura Qwen4/MoE esta soportada, extremo no confirmado. Existen cuantizaciones imatrix en mradermacher/Kvark-Sparkle-2.0-35B-A3B-i1-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,4B / ~3B | no disponible | Apache 2.0 | GGUF, safetensors | MoE con MTP y mmproj |
| Qwen1.5-MoE-A2.7B | 14,3B / 2,7B | 32K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Referencia MoE eficiente de la familia Qwen |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | safetensors, GGUF | MoE con mas parametros activos |
| DeepSeek-V2-Lite | 15,7B / 2,4B | 32K | licencia propia | safetensors | MoE eficiente con atencion MLA |

Nota: los datos de los modelos comparados son de referencia general; la informacion proporcionada no incluye comparativas oficiales con este modelo.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta validado.
- No hay benchmarks publicados, por lo que la calidad real frente a modelos comparables es desconocida.
- Existe una discrepancia entre el nombre comercial (35B) y los parametros reales de safetensors (56,4B); conviene verificar la arquitectura antes de planificar el despliegue.
- La model card del repositorio GGUF es una plantilla generica de cuantizacion; no documenta sesgos, datos de entrenamiento ni limitaciones.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicadas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad en modelos MoE; se recomienda Q4_K_M o superior para produccion.
- El uso comercial esta permitido por Apache 2.0, pero el modelo base Egzakta/Kvark-Sparkle-2.0-35B-A3B debe verificarse por si tuviera terminos adicionales.
- El soporte de tool calling, agentes y contexto largo no esta confirmado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Kvark-Sparkle-2.0-35B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kvark-Sparkle-2.0-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
