# mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-GGUF

## Resumen

Gemma-4-20B-A4.20B-it-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored, publicada por mradermacher. Se trata de una variante afinada del modelo Gemma 4 de Google con arquitectura de mezcla de expertos (MoE), sometida a un proceso de pruning de expertos mediante la tecnica REAP y a un procedimiento de "abliteration" (etiquetado como heretic) orientado a eliminar los mecanismos de rechazo y censura del modelo original. El resultado es un modelo conversacional sin restricciones de contenido, con capacidades multimodales (vision) y un total de 19.520.941.406 parametros.

El modelo resuelve la necesidad de disponer de una version ejecutable en hardware de consumo de un MoE de aproximadamente 20.000 millones de parametros totales, con solo 4.200 millones de parametros activos por token (de ahi la denominacion A4.20B). Esto permite una inferencia significativamente mas rapida y con menor huella de memoria que un modelo denso equivalente. mradermacher ofrece el catalogo completo de cuantizaciones estaticas (de Q2_K a Q8_0, mas IQ4_XS) junto con los ficheros mmproj necesarios para el procesamiento de imagenes.

La relevancia actual del modelo radica en tres factores: la licencia Apache 2.0 que permite uso comercial sin restricciones adicionales, la disponibilidad de cuantizaciones que caben en GPUs de consumo (la Q4_K_M ocupa 13,1 GB) y la ausencia de filtros de rechazo, lo que lo hace util para aplicaciones de investigacion que requieran respuestas sin sesgo de seguridad. El repositorio acumula 1605 descargas desde su publicacion el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pruning de expertos mediante REAP |
| Parametros totales | 19.520.941.406 |
| Parametros activos | 4.200 millones (aproximado, segun denominacion A4.20B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 con arquitectura de mezcla de expertos. La variante Nitral-AI aplica dos transformaciones principales sobre el modelo original: por un lado, un pruning de expertos mediante la tecnica REAP (Router-weighted Expert Activation Pruning), que elimina expertos con baja activacion para reducir el numero total de parametros manteniendo el rendimiento; por otro, un proceso de "abliteration" etiquetado como heretic, que modifica los pesos para suprimir el comportamiento de rechazo aprendido durante el ajuste por instrucciones. El resultado conserva la estructura MoE pero con un conjunto reducido de expertos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la variante afinada. Tampoco se especifica la innovacion concreta del Gemma 4 original en cuanto a mecanismos de atencion. El repositorio de mradermacher incluye los ficheros mmproj (Q8_0 y f16) que habilitan la torre de vision del modelo multimodal, lo que confirma que la capacidad de procesamiento de imagenes se conserva en la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes (vision) mediante los ficheros mmproj incluidos.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo (uncensored).
- Capacidades de codigo y matematicas heredadas del modelo base Gemma 4.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en la cuantizacion).
- Razonamiento multi-paso y uso como agente (heredado del modelo base, no verificado).
- Capacidad multilingue limitada: la model card solo declara ingles.
- Modo de pensamiento (thinking) con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sin censura permite estudiar el comportamiento de un LLM ante prompts que el modelo original rechazaria, comparando respuestas antes y despues del proceso de abliteration.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros de seguridad del modelo base resultarian un obstaculo.
- Procesamiento de documentos con imagenes en local: gracias a los ficheros mmproj, el modelo puede extraer y describir contenido de capturas, diagramas o formularios en un equipo de sobremesa con GPU de consumo.
- Despliegue en hardware limitado: la cuantizacion Q4_K_M (13,1 GB) permite ejecutar un MoE de 20.000 millones de parametros en una RTX 4090 o incluso en una GPU de 16 GB con offloading parcial, algo inviable con el modelo en precision completa.
- Analisis de contenido sensible en entornos controlados: clasificacion y resumen de material que incluya lenguaje explicito o tematicas delicadas, donde un modelo censurado se negaria a procesar la entrada.
- Prototipado rapido con llama.cpp u Ollama: la disponibilidad de cuantizaciones desde Q2_K (8,4 GB) facilita pruebas en portatiles con GPU integrada o CPU, sin necesidad de infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el catalogo completo de mradermacher permite medir el impacto de cada nivel de cuantizacion en la perplejidad y la calidad de las respuestas sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - Q2_K: ~8,4 GB.
  - Q3_K_M: ~10,4 GB.
  - IQ4_XS: ~11,0 GB.
  - Q4_K_M: ~13,1 GB.
  - Q5_K_M: ~14,9 GB.
  - Q6_K: ~17,6 GB.
  - Q8_0: ~20,9 GB.
  - Vision (mmproj): ~0,9 GB adicionales en Q8_0 o ~1,3 GB en f16.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K o Q8_0; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M o Q5_K_S; RTX 4060 Ti (16 GB) para IQ4_XS; GPUs de 8-12 GB para Q2_K o Q3_K_S con offloading parcial.
- Cabe en GPU de consumo: si, desde Q2_K en adelante. La Q4_K_M es la recomendada por el autor ("fast, recommended").
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible. Al ser un MoE con 4.200 millones de parametros activos, el throughput por token deberia aproximarse al de un modelo denso de ese tamano, aunque la informacion no proporciona cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-20B-A4.20B-it-Uncensored-GGUF (este) | 19.520 M | ~4.200 M | no disponible | Apache 2.0 | GGUF | Vision, uncensored, pruning REAP |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | ~30.000 M | ~3.000 M | no disponible | no disponible | GGUF | MoE abliterated, sin vision declarada |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | ~9.000 M | denso | no disponible | no disponible | GGUF | Denso, uncensored, sin vision declarada |

La comparativa se limita a otras cuantizaciones del mismo autor encontradas en la busqueda web, ya que no se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos. No se dispone de informacion sobre modelos comparables de otros autores con caracteristicas equivalentes (MoE de ~20B con vision y sin censura).

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los rechazos de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Solo ingles declarado: la model card no garantiza un rendimiento adecuado en castellano u otros idiomas, aunque el modelo base Gemma 4 sea multilingue.
- Riesgo de alucinacion: inherente a los LLM; el proceso de pruning de expertos puede degradar la calidad en dominios especializados respecto al modelo original.
- El pruning REAP reduce el numero de expertos, lo que puede afectar a la cobertura de tareas minoritarias del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base (Google) podria tener terminos adicionales sobre Gemma 4; verificar la licencia del modelo original antes de desplegar en produccion.
- No se especifica la longitud de contexto soportada en la cuantizacion; las cuantizaciones GGUF pueden degradar el rendimiento en contextos muy largos.
- El proceso de abliteration puede introducir artefactos o degradar la coherencia en tareas de razonamiento complejo.
- Los ficheros mmproj son necesarios para la vision; sin ellos, el modelo funciona solo como texto.
- No hay datos de benchmarks publicados para esta variante concreta, por lo que el rendimiento real es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-20B-A4.20B-it-Uncensored-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
