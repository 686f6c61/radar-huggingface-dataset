# mradermacher/Gemma3-Rhino-27B-DPOv1-GGUF

## Resumen

Gemma3-Rhino-27B-DPOv1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo QomSSLab/Gemma3-Rhino-27B-DPOv1, un ajuste fino derivado de la familia Gemma 3 de Google. El modelo original parte de una base de 27.009.346.304 parametros (aproximadamente 27B) y ha sido sometido a un proceso de DPO (Direct Preference Optimization) por parte de QomSSLab, lo que sugiere un alineamiento adicional orientado a preferencias humanas sobre la base Gemma 3.

Este repositorio no contiene pesos nuevos ni un entrenamiento propio: es una distribucion de conveniencia que empaqueta el modelo en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de un proyector multimodal mmproj) para facilitar su ejecucion en llama.cpp y entornos compatibles con GGUF. Es relevante para desarrolladores que quieran desplegar un modelo de ~27B en hardware de consumo o servidores modestos sin depender de pesos en safetensors de gran tamano.

La ficha se centra en lo que se puede verificar a partir de la informacion disponible: el modelo base, el proceso de cuantizacion, los formatos ofrecidos y los requisitos practicos de despliegue. Los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original no estan documentados en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 3, transformer multimodal; no confirmado en la informacion) |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El repositorio es una distribucion de cuantizaciones estaticas del modelo QomSSLab/Gemma3-Rhino-27B-DPOv1, que a su vez se basa en la familia Gemma 3 de Google. La informacion disponible no detalla la arquitectura exacta del modelo original (numero de capas, dimensiones, mecanismo de atencion, ventana de contexto), aunque el prefijo "Gemma3" y la presencia de un proyector multimodal mmproj indican que se trata de un modelo con capacidades de vision, coherente con la linea Gemma 3.

El sufijo "DPOv1" indica que el modelo ha pasado por una fase de Direct Preference Optimization, un metodo de alineamiento que ajusta el modelo para preferir respuestas mejor valoradas por anotadores o por un modelo de referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la configuracion exacta del proceso DPO. Las cuantizaciones son estaticas: no se han publicado variantes con imatrix o ponderadas por el autor en el momento de la captura, segun la propia model card.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Capacidades multimodales: la presencia de un proyector mmproj (Q8_0 y f16) indica soporte de entrada de imagenes, heredado de la base Gemma 3.
- Razonamiento y generacion de codigo: esperable por herencia de Gemma 3, aunque no confirmado explicitamente en la informacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (~16,6 GB) y Q5_K_M (~19,4 GB), el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM como la RTX 4090, o en configuraciones con offload parcial a CPU.
- Prototipado de asistentes conversacionales en ingles: el ajuste DPO sugiere un comportamiento alineado con preferencias humanas, adecuado para bots de chat multi-turno en entornos de desarrollo.
- Procesamiento de documentos con imagenes: el proyector mmproj permite combinar el modelo de lenguaje con entrada visual, util para tareas de descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once niveles de cuantizacion, lo que permite medir el impacto de la compresion en calidad (perplejidad) y velocidad para elegir el punto optimo en produccion.
- Investigacion sobre alineamiento DPO: util para estudiar el efecto del ajuste por preferencias sobre la base Gemma 3 en tareas controladas, comparando con el modelo base.
- Despliegue en servidores con llama.cpp o Ollama: los ficheros GGUF son directamente compatibles con estas herramientas, lo que facilita servir el modelo mediante una API compatible con OpenAI en infraestructura sin GPUs de datacenter.
- Fine-tuning posterior o destilacion: los pesos cuantizados no son ideales para reentrenar, pero el modelo base en safetensors sirve como punto de partida para adaptaciones con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos, sin contar KV cache):
  - Q2_K: ~10,6 GB
  - Q3_K_M: ~13,5 GB
  - IQ4_XS: ~15,0 GB
  - Q4_K_M: ~16,6 GB
  - Q5_K_M: ~19,4 GB
  - Q6_K: ~22,3 GB
  - Q8_0: ~28,8 GB
- Proyector multimodal: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 3090 (24 GB) como alternativa consumer para cuantizaciones medias.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4/Q5; en tarjetas de 16 GB solo con Q2_K/Q3_K y posible offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma3-Rhino-27B-DPOv1-GGUF (este) | ~27B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de un fine-tune DPO sobre Gemma 3 |
| QomSSLab/Gemma3-Rhino-27B-DPOv1 | ~27B | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Gemma 3 (base de Google) | ~27B (variante) | no disponible | no disponible | safetensors | Modelo fundacional del que deriva; sin ajuste DPO |
| Otras cuantizaciones GGUF de Gemma 3 27B (p. ej. de otros cuantizadores) | ~27B | no disponible | no disponible | GGUF | Alternativas de cuantizacion con posibles variantes imatrix |

La comparacion con alternativas concretas no puede completarse con datos verificables a partir de la informacion proporcionada; los datos de rendimiento y contexto de los modelos comparados no estan disponibles.

## Limitaciones y advertencias

- El repositorio solo contiene cuantizaciones; la calidad final depende del modelo original QomSSLab/Gemma3-Rhino-27B-DPOv1 y de la cuantizacion elegida. Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad.
- Idioma limitado al ingles segun la etiqueta del repositorio; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: antes de uso comercial es imprescindible verificar la licencia del modelo base (Gemma 3 tiene terminos propios de Google) y del fine-tune de QomSSLab.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones de fidelidad para este fine-tune.
- No hay datos publicados de benchmarks, sesgos ni evaluaciones de seguridad para este modelo concreto.
- El proceso DPO puede introducir sesgos hacia las preferencias de los anotadores; no se documenta la composicion del dataset de preferencias.
- El tamano del repositorio (188,1 GB) implica descargas grandes; conviene seleccionar solo la cuantizacion necesaria.
- No se ofrecen cuantizaciones ponderadas/imatrix por parte de este autor, lo que puede suponer una ligera perdida de calidad frente a alternativas con imatrix a igual tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma3-Rhino-27B-DPOv1-GGUF
- Modelo base: https://huggingface.co/QomSSLab/Gemma3-Rhino-27B-DPOv1
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma3-Rhino-27B-DPOv1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
