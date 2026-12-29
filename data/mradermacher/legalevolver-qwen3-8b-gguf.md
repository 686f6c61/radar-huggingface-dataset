# mradermacher/LegalEvolver-Qwen3-8B-GGUF

## Resumen

LegalEvolver-Qwen3-8B-GGUF es la version cuantizada en formato GGUF del modelo LegalEvolver-Qwen3-8B, desarrollado originalmente por tdd919 y derivado de Qwen3-8B. La cuantizacion corre a cargo de mradermacher, que publica 12 variantes de precision (desde Q2_K hasta f16) para facilitar su ejecucion en hardware de consumo mediante llama.cpp y runtimes compatibles con GGUF.

El modelo esta especializado en tareas juridicas en chino, en particular la prediccion de sentencias judiciales (legal-judgment-prediction) y la recuperacion agentica de informacion legal (agentic-retrieval). Su tamano de 8.190.735.360 parametros lo situa en la categoria de 8B, con un equilibrio razonable entre calidad y requisitos de memoria.

Su relevancia actual radica en que permite desplegar localmente un modelo juridico especializado en chino sin depender de APIs externas, con opciones que van desde 3,4 GB (Q2_K) hasta 16,5 GB (f16), lo que amplia el abanico de GPU y CPU capaces de ejecutarlo. El repositorio acumula 981 descargas y fue actualizado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de Qwen3-8B; familia transformer segun la nomenclatura del modelo base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo. Se sabe que deriva del modelo base tdd919/LegalEvolver-Qwen3-8B, que a su vez parte de la familia Qwen3, y que los tags indican especializacion en dominios juridicos en chino: legal, legal-judgment-prediction y agentic-retrieval. No constan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion de esta ficha concreta es la cuantizacion: mradermacher genera versiones estaticas (sin imatrix/weighted quants, que el autor indica que no estan disponibles por ahora) con conversiones de tipo hf y cuantizacion de tensores de salida. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino (etiqueta conversational).
- Prediccion de sentencias judiciales (legal-judgment-prediction).
- Recuperacion agentica de informacion legal (agentic-retrieval), orientada a flujos de busqueda y razonamiento multi-paso.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo de pensamiento: no disponible en la informacion proporcionada; el modelo base Qwen3 utiliza etiquetas think, pero no se confirma su exposicion en esta version.
- Capacidades multilingues: limitadas al chino (zh) segun los metadatos.
- Vision y audio: no disponibles.

## Casos de uso

- Prediccion de resultados judiciales: el modelo puede analizar la descripcion de un caso y estimar el sentido de la sentencia, aprovechando su especializacion en legal-judgment-prediction para asistir a despachos y equipos de investigacion juridica en chino.
- Recuperacion agentica de jurisprudencia: en un pipeline RAG, el modelo puede planificar consultas sucesivas contra bases de datos legales y sintetizar los resultados, gracias a su entrenamiento en agentic-retrieval.
- Asistencia en redaccion de escritos juridicos en chino: generacion y revision de borradores de demandas o dictamenes con terminologia especializada, desplegable en local con llama.cpp para preservar la confidencialidad de los documentos.
- Analisis de contratos y clausulas: extraccion de obligaciones y deteccion de riesgos en documentos contractuales en chino, ejecutable en una estacion de trabajo con GPU de consumo usando Q4_K_M (5,1 GB).
- Investigacion academica en PLN juridico: evaluacion de modelos especializados frente a modelos generalistas en tareas de derecho chino, con cuantizaciones ligeras (Q2_K, 3,4 GB) para experimentos repetidos en hardware modesto.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse íntegramente en local mediante GGUF, encaja en organismos o empresas que no pueden enviar expedientes legales a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,4 GB; Q3_K_M ~4,2 GB; IQ4_XS ~4,7 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB (tamanos de archivo del repositorio; la VRAM real anade overhead de contexto KV).
- GPU recomendadas: para Q4_K_M, una RTX 3060 de 12 GB o superior; para Q8_0, una RTX 4080/4090 de 16-24 GB; para f16, una A100 40 GB o H100. Las cuantizaciones Q2_K a Q3_K caben en GPUs de 6-8 GB como la RTX 3050 o la RTX 4060.
- Cabe en GPU de consumo: si, con Q4_K_M o inferiores en tarjetas de 8-12 GB; Q6_K y Q8_0 requieren 10-12 GB o mas.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), LM Studio, y runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LegalEvolver-Qwen3-8B-GGUF (este) | 8,19B | no disponible | sin benchmarks publicados | no disponible | GGUF (12 cuantizaciones) en HF |
| tdd919/LegalEvolver-Qwen3-8B (base) | 8,19B | no disponible | sin benchmarks publicados | no disponible | safetensors en HF |
| Qwen3-8B (familia original) | 8B aprox. | no disponible | no disponible en la informacion | no disponible | HF |

No se dispone de datos de rendimiento ni de contexto para una comparativa cuantitativa con alternativas especializadas en derecho chino de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; un modelo juridico entrenado solo con datos en chino puede reflejar sesgos del sistema legal y de las fuentes utilizadas, sin que la informacion permita cuantificarlos.
- Riesgo de alucinacion: relevante en un dominio juridico; las predicciones de sentencias y citas legales deben verificarse siempre contra fuentes oficiales.
- Limitacion de idioma: los metadatos indican exclusivamente chino (zh); el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: no disponible en la informacion del repositorio; antes de un uso comercial es imprescindible consultar la licencia del modelo base (tdd919/LegalEvolver-Qwen3-8B) y de Qwen3.
- Cuantizaciones de baja precision: Q3_K_M aparece marcada como "lower quality" por el autor; IQ4_XS y Q2_K pueden degradar tareas sensibles como la prediccion judicial.
- No hay cuantizaciones con imatrix/weighted disponibles en el momento de la consulta, segun el autor.
- El despliegue en produccion requiere validacion en la tarea legal concreta, dado que no existen benchmarks publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LegalEvolver-Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/tdd919/LegalEvolver-Qwen3-8B
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#LegalEvolver-Qwen3-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes y FAQ de cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
