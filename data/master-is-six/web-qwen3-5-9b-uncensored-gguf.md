# master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base Web-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante afinada y sin censura (uncensored) orientada al desarrollo web, construida sobre la familia Qwen3.5 y con soporte multimodal mediante un proyector de visión nativo. El repositorio ofrece seis niveles de cuantización calibrados con imatrix, además de un proyector de visión en F16 separado para su uso con llama.cpp.

El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 9B), lo que lo sitúa en la gama de modelos densos de tamaño medio, aptos para ejecución en GPU de consumo con cuantizaciones de 4 a 8 bits. La propuesta diferencial del autor es el nivel denominado Optimal-Quant-DP, una cuantización de 4,82 GiB que, según la model card, supera la perplejidad de Q4_K_M con un tamaño inferior a IQ4_XS, buscando un equilibrio estricto de Pareto entre calidad y tamaño.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo paquete: pesos GGUF listos para llama.cpp, capacidades multimodales mediante proyector de visión y un ajuste orientado a tareas de desarrollo web sin restricciones de contenido. La licencia es Apache 2.0 y el repositorio ocupa 40,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; transformer denso presumiblemente, no confirmado) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Optimal-Quant-DP (4,82 GiB), IQ4_XS (4,9 GiB), Q4_K_M (5,3 GiB), Q5_K_M (6,1 GiB), Q6_K (6,9 GiB), Q8_0 (8,9 GiB); proyector de vision en F16 (876 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por la nomenclatura y el tamano (9B parametros), se trata presumiblemente de un transformer denso de la familia Qwen3.5, pero este dato no esta confirmado en la model card. El repositorio unicamente describe el proceso de cuantizacion: seis niveles calibrados con imatrix, incluyendo el nivel propietario Optimal-Quant-DP, que el autor presenta como una cuantizacion de 4,82 GiB con perplejidad inferior a Q4_K_M y tamano inferior a IQ4_XS.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del modelo base. La model card se limita a describir los artefactos de cuantizacion y el proyector de vision nativo en F16, que habilita el procesamiento de imagenes en llama.cpp mediante el flag --mmproj. El ajuste "uncensored" y la orientacion a "webdev" son caracteristicas declaradas por el autor, pero no se documenta la metodologia de ajuste fino empleada.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Procesamiento multimodal de imagenes mediante el proyector de vision nativo (mmproj-F16.gguf), integrable en llama.cpp con el flag --mmproj.
- Orientacion declarada al desarrollo web (etiqueta "webdev"), aunque no se especifican las tareas concretas cubiertas.
- Modo sin censura (uncensored): el autor declara que el modelo no aplica los filtros de rechazo habituales, si bien no se documenta el alcance exacto de esta caracteristica.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integracion con infraestructuras de inferencia estandar.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo web asistido: el modelo esta etiquetado como "webdev" y puede emplearse para generar y revisar codigo HTML, CSS y JavaScript en entornos de desarrollo, aprovechando su tamano de 9B para ejecucion local en estaciones de trabajo.
- Prototipado local sin conexion: gracias a las cuantizaciones de 4 a 5 GiB, puede desplegarse en portatiles con GPU de consumo para tareas de generacion de texto en entornos sin acceso a la nube.
- Procesamiento de capturas y maquetas: mediante el proyector de vision F16, el modelo puede recibir imagenes de interfaces o disenos y generar codigo o descripciones a partir de ellas en un flujo de trabajo de desarrollo front-end.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos sin filtros de rechazo en tareas de evaluacion controlada, comparando respuestas con variantes censuradas del mismo modelo base.
- Despliegue en llama.cpp y entornos embebidos: la disponibilidad de seis niveles de cuantizacion permite ajustar el modelo a distintos presupuestos de VRAM, desde 4,82 GiB hasta 8,9 GiB, facilitando su integracion en pipelines de inferencia locales.
- Generacion de documentacion tecnica: el modelo puede redactar documentacion de APIs y guias de desarrollo, aprovechando su ajuste orientado a web y su naturaleza conversacional.
- Evaluacion comparativa de cuantizaciones: el nivel Optimal-Quant-DP permite a investigadores comparar la calidad (perplejidad) frente a cuantizaciones estandar como Q4_K_M o IQ4_XS en un mismo modelo, con tamanos muy proximos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es la comparacion de perplejidad del nivel Optimal-Quant-DP frente a Q4_K_M e IQ4_XS, que el autor describe como favorable en terminos de tamano y perplejidad, pero sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con DP-5GB (4,82 GiB), unos 5 GB con IQ4_XS, 5,5 GB con Q4_K_M, 6,5 GB con Q5_K_M, 7,5 GB con Q6_K y 9,5 GB con Q8_0; el proyector de vision anade unos 0,9 GB adicionales cuando se usa.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080, RTX 4090; en el segmento profesional, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 8 GB o mas para las cuantizaciones de 4 a 5 bits; las cuantizaciones Q6_K y Q8_0 requieren 8 GB y 12 GB respectivamente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como llama-cpp-python o LM Studio; vLLM y TGI no soportan GGUF de forma nativa en su flujo estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-GGUF | 8,95B | no disponible | GGUF | Apache 2.0 | Variante sin censura orientada a web, con vision |
| Qwen2.5-7B-Instruct (GGUF) | 7,6B | 32K (tipico) | GGUF | Apache 2.0 | Referencia de la familia Qwen en tamano similar; contexto y datos no verificados en esta ficha |
| Llama 3.1 8B Instruct (GGUF) | 8B | 128K | GGUF | Llama 3.1 Community | Alternativa densa de 8B con contexto largo y amplio ecosistema |
| Mistral 7B Instruct (GGUF) | 7,2B | 32K | GGUF | Apache 2.0 | Modelo denso de referencia en el segmento 7-8B |

La comparacion con Qwen2.5-7B, Llama 3.1 8B y Mistral 7B se ofrece como referencia de categoria; los datos de contexto de esos modelos no se han verificado en la informacion proporcionada y pueden variar segun la variante.

## Limitaciones y advertencias

- El ajuste "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- No se documentan los sesgos del modelo ni la composicion de los datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion inherente a los modelos de 9B; no se han publicado evaluaciones de fidelidad.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- No se detallan los idiomas soportados; la calidad fuera del ingles y el chino (idiomas habituales en la familia Qwen) es incierta.
- El modelo base y sus cuantizaciones tienen pocas descargas y likes (0 en el momento de la consulta), por lo que no hay validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen, ya que el ajuste fino no elimina las obligaciones de la licencia subyacente.
- El rendimiento del nivel Optimal-Quant-DP se basa en afirmaciones del autor sin cifras de perplejidad publicadas; conviene validarlo con evaluaciones propias antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
