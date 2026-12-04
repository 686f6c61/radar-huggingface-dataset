# mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-ARA-heretic-GGUF es una distribucion en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic, un derivado del Olmo 3.1 32B Instruct de Ai2 al que se le han eliminado los mecanismos de rechazo (refusal) mediante la tecnica conocida como heretic o abliteration. El modelo original parte de la familia Olmo 3 de Allen Institute for AI, y esta version concreta ha sido modificada para que responda a practicamente cualquier peticion sin negativas, lo que la orienta explicitamente a investigacion en seguridad de IA, red-teaming y evaluacion.

La ficha corresponde al repositorio de cuantizaciones estaticas publicado por mradermacher, que ofrece el modelo en once variantes GGUF (desde Q2_K hasta Q8_0) generadas con llama.cpp. El modelo base cuenta con 32.233.522.176 parametros (aproximadamente 32,2 mil millones) y esta pensado para inferencia local o en servidores con GPUs de gama alta, ya que el tamano del repositorio completo asciende a 219,8 GB.

La relevancia de esta publicacion radica en dos factores: por un lado, facilita el acceso a un modelo de 32B en formatos ligeros y ejecutables con llama.cpp, Ollama o servidores compatibles con endpoints; por otro, su naturaleza de modelo sin censura lo convierte en una herramienta util para estudiar comportamientos no filtrados, aunque tambien implica riesgos importantes que deben tenerse en cuenta antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Olmo 3 de Ai2; detalles especificos de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 32.233.522.176 (32,2 B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio i1 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (el modelo base declara ademas acceso condicionado con campos de gating y la etiqueta openrail++ en los tags) |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32,2 mil millones de parametros, heredado del Olmo 3.1 32B Instruct de Allen Institute for AI. La informacion proporcionada no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni la ventana de contexto nativa, por lo que estos datos deben consultarse en la model card del modelo base original de Ai2. El dataset declarado en los metadatos es allenai/Dolci-Instruct-RL, un conjunto de instrucciones y preferencias empleado en el ajuste del modelo base.

La modificacion principal respecto al modelo original es la eliminacion de rechazos mediante la tecnica heretic (abliteration), que identifica y suprime las direcciones de activacion asociadas a comportamientos de negativa. El resultado es un modelo que mantiene las capacidades del original pero sin el filtrado de seguridad por alineamiento. El autor del modelo base, Richard J. Young, describe el proceso como reproducible y lo enmarca explicitamente en la investigacion en seguridad de IA. Las cuantizaciones GGUF de mradermacher se generan con llama.cpp en modo estatico (quantize_version 2, output_tensor_quantised 1), sin imatrix en este repositorio; las versiones ponderadas con imatrix estan en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, heredada del ajuste instructivo del modelo base.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo, lo que permite explorar respuestas a peticiones que el modelo original declinaria.
- Generacion de codigo y matematicas: capacidades propias de un modelo instructivo de 32B, aunque no se detallan resultados especificos en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; debe verificarse en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: limitado a ingles segun el campo language de la model card.
- Capacidad especial: ausencia de rechazos (refusal-removed), orientada a red-teaming y evaluacion de seguridad.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo sirve como generador de prompts y respuestas sin filtro para evaluar la robustez de clasificadores de seguridad, guardrails y sistemas de moderacion, aprovechando precisamente su ausencia de rechazos.
- Investigacion en alineacion y seguridad: permite estudiar que informacion o comportamientos emergen cuando se eliminan las capas de rechazo, comparando respuestas con el modelo original para cuantificar el efecto de la abliteration.
- Evaluacion de sesgos y toxicidad: al no declinar peticiones, facilita la generacion de conjuntos de datos de prueba sobre temas sensibles para medir sesgos en pipelines de evaluacion automatizada.
- Experimentacion personal con modelos locales: las cuantizaciones Q4_K_M (19,6 GB) y Q5_K_M (23,0 GB) permiten ejecutar un modelo de 32B en estaciones de trabajo con 24 GB de VRAM, algo imposible con los pesos completos en fp16.
- Docencia sobre cuantizacion: el repositorio ofrece once variantes de cuantizacion del mismo modelo, lo que lo convierte en un caso practico para explicar el impacto de la cuantizacion en calidad, tamano y velocidad.
- Pruebas de estres de aplicaciones conversacionales: util para comprobar como se comporta un asistente sin capa de rechazo ante entradas adversarias antes de decidir que guardrails anadir en produccion.
- Analisis de robustez de filtros propios: integrar el modelo en un pipeline de evaluacion que compare sus salidas con las de un modelo alineado para detectar lagunas en los filtros de una aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): Q2_K unos 12-14 GB; Q3_K_M unos 16-18 GB; Q4_K_M unos 20-22 GB; Q5_K_M unos 23-25 GB; Q6_K unos 27-29 GB; Q8_0 unos 35-37 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) resulta suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 24 GB o mas usando cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con Q2_K o Q3_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (el tag endpoints_compatible lo indica), y cualquier runtime que acepte GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la cuantizacion, la GPU y el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-ARA-heretic-GGUF (este) | 32,2 B | No disponible | Apache 2.0 (con gating en el base) | GGUF | Sin rechazos, solo ingles |
| Olmo-3.1-32B-Instruct (Ai2) | 32,2 B | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original alineado; rechaza peticiones daninas |
| richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic | 32,2 B | No disponible | Apache 2.0 | Safetensors | Version abliterated en precision completa, con gating |
| Otros modelos abliterated de ~32B (p. ej. variantes de Qwen o Llama) | ~30-35 B | Variable | Variable | GGUF, Safetensors | Alternativas de la misma categoria; datos concretos no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin rechazos: puede generar contenido danino, ilegal o peligroso; el autor lo libera exclusivamente para investigacion en seguridad y red-teaming.
- Acceso condicionado: el modelo base exige rellenar un formulario de gating con afiliacion y uso previsto; las cuantizaciones heredan esa restriccion de facto aunque el repositorio GGUF no la aplique tecnicamente.
- Riesgo de alucinacion: como cualquier modelo de 32B, puede inventar hechos, citas o codigo; la ausencia de rechazos no implica mayor precision.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificarla en la model card del modelo base antes de disenar aplicaciones con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el gating del modelo base y la etiqueta openrail++ en los tags introducen ambiguedad que conviene aclarar con el autor antes de un despliegue comercial.
- Produccion: no se recomienda su uso en aplicaciones de cara al publico sin una capa adicional de moderacion y sin evaluar el impacto de la eliminacion de rechazos en la calidad general del modelo.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas como de menor calidad por el propio autor; para uso serio se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Olmo-3.1-32B-Instruct-ARA-heretic-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Olmo-3.1-32B-Instruct-ARA-heretic-i1-GGUF
- Modelo base abliterated: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-ARA-heretic
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- CV del autor del modelo base: https://cv.deepneuro.ai
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset declarado: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL
