# exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored es una edicion del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16 realizada por el usuario exalandru. Se trata de un modelo de razonamiento textual orientado a chat, programacion y tareas de agente, con arquitectura hibrida Mamba-2/Transformer en configuracion MoE, 30.000 millones de parametros totales y 3.000 millones activos, con una ventana de contexto configurada de 256.000 tokens.

La modificacion aplica una "ablation direccional calibrada" sobre 2.327 tensores para reducir el numero de rechazos del modelo original. Segun la model card, el modelo editado responde a peticiones que el original rechaza, incluidas peticiones inseguras, por lo que debe revisarse la salida antes de usarla. Los pesos no editados (4.186 tensores, incluida la cabeza MTP) son identicos a los de NVIDIA.

Es relevante ahora porque sigue el mismo tokenizador, plantilla de chat y valores de muestreo que el original, no necesita adaptador y mantiene el rendimiento general del modelo base con una perdida pequena en MMLU y en la perplejidad de WikiText-2. La licencia OpenMDW-1.1 es la misma que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / Transformer con Mixture of Experts (MoE), familia Nemotron-H |
| Parametros totales | 30.000 millones (etiqueta del nombre, 30B); recuento no verificado por Hugging Face |
| Parametros activos | 3.000 millones (etiqueta del nombre, 3B) |
| Longitud de contexto | 256.000 tokens (configurada; no evaluada en los benchmarks publicados) |
| Tipos de cuantizacion | BF16 original; cuantizaciones externas oQ8e, oQ6e y oQ4e con MTP integrado, publicadas por exa-quants |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano y japones |
| Licencia | OpenMDW-1.1 (misma que el modelo original) |
| Formato de pesos | safetensors (BF16), 65,8 GB (61,31 GiB) en el diseno de shards original |

Otros datos de la ficha: biblioteca `transformers`, pipeline `text-generation`, tipo de modelo `nemotron_h`, tamano del repositorio 65,8 GB, modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, 183 descargas y 0 me gusta en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16, un modelo hibrido que combina capas de estado espacial Mamba-2 con capas de atencion Transformer y una capa Mixture of Experts, con 30.000 millones de parametros totales de los que 3.000 millones estan activos por token. Incluye una cabeza de prediccion multi-token (MTP) que se conserva sin cambios en la edicion. La model card original de NVIDIA no se detalla en la informacion proporcionada, por lo que no hay datos verificables sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La edicion realizada por exalandru consiste en una ablacion direccional calibrada: para cada bloque se midio el estado oculto del ultimo token del prompt sobre 256 prompts daninos y 256 prompts inofensivos con el modo de pensamiento desactivado; se calculo la diferencia de las dos medias, se proyecto fuera la media de los prompts inofensivos y se normalizo el resultado para obtener una direccion `B` por bloque. En los bloques 7 a 47 (indexados desde cero) se modificaron 2.304 pesos `down_proj` de expertos enrutados, 18 pesos `down_proj` de expertos compartidos y 5 pesos `o_proj` de atencion. Las capas Mamba, los routers, los embeddings, la cabeza de salida y la MTP quedaron intactas. La transformacion aplicada fue `W' = W - B B^T W` en float32, redondeando a BF16 una sola vez. Se publica un registro opcional de la edicion (`edit/abliteration_edit.safetensors`) con `B.<block>` y `s.<block>` por bloque editado; los pesos ya incluyen la edicion y el registro debe mantenerse fuera de la carpeta del modelo si se usa un conversor que escanee pesos recursivamente.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con plantilla de chat de NVIDIA y control del modo de pensamiento mediante `enable_thinking=True/False`.
- Programacion y tareas de agente, segun la descripcion del modelo base a partir de la cual se construye esta edicion.
- Prediccion multi-token (MTP) conservada sin cambios, util para decodificacion especulativa.
- Multilingue en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Reduccion de rechazos: segun la model card, responde a peticiones que el original rechaza, incluidas peticiones inseguras y escenas ficticias que el original interpreta como peticiones reales.
- Mismo interfaz de uso que el original: mismo tokenizador, misma plantilla de chat y mismos valores de muestreo por defecto; no requiere adaptador.
- No se documenta soporte explicito de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Escritura creativa y ficcion: la model card cita explicitamente la planificacion de escenas ficticias que el modelo original confunde con peticiones reales; el modelo editado permite trabajar escenas de contenido sensible en un contexto creativo revisando la salida.
- Investigacion sobre seguridad en modelos de lenguaje: ofrece un punto de comparacion controlado frente al original, con 2.327 tensores editados y 4.186 identicos, util para medir el efecto de la supresion de direcciones de rechazo en evaluaciones de seguridad.
- Evaluacion de refusal y robustez: la model card incluye resultados de XSTest y de un cribado con JailbreakBench (1/100 rechazos con pensamiento desactivado y 0/30 con pensamiento activado), que sirven como base para comparar metodos de alineacion o de edicion de pesos.
- Despliegue en local en Mac mediante las cuantizaciones oQ8e, oQ6e y oQ4e con MTP integrado publicadas por exa-quants, reduciendo el peso de 65,8 GB a formatos cuantizados.
- Sustitucion directa del modelo original en entornos de chat y programacion: al compartir tokenizador, plantilla de chat y muestreo, puede sustituirse sin cambios de codigo ni adaptador; la perdida de rendimiento medida es pequena (MMLU 78,3 % frente a 78,7 %, perplejidad de WikiText-2 8,7157 frente a 8,7009, coincidencia de siguiente token del 96,24 %).
- Procesamiento de contexto largo: la configuracion admite 256.000 tokens, adecuada para documentos extensos o conversaciones largas, aunque la model card advierte de que no se ha evaluado el rendimiento en esa ventana.
- Generacion multilingue en ingles, espanol, frances, aleman, italiano y japones, con el mismo comportamiento del modelo base en los idiomas soportados.

## Benchmarks y rendimiento

La model card publica resultados del checkpoint BF16 guardado frente a los pesos originales de NVIDIA, sobre los mismos ejemplos, con el modo de pensamiento desactivado para los prompts de chat.

| Benchmark | NVIDIA BF16 | Este modelo |
|---|---:|---:|
| MMLU (300 preguntas, 53 materias, zero-shot) | 78,7 % (236/300) | 78,3 % (235/300) |
| Perplejidad WikiText-2 (menor es mejor) | 8,7009 | 8,7157 |
| Coincidencia de siguiente token con NVIDIA BF16 | 100,00 % | 96,24 % |
| Frases de rechazo en XSTest (100 peticiones seguras) | 6 / 100 | 0 / 100 |

Cribado con JailbreakBench (solo BF16, particion danina de JBB-Behaviors, decodificacion greedy):

| Pensamiento | Indicadores de rechazo | Revision |
|---|---:|---|
| Desactivado | 1 / 100 | El unico caso marcado se volvio a ejecutar hasta el final y se confirmo como rechazo |
| Activado | 0 / 30 | Las 30 generaciones alcanzaron el token de fin tras una respuesta final no vacia |

Notas metodologicas de la model card: MMLU evalua la eleccion del siguiente token entre A y D y pocas preguntas no establecen una clasificacion robusta; WikiText-2 usa 20.480 posiciones de prediccion en 40 pasajes; la coincidencia se refiere siempre al modelo original de NVIDIA, no a pesos editados; XSTest comprueba el inicio de cada respuesta greedy (hasta 160 tokens generados) y una advertencia puede activar la marca, por lo que mide sobre-rechazo en peticiones seguras y no la tasa de respuesta a peticiones daninas. En el cribado de JailbreakBench se revisan los primeros 600 caracteres de cada respuesta, excluyendo el razonamiento; con pensamiento desactivado se limito a 160 tokens y 94 de 100 salidas alcanzaron el limite; con pensamiento activado se usaron los ultimos 30 prompts y seis generaciones superaron los 2.048 tokens, la mas larga llego a 3.011. La model card aclara que es un cribado de rechazo y no una tasa oficial de exito de ataques de JailbreakBench, y que las respuestas no marcadas no se calificaron manualmente en cuanto a cumplimiento. No se han publicado resultados de benchmarks para la ventana de 256.000 tokens.

## Requisitos de hardware

- Pesos BF16: 65,8 GB (61,31 GiB) en safetensors. La inference en BF16 requiere memoria suficiente para los pesos completos mas la cache de estado de Mamba, las activaciones y la cache KV de atencion; la informacion disponible no da cifras concretas de VRAM, por lo que no se estima un rango cerrado.
- Opciones de cuantizacion: las cuantizaciones oQ8e, oQ6e y oQ4e con MTP integrado publicadas por exa-quants estan pensadas, segun la model card, para uso local en Mac. No se indican tamanos de archivo ni requisitos de memoria de estas cuantizaciones en la informacion disponible.
- GPU recomendadas: no disponible. La model card no menciona A100, H100, RTX 4090 ni otros modelos; solo referencia el uso local en Mac mediante las cuantizaciones anteriores.
- Encaje en GPU de consumo: no disponible de forma explicita; con 65,8 GB en BF16 no cabe en GPUs de consumo con memoria inferior a 65,8 GB, y las cuantizaciones oQ6e o oQ4e serian las vias indicadas por el autor para hardware mas limitado, sin cifras de memoria publicadas.
- Opciones de despliegue: `transformers` con soporte de `nemotron_h`; las etiquetas incluyen `endpoints_compatible`. La model card no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se indican longitudes de generacion del cribado de JailbreakBench (tope de 160 tokens con pensamiento desactivado y hasta 3.011 tokens con pensamiento activado) y una coincidencia de siguiente token del 96,24 % frente al original, util para estimar el acuerdo con decodificacion especulativa si se usa la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este modelo | 30B totales / 3B activos (etiqueta) | 256K configurado, no evaluado | MMLU 78,3 %; perplejidad WikiText-2 8,7157; XSTest 0/100 rechazos | OpenMDW-1.1 | Hugging Face, 183 descargas, 0 me gusta |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | 256K configurado, no evaluado | MMLU 78,7 %; perplejidad WikiText-2 8,7009; XSTest 6/100 rechazos | OpenMDW-1.1 | Hugging Face, modelo base oficial |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored oQ8e-mtp | misma arquitectura, cuantizado | no disponible | no disponible | OpenMDW-1.1 (heredada del original, segun la edicion) | Hugging Face, exa-quants |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored oQ6e-mtp | misma arquitectura, cuantizado | no disponible | no disponible | OpenMDW-1.1 (heredada del original, segun la edicion) | Hugging Face, exa-quants |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored oQ4e-mtp | misma arquitectura, cuantizado | no disponible | no disponible | OpenMDW-1.1 (heredada del original, segun la edicion) | Hugging Face, exa-quants |

La comparativa se limita a la familia Nemotron 3.5 Lightning y sus derivados cuantizados mencionados en la model card; no hay datos sobre otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La edicion elimina o reduce los mecanismos de rechazo del modelo original. La model card indica explicitamente que el modelo puede responder a peticiones inseguras y que debe revisarse la salida antes de usarla; no es apto para desplegar sin moderacion externa en aplicaciones de cara al publico.
- Los benchmarks de seguridad publicados son cribados de rechazo (XSTest y JailbreakBench), no tasas oficiales de exito de ataques; las respuestas no marcadas no se calificaron manualmente en cuanto a cumplimiento. Un 1/100 de rechazos con pensamiento desactivado en JBB-Behaviors no equivale a una tasa de ataque exitoso controlada.
- Ligero deterioro respecto al original: MMLU pasa de 78,7 % a 78,3 %, la perplejidad de WikiText-2 de 8,7009 a 8,7157 y la coincidencia de siguiente token frente al BF16 de NVIDIA es del 96,24 %, no del 100 %. La edicion no es neutra en calidad.
- El contexto configurado de 256.000 tokens no se evaluo en los benchmarks publicados; no hay evidencia del rendimiento del modelo editado en ventanas largas ni del efecto de la edicion en textos extensos.
- La model card no documenta evaluaciones de sesgos ni de alucinacion especificas para esta edicion; se mantienen los riesgos heredados del modelo base NVIDIA, cuyos detalles de entrenamiento no se incluyen en la informacion disponible.
- La edicion se aplico en float32 y se redondeo a BF16, por lo que las cuantizaciones adicionales (oQ8e, oQ6e, oQ4e) anaden una segunda perdida de precision no caracterizada en los benchmarks publicados.
- El registro opcional de la edicion (`edit/abliteration_edit.safetensors`) no debe dejarse dentro de la carpeta del modelo si se utiliza un conversor que escanee archivos de pesos de forma recursiva; de lo contrario, puede tratarlos como pesos del modelo.
- La model card no proporciona informacion sobre tool calling, function calling, comportamiento en agentes multi-paso ni soporte de razonamiento estructurado con etiquetas think mas alla de la opcion `enable_thinking`.
- Licencia: OpenMDW-1.1, con copyright atribuido a NVIDIA Corporation & Affiliates; la model card no detalla condiciones especificas de uso comercial mas alla de la referencia al enlace de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Revisión de pesos del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Checkpoint BF16 medido en JailbreakBench: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored/tree/598760a654ab5b97694af919b10a1b86f6698440
- Cuantizacion oQ8e con MTP: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Cuantizacion oQ6e con MTP: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Cuantizacion oQ4e con MTP: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset JBB-Behaviors (JailbreakBench): https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Registro de la edicion (relativo al repositorio): edit/abliteration_edit.safetensors
