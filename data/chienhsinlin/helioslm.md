# chienhsinlin/helioslm

## Resumen

HeliosLM (羲和) es una familia de modelos abiertos centrada en chino tradicional de Taiwan, publicada por el desarrollador independiente chienhsinlin. La familia se compone de varios modelos derivados: modelos de conversacion y de seguridad basados en Google Gemma 4 (variantes E4B y 26B-A4B), modelos especializados en diseno de hardware (Verilog/SystemVerilog) y modelos de reconocimiento automatico del habla basados en OpenAI Whisper large-v3. El repositorio principal `chienhsinlin/helioslm` actua como punto de entrada y contenedor de los checkpoints de investigacion originales.

El repositorio alberga implementaciones de referencia de bloques constructivos habituales de los LLM (atencion latente, enrutamiento mixture-of-experts, atencion lineal y decodificacion especulativa) con tests de verificacion, ademas de un experimento de capa de decision calibrada y su working paper en `docs/`. Estos checkpoints de juguete, de entre 8,5 y 360 millones de parametros, estan pensados para aprendizaje e investigacion, no para produccion.

El checkpoint concreto alojado en este repositorio tiene 9.020.056 parametros en formato safetensors y un tamano de repositorio de 1,7 GB, lo que sugiere que el peso dominante del repo son los artefactos auxiliares y las versiones GGUF, no el checkpoint principal. La relevancia actual del proyecto radica en su enfoque en un idioma poco cubierto (chino tradicional de Taiwan) y en su orientacion a despliegue local en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el checkpoint de este repo; la familia deriva de Gemma 4 (chat/guard/HDL) y Whisper large-v3 (ASR) |
| Parametros totales | 9.020.056 (checkpoint de este repo, safetensors) |
| Parametros activos | No disponible (la variante 26B-A4B de la familia es MoE, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes -GGUF de la familia); niveles concretos no disponibles |
| Idiomas soportados | Chino (zh, tradicional de Taiwan) e ingles (en) |
| Licencia | Apache-2.0 (este repo); cada modelo de la familia sigue la licencia de su propia model card |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del checkpoint de 9,02 M de parametros alojado en este repositorio. El proyecto lo describe como parte de los checkpoints de investigacion originales: implementaciones de referencia, ejecutables en CPU, de bloques habituales de los LLM, que incluyen atencion latente, enrutamiento mixture-of-experts, atencion lineal y decodificacion especulativa, acompanadas de tests de verificacion (oracle tests). El rango declarado para estos checkpoints de juguete es de 8,5 M a 360 M de parametros.

Los modelos de la familia orientados a uso real se construyen sobre bases de terceros: los modelos de chat, seguridad y HDL parten de Google Gemma 4 (E4B-it y 26B-A4B-it), y los modelos de reconocimiento del habla parten de OpenAI Whisper large-v3. No se han publicado en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion o atencion mas alla de la mencion de los bloques implementados en los checkpoints de referencia.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino tradicional de Taiwan e ingles (modelos de chat de la familia).
- Clasificacion de seguridad de contenido (modelo guard).
- Asistencia en diseno de hardware: generacion de Verilog y SystemVerilog, incluidos testbenches y aserciones SVA.
- Reconocimiento automatico del habla en mandarin y, en la variante v6m, con mayor soporte de hokkien taiwanes.
- Implementaciones de referencia educativas de atencion latente, enrutamiento MoE, atencion lineal y decodificacion especulativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada, salvo el flujo de autocorreccion con simulador descrito para el asistente HDL.
- Capacidades de vision o audio en los modelos de chat: no disponible.

## Casos de uso

- Atencion al cliente en chino tradicional de Taiwan: los modelos de chat de la familia pueden gestionar conversaciones en registro local, un nicho poco cubierto por modelos genericos entrenados mayormente en chino simplificado.
- Moderacion de contenido en comunidades taiwanesas: el modelo guard permite clasificar contenido sensible en zh-TW, integrable como filtro previo o posterior a un sistema de publicacion.
- Generacion de codigo HDL en flujos de diseno de circuitos: el modelo HDL produce modulos Verilog/SystemVerilog verificables con simuladores abiertos, util para prototipado rapido de FIFOs, arbitros o perifericos.
- Correccion de bugs en RTL existente: el flujo demostrado localiza y corrige errores en modulos reales como el UART de OpenTitan, validando cada propuesta contra testbenches propios.
- Transcripcion de audio en mandarin y hokkien taiwanes: los modelos ASR basados en Whisper large-v3 permiten subtitulado y actas de reuniones en variedades linguisticas de Taiwan.
- Despliegue local en hardware modesto: las variantes GGUF de la familia, incluida la de 26B-A4B, estan disenadas para ejecutarse en GPU de 8 GB de VRAM, lo que habilita prototipos en estaciones de trabajo sin aceleradores de datacenter.
- Investigacion y docencia sobre arquitecturas de LLM: los checkpoints de 8,5 M a 360 M de parametros se ejecutan en CPU y sirven para experimentar con atencion latente, MoE o decodificacion especulativa sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el checkpoint de este repositorio. La model card indica que cada modelo de la familia lista sus propios datos de entrenamiento, configuracion de evaluacion y puntuaciones, todas autoevaluadas por el autor, y remite al dataset `chienhsinlin/helioslm-tw-eval` para consultar configuraciones y resultados.

## Requisitos de hardware

- VRAM para el checkpoint de este repo: al tratarse de un modelo de 9,02 M de parametros, la inferencia en fp32 ocupa del orden de decenas de MB; es ejecutable en CPU sin GPU.
- VRAM para la familia: la variante 26B-A4B en GGUF esta declarada como ejecutable en GPU de 8 GB; las variantes E4B requieren menos memoria, aunque no se especifican cifras exactas.
- GPU recomendadas: RTX PRO 6000 para el asistente HDL de referencia segun la demo del autor; RTX 4090 y GPU de 8 GB en adelante para las variantes GGUF.
- Cabe en GPU de consumo: si, segun la model card, al menos la variante GGUF de 26B-A4B en 8 GB.
- Opciones de despliegue: llama.cpp u otros runners compatibles con GGUF para las variantes cuantizadas; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. No se detallan integraciones con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeliosLM (familia) | 9,02 M (este repo); E4B y 26B-A4B en la familia | No disponible | Chino tradicional de Taiwan, HDL, ASR | Apache-2.0 (este repo); por modelo en la familia | Hugging Face |
| Google Gemma 4 E4B-it | No disponible en la informacion | No disponible | Modelo base generalista | Licencia de Gemma | Hugging Face |
| OpenAI Whisper large-v3 | No disponible en la informacion | No disponible | ASR multilingue | Licencia de Whisper | Hugging Face |

La comparativa se limita a las bases declaradas por el autor; no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los checkpoints de este repositorio son implementaciones de juguete para aprendizaje e investigacion; el autor advierte explicitamente que no son para uso en produccion.
- El enfasis linguistico esta en chino tradicional de Taiwan e ingles; el rendimiento en otras lenguas o en chino simplificado no esta documentado.
- Las puntuaciones de la familia son autoevaluadas por el autor; no se han verificado de forma independiente en la informacion disponible.
- La licencia Apache-2.0 aplica a este repositorio, pero cada modelo de la familia sigue la licencia de su propia model card; antes de un uso comercial hay que revisar la licencia de cada derivado, en particular la de los basados en Gemma 4 y Whisper.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto para el checkpoint de este repo.
- El asistente HDL depende de un bucle de verificacion con simulador; sin esa validacion, las salidas de RTL no deberian considerarse correctas.
- El repositorio mezcla pesos, datasets y codigo de investigacion, lo que exige revisar cada artefacto por separado antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chienhsinlin/helioslm
- Modelo de chat E4B: https://huggingface.co/chienhsinlin/helioslm-chat-e4b
- Modelo guard E4B: https://huggingface.co/chienhsinlin/helioslm-guard-e4b
- Modelo de chat 26B-A4B GGUF: https://huggingface.co/chienhsinlin/helioslm-chat-26b-a4b-GGUF
- Modelo HDL E4B: https://huggingface.co/chienhsinlin/helioslm-hdl-e4b
- Modelo HDL E4B GGUF: https://huggingface.co/chienhsinlin/helioslm-hdl-e4b-GGUF
- Modelo ASR TW v5: https://huggingface.co/chienhsinlin/helioslm-asr-tw-v5
- Modelo ASR TW v6m: https://huggingface.co/chienhsinlin/helioslm-asr-tw-v6m
- Dataset de evaluacion: https://huggingface.co/datasets/chienhsinlin/helioslm-tw-eval
- Dataset de demo HDL: https://huggingface.co/datasets/chienhsinlin/helioslm-hdl-demo
- Space de demo HDL: https://huggingface.co/spaces/chienhsinlin/helioslm-hdl-demo
- Space de demo en CPU: https://huggingface.co/spaces/chienhsinlin/helioslm
- Codigo fuente: https://github.com/tonythetiger168/helioslm
- Sitio web: https://helioslm.pages.dev/
- Demo HDL web: https://helioslm.pages.dev/hdl/demo.html
