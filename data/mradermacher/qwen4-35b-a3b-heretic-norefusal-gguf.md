# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-NoRefusal es un modelo derivado de la familia Qwen4 con arquitectura MoE (Mixture of Experts), publicado por el usuario sss22213 y cuantizado a formato GGUF por mradermacher. El nombre indica una configuracion de 35B parametros totales con 3B activos por token, aunque el recuento real de parametros en safetensors asciende a 56.376.690.560 (56,4B), discrepancia habitual entre el naming comercial y el computo exacto de tensores. La variante "Heretic-NoRefusal" implica que se ha aplicado una ablacion de rangos arbitrarios (arbitrary-rank-ablation) sobre el modelo base para eliminar los mecanismos de rechazo, siguiendo la estela de tecnicas de abliteration.

El modelo se distribuye exclusivamente en formato GGUF con 11 cuantizaciones estaticas mas dos ficheros mmproj (Q8_0 y f16) que anaden capacidad multimodal, lo que sugiere que el modelo base incorpora vision. Esta pensado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), no para despliegue con transformers en precision completa. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

Es relevante para desarrolladores que necesitan un modelo MoE de gran tamano con contexto conversacional, capacidad multimodal y sin filtros de rechazo, ejecutable en hardware de consumo mediante cuantizacion agresiva. No obstante, la ausencia de benchmarks publicados y la naturaleza experimental de la ablacion exigen validacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), etiquetado qwen4_moe |
| Parametros totales | 56.376.690.560 (56,4B) segun safetensors; el nombre comercial indica 35B |
| Parametros activos | 3B por token segun el nombre (A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (estos dos ultimos solo en el repo i1); mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo original en safetensors |
| Tamano del repo | 413,0 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE, segun las etiquetas `qwen4` y `qwen4_moe`. El modelo base es `sss22213/Qwen4-35B-A3B-Heretic-NoRefusal`, a su vez derivado de un Qwen4 con 35B parametros totales y 3B activos. La tecnica de modificacion es una ablacion de rangos arbitrarios (arbitrary-rank-ablation), una variante de abliteration que proyecta fuera del espacio de activaciones las direcciones asociadas a comportamientos de rechazo, en lugar de eliminar un unico vector. Los datasets empleados para calcular esas direcciones son `mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors` y `JailbreakBench/JBB-Behaviors`, lo que indica que la ablacion se calibro con pares de prompts daninos e inofensivos.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original, ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF es puramente de cuantizacion y no documenta el proceso de entrenamiento. Los ficheros mmproj confirman que el modelo base incorpora un encoder multimodal (vision), aunque no se detalla su arquitectura ni resolucion de imagen soportada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones, heredado del modelo Qwen4 base.
- Capacidad multimodal de vision a traves de los ficheros mmproj (Q8_0 y f16), que permiten procesar imagenes junto a texto en llama.cpp.
- Comportamiento sin rechazo (no-refusal) gracias a la ablacion: el modelo no declina responder a peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh); el resto de idiomas no esta garantizado.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base sin modificar, util para papers sobre refusal behavior.
- Red teaming y evaluacion de robustez: sirve como modelo objetivo para probar clasificadores de contenido y sistemas de moderacion, ya que genera respuestas que los filtros deberian interceptar.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas tipicas de modelos alineados.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede extraer y razonar sobre texto en capturas, diagramas o formularios en ingles y chino.
- Asistente conversacional local: con cuantizaciones Q4_K_M (36,7 GB) puede ejecutarse en estaciones de trabajo con 48 GB de VRAM o en configuracion CPU+GPU, ofreciendo conversacion multi-turno sin dependencia de la nube.
- Experimentacion con MoE en hardware de consumo: la relacion 56B totales / 3B activos permite estudiar el trade-off entre calidad y velocidad de inferencia en entornos con recursos limitados.
- Traduccion y generacion bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, adecuado para pipelines de localizacion entre estos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero, mas overhead de contexto y cache KV):
  - Q2_K: 25,7 GB
  - Q3_K_M: 29,6 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
- GPU recomendadas: A100 80 GB o H100 para Q8_0 sin offload; RTX 6000 Ada / RTX 4090 24 GB solo con cuantizaciones Q2_K o Q3_K y offload parcial a RAM; configuraciones multi-GPU (2x RTX 4090, 2x RTX 3090) para Q4_K_M y superiores.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K o Q3_K_S en tarjetas de 24 GB, aunque con offload de capas a RAM del sistema; para Q4_K_M se recomienda 48 GB de VRAM combinada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui; tambien vLLM si se convierte el GGUF o se usa el repo original en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 3B activos, se espera throughput superior al de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Abliterado, multimodal via mmproj |
| Qwen4-35B-A3B (base, sin ablacion) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineacion intacta |
| Modelos abliterados de la familia Llama o Mistral | variable | variable | variable | GGUF | Alternativas de la misma tecnica en otros linajes |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina los mecanismos de rechazo, lo que puede degradar la calidad general del modelo y aumentar la probabilidad de generar contenido danino, ilegal o inseguro.
- Riesgo elevado de alucinacion: la modificacion de activaciones puede afectar a la coherencia y veracidad de las respuestas, sin benchmarks que lo cuantifiquen.
- Sesgos desconocidos: no se ha documentado una evaluacion de sesgos tras la ablacion; los sesgos del modelo base persisten y pueden amplificarse.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo puede acarrear responsabilidad legal segun la jurisdiccion; se recomienda revision legal.
- El nombre comercial (35B) no coincide con el recuento real de parametros (56,4B), lo que puede llevar a infraestimar los requisitos de memoria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Los ficheros mmproj anaden vision, pero no se documenta la resolucion, el numero de imagenes por prompt ni el rendimiento en tareas visuales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-GGUF
- Repositorio i1 (quants con imatrix): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-NoRefusal-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
