# mradermacher/sakthai-context-3b-merged-v6-GGUF

## Resumen

`sakthai-context-3b-merged-v6-GGUF` es la version cuantizada en formato GGUF del modelo `sakthai-context-3b-merged-v6`, publicado por el usuario Nanthasit y cuantizado por mradermacher. Se trata de un modelo derivado de la familia Qwen2.5-3B, ajustado mediante QLoRA sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` y fusionado (merged) en su version v6, con enfasis declarado en tool calling, function calling y comportamiento de agente.

El modelo esta orientado a tareas de llamada a herramientas y razonamiento multi-paso, con etiquetas que mencionan "zero-leak" y "agent". Su tamano nominal de 3B parametros lo situa en la categoria de modelos pequenos desplegables en hardware de consumo, y esta version GGUF facilita la inferencia local con llama.cpp, Ollama y motores compatibles.

La relevancia practica de esta ficha radica en que permite evaluar rapidamente un modelo pequeno especializado en agentes y tool calling, con licencia heredada de Qwen (qwen-research), antes de integrarlo en pipelines de automatizacion o prototipos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B, segun tags del repo) |
| Parametros totales | 3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-3B realizado mediante QLoRA y posteriormente fusionado (merged) en la version v6. La model card indica que el dataset de entrenamiento es `Nanthasit/sakthai-cycle-suite-v1` y que el modelo base es `Nanthasit/sakthai-context-3b-merged-v6`. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF ha sido realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, generando cuantizaciones estaticas. El autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Comportamiento de agente y razonamiento multi-paso (tag "agent").
- Enfoque declarado en "zero-leak" (prevencion de fuga de informacion, segun la etiqueta del repo; sin detalle tecnico en la model card).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes locales de automatizacion: el modelo puede emplearse como nucleo de un agente que invoca funciones locales mediante tool calling en entornos con recursos limitados, gracias a su tamano de 3B y a las cuantizaciones Q4_K_M de 2.0 GB.
- Prototipado de asistentes con function calling: util para validar disenos de esquemas de herramientas y flujos de agente antes de migrar a modelos mayores, ejecutandose en una GPU de consumo.
- Integracion en pipelines de CI/CD para tareas de clasificacion o extraccion estructurada mediante llamadas a funciones, con despliegue en llama.cpp u Ollama.
- Evaluacion comparativa de modelos pequenos especializados en agentes: sirve como baseline para medir el impacto de ajustes QLoRA en tareas de tool calling frente a Qwen2.5-3B-Instruct.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ser un GGUF ejecutable en local, permite procesar datos sensibles sin salida a la nube, siempre que se respete la licencia.
- Experimentacion academica en tecnicas de fusion de adaptadores QLoRA: el modelo documenta el resultado de un ciclo de ajuste y fusion (v6) sobre un dataset propio, util como caso de estudio reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de pesos GGUF): aproximadamente 1.4 GB para Q2_K, 2.0 GB para Q4_K_M, 3.4 GB para Q8_0 y 6.3 GB para f16, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para un modelo de 3B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF. El repo tambien indica `endpoints_compatible` y libreria `transformers` para la version original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6-GGUF | 3B (nominal) | no disponible | Tool calling / agente | qwen-research | GGUF en HF |
| Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | Instrucciones generales | qwen-research | HF, GGUF comunitarios |
| Llama 3.2 3B Instruct | 3B | no disponible en esta ficha | Instrucciones generales | Llama 3.2 Community License | HF, GGUF comunitarios |
| Phi-3.5-mini | 3.8B | no disponible en esta ficha | Instrucciones generales | MIT | HF, GGUF comunitarios |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-3B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo ingles segun el campo `language`; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia `qwen-research`, lo que implica restricciones para uso comercial; debe revisarse el enlace de licencia de Qwen2.5-3B-Instruct antes de desplegar en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y no cuenta con benchmarks publicados; se recomienda validacion propia antes de uso real. El recuento de parametros no esta verificado y la model card no detalla el proceso de entrenamiento ni el dataset.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sakthai-context-3b-merged-v6-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#sakthai-context-3b-merged-v6-GGUF
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
