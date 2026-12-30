# ggufvault/MiniCPM5-15B-A2.5B-SFT-GGUF

## Resumen

MiniCPM5-15B-A2.5B-SFT-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B-SFT, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (arquitectura MiniCPM5MoEForCausalLM) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, segun indica el propio identificador del modelo. Esta pensado para generacion de texto conversacional, con soporte declarado de tool calling y ventana de contexto de 524.288 tokens.

El modelo base pertenece a la familia MiniCPM5 de OpenBMB y ha pasado por una fase de ajuste supervisado (SFT) sobre un corpus compuesto por Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La relevancia de esta publicacion concreta es practica: ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de centro de datos, con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con el corpus bartowski_v6.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas. El repositorio ocupa 28,4 GB y las etiquetas del Hub incluyen q8_0 y q6_k, ademas de referencias a on-device y edge-ai. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, tipo minicpm5_moe) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (indicado en el nombre del modelo) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants ponderados con iMatrix (IQ4_NL, IQ4_XS, IQ3_M y otros) en el repositorio i1-GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors via openbmb) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de 15.000 millones de parametros totales, de los cuales 2.500 millones se activan por token. Esta relacion de activacion (aproximadamente un 16,7 % de los parametros totales) es el mecanismo que hace viable la inferencia en hardware de consumo, manteniendo un coste computacional por token cercano al de un modelo denso de 2,5B. La implementacion vive en la clase `MiniCPM5MoEForCausalLM` y se serializa como GGUF, lo que permite cargarla en llama.cpp y en los runtimes derivados.

Los datos de entrenamiento declarados incluyen seis datasets de OpenBMB: Ultra-FineWeb y Ultra-FineWeb-L3 (pretraining web), UltraX-Preview, UltraData-Code, UltraData-Math y UltraData-SFT-2605 (esta ultima, presumiblemente la fase de ajuste supervisado). No se especifican el numero total de tokens de entrenamiento, la composicion exacta de cada fase ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay informacion sobre innovaciones internas como attention lineal, decodificacion especulativa o mecanismos de routing especificos. La cuantizacion de esta publicacion se realizo con `llama.cpp` mediante conversion K-Quant estatica, usando como corpus de calibracion una mezcla estratificada (`bartowski_v6`) con chat multi-turno, tool calling, razonamiento matematico y codigo; se ha generado tambien una variante con iMatrix (iQuants) que mejora la calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML, etiquetas de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling: la plantilla Jinja2 incrustada en el GGUF define la sintaxis `<tools>`, `<function name="...">` y `<param name="...">`, e incluye gestion de multi-step tool use con turnos de respuesta etiquetados `<tool_response>`.
- Capacidades de razonamiento: la plantilla se describe como "Thinking-Ready" y el corpus de calibracion incluye CoT y matemticas, si bien no se documenta un modo de pensamiento explicito con etiquetas propias.
- Soporte multilingue limitado a ingles y chino.
- Ventana de contexto de 524.288 tokens, adecuada para documentos largos y conversaciones extensas.
- Ejecucion local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con un contexto de hasta 512K tokens, lo que permite incorporar historial completo, politicas de la empresa y documentacion de producto sin truncar; el soporte de tool calling posibilita consultar sistemas de pedidos o gestion de tickets.
- Asistentes de codigo en local: con 2,5B parametros activos y cuantizaciones Q4_K_M/Q5_K_M, el modelo cabe en GPUs de consumo y puede integrarse en IDE o en pipelines de CI/CD para asistencia de completado, revision de fragmentos y generacion de tests, sin enviar codigo a servicios externos.
- Agentes con uso de herramientas (multi-step): la plantilla incrustada contempla cadenas de llamadas con `<function>` y respuestas `<tool_response>`, lo que permite construir agentes que encadenan busquedas, calculo y ejecucion de comandos sobre un entorno controlado.
- Analisis de documentos largos: la ventana de 512K habilit y una alternativa local a APIs de pago para resumir contratos, extraer datos de informes extensos o responder preguntas sobre manuales tecnicos sin segmentacion previa.
- Despliegue on-device / edge: los tags on-device y edge-ai, junto con Q8_0 y Q6_K como cuantizaciones principales, indican que el modelo esta pensado para portatiles, mini-PC o equipos con GPU modesta, donde un denso de 15B no cabria con calidad aceptable.
- Procesamiento bilingüe ingles-chino: util para equipos que operan en ambos idiomas y necesitan una unica instancia local para traduccion, resumen o atencion en esas dos lenguas.
- Generacion de contenido asistida con citas: combinando el contexto largo y el formato ChatML, se puede alimentar con un corpus documental propio y obtener respuestas trazables a las fuentes incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 28,4 GB en el repositorio completo (todas las cuantizaciones); un archivo individual de cuantizacion Q8_0 rondaria los 15-16 GB, Q6_K en torno a 12-13 GB, Q5_K_M aproximadamente 10-11 GB y Q4_K_M cerca de 8-9 GB. A esto hay que sumar la cache KV, que crece de forma significativa con el contexto: activar los 512K tokens exige mucha mas memoria y no es viable en GPUs de consumo.
- GPU recomendadas: para Q8_0 en contexto moderado, A100 40GB/80GB, H100 o RTX 4090 24GB; para Q4_K_M, GPUs consumer de 12-16 GB como RTX 4070 Ti, RTX 4080 o superiores. Las variantes iQ (IQ4_NL, IQ4_XS, IQ3_M) reducen aun mas el requisito en el repositorio i1-GGUF.
- Cabe en GPU consumer: si, con Q4_K_M o cuantizaciones inferiores en tarjetas de 8-12 GB, siempre que se limite el contexto efectivo; para ventanas de cientos de miles de tokens se requiere hardware profesional o configuraciones con offload a memoria RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien es compatible con el formato de endpoints del Hub y con el runtime de transformers si se usa el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 2,5B parametros activos, el rendimiento dependera fundamentalmente del ancho de banda de memoria de la GPU y del contexto configurado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de la model card de los comparables, por lo que la comparacion se limita a parametros y contexto disponibles. Se indican "no disponible" los campos sin datos verificados.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-SFT (GGUF, esta ficha) | 15,00B | 2,5B | 524.288 | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M e iQuants |
| openbmb/MiniCPM5-15B-A2.5B-SFT (modelo base) | 15,00B | 2,5B | 524.288 (segun model card) | Apache 2.0 | pesos originales en safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano u otras lenguas no esta validado y puede degradarse sensiblemente.
- No se han publicado benchmarks, por lo que las afirmaciones de calidad en tool calling, matematicas o codigo no estan respaldadas con numeros verificables; conviene evaluar el modelo contra una tarea propia antes de llevarlo a produccion.
- Respecto a la cuantizacion: Q8_0 y Q6_K son casi sin perdida pero exigen mas VRAM; Q4_K_M introduce mas error y debe testearse en tareas de razonamiento o codigo sensible. Las variantes iQ del repositorio i1-GGUF estan calibradas con iMatrix y pueden ser preferibles en baja precision.
- El riesgo de alucinacion es inherente a un modelo de este tamano en tareas abiertas; no hay datos publicados de tasas de alucinacion ni de mitigaciones aplicadas.
- La ventana anunciada de 524.288 tokens no implica que la calidad se mantenga en todo el rango: sin benchmarks de long-context, el rendimiento en contextos muy extensos es incierto y el coste en memoria KV es elevado.
- La plantilla ChatML incrustada define una sintaxis de tool calling propia (`<function>`/`<param>` con soporte de `<![CDATA[...]]>`); no es compatible sin traduccion con el formato OpenAI o con el de otros modelos, lo que exige adaptar el orquestador de agentes.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el modelo deriva de pesos de OpenBMB y conviene revisar las condiciones del modelo base por si anaden requisitos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha y fue creado el 30 de diciembre de 2026; se trata de una publicacion recien subida sin validacion de la comunidad, lo que aconseja verificar la integridad de los archivos antes de desplegarlos.
- Repositorio de 28,4 GB: descargar todas las cuantizaciones puede consumir disco rapidamente; conviene seleccionar solo el archivo que se vaya a usar.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-SFT-GGUF
- Variante con iQuants ponderados: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-SFT
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets declarados: https://huggingface.co/datasets/openbmb/Ultra-FineWeb, https://huggingface.co/datasets/openbmb/UltraX-Preview, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3, https://huggingface.co/datasets/openbmb/UltraData-Math, https://huggingface.co/datasets/openbmb/UltraData-Code, https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
