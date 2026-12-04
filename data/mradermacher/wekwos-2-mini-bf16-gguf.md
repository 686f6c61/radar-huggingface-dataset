# mradermacher/wekwos-2-mini-bf16-GGUF

## Resumen

Wekwos-2-mini-bf16 es un modelo de lenguaje conversacional de aproximadamente 26.070 millones de parametros, publicado originalmente por el usuario disinfozone en Hugging Face y distribuido en formato GGUF por mradermacher. El modelo esta especializado en linguistica historica, concretamente en la reconstruccion del protoindoeuropeo (etiquetado como `ine` en el campo de idiomas) y en el trabajo con lenguas reconstruidas, ademas del ingles. La model card lo vincula al proyecto Wekwos y a la tecnica de entrenamiento GRPO (Group Relative Policy Optimization), lo que sugiere un ajuste fino mediante aprendizaje por refuerzo sobre un modelo base.

La version aqui descrita es una cuantizacion estatica del checkpoint bf16 original, generada con la herramienta de mradermacher y disponible en un rango de cuantizaciones que va desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), ademas de dos ficheros mmproj para un componente multimodal. El repositorio ocupa 190,5 GB en total, aunque cada fichero GGUF individual es mucho mas manejable. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es de nicho: no compite con modelos generalistas, sino que cubre una tarea muy especifica (filologia indoeuropea y generacion de formas reconstruidas) para la que los modelos generalistas rinden mal. Para desarrolladores e investigadores en humanidades digitales, es una de las pocas opciones publicas con este enfoque, y la disponibilidad de cuantizaciones GGUF lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; tag `inkling2_loop`) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | `ine` (protoindoeuropeo reconstruido), `en` (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors/bf16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer con pesos en bf16 en el checkpoint original. El tag `inkling2_loop` sugiere el uso de alguna variante de bucle o recurrencia en la arquitectura, pero no se aporta documentacion tecnica que lo confirme. El tag `grpo` indica que el modelo fue ajustado con Group Relative Policy Optimization, un algoritmo de aprendizaje por refuerzo con preferencias que se ha popularizado para mejorar el razonamiento y la fidelidad de las respuestas en modelos conversacionales.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO mencionado. El enfasis declarado en protoindoeuropeo y linguistica historica sugiere un corpus especializado de textos filologicos y formas reconstruidas, pero no hay cifras publicadas. La cuantizacion de mradermacher es estatica (no imatrix); existe una version con cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y manipulacion de formas protoindoeuropeas reconstruidas (etiqueta `ine`).
- Razonamiento linguistico historico: correspondencias foneticas, evolucion de raices, etimologia.
- Soporte multimodal parcial: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de procesar entradas de imagen en el modelo base, aunque no se documenta el alcance.
- Ajuste por refuerzo (GRPO) orientado a mejorar la calidad de las respuestas, segun los tags.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a ingles y protoindoeuropeo segun los metadatos; no se confirma soporte de otras lenguas.

## Casos de uso

- Investigacion filologica asistida: el modelo puede generar y contrastar formas protoindoeuropeas reconstruidas, ayudando a filologos a explorar hipotesis etimologicas y correspondencias foneticas entre lenguas indoeuropeas.
- Docencia de linguistica historica: generacion de ejercicios y explicaciones sobre evolucion de raices indoeuropeas a lenguas hijas, con la ventaja de un vocabulario tecnico especializado.
- Creacion de contenido divulgativo: redaccion de articulos o materiales sobre linguistica comparada en ingles, con terminologia consistente.
- Anotacion y preprocesado de corpus: generacion de glosas y etiquetas morfologicas para textos en lenguas indoeuropeas antiguas, integrable en pipelines de humanidades digitales.
- Prototipado de asistentes especializados: despliegue en Ollama o llama.cpp con cuantizacion Q4_K_M (17,6 GB) para un chatbot de consulta filologica en local, sin dependencia de la nube.
- Experimentacion con RLHF/GRPO: al estar disponible el checkpoint base y las cuantizaciones, sirve como punto de partida para estudiar el efecto del ajuste por refuerzo en dominios especializados.
- Analisis multimodal de manuscritos: si el componente `mmproj` funciona como se espera, podria procesar imagenes de inscripciones o manuscritos junto con texto, aunque esta capacidad no esta documentada y requeriria validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto):
  - Q2_K: ~11 GB, viable en GPU de 12 GB.
  - Q4_K_M: ~17,6 GB, requiere 20-24 GB de VRAM.
  - Q5_K_M: ~20 GB, requiere 24 GB.
  - Q8_0: ~27,9 GB, requiere 32 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y bf16 completo; RTX 3090 (24 GB) tambien sirve para cuantizaciones intermedias.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 12 GB solo con Q2_K o Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. Para el checkpoint bf16 original, vLLM o TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el mismo nicho (linguistica historica y protoindoeuropeo). Como referencia de tamano, se compara con modelos generalistas de ~27B, pero la comparacion de rendimiento no es posible sin benchmarks.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| wekwos-2-mini-bf16 | ~26,1B | no disponible | Apache 2.0 | Linguistica historica / protoindoeuropeo |
| Gemma 2 27B | 27B | 8K | Gemma license | Generalista |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Generalista |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Generalista |

Los datos de los modelos de referencia son orientativos y no provienen de la informacion proporcionada para este modelo; no se ha realizado una evaluacion comparativa real.

## Limitaciones y advertencias

- Nicho muy especifico: fuera de linguistica historica e ingles, el rendimiento es desconocido y probablemente limitado.
- Riesgo de alucinacion elevado en un dominio donde las "formas reconstruidas" son hipotesis academicas; el modelo puede presentar reconstrucciones plausibles pero incorrectas con total seguridad.
- No hay documentacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El campo de idiomas solo declara `ine` y `en`; no se garantiza soporte de castellano ni de otras lenguas.
- La capacidad multimodal (ficheros `mmproj`) no esta documentada; no debe asumirse en produccion sin validacion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de model card detallada dificulta la evaluacion de riesgos legales o eticos.
- El repositorio completo ocupa 190,5 GB; conviene descargar solo el fichero GGUF necesario.
- No hay informacion sobre la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- La fecha de creacion (2026-11-27) y el bajo numero de likes (1) sugieren un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/wekwos-2-mini-bf16-GGUF
- Modelo base: https://huggingface.co/disinfozone/wekwos-2-mini-bf16
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/wekwos-2-mini-bf16-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#wekwos-2-mini-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
