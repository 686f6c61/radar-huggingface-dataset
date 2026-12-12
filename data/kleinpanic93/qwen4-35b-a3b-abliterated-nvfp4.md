# kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA) del modelo Qwen4-35B-A3B en su variante "abliterated", un proceso de modificacion de pesos que elimina o atenua el comportamiento de rechazo (refusal) aprendido durante el alineamiento. El modelo original pertenece a la familia Qwen4, una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), aunque el checkpoint safetensors real registra 56.823.261.843 parametros totales. Lo publica el usuario kleinpanic93, no el equipo oficial de Qwen, y deriva del checkpoint orcarouter/Qwen4-35B-A3B-abliterated.

La relevancia de esta ficha es doble. Por un lado, documenta el primer caso de cuantizacion NVFP4 aplicada a un modelo Qwen4 con pipeline image-text-to-text, lo que implica capacidades multimodales (vision). Por otro lado, el caracter abliterated y la etiqueta "uncensored" lo situan en el terreno de los modelos sin filtros de seguridad, algo que condiciona por completo su uso en produccion. El repositorio es de acceso restringido (gated) y acumula muy pocas descargas (7) y cero likes en el momento de la consulta, lo que sugiere un artefacto reciente y poco validado por la comunidad.

La licencia declarada es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors cuantizado a 8 bits segun los tags de Hugging Face, con un tamano de repositorio de 46,9 GB. No hay informacion publicada sobre idiomas soportados ni sobre el proceso de entrenamiento del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Qwen4 (tag qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B en el nombre |
| Parametros activos | Aproximadamente 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA via ModelOpt); tag 8-bit en Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado NVFP4) |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated |
| Tamano del repositorio | 46,9 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, un transformer con capas de mezcla de expertos en las que solo se activa una fraccion de los parametros por token (aproximadamente 3B de 35B nominales, aunque el checkpoint cuantizado declara 56,8B totales). Esta configuracion busca el equilibrio entre capacidad y coste de inferencia: el computo por token es comparable a un modelo denso de 3B, mientras que la memoria de pesos se acerca a la de un modelo de 35B. La variante abliterated implica que los pesos han sido modificados mediante tecnicas de edicion de direcciones de activacion para suprimir la tendencia al rechazo, un procedimiento sin documentacion publica en este repositorio concreto.

La cuantizacion NVFP4 se ha realizado con ModelOpt (tag modelopt) y esta orientada a vLLM, segun los tags del repositorio. NVFP4 es un formato de coma flotante de 4 bits con escalas compartidas por bloques, disenado para las GPU Blackwell de NVIDIA; permite reducir el peso a la cuarta parte de FP16 con perdida de precision controlada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Tampoco se documenta el proceso de abliteration ni el dataset multimodal empleado para las capacidades image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen4 base.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada y genera texto.
- Razonamiento multi-paso y soporte de agentes, presumiblemente heredado del modelo base (no verificado en esta ficha).
- Tool calling / function calling: probable por herencia de la familia Qwen, pero no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Comportamiento sin filtros de rechazo (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Cuantizacion NVFP4 optimizada para inferencia en vLLM sobre hardware Blackwell.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration altera las respuestas ante prompts sensibles, comparando con el checkpoint original no modificado.
- Evaluacion de cuantizacion NVFP4: sirve como banco de pruebas para medir la degradacion de calidad de FP4 frente a FP16/BF16 en un MoE multimodal, util para equipos que preparan despliegues en GPU Blackwell.
- Procesamiento de documentos con imagenes en entornos de investigacion: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios, aunque sin garantias de produccion.
- Generacion de codigo y analisis tecnico en pipelines internos: el bajo numero de parametros activos (3B) reduce el coste por token frente a modelos densos de 35B, adecuado para tareas de autocompletado o revision en entornos controlados.
- Experimentacion con agentes multi-paso: la ventana de contexto no esta documentada, por lo que su uso en agentes requiere validacion previa de la longitud efectiva soportada.
- Red teaming y generacion de casos adversarios: la ausencia de rechazo lo hace util para construir datasets de pruebas de seguridad, siempre con las salvaguardas organizativas adecuadas.
- Prototipado de asistentes multimodales sin restricciones editoriales: en contextos de investigacion donde se necesita que el modelo no derive la conversacion por motivos de politica de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos NVFP4 de 4 bits y 56,8B parametros, el peso ocupa aproximadamente 28-30 GB, mas overhead de escalas y cache KV; el repositorio completo son 46,9 GB, lo que sugiere margen para metadatos y posible almacenamiento en 8 bits.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) por el soporte nativo de NVFP4; en arquitecturas anteriores la cuantizacion puede no ser compatible o requerir emulacion.
- Consumer GPU: probablemente viable en RTX 5090 (32 GB) con cuantizacion NVFP4, aunque no confirmado; en RTX 4090 (24 GB) el margen es ajustado y depende del contexto.
- Despliegue: vLLM es el runtime indicado por los tags (vllm); llama.cpp y Ollama no soportan NVFP4 de forma nativa en el momento de la consulta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | safetensors NVFP4 | Multimodal, sin filtros, gated |
| orcarouter/Qwen4-35B-A3B-abliterated | ~35B nominales | no disponible | Apache 2.0 (presumible) | safetensors | Checkpoint padre sin cuantizar |
| Qwen4-35B-A3B (original) | ~35B nominales | no disponible | Apache 2.0 (presumible) | safetensors | Version alineada con rechazo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o sesgado; no apto para exposicion directa a usuarios finales sin capas de moderacion externas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue y limita la reproducibilidad.
- Sesgos conocidos: no documentados, pero heredados del corpus de entrenamiento de Qwen4 y potencialmente amplificados por la eliminacion de rechazo.
- Riesgo de alucinacion: no evaluado; la cuantizacion NVFP4 puede incrementar la degradacion en tareas de razonamiento largo.
- Idiomas y contexto: sin informacion publicada; no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Compatibilidad hardware: NVFP4 requiere GPU Blackwell o emulacion; el soporte en vLLM puede variar segun version.
- Licencia Apache 2.0: permite uso comercial, pero el caracter uncensored traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Madurez: 7 descargas y 0 likes; sin validacion comunitaria ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
