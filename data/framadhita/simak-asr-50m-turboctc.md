# framadhita/simak-asr-50m-turboctc

## Resumen

SimakASR-TurboCTC-41m es un modelo de reconocimiento automático del habla (ASR) en indonesio disenado para transcripcion en streaming, es decir, con latencia acotada y memoria constante sobre audio en vivo. Lo desarrolla el autor independiente framadhita y se presenta como una adaptacion del modelo Granite 5.0 TurboCTC (arXiv:2609.20104) a una configuracion pequena y causal. Su interes radica en que reestructura toda la cadena, desde la extraccion de caracteristicas hasta la decodificacion CTC, para eliminar cualquier dependencia de contexto futuro mas alla del fragmento activo.

El modelo tiene 50.866.304 parametros reales segun los pesos en safetensors y un tamano de repositorio de aproximadamente 0,1 GB, lo que lo situa en la gama de modelos ligeros aptos para CPU, dispositivos de borde y GPU unica. Emite subpalabras en indonesio de forma incremental tras cada fragmento de 640 ms, manteniendo un contexto izquierdo acotado de 10,24 segundos.

Es relevante ahora porque cubre un nicho poco atendido: ASR en indonesio con arquitectura nativamente causal para produccion en tiempo real, sin necesidad de ventanas offline grandes. No obstante, la informacion publicada es escasa en cuanto a licencia, idiomas declarados, benchmarks y datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal por fragmentos (chunk-wise hybrid causal) con cabecera CTC |
| Parametros totales | 50.866.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 fragmentos pasados + 1 actual = 128 frames (10,24 s) de contexto izquierdo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (entrenado exclusivamente con habla en indonesio) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo es un Conformer causal de 10 capas con dimension oculta de 512 (8 cabezas de atencion de 64 dimensiones) y expansion FFN de 2x (dimension interna 1.024). La primera y segunda capas aplican subsampling temporal de 2x cada una, pasando de 50 Hz a 12,5 Hz. El modulo convolucional usa Conv1d depthwise causal con kernel 7 y expansion GLU de 2x. La atencion es hibrida por fragmentos: bidireccional dentro de cada fragmento y causal entre fragmentos, con cache KV limitada a 15 fragmentos pasados. Las convoluciones usan padding solo a la izquierda con cache de frontera rodante, y el frontend acustico aplica STFT con padding izquierdo, suelo de rango dinamico acumulativo, CMVN acumulativo y deltas causales. La decodificacion CTC es con estado, recordando solo el ultimo token emitido entre fragmentos.

El entrenamiento se realizo exclusivamente con habla en indonesio procedente de GigaSpeech 2 y Mozilla Common Voice. No se especifican el numero de tokens de audio, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en ASR). La innovacion tecnica destacable es la conversion completa de un modelo TurboCTC offline a un pipeline causal con cero lookahead futuro, incluyendo caches por capa de atencion y convolucion.

## Capacidades

- Transcripcion de voz en indonesio en modo streaming con latencia de 640 ms por fragmento.
- Emision incremental de subpalabras tras cada fragmento, con memoria constante.
- Contexto izquierdo acotado de hasta 10,24 segundos para mantener coherencia entre fragmentos.
- Inferencia eficiente en CPU, dispositivos de borde y GPU unica gracias a su tamano reducido.
- Soporte de audio en vivo con caches de estado por capa (KV y convolucion).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de ASR.
- Capacidad multilingue limitada al indonesio.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas en indonesio: el modelo emite texto cada 640 ms con contexto de 10,24 s, adecuado para subtitulos con retardo perceptible bajo.
- Transcripcion de atencion al cliente telefonica: al operar en streaming con memoria constante, puede procesar llamadas largas sin crecimiento de memoria y generar transcripciones en tiempo real.
- Asistentes de voz embebidos en dispositivos de borde: sus 50,9 millones de parametros y su diseno causal permiten ejecucion en CPU o SoC de bajo consumo.
- Indexacion y busqueda de audio en plataformas de podcast o radio: transcripcion incremental de emisiones largas en indonesio para generar indices consultables.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en vivo en eventos y clases en indonesio con latencia acotada.
- Analisis de conformidad y moderacion en centros de llamadas: transcripcion en tiempo real para deteccion de palabras clave y auditoria posterior.
- Prototipado rapido de pipelines ASR en indonesio: su formato safetensors y su naturaleza causal facilitan integraciones en servicios de streaming propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 0,1 GB del repositorio; en cuantizacion seria aun menor, aunque no se documentan formatos.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: al requerir custom_code, es necesario cargar con `trust_remote_code`; no se documenta soporte explicito en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia de fragmento declarada de 640 ms (8 frames de salida a 12,5 Hz); no se publican cifras de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de ASR en indonesio con arquitectura causal ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Solo soporta indonesio; no se declaran otros idiomas.
- Licencia no disponible: no puede asumirse uso comercial sin verificacion previa con el autor.
- Sin benchmarks publicados, por lo que el rendimiento real frente a alternativas no esta validado.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos CTC, especialmente en audio con ruido o acentos no representados en GigaSpeech 2 y Common Voice.
- El contexto izquierdo esta limitado a 10,24 s, lo que puede afectar a la coherencia en discursos con dependencias largas.
- Requiere `custom_code` para cargar el modelo, lo que anade dependencia del codigo del autor y posibles riesgos de seguridad si no se audita.
- Sin datos sobre sesgos demograficos o dialectales del entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/framadhita/simak-asr-50m-turboctc
- Paper de referencia (Granite 5.0 TurboCTC): https://arxiv.org/abs/2609.20104
- GigaSpeech 2: no disponible en la informacion proporcionada
- Mozilla Common Voice: no disponible en la informacion proporcionada
