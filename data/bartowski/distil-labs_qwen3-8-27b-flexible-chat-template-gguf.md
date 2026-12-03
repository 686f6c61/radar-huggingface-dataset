# bartowski/distil-labs_Qwen3.8-27B-flexible-chat-template-GGUF

## Resumen

distil-labs_Qwen3.8-27B-flexible-chat-template es un modelo de lenguaje y vision (image-text-to-text) afinado a partir de Qwen3.8-27B por distil-labs. Su caracteristica principal es una plantilla de chat "flexible" que permite renderizar mensajes de sistema despues del primer turno de la conversacion, algo poco habitual en los formatos de chat estandar. Esta pensado para el ajuste fino de modelos "estudiante" (destilacion) sobre conversaciones de agente en las que se inyectan mensajes de sistema a mitad del dialogo.

El modelo conserva el modo de razonamiento opcional (thinking mode) del modelo base Qwen3.8-27B y admite entrada de imagenes mediante un fichero mmproj en el ecosistema llama.cpp. Cuenta con 27.320.697.856 parametros totales (etiquetado como 28B en la model card del checkpoint de origen) y soporta decodificacion especulativa mediante MTP (multi-token prediction).

Esta ficha documenta la version cuantizada en GGUF publicada por bartowski, que ofrece un abanico de cuantizaciones con calibracion imatrix generadas con llama.cpp b12843, desde bf16 (54,66 GB) hasta Q4_K_L (18,80 GB), lo que permite desplegar el modelo en una amplia gama de hardware, incluido equipo de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con soporte multimodal image-text-to-text y decodificacion especulativa MTP |
| Parametros totales | 27.320.697.856 (etiquetado como 28B en la model card de origen) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones de bartowski); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen3.8-27B, afinado por distil-labs con una plantilla de chat personalizada. La innovacion central es el renderizado de mensajes de sistema despues del primer mensaje del dialogo, lo que permite entrenar modelos estudiante sobre trayectorias de agente donde se inyectan instrucciones de sistema a mitad de conversacion. Conserva el modo de razonamiento opcional del modelo base, con un bloque de razonamiento previo a la respuesta final.

La model card indica soporte de decodificacion especulativa mediante MTP (multi-token prediction), lo que puede acelerar la inferencia en llama.cpp. Las cuantizaciones de esta publicacion usan calibracion imatrix con llama.cpp b12843. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking opcional (etiquetas think) y niveles de esfuerzo de razonamiento configurables en la plantilla (por ejemplo, "xhigh").
- Entrada multimodal de imagenes mediante el fichero mmproj en llama.cpp.
- Soporte de tool calling / function calling con un formato XML especifico (bloques tool_call y function).
- Capacidad de razonar en lenguaje natural antes de emitir una llamada a funcion.
- Adecuado como modelo profesor para destilacion sobre conversaciones de agente con mensajes de sistema intercalados.
- Decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Destilacion de modelos estudiante: el modelo sirve como profesor para generar trayectorias de agente con mensajes de sistema inyectados a mitad de dialogo, aprovechando su plantilla flexible y su modo de razonamiento.
- Agentes con herramientas: el formato de tool calling XML permite integrarlo en pipelines donde el modelo decide que funcion invocar y con que parametros, con razonamiento previo explicito.
- Asistencia sobre documentos con imagenes: al aceptar entrada image-text-to-text, puede responder preguntas sobre capturas, diagramas o formularios junto a texto.
- Prototipado local de asistentes conversacionales: las cuantizaciones Q4 y Q5 permiten ejecutar el modelo en una sola GPU de consumo con llama.cpp u Ollama.
- Generacion de datos sinteticos para ajuste fino: su modo thinking y su plantilla de chat lo hacen util para producir conversaciones etiquetadas de alta calidad.
- Evaluacion de estrategias de razonamiento: permite comparar respuestas con y sin modo thinking y con distintos niveles de esfuerzo de razonamiento en la plantilla.
- Investigacion en formatos de chat no estandar: util para estudiar como afecta la posicion de los mensajes de sistema al comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: bf16 ~54,66 GB; Q8_0 ~29,05 GB; Q6_K ~23,78 GB; Q5_K_M ~20,85 GB; Q4_K_M ~17,38 GB; Q4_K_L ~18,80 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16 y Q8_0; RTX 4090 (24 GB) o A6000 (48 GB) para Q5 y Q6; GPUs de 16-24 GB para Q4.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o Q4_K_L en tarjetas de 16-24 GB (por ejemplo, RTX 4080, RTX 4090); las cuantizaciones Q5 y Q6 requieren 20-24 GB.
- Opciones de despliegue: llama.cpp (version b12843 o superior), Ollama, y servidores compatibles con endpoints OpenAI; el fichero mmproj es necesario para la entrada de imagenes.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP puede reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| distil-labs_Qwen3.8-27B-flexible-chat-template (esta ficha) | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors | Plantilla de chat flexible, vision, thinking mode |
| Qwen3.8-27B (modelo base) | ~28B | no disponible | Apache 2.0 | safetensors | Modelo original sin la plantilla flexible |
| Otras cuantizaciones GGUF de Qwen3.8-27B | ~28B | no disponible | Apache 2.0 | GGUF | Sin plantilla flexible ni ajuste de distil-labs |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La plantilla de chat no estandar (mensajes de sistema despues del primer turno) puede no ser compatible con frameworks que asumen un unico mensaje de sistema inicial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking no lo elimina.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.8-27B enlazados en la model card.
- Las cuantizaciones Q4 y Q5 pueden degradar la calidad respecto a bf16, especialmente en tareas de razonamiento y tool calling.
- La entrada de imagenes requiere el fichero mmproj y un runtime de llama.cpp con soporte multimodal; no todos los servidores lo admiten.
- No hay datos publicados de benchmarks que permitan validar el rendimiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/distil-labs_Qwen3.8-27B-flexible-chat-template-GGUF
- Modelo base: https://huggingface.co/distil-labs/Qwen3.8-27B-flexible-chat-template
- Modelo Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b12843: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
