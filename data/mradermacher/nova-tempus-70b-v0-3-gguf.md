# mradermacher/Nova-Tempus-70B-v0.3-GGUF

## Resumen

Nova-Tempus-70B-v0.3-GGUF es la version cuantizada en formato GGUF del modelo Nova-Tempus-70B-v0.3, un merge de modelos de 70.553.706.560 parametros creado por sophosympatheia mediante mergekit. La cuantizacion la ha realizado mradermacher, un autor habitual de repositorios GGUF en Hugging Face, y ofrece 11 variantes de cuantizacion estatica que van desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB).

El modelo esta pensado para conversacion en ingles y se distribuye bajo licencia llama3.3, lo que lo vincula a las condiciones de uso de la familia Llama 3.3. Su relevancia practica reside en que permite ejecutar un modelo de 70.000 millones de parametros en hardware de consumo o semiprofesional mediante llama.cpp y derivados, sin necesidad de GPUs de datacenter.

El repositorio tiene 481,3 GB en total y 166 descargas en el momento de la consulta. La model card no incluye informacion sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de 70.553.706.560 parametros; tecnica de creacion: merge con mergekit) |
| Parametros totales | 70.553.706.560 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; existen cuantizaciones ponderadas/imatrix en repositorio aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base sophosympatheia/Nova-Tempus-70B-v0.3) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base. Los metadatos indican que el modelo original fue generado con mergekit, es decir, es el resultado de fusionar los pesos de varios modelos existentes en lugar de entrenarse desde cero. El repositorio es una cuantizacion estatica (convert_type: hf, quantize_version: 2) del modelo base sophosympatheia/Nova-Tempus-70B-v0.3.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica de atencion o decodificacion. El tag "not-for-all-audiences" sugiere que el merge no aplica filtros estrictos de contenido.

## Capacidades

- Generacion de texto conversacional en ingles (el repositorio incluye la etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, text-generation-webui).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponible, no se documentan en la informacion proporcionada.
- Soporte multilingue: limitado al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una GPU de consumo usando cuantizaciones Q4_K_M (42,6 GB) o inferiores, evitando enviar datos a servicios en la nube.
- Prototipado de aplicaciones con modelos grandes sin presupuesto de datacenter: con Q2_K (26,5 GB) o Q3_K_S (31,0 GB) se puede experimentar con un modelo de 70B en una unica GPU de 48 GB o en configuraciones multi-GPU modestas.
- Investigacion sobre tecnicas de merge de modelos: el repositorio proporciona una version cuantizada del merge Nova-Tempus, util para comparar el comportamiento del merge frente a los modelos originales.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 11 variantes, lo que permite medir en la practica el impacto de la cuantizacion (Q2_K frente a Q8_0) en calidad y velocidad sobre el mismo modelo.
- Generacion de texto creativo y conversacional sin filtros estrictos: el tag "not-for-all-audiences" indica que el merge no aplica el mismo nivel de restriccion que otros modelos alineados, lo que puede interesar en entornos de investigacion controlados.
- Despliegue en entornos aislados (air-gapped): al ser un GGUF autocontenido, se puede transportar en un repositorio local sin dependencia de APIs externas, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K 26,5 GB; Q3_K_S 31,0 GB; Q3_K_M 34,4 GB; Q3_K_L 37,2 GB; IQ4_XS 38,4 GB; Q4_K_S 40,4 GB; Q4_K_M 42,6 GB; Q5_K_S 48,8 GB; Q5_K_M 50,0 GB; Q6_K 58,0 GB; Q8_0 75,1 GB. A estas cifras hay que sumar el overhead de contexto KV cache.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se necesitan GPUs de datacenter como A100 80GB, H100 80GB o configuraciones multi-GPU de 2 x RTX 3090/4090. Para Q2_K/Q3_K_S, una GPU de 48 GB (por ejemplo A6000 o RTX 6000 Ada) puede ser suficiente.
- Cabe en consumer GPU: si, en cuantizaciones bajas (Q2_K, Q3_K_S) sobre GPUs de 24-48 GB, o repartiendo capas entre VRAM y RAM del sistema con llama.cpp. En una RTX 4090 de 24 GB no cabe completo ninguna variante.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Los archivos Q6_K y Q8_0 estan divididos en dos partes (part1of2 y part2of2).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nova-Tempus-70B-v0.3-GGUF (este) | 70,55B | No disponible | llama3.3 | GGUF (11 cuants) | Hugging Face |
| sophosympatheia/Nova-Tempus-70B-v0.3 | No disponible (pesos completos) | No disponible | llama3.3 | safetensors | Hugging Face |
| mradermacher/Nova-Tempus-70B-v0.3-i1-GGUF | No disponible | No disponible | llama3.3 | GGUF (imatrix/ponderadas) | Hugging Face |

No se dispone de datos de rendimiento para comparar con otras alternativas de la misma categoria. Otras alternativas genericas de 70B en GGUF (por ejemplo cuantizaciones de Llama 3.3 70B Instruct) son comparables en tamano, pero no se dispone de comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- No hay datos de benchmarks, por lo que la calidad real del merge frente a los modelos base es desconocida.
- El tag "not-for-all-audiences" advierte de que el modelo puede generar contenido no filtrado; no es adecuado para productos dirigidos a audiencias sensibles sin filtros adicionales.
- La licencia llama3.3 impone condiciones de uso de la licencia de Llama 3.3 (politica de uso aceptable, requisitos de atribucion y clausulas de empresas dependiendo del numero de usuarios mensuales); conviene leerla antes de uso comercial.
- Riesgo de alucinacion propio de un modelo de 70B sin verificacion documentada; no se han publicado evaluaciones.
- Las cuantizaciones Q2_K y Q3_K_M se marcan en la model card como de calidad reducida o no recomendadas frente a alternativas del mismo tamano.
- Q6_K y Q8_0 estan partidos en dos archivos; es necesario concatenarlos antes de usarlos.
- El repositorio de 481,3 GB incluye todas las variantes; descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nova-Tempus-70B-v0.3-GGUF
- Modelo base: https://huggingface.co/sophosympatheia/Nova-Tempus-70B-v0.3
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Nova-Tempus-70B-v0.3-i1-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Nova-Tempus-70B-v0.3-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
