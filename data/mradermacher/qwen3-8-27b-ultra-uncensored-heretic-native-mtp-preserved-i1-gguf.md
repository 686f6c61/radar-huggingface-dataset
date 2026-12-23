# mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato i1 (imatrix) del modelo `llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1`, un derivado de la familia Qwen3.8 de 27.000 millones de parametros sometido a un proceso de "abliteration" o decensurado (etiquetas heretic, uncensored, decensored, abliterated). El trabajo de cuantizacion lo firma mradermacher y se distribuye bajo licencia Apache 2.0.

El modelo base conserva de forma nativa el mecanismo MTP (multi-token prediction) y se presenta como modelo multimodal (la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, residen en el repositorio estatico). El repositorio ofrece 15 cuantizaciones distintas, desde i1-Q2_K (11,0 GB) hasta i1-Q6_K (22,5 GB), mas el fichero imatrix empleado para generarlas.

Su relevancia practica radica en que permite ejecutar en local un modelo de 27B sin las restricciones de rechazo del modelo original, con un rango de tamanos que va desde configuraciones aptas para GPU de consumo hasta cuantizaciones de mayor fidelidad para servidores. El repositorio acumula 3010 descargas y 3 likes, con ultima actualizacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8), con MTP (multi-token prediction) nativo preservado; modelo multimodal segun la model card |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.8 con 27B de parametros, modificado mediante tecnicas de abliteration/decensurado (etiquetas heretic, uncensored, decensored, abliterated, mpoa) para eliminar las capas de rechazo del modelo original. Conserva el mecanismo MTP (multi-token prediction) de forma nativa, lo que permite predecir varios tokens por paso de decodificacion y, en teoria, mejorar el throughput de generacion. La model card de este repositorio no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

La contribucion de este repositorio es exclusivamente de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (formato i1) a partir del checkpoint en transformers del modelo base, cubriendo desde Q2_K hasta Q6_K. Las cuantizaciones IQ (IQ3_S, IQ3_M, IQ4_XS) se ofrecen como alternativas de mejor relacion calidad/tamano frente a las K-quants de tamano equivalente. El repositorio incluye tambien el fichero imatrix (0,1 GB) para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen3.8, aunque no se documentan explicitamente en la model card.
- Capacidades multimodales (vision): la model card indica que es un modelo de vision; los ficheros mmproj, si existen, estan en el repositorio estatico.
- Decodificacion con MTP (multi-token prediction) nativo preservado en el modelo base.
- Comportamiento decensurado: ausencia de rechazos ante contenido que el modelo original filtraria (etiquetas uncensored, abliterated).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo original, util para trabajos academicos sobre robustez de filtros de rechazo.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas que los modelos alineados rechazan, ejecutada en local con llama.cpp u Ollama.
- Evaluacion de cuantizaciones: el rango de 15 cuantizaciones permite medir la degradacion de calidad (perplejidad) frente al tamano, usando el fichero imatrix como referencia.
- Despliegue en GPU de consumo: la cuantizacion i1-Q4_K_M (16,9 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo inferencia local de un modelo de 27B sin conexion a la nube.
- Procesamiento de imagenes en local: al tratarse de un modelo de vision, puede usarse para descripcion de imagenes o extraccion de informacion visual en entornos aislados, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Prototipado de pipelines conversacionales: con el formato GGUF y compatibilidad con endpoints, puede integrarse en servidores de inferencia locales para pruebas de chatbots de dominio especifico en ingles.
- Estudio de decodificacion especulativa: el MTP nativo preservado permite experimentar con decodificacion multi-token en llama.cpp para medir ganancias de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Orientativamente: i1-Q2_K ~11 GB, i1-Q3_K_M ~13,6 GB, i1-Q4_K_S ~15,9 GB, i1-Q4_K_M ~16,9 GB, i1-Q5_K_M ~19,6 GB, i1-Q6_K ~22,5 GB (el contexto KV cache anade memoria adicional no cuantificada aqui).
- GPU recomendadas: RTX 4090 (24 GB) para i1-Q4_K_M o i1-Q5_K_M con contexto moderado; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo para cuantizaciones Q2/Q3.
- Cabe en consumer GPU: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4/Q5; en GPUs de 16 GB con Q3 o IQ3.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo), servidores compatibles con endpoints; el modelo base admite transformers. vLLM y TGI no estan documentados para este GGUF.
- Latencia y throughput estimados: no disponibles. El MTP nativo podria mejorar el throughput, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Ultra-Uncensored-Heretic (este, i1-GGUF) | 27B | no disponible | sin benchmarks | Apache 2.0 | GGUF i1, 15 cuantizaciones |
| Qwen3.8-27B-Ultra-Uncensored-Heretic (static GGUF) | 27B | no disponible | sin benchmarks | Apache 2.0 | GGUF estatico + mmproj |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27B | no disponible | sin benchmarks | Apache 2.0 | transformers (modelo base) |
| Qwen3.8-27B original | 27B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Modelo decensurado: la abliteration elimina los filtros de rechazo, por lo que puede generar contenido danino, ilegal o inseguro sin advertencia; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Solo ingles declarado: el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas; la modificacion de pesos por abliteration puede degradar capacidades de razonamiento respecto al modelo original.
- Recuento de parametros no verificado: el tamano de 27B proviene del nombre del modelo; no se infiere VRAM a partir del recuento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo decensurado; la responsabilidad legal del contenido generado recae en el usuario.
- Contexto no documentado: se desconoce la longitud maxima de contexto efectiva en estas cuantizaciones.
- Ficheros mmproj: para uso multimodal deben descargarse del repositorio estatico, no de este repositorio i1.
- Cuantizaciones bajas (Q2_K, Q3_K_S): la propia model card advierte que IQ3_XXS o IQ3_XS son probablemente mejores en esos tamanos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
