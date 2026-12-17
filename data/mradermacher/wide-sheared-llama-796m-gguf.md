# mradermacher/Wide-Sheared-LLaMA-796M-GGUF

## Resumen

Wide-Sheared-LLaMA-796M-GGUF es la version cuantizada en formato GGUF del modelo base Wide-Sheared-LLaMA-796M, publicado por el usuario mradermacher a partir del trabajo original de minghaoyan. Se trata de un modelo de lenguaje de tipo LLaMA con aproximadamente 796 millones de parametros nominales (1.274 millones de parametros segun los metadatos del Hub), disenado para investigacion sobre escalado eficiente de modelos de lenguaje de tamano reducido.

El modelo pertenece a la familia Sheared-LLaMA, una linea de investigacion centrada en producir modelos pequenos de alta calidad mediante poda estructurada y destilacion, en lugar de entrenar desde cero. La variante "Wide" hace referencia a una configuracion con dimensiones de capa mas anchas que las habituales en modelos de su tamano. El repositorio proporciona exclusivamente cuantizaciones GGUF estaticas, lo que facilita su ejecucion en CPU y en GPUs de consumo mediante llama.cpp y herramientas compatibles.

Su relevancia actual es limitada pero concreta: sirve como caso de estudio para tecnicas de compresion de modelos y como opcion ligera para pruebas de inferencia local en entornos con recursos muy restringidos. No obstante, la ausencia de licencia explicita y de datos detallados de entrenamiento en la informacion disponible limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (familia Sheared-LLaMA, variante Wide) |
| Parametros totales | 1.274.064.896 (metadatos del Hub); ~796M nominales segun el nombre |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Modelo base | minghaoyan/Wide-Sheared-LLaMA-796M |
| Tamano del repositorio | 11,5 GB |
| Libreria | transformers |
| Descargas | 73 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia LLaMA, en la linea de los modelos Sheared-LLaMA. El termino "Sheared" alude a la tecnica de poda estructurada (shearing) aplicada sobre modelos mayores para reducir su numero de capas y dimensiones, seguida de un proceso de recuperacion o destilacion que permite mantener el rendimiento con una fraccion de los parametros. La variante "Wide" indica una configuracion con dimensiones de capa mas anchas de lo habitual para su profundidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El repositorio GGUF es una conversion estatica del modelo base original; el autor de la cuantizacion indica que no hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles como capacidad principal.
- Razonamiento basico y completado de texto, propio de un modelo de ~800M de parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (etiqueta de idioma: en).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Ejecucion local en CPU y GPU mediante el formato GGUF y llama.cpp.

## Casos de uso

- Pruebas de inferencia local en CPU: con cuantizaciones Q4_K_M (0,9 GB) o Q2_K (0,6 GB), el modelo puede ejecutarse en portatiles sin GPU dedicada usando llama.cpp u Ollama, lo que lo hace util para validar pipelines de despliegue antes de pasar a modelos mayores.
- Investigacion sobre compresion de modelos: como ejemplo de la familia Sheared-LLaMA, permite reproducir experimentos de poda estructurada y evaluar el impacto de la cuantizacion en un modelo de ~800M de parametros.
- Prototipado rapido de aplicaciones de texto: para tareas de generacion simple en ingles (resumenes cortos, completado de frases, clasificacion basica) donde no se requiere alta calidad y se prioriza baja latencia y bajo consumo de memoria.
- Educacion y docencia: permite ilustrar en un entorno docente el funcionamiento de un transformer y el efecto de las cuantizaciones GGUF (comparando Q2_K frente a Q8_0) con recursos de laboratorio modestos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que facilita medir el compromiso entre tamano, calidad (perplejidad) y velocidad en un mismo modelo.
- Despliegue en dispositivos embebidos o edge: con pesos de 0,6-1,5 GB, puede integrarse en dispositivos con memoria muy limitada para tareas de generacion de texto no criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (Q2_K) y 1,5 GB (Q8_0) solo para pesos; anadir margen para el contexto y el estado de la KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva es suficiente; modelos como RTX 3060, RTX 4060 o incluso iGPUs con memoria compartida pueden ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (~800M) se espera una latencia muy baja en GPU y uso viable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wide-Sheared-LLaMA-796M-GGUF | ~796M nominales (1.274M en metadatos) | no disponible | no disponible | GGUF | Cuantizaciones estaticas; solo ingles |
| Sheared-LLaMA-1.3B | ~1.3B | no disponible | no disponible | safetensors/GGUF | Misma linea de investigacion, mayor tamano |
| TinyLlama-1.1B | ~1.1B | 2048 tokens (segun documentacion publica) | Apache 2.0 | safetensors/GGUF | Modelo pequeno popular con licencia permisiva |
| Qwen2.5-0.5B | ~0.5B | 32K tokens (segun documentacion publica) | Apache 2.0 | safetensors/GGUF | Alternativa moderna multilingue |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- Solo ingles: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Tamano reducido: con ~800M de parametros, la capacidad de razonamiento, el conocimiento factual y la coherencia en contextos largos son limitadas; riesgo alto de alucinacion en tareas abiertas.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones multi-turno largas sin verificar experimentalmente el contexto soportado.
- Cuantizaciones de baja precision: las variantes Q2_K y Q3_K degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Sin datos de entrenamiento: no se conoce la composicion del dataset ni si hubo filtrado de sesgos, por lo que no se pueden evaluar sesgos conocidos.
- Repositorio de cuantizacion de terceros: el modelo es una conversion de mradermacher, no la publicacion oficial del autor original; conviene verificar el modelo base minghaoyan/Wide-Sheared-LLaMA-796M.
- Sin cuantizaciones imatrix/ponderadas: el autor indica que no estan disponibles, lo que limita las opciones de calidad intermedia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wide-Sheared-LLaMA-796M-GGUF
- Modelo base: https://huggingface.co/minghaoyan/Wide-Sheared-LLaMA-796M
- Pagina de descargas del autor: https://hf.tst.eu/model#Wide-Sheared-LLaMA-796M-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
