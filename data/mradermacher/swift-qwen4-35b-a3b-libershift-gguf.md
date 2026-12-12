# mradermacher/Swift-Qwen4-35B-A3B-LiberShift-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-GGUF es una cuantizacion estatica en formato GGUF del modelo akumaburn/Swift-Qwen4-35B-A3B-LiberShift, publicada por mradermacher. El modelo base se presenta como una variante de Qwen4 con arquitectura MoE (mixture of experts), derivada a su vez de la linea Qwen4-35B-A3B, y etiquetada como "LiberShift" y "abliterated", lo que indica que ha sido modificada para eliminar los mecanismos de rechazo o censura del modelo original. La informacion disponible es escasa y proviene casi exclusivamente de los metadatos del repositorio y de la model card del cuantizador.

El repositorio incluye unicamente cuantizaciones estaticas en formato GGUF y un suplemento multimodal (mmproj) en Q8_0 y f16, lo que sugiere que el modelo base incorpora capacidad de vision. El tamano del repo es de 1,5 GB y los parametros totales registrados en safetensors son 446.571.248, un dato que no concuerda con la nomenclatura "35B-A3B" del nombre del modelo y que conviene tratar con cautela.

La relevancia de esta ficha es limitada pero concreta: se trata de una publicacion de cuantizacion para ejecucion local, dirigida a investigadores que quieran probar variantes sin censura de modelos Qwen4 en hardware de consumo, con las advertencias propias de un modelo "abliterated" y marcado como "research-only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; detalles no disponibles |
| Parametros totales | 446.571.248 segun safetensors del repo; la nomenclatura del nombre indica 35B-A3B (no verificable) |
| Parametros activos | 3B segun la nomenclatura "A3B" del nombre; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: qwen4, qwen4_moe y moe, lo que indica un transformer con mezcla de expertos. La etiqueta mtp sugiere soporte de multi-token prediction. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y etiquetado como "LiberShift" y "uncensored".

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia arquitectura MoE y la mencion a MTP. El cuantizador indica que las cuantizaciones son estaticas y que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4.
- Capacidad multimodal: el repositorio incluye suplementos mmproj, lo que apunta a soporte de vision en el modelo base.
- Modo de prediccion multi-token (etiqueta mtp).
- Comportamiento sin censura ("abliterated", "uncensored"): reduce los rechazos a peticiones, con los riesgos asociados.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando respuestas con el modelo base original en tareas controladas.
- Evaluacion de cuantizaciones GGUF: util para medir la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 en un mismo modelo MoE en entornos locales.
- Pruebas de inferencia multimodal local: el suplemento mmproj permite experimentar con entrada de imagenes en llama.cpp u otros runners compatibles con GGUF.
- Desarrollo de pipelines de generacion de texto en ingles sobre hardware de consumo, aprovechando los parametros activos reducidos propios de un MoE.
- Analisis de robustez y sesgos: al carecer de mecanismos de rechazo, sirve para auditar que contenidos genera el modelo sin filtros y documentar riesgos.
- Prototipado de asistentes conversacionales sin restricciones editoriales en entornos de laboratorio aislados, nunca en produccion abierta al publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida; el repo completo ocupa 1,5 GB, por lo que las cuantizaciones pequenas (Q2_K, Q3_K_S) caben en GPUs de 8 GB o menos, y las mayores (Q8_0, f16) requieren mas memoria. No se dispone de cifras exactas por archivo.
- GPU recomendadas: no disponible. Por el tamano del repo, es plausible su ejecucion en RTX 3060, RTX 4060 Ti, RTX 4090 y GPUs de datacenter (A100, H100), pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion; sin confirmacion oficial.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; compatibilidad con vLLM o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-GGUF (este) | 446M segun safetensors; 35B-A3B segun nombre | no disponible | apache-2.0 | GGUF | Variante abliterated, solo ingles, research-only |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B-A3B (MoE) | no disponible | no disponible | GGUF | Misma familia de cuantizador, tambien abliterated |
| Qwen3-30B-A3B (original) | 30B totales, 3B activos | no disponible | no disponible | safetensors, GGUF | Modelo base de referencia de la generacion anterior |

La comparacion con el modelo original Qwen4-35B-A3B no es posible con los datos disponibles; no se han encontrado resultados de rendimiento publicados para esta variante.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o sesgado sin advertencia.
- Etiquetado explicitamente como "research-only": no apto para uso en produccion orientada al publico sin auditoria previa.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la falta de benchmarks publicados.
- Discrepancia entre los parametros declarados en safetensors (446M) y la nomenclatura del nombre (35B-A3B): verificar el modelo antes de confiar en sus especificaciones.
- Licencia apache-2.0 en el repo de cuantizacion, pero las condiciones del modelo base y del proceso de abliteration deben revisarse por separado.
- Sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.
- Contexto maximo no documentado: planificar los prompts sin asumir una ventana concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-GGUF
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-LiberShift-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- Modelo comparable abliterated: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
