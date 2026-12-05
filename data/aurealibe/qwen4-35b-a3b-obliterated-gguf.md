# Aurealibe/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Aurealibe/Qwen4-35B-A3B-OBLITERATED-GGUF es una cuantizacion en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (sin censura) de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El modelo esta pensado para su uso con llama.cpp y entornos compatibles con GGUF, y conserva la capacidad multimodal image-text-to-text del modelo base, lo que permite entrada conjunta de imagenes y texto.

La relevancia de esta publicacion reside en que ofrece una version cuantizada de un modelo MoE de gran tamano con modificaciones de "abliteration" orientadas a eliminar los mecanismos de rechazo, empaquetada con tecnicas de cuantizacion con matriz de importancia (imatrix) para preservar calidad en bitrates bajos. El repositorio ocupa 16,7 GB, lo que sugiere cuantizaciones de 4-5 bits para un modelo de 35B, y declara compatibilidad con endpoints y uso conversacional.

Es importante senalar que el acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3B (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (bitrates concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 16,7 GB |
| Acceso | Restringido (gated) |
| Pipeline | image-text-to-text |
| Modelo base | OBLITERATUS/Qwen4-35B-A3B-OBLITERATED |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer con capas de mezcla de expertos (MoE), con 35.037.607.040 parametros totales y aproximadamente 3.000 millones activos por token, segun se deduce del identificador A3B. Esta configuracion busca mantener la capacidad de un modelo de gran tamano con un coste de computo por token reducido, similar a otros modelos MoE de la familia Qwen. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada multimodal (imagenes y texto) ademas de generacion de texto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. El termino "OBLITERATED" hace referencia a una modificacion de tipo "abliteration", una tecnica de edicion de pesos que busca eliminar las direcciones de activacion asociadas a rechazos y respuestas condicionadas por politicas de seguridad, dando lugar a un modelo "uncensored". La cuantizacion GGUF se ha realizado con imatrix, un metodo que calibra la cuantizacion por capas para reducir la perdida de calidad en modelos grandes. No hay datos publicados sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento y generacion de codigo, heredados de la familia Qwen4 (no verificado en la informacion disponible).
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para reducir los rechazos ante solicitudes que el modelo original rechazaria.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo Qwen4 original, util para analizar como se distribuyen las direcciones de rechazo en un MoE de 35B.
- Despliegue local en estaciones de trabajo con llama.cpp: al estar en formato GGUF con imatrix, puede ejecutarse en equipos con GPU consumer de gama alta o incluso en CPU con suficiente RAM, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales sin restricciones de contenido: util en entornos de investigacion donde se necesita explorar respuestas sin filtros previos, siempre con las salvaguardas externas adecuadas.
- Procesamiento de documentos con imagenes: gracias a su pipeline image-text-to-text, puede emplearse para extraer y describir informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion GGUF con imatrix de un modelo de 35B, sirve para medir la degradacion de calidad frente al modelo en safetensors en tareas de generacion y razonamiento.
- Fine-tuning y experimentacion sobre modelos MoE: el modelo base sin censura puede servir como punto de partida para ajustes especificos de dominio donde los rechazos del modelo original interfieren con el dataset de entrenamiento.
- Generacion de codigo en pipelines internos: si se confirma la herencia de capacidades de Qwen4, podria integrarse en herramientas de autocompletado o revision de codigo en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 16,7 GB, por lo que la cuantizacion principal requiere aproximadamente 17-20 GB de VRAM/RAM para cargar los pesos, mas el espacio para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para la cuantizacion de ~4-5 bits; A100 40/80 GB o H100 para cuantizaciones mayores o contextos largos.
- Cabe en GPU consumer: si, en tarjetas con 24 GB de VRAM para la cuantizacion incluida; en GPUs de 16 GB seria necesario usar cuantizaciones mas agresivas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con endpoints (etiqueta "endpoints_compatible"). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriria conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con ~3B parametros activos, el throughput esperado es superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35,0B | ~3B | no disponible | Apache 2.0 | GGUF | Gated |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35,0B | ~3B | no disponible | no disponible | safetensors (presumible) | no disponible |
| Modelo Qwen4-35B-A3B original | 35,0B | ~3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Modelo "abliterated" / "uncensored": la modificacion de pesos elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido danino, ofensivo o inexacto sin filtros. No es adecuado para aplicaciones de cara al publico sin salvaguardas externas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la abliteration puede agravar la tendencia a afirmar informacion falsa con confianza.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado en pipelines que no gestionen tokens de acceso.
- Idiomas y contexto no documentados: se desconoce la ventana de contexto real y la cobertura linguistica, lo que dificulta planificar su uso en produccion multilingue.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base y el modelo original Qwen4 pueden tener condiciones adicionales que no se detallan; conviene verificar la licencia del modelo base antes de uso comercial.
- Ausencia de benchmarks: no hay evaluaciones publicadas que permitan estimar la perdida de calidad introducida por la cuantizacion ni por la abliteration.
- Sin soporte verificado de tool calling ni de agentes: no se puede asumir su uso en flujos que dependan de function calling.
- El pipeline image-text-to-text en formato GGUF puede tener soporte limitado o experimental en llama.cpp, dependiendo de la version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aurealibe/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
