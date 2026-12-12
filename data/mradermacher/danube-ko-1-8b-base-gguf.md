# mradermacher/danube-ko-1.8b-base-GGUF

## Resumen

danube-ko-1.8b-base-GGUF es la version cuantizada en formato GGUF del modelo jjhsnail0822/danube-ko-1.8b-base, un modelo de lenguaje de 1.870 millones de parametros (1,8B) especializado en coreano e ingles. Lo publica mradermacher, un conocido mantenedor de cuantizaciones estaticas en Hugging Face, que genera versiones comprimidas de modelos open source para facilitar su ejecucion en hardware de consumo. El modelo original parte de la familia H2O-Danube2 y ha sido adaptado al coreano mediante entrenamiento sobre el dataset CulturaX.

La relevancia de esta ficha reside en que ofrece un modelo pequeno (sLLM) con licencia Apache 2.0, lo que permite uso comercial sin restricciones, y con cuantizaciones que van desde 0,8 GB (Q2_K) hasta 3,8 GB (f16). Esto lo hace apto para despliegue en GPUs de consumo, portatiles e incluso entornos con recursos limitados, manteniendo capacidades bilingues coreano-ingles.

Al tratarse de un modelo base (no instruido ni alineado con RLHF), su proposito principal es servir como punto de partida para fine-tuning o para generacion de texto sin formato conversacional. No se dispone de informacion publica sobre benchmarks, contexto maximo ni detalles de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia H2O-Danube2) |
| Parametros totales | 1.872.161.280 (1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia H2O-Danube2, un transformer decoder-only de tipo denso (no MoE) con 1,8B de parametros. La model card del repositorio cuantizado no detalla el numero de capas, dimensiones ocultas ni mecanismos de atencion especificos; estos datos deberian consultarse en la ficha del modelo original jjhsnail0822/danube-ko-1.8b-base.

El entrenamiento del modelo original se realizo sobre el dataset uonlp/CulturaX, un corpus multilingue a gran escala extraido de Common Crawl. La model card indica que el modelo esta orientado a coreano e ingles, lo que sugiere un enfasis en datos de ambos idiomas, aunque no se especifica el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset. No hay evidencia de que se haya aplicado RLHF, DPO o instruccion supervisada, ya que se trata de un modelo base. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Las cuantizaciones han sido generadas por mradermacher con quantize_version 2 y output_tensor_quantised 1, empleando el tipo de conversion hf. Se ofrecen tanto cuantizaciones estaticas (este repositorio) como cuantizaciones ponderadas/imatrix en el repositorio danube-ko-1.8b-base-i1-GGUF.

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles, sin modo conversacional nativo al ser un modelo base.
- Razonamiento basico y continuacion de texto, limitado por el tamano de 1,8B parametros.
- Capacidad de servir como base para fine-tuning supervisado o instruccion en tareas especificas del coreano.
- Soporte de tool calling / function calling: no disponible de forma nativa (modelo base sin alineacion).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues limitadas a coreano e ingles; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia eficiente en CPU y GPU gracias a las cuantizaciones GGUF de bajo peso.

## Casos de uso

- Fine-tuning para tareas de procesamiento de lenguaje natural en coreano: el modelo base puede ajustarse con datasets especificos (clasificacion, extraccion de entidades, resumen) partiendo de un conocimiento previo del idioma adquirido via CulturaX.
- Generacion de texto en aplicaciones editoriales coreanas: continuacion de articulos, redaccion asistida o generacion de borradores donde no se requiere un modelo conversacional y se prioriza el coste computacional bajo.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (1,2 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rapido de pipelines bilingues coreano-ingles: al soportar ambos idiomas, sirve para validar arquitecturas de traduccion o sistemas de recuperacion antes de escalar a modelos mayores.
- Educacion e investigacion: modelo pequeno y de licencia permisiva para experimentar con tecnicas de cuantizacion, destilacion o evaluacion de sesgos en coreano.
- Generacion de embeddings o representaciones intermedias: aunque no esta disenado especificamente para ello, las capas ocultas pueden extraerse para tareas de similitud semantica en coreano.
- Base para modelos especializados en dominios verticales (legal, medico, financiero) en coreano, con coste de fine-tuning reducido gracias al tamano de 1,8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K), 1,2 GB (Q4_K_M), 1,6 GB (Q6_K), 2,1 GB (Q8_0) y 3,8 GB (f16), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, GTX 1660 o superiores para Q8_0; A100/H100 no son necesarias pero pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso iGPU con memoria compartida suficiente para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (endpoints_compatible segun los tags). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para produccion ligera.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| danube-ko-1.8b-base-GGUF | 1,8B | no disponible | ko, en | Apache 2.0 | GGUF |
| H2O-Danube2-1.8B (original) | 1,8B | no disponible | en (principal) | Apache 2.0 | safetensors |
| Qwen2.5-1.5B | 1,5B | 32K (tipico) | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B | 2B | 8K | multilingue | Gemma license | safetensors, GGUF |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento comparativo para danube-ko-1.8b-base en la informacion proporcionada. La principal ventaja de este modelo es su especializacion en coreano y su licencia Apache 2.0 sin restricciones comerciales, frente a licencias mas restrictivas como la de Gemma.

## Limitaciones y advertencias

- Al ser un modelo base sin alineacion, puede generar contenido sesgado, ofensivo o factualmente incorrecto; no es apto para uso directo en produccion sin fine-tuning y filtros.
- Riesgo de alucinacion elevado en tareas factuales, especialmente con solo 1,8B de parametros.
- Limitacion de contexto: no se documenta la longitud maxima de contexto, lo que impide garantizar conversaciones multi-turno largas.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en otros idiomas sera pobre.
- No se han publicado evaluaciones de sesgo ni de seguridad; se desconoce el comportamiento en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base original podria tener condiciones adicionales no reflejadas en esta cuantizacion; se recomienda verificar la ficha de jjhsnail0822/danube-ko-1.8b-base.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la perplejidad y la coherencia; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocas descargas (156) y cero likes, lo que indica escasa validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (cuantizaciones estaticas): https://huggingface.co/mradermacher/danube-ko-1.8b-base-GGUF
- Repositorio de cuantizaciones imatrix: https://huggingface.co/mradermacher/danube-ko-1.8b-base-i1-GGUF
- Modelo base original: https://huggingface.co/jjhsnail0822/danube-ko-1.8b-base
- Pagina de resumen de mradermacher para este modelo: https://hf.tst.eu/model#danube-ko-1.8b-base-GGUF
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Repositorio de peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
