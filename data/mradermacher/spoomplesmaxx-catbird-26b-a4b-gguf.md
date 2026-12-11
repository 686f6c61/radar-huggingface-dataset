# mradermacher/spoomplesmaxx-catbird-26B-A4B-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos, segun indica el sufijo A4B de su nombre. El modelo base fue desarrollado por el usuario aimeri y esta etiquetado como una variante "heretic" y "abliterated", terminos que en la comunidad open source designan ajustes destinados a eliminar o atenuar los mecanismos de rechazo y censura del modelo original. La arquitectura declarada es gemma4, lo que sugiere una derivacion de la familia Gemma 4 de Google.

La version aqui descrita es una cuantizacion GGUF estatica producida por mradermacher, un conocido publicador de cuantizaciones para llama.cpp. El modelo esta orientado explicitamente a roleplay, escritura creativa y conversacion con formato de plantilla ChatML, y solo declara soporte para ingles. Su licencia es Apache 2.0.

Es relevante para desarrolladores que necesitan desplegar un modelo de 26B con activacion dispersa en hardware de consumo, ya que las cuantizaciones disponibles van desde 10,7 GB (Q2_K) hasta 27,0 GB (Q8_0), lo que permite ejecutarlo en GPUs de gama alta consumer o incluso en configuraciones con memoria unificada. No obstante, la ausencia de benchmarks publicados y su naturaleza de modelo "abliterated" limitan su uso en entornos de produccion sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en gemma4; transformer disperso |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | Aproximadamente 4B (indicado por el sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base aimeri/spoomplesmaxx-catbird-26B-A4B emplea una arquitectura de mezcla de expertos (MoE) etiquetada como gemma4, con 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. Esta configuracion dispersa reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano, manteniendo una capacidad de representacion elevada. El modelo incluye componentes multimodales, como demuestra la presencia de archivos mmproj (proyector multimodal) entre las cuantizaciones publicadas, lo que sugiere soporte de vision o entrada de imagenes.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas "heretic" y "abliterated" indican que el modelo ha sido sometido a un proceso de modificacion de pesos orientado a eliminar comportamientos de rechazo, una practica habitual en la comunidad de modelos de rol y escritura creativa. El formato de conversacion declarado es ChatML.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Soporte de entrada multimodal (archivos mmproj incluidos), presumiblemente vision, aunque no se detalla en la model card.
- Formato de chat compatible con la plantilla ChatML.
- Capacidad de conversacion multi-turno.
- Modelo "abliterated": no aplica rechazos ni filtros de contenido tipicos de los modelos alineados.
- Idiomas: exclusivamente ingles segun la metadata.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado especificamente para este dominio y su naturaleza abliterated evita los rechazos que interrumpen las narrativas, lo que lo hace adecuado para motores de personajes y ficcion interactiva.
- Escritura creativa asistida: generacion de relatos, dialogos y descripciones con contexto conversacional en ChatML, util para herramientas de escritura que requieren continuidad estilistica.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M de 16,9 GB, cabe en GPUs con 24 GB de VRAM como la RTX 4090, permitiendo inferencia privada sin conexion.
- Prototipado de chatbots de personaje: la ventana de contexto (no documentada) y el formato ChatML facilitan la integracion en frameworks de agentes conversacionales.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve como caso de estudio para analizar el efecto de la eliminacion de rechazos en el comportamiento del modelo.
- Generacion de contenido para videojuegos y mods: su enfasis en roleplay y su tamano moderado con activacion dispersa permiten integrarlo en pipelines de generacion de dialogos dinamicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 10,7 GB; Q3_K_S 12,3 GB; Q3_K_M 13,4 GB; Q3_K_L 13,9 GB; IQ4_XS 14,2 GB; Q4_K_S 15,6 GB; Q4_K_M 16,9 GB; Q5_K_S 18,1 GB; Q5_K_M 19,2 GB; Q6_K 22,7 GB; Q8_0 27,0 GB. Anadir 0,9 GB (mmproj-Q8_0) o 1,3 GB (mmproj-f16) si se usa la entrada multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) para las mismas; A100 40 GB o H100 para Q8_0 y contextos largos; GPUs con 16 GB (RTX 4080, 4070 Ti Super) para Q3_K_M o IQ4_XS.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM segun la cuantizacion; las cuantizaciones Q2_K y Q3_K_S caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de endpoints (el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI). No se documenta soporte en vLLM o TGI para este formato GGUF.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B (este) | 25,2B | ~4B | No disponible | Apache 2.0 | GGUF, safetensors |
| Gemma 2 27B (referencia densa) | 27B | 27B | 8K | Gemma license | Safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | Safetensors, GGUF |
| Qwen2.5 32B | 32,5B | 32,5B | 128K | Apache 2.0 | Safetensors, GGUF |

La comparativa es orientativa: no hay datos de rendimiento publicados para este modelo que permitan una comparacion cuantitativa con las alternativas. La principal diferencia frente a modelos densos de tamano similar es su activacion dispersa (~4B), que reduce el coste de inferencia, y su naturaleza abliterated, que lo aleja de los modelos alineados convencionales.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de los mecanismos de rechazo implica que puede generar contenido inapropiado, ofensivo o danino sin filtros; no es apto para aplicaciones orientadas al publico general sin moderacion adicional.
- Solo soporte de ingles: no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion: no hay benchmarks que cuantifiquen su fiabilidad factual; al estar orientado a ficcion, la precision factual no es un objetivo del ajuste.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni procesos de mitigacion de sesgos.
- Longitud de contexto no documentada: impide planificar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados abliterated pueden incumplir los terminos de uso de la familia Gemma original; conviene verificar la cadena de licencias antes de un despliegue comercial.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas con datos objetivos.
- Repositorio de 184,9 GB: requiere espacio de almacenamiento considerable para descargar todas las cuantizaciones.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/spoomplesmaxx-catbird-26B-A4B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#spoomplesmaxx-catbird-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
