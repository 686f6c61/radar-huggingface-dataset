# medic17/Qwen4-35B-A3B-Unbound-v1.4-Q4_K_M-GGUF

## Resumen

`medic17/Qwen4-35B-A3B-Unbound-v1.4-Q4_K_M-GGUF` es una cuantizacion GGUF en formato Q4_K_M del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (version 1.4), una variante "abliterated" y sin censura de Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento, codigo, tool calling y escritura creativa, con soporte declarado de entrada imagen-texto.

El modelo base Unbound v1.4 corrige problemas del Qwen4-35B-A3B original: respuestas en idioma incorrecto, llamadas a herramientas inestables y falta de espacio para responder tras el modo de razonamiento. La cuantizacion Q4_K_M reduce el peso a 37,31 GB totales repartidos en dos ficheros (23,23 GB el principal y 14,08 GB la tabla de embeddings, que puede residir en RAM del sistema), lo que permite ejecutarlo con llama.cpp en equipos con 24-32 GB de VRAM o con descarga parcial a CPU.

Es relevante ahora porque ofrece una alternativa local, sin filtros de contenido, con licencia Apache 2.0 y compatible con endpoints, orientada a desarrolladores que necesitan inferencia privada de un MoE grande en hardware de consumo o estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 56.376.690.560 (pesos completos segun metadatos del Hub); 35B-A3B segun nomenclatura |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama-server usa `--ctx-size 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ2_M; variantes "-Paired" con gate y up igualados (Q4_K_M-Paired, Q5_K_M-Paired, Q6_K-Paired, IQ3_M-Paired) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por cuantizacion |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La variante Unbound v1.4 de nokeepai aplica un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para retirar los filtros de contenido del modelo original, y anade ajustes para reducir respuestas en idioma incorrecto, estabilizar el tool calling y reservar espacio de respuesta despues del bloque de razonamiento (etiquetas think).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base o en la variante Unbound. La cuantizacion Q4_K_M emplea una tabla de embeddings de tipo Q5_0 separada del fichero principal (14,08 GB), disenada para poder mantenerse en RAM del sistema mediante `-ot per_layer_token_embd=CPU`. El autor menciona el uso de imatrix y layouts especificos documentados en `docs/QUANTIZATION.md`, aunque los detalles no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con recomendacion del autor de usar "low thinking" para chat y escritura.
- Generacion de codigo y tareas de programacion de distinta duracion.
- Tool calling / function calling, con mejoras de estabilidad respecto al modelo original segun el autor.
- Escritura creativa y roleplay, con preset de SillyTavern incluido en el repositorio base.
- Capacidades multilingues declaradas mediante la etiqueta `multilingual`; el autor indica que se han reducido las respuestas en idioma incorrecto.
- Soporte de entrada imagen-texto segun el pipeline declarado (`image-text-to-text`), aunque no se detallan las capacidades de vision en la informacion disponible.
- Comportamiento "uncensored" / "abliterated": el modelo no aplica los rechazos tipicos del modelo original.
- Compatible con endpoints (`endpoints_compatible`).

## Casos de uso

- Asistente de programacion local: el modelo puede generar codigo y llamar a herramientas en un servidor llama.cpp con `--jinja`, integrándose en flujos de edicion asistida y tareas de refactorizacion; su naturaleza MoE reduce el coste por token al activar solo ~3B parametros.
- Roleplay y escritura creativa sin restricciones: con el preset de SillyTavern y temperatura 0,7 / top-p 0,95 recomendados, el modelo mantiene conversaciones largas y personajes consistentes, aprovechando la ausencia de filtros de contenido.
- Atencion al cliente y chat multi-turno: la ventana de contexto configurable (8K en el ejemplo, ampliable) permite mantener historial de conversacion; el tool calling permite consultar APIs o bases de datos.
- Agentes con razonamiento multi-paso: el modo de pensamiento y el tool calling habilitan pipelines de agentes que planifican, invocan herramientas y sintetizan respuestas, con la advertencia de reservar tokens para la respuesta final.
- Analisis de imagenes con texto asociado: el pipeline `image-text-to-text` permite describir, resumir o extraer informacion de imagenes acompanadas de instrucciones, siempre que el runner GGUF soporte la parte multimodal.
- Generacion de contenido creativo y marketing: el modelo produce textos largos y estilizados sin las restricciones del modelo base, util para borradores y variaciones.
- Despliegue privado en estacion de trabajo: con la tabla de embeddings en RAM del sistema y el fichero principal en GPU, se puede servir un MoE de 35B en una RTX 4090 de 24 GB o en un equipo con 32 GB de RAM y GPU de 16-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 23,23 GB en el fichero principal; con la tabla de embeddings en CPU (`-ot per_layer_token_embd=CPU`) se necesitan aproximadamente 24 GB de VRAM mas la cache de contexto. Si la tabla va en GPU, el total ronda 37,31 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB) para la version completa en GPU; RTX 4090 (24 GB) o RTX 3090 (24 GB) para el fichero principal con tabla en CPU.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con la configuracion de tabla en RAM; en GPUs de 16 GB seria necesario bajar a IQ3_M/IQ2_M o descargar capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (a partir del GGUF), y cualquier runner compatible con Qwen4; el autor recomienda una build de llama.cpp compatible con Qwen4.
- Latencia y throughput estimados: no disponibles. El ejemplo del autor usa `--ctx-size 8192`, `--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 Q4_K_M (este) | 35B totales / ~3B activos (56,38B en metadatos) | No disponible (ejemplo 8K) | Apache 2.0 | GGUF | Abliterated, uncensored, tool calling |
| Qwen4-35B-A3B (base) | 35B / ~3B activos | No disponible | Apache 2.0 | safetensors / GGUF | Modelo original con filtros; Unbound corrige idioma y tool calling |
| Qwen4-35B-A3B-Unbound v1.3 GGUF | 35B / ~3B activos | No disponible | Apache 2.0 | GGUF | Version anterior; los segundos ficheros de v1.4 coinciden en checksum con v1.3 |
| Qwen4-35B-A3B-Unbound v1.4 (safetensors) | 35B / ~3B activos | No disponible | Apache 2.0 | safetensors | Pesos sin cuantizar del modelo base de esta ficha |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": puede generar contenido sensible, ofensivo o inapropiado; no es apto para productos orientados al publico general sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Aunque se declara multilingue y se han reducido respuestas en idioma incorrecto, la lista de idiomas soportados no esta disponible.
- El contexto maximo real no se especifica; el ejemplo usa 8K, y ampliarlo incrementa el consumo de VRAM/RAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4 y de la variante Unbound; conviene verificar las condiciones del modelo base y del autor de la abliteration.
- Requiere una build de llama.cpp compatible con Qwen4; runners antiguos pueden rechazar los tensores mixtos gate/up (de ahi las variantes "-Paired").
- El pipeline `image-text-to-text` esta declarado, pero no se detalla el soporte multimodal en llama.cpp; la parte de vision puede no funcionar en todos los runners.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/medic17/Qwen4-35B-A3B-Unbound-v1.4-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio GGUF del autor original: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/tree/v1.4
- Seccion "What unbound fixes": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#what-unbound-fixes
- Seccion "What's new in 1.4": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#whats-new-in-14
- Documentacion de cuantizacion: docs/QUANTIZATION.md (en el repositorio del autor)
- Guia de actualizacion desde 1.3: docs/UPGRADE.md (en el repositorio del autor)
- Preset de SillyTavern: sillytavern_qwen4_unbound_v1_4.json (en el repositorio del autor)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
