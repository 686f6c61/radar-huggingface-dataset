# mradermacher/granite-4.2-3b-abliterated-v7-i1-GGUF

## Resumen

`mradermacher/granite-4.2-3b-abliterated-v7-i1-GGUF` es una distribucion de pesos en formato GGUF de un modelo derivado de la familia Granite 4.2 de IBM, en su variante de 3.000 millones de parametros, sometido a un proceso de "abliteration" (una modificacion de pesos orientada a eliminar el comportamiento de rechazo alineado) por el usuario `Wednesdayse1`, y posteriormente cuantizado por `mradermacher`. El modelo base pertenece a la familia Granite 4.x de IBM, orientada a tareas empresariales, generacion de codigo y uso en produccion con contextos largos.

El repositorio es exclusivamente una coleccion de cuantizaciones GGUF (con y sin matriz de importancia) generadas con llama.cpp, pensadas para inferencia local en CPU y GPU de consumo. La model card no aporta informacion sobre arquitectura interna, datos de entrenamiento, licencia, idiomas ni benchmarks; solo documenta el proceso de cuantizacion y la lista de ficheros generados.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion de un modelo derivado no oficial, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin metadatos de licencia. Cualquier uso en produccion requiere verificar de forma independiente la licencia del modelo base y validar el comportamiento del modelo abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Granite 4.2 3B; no declarada en la model card) |
| Parametros totales | 1.887.800 (dato reportado en safetensors del repo base; inconsistente con la denominacion "3b", ver limitaciones) |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp, con y sin imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la model card proporcionada. El identificador indica que deriva de Granite 4.2 3B, familia de transformers densos de IBM, pero el repositorio no documenta numero de capas, dimensiones ocultas, tipo de atencion ni mecanismo de positional encoding. Tampoco se documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del corpus, fases de RLHF/DPO).

Lo unico documentado es el pipeline de cuantizacion: los comentarios de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que las cuantizaciones se generaron a partir de pesos en formato Hugging Face convertidos a GGUF. Se incluyen variantes con matriz de importancia (`weighted/imatrix quants`) y variantes sin ella. El proceso de abliteration aplicado por `Wednesdayse1` no se describe tecnicamente en este repositorio.

## Capacidades

- Generacion de texto autoregresiva en el formato estandar de llama.cpp.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Granite, no verificadas en esta distribucion.
- Soporte de tool calling / function calling: no confirmado para esta variante; depende de la plantilla de chat del modelo base, que no se incluye documentada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision o audio: no disponible.
- Comportamiento de rechazo reducido por construccion (modelo abliterado), lo que cambia el perfil de respuestas respecto al modelo base.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en CPU con llama.cpp sobre equipos de 8-16 GB de RAM, util para prototipado offline.
- Evaluacion de seguridad y alineacion: el caracter abliterado lo hace util como caso de estudio para medir como cambia la tasa de rechazo y la calidad de respuesta tras eliminar el alineamiento, en entornos de investigacion controlados.
- Pruebas de integracion con llama.cpp y Ollama: sirve para validar pipelines de despliegue GGUF (carga, plantilla de chat, muestreo) antes de mover a un modelo con licencia clara.
- Generacion de texto asistida en local para tareas de bajo riesgo (resumen, reformulacion) donde no se requiere trazabilidad de licencia, siempre que se valide la calidad con el modelo base.
- Benchmarking de cuantizacion: comparar la degradacion de perplejidad entre Q2_K, Q4_K_M y Q6_K sobre el mismo modelo base para calibrar decisiones de despliegue.
- Filtrado y clasificacion de texto a gran escala en local: con cuantizaciones Q2_K o IQ2_M cabe en equipos muy limitados para tareas de etiquetado simple, asumiendo perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,5-2 GB para Q2_K, 2-2,5 GB para Q4_K_M, 3-3,5 GB para Q6_K (estimacion orientativa segun el tamano declarado; no verificada).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano y solo aportan velocidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB; tambien en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-3b-abliterated-v7-i1-GGUF (este) | 1.887.800 (reportado) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Modelo base Granite 4.2 3B (IBM) | ~3B (segun denominacion) | no disponible | no disponible en esta ficha | safetensors | Hugging Face |
| Otras cuantizaciones GGUF de la familia Granite | ~3B | no disponible | depende del base | GGUF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Inconsistencia de metadatos: el campo de parametros totales (1.887.800) no cuadra con la denominacion "3b"; conviene verificar el modelo base antes de asumir el tamano real.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. La licencia del modelo base Granite de IBM debe verificarse por separado y prevalece.
- Modelo abliterado: la eliminacion del comportamiento de rechazo puede aumentar la probabilidad de contenido inapropiado, danino o factualmente incorrecto. No recomendado para aplicaciones orientadas al usuario final sin filtros adicionales.
- Sin pipeline declarado, sin idiomas declarados y sin benchmarks: no hay evidencia publicada de calidad ni de cobertura linguistica.
- Riesgo de alucinacion: no evaluado en esta variante; el proceso de abliteration puede alterar calibracion y coherencia.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en 2026-12-03: sin validacion comunitaria.
- La model card no incluye plantilla de chat ni instrucciones de uso; la integracion con herramientas y agentes requiere reconstruir el formato a partir del modelo base.
- El proceso de cuantizacion a Q2/IQ1/IQ2 degrada notablemente la calidad; no usar cuantizaciones por debajo de Q4_K_M para tareas que requieran precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v7-i1-GGUF
- Modelo de origen de la abliteration: https://huggingface.co/Wednesdayse1/granite-4.2-3b-abliterated-v7
- Familia Granite de IBM: https://huggingface.co/ibm-granite
- llama.cpp (motor de cuantizacion e inferencia): https://github.com/ggerganov/llama.cpp
