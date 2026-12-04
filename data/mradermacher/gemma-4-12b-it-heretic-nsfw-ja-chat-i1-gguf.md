# mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF

## Resumen

El modelo `gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF` es una cuantizacion en formato GGUF realizada por el usuario mradermacher sobre el modelo base `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`. Se trata de un fine-tune de la familia Gemma 4 de Google, con 11.907.350.576 parametros (aproximadamente 12B), orientado a conversacion en japones y con un ajuste de tipo "heretic" y contenido NSFW, lo que indica que se han relajado o eliminado las restricciones de seguridad del modelo original.

El modelo base parte de la arquitectura transformer decoder-only de Gemma 4, adaptada mediante fine-tuning conversacional sobre un modelo "it" (instruction-tuned) y posteriormente modificada para eliminar los rechazos de contenido (el termino "heretic" se usa habitualmente en la comunidad para modelos con el alignment de seguridad atenuado). El sufijo "ja-chat" indica especializacion en japones conversacional.

Esta ficha describe la version cuantizada i1 (imatrix) publicada en GGUF, que incluye un amplio conjunto de niveles de cuantizacion (desde IQ1_S hasta Q6_K) para facilitar el despliegue en hardware modesto mediante llama.cpp y herramientas compatibles. La relevancia actual radica en que permite ejecutar un modelo de ~12B especializado en japones en GPUs de consumo, aunque con las advertencias de contenido y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), segun modelo base |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible (el sufijo ja-chat sugiere especializacion en japones) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`, que a su vez deriva de la familia Gemma 4 de Google. Se trata de un transformer decoder-only de aproximadamente 11,9 mil millones de parametros. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas (RLHF, DPO u otras) en la informacion proporcionada.

El proceso de cuantizacion realizado por mradermacher utiliza tecnicas de imatrix (importance matrix) y cuantizacion ponderada, segun los metadatos de la model card (`imatrix`, `weighted/imatrix quants`). Esto permite generar versiones de baja precision (incluso IQ1_S e IQ2) con una perdida de calidad mas controlada que la cuantizacion estandar. El modelo base incorpora un ajuste "heretic" que, segun la convencion de la comunidad, implica la eliminacion o atenuacion de los mecanismos de rechazo de contenido del modelo original, y un fine-tune conversacional orientado al japones.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el ajuste "it" y "chat" del modelo base.
- Especializacion en japones (sufijo `ja-chat`), aunque no se detalla el nivel de competencia en otros idiomas.
- Contenido NSFW y sin las restricciones de seguridad habituales del modelo original (ajuste "heretic").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de chatbots en japones: el modelo puede gestionar conversaciones multi-turno en japones gracias a su ajuste `ja-chat`, adecuado para experimentar con asistentes conversacionales en ese idioma.
- Investigacion sobre alineacion y seguridad: al ser un modelo "heretic", resulta util para estudiar el comportamiento de modelos con las restricciones de seguridad atenuadas y comparar respuestas frente al modelo original.
- Generacion creativa de ficcion para adultos: el ajuste NSFW permite su uso en entornos controlados para escritura creativa de contenido explicito, siempre que se cumplan los requisitos legales y eticos.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp, util para pruebas offline sin dependencia de APIs.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 niveles de cuantizacion, lo que permite medir el impacto de la precision en la calidad de las respuestas para tareas en japones.
- Fine-tuning posterior o experimentacion con LoRA: al disponer de pesos GGUF y de un modelo base en formato Hugging Face, se puede usar como punto de partida para ajustes especificos, aunque las herramientas para fine-tuning sobre GGUF son limitadas.
- Analisis de sesgos y contenido nocivo: util para investigadores que necesiten un modelo con menos filtros para estudiar la generacion de contenido problematico en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y longitud de contexto):
  - IQ1_S / IQ1_M: ~3-4 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M / Q2_K: ~4-5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: ~5-7 GB.
  - IQ4_XS / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / small-IQ4_NL: ~7-9 GB.
  - Q5_K_S / Q5_K_M: ~9-11 GB.
  - Q6_K: ~11-13 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones medias y altas; A100/H100 para despliegues concurrentes o contexto largo.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 e inferiores; las Q5 y Q6 requieren 12 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF (este modelo) | ~11,9B | no disponible | no disponible | GGUF | Cuantizacion imatrix de un fine-tune japones NSFW |
| yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat | ~11,9B | no disponible | no disponible | safetensors (presumiblemente) | Modelo base del que deriva esta cuantizacion |
| Gemma 4 12B it (original de Google) | ~12B | no disponible | Gemma Terms of Use | safetensors, GGUF | Modelo oficial con alignment de seguridad intacto |
| Otras cuantizaciones GGUF de Gemma 4 12B | ~12B | no disponible | segun modelo base | GGUF | Alternativas sin ajuste NSFW ni especializacion en japones |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "heretic" elimina o atenua los rechazos de seguridad, lo que aumenta el riesgo de generar contenido nocivo, ofensivo o ilegal. No es apto para aplicaciones de produccion orientadas al publico general.
- El contenido NSFW puede incluir material para adultos; su uso debe cumplir la legislacion aplicable y las politicas de la plataforma de despliegue.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar informacion falsa con aparente seguridad, especialmente en cuantizaciones muy bajas (IQ1, IQ2).
- Las cuantizaciones por debajo de Q4 pueden degradar notablemente la coherencia y la calidad del japones.
- La licencia no esta disponible en la informacion proporcionada; es imprescindible verificar la licencia del modelo base (`yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`) y de Gemma 4 antes de cualquier uso comercial.
- El modelo esta especializado en japones; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el soporte de tool calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
