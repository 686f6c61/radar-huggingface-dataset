# mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF es la version cuantizada en formato GGUF del modelo Veloxy-Qwen4-35B-A3B-Uncensored, un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4 y publicado por el usuario zveloxy, con cuantizacion realizada por mradermacher. El modelo se presenta como una variante "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas o reducidas, y con un mecanismo adicional denominado "kl-guarded" que busca preservar la calidad del modelo original tras la ablacion.

El modelo tiene 35 mil millones de parametros en la nomenclatura comercial (A3B indica aproximadamente 3 mil millones de parametros activos por token), aunque los metadatos del Hub reportan 56.376.690.560 parametros totales en los pesos. El repositorio i1-GGUF ofrece cuantizaciones con imatrix en un rango muy amplio, desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores. La licencia es Apache 2.0 y el modelo esta etiquetado como compatible con endpoints y como modelo de vision, con los archivos mmproj disponibles en el repositorio estatico.

La relevancia actual de este modelo radica en que combina una arquitectura MoE eficiente en inferencia con un proceso de cuantizacion muy granular (imatrix) que facilita su ejecucion local, y en que la variante "uncensored" interesa a desarrolladores que necesitan modelos sin filtros de rechazo para tareas de investigacion, generacion creativa o evaluacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (qwen4_moe) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B en la nomenclatura del modelo |
| Parametros activos | ~3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | ingles (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de la familia Qwen4, con un total de aproximadamente 56 mil millones de parametros y unos 3 mil millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El proceso destacable de esta version es la combinacion de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) con un mecanismo "kl-guarded", que segun la model card busca limitar la divergencia respecto al modelo original mediante una restriccion de divergencia KL durante el ajuste. La cuantizacion i1-GGUF utiliza una matriz de importancia (imatrix) generada sobre el modelo, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas del repositorio hermano. El modelo esta etiquetado como modelo de vision, y los archivos mmproj necesarios para el procesamiento de imagenes se encuentran en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Razonamiento y generacion de codigo, si bien no se detallan capacidades especificas en la model card.
- Soporte de vision: el modelo esta marcado como vision model y los archivos mmproj estan disponibles en el repositorio estatico.
- Comportamiento "uncensored": el modelo ha sido abliterated para reducir los rechazos ante peticiones sensibles, orientado a investigacion y generacion sin filtros.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con plataformas de inferencia gestionada.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion y del mecanismo kl-guarded comparando sus respuestas con las del modelo base Qwen4, util para analizar como se degrada o preserva la calidad tras eliminar los rechazos.
- Generacion creativa sin filtros: escritores y creadores de contenido pueden usar el modelo para narrativa, guiones o dialogos que requieran tematicas adultas o controvertidas, aprovechando la variante uncensored y la eficiencia de un MoE de ~3B activos.
- Despliegue local en hardware de consumo: las cuantizaciones IQ4_XS (31,6 GB) o Q4_K_S (35,3 GB) permiten ejecutar el modelo en GPUs de 24-48 GB o en configuraciones con offload a CPU, gracias al formato GGUF y a llama.cpp.
- Procesamiento de imagenes y texto: al ser un modelo de vision con archivos mmproj, puede emplearse en tareas de descripcion de imagenes o preguntas visuales en ingles y turco, aunque no se detallan benchmarks de vision.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que lo convierte en un banco de pruebas practico para medir el impacto de la precision en la calidad de un MoE grande en tareas de generacion conversacional.
- Prototipado de asistentes conversacionales multilingues (ingles/turco): con contexto no documentado, es adecuado para experimentos de chat en esos dos idiomas en entornos de investigacion donde no se requieran filtros de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,1 GB (IQ1_S) y 51,8 GB (Q6_K) segun la cuantizacion; las opciones recomendadas Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) requieren alrededor de 36-40 GB de VRAM o una combinacion de GPU y RAM con offload.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de 24 GB solo con cuantizaciones muy bajas (IQ1/IQ2, 20-24 GB) y posible offload; para calidad razonable se recomienda una GPU de 48 GB o superior.
- Cabe en consumer GPU: si, con cuantizaciones IQ1/IQ2 (20-24 GB) en RTX 4090 (24 GB) o similares, aunque con calidad muy degradada; las cuantizaciones Q4 requieren dos GPUs de 24 GB o una GPU profesional.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers y la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles; al ser un MoE con ~3B parametros activos, el throughput por token es previsiblemente superior al de un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF | ~56B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Variante uncensored/abliterated con kl-guard |
| Veloxy-Qwen4-35B-A3B-Uncensored (base) | ~56B totales / ~3B activos | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| Veloxy-Qwen4-35B-A3B-Uncensored-GGUF (estatico) | ~56B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas y archivos mmproj |
| Qwen4-35B-A3B (familia original) | ~35B / ~3B activos | no disponible | no disponible | no disponible | Modelo original sin abliteration; datos no disponibles en esta ficha |

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico sin moderacion adicional.
- El mecanismo kl-guarded mitiga pero no garantiza la preservacion de la calidad del modelo original; pueden aparecer degradaciones en razonamiento, codigo o coherencia.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion.
- Idiomas limitados a ingles y turco; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante uncensored puede incumplir politicas de plataformas o normativas locales; el usuario asume la responsabilidad legal.
- El repositorio ocupa 687,6 GB en total; descargar todas las cuantizaciones no es practico y conviene seleccionar una sola.
- Los archivos mmproj para vision no estan en este repositorio sino en el estatico, lo que requiere descargas adicionales para usar capacidades visuales.
- No se documenta soporte de tool calling ni de agentes, por lo que no se recomienda para pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
