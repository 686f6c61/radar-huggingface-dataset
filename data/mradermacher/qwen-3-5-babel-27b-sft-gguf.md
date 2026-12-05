# mradermacher/qwen-3.5-babel-27b-sft-GGUF

## Resumen

qwen-3.5-babel-27b-sft-GGUF es la version cuantizada en formato GGUF del modelo theostos/qwen-3.5-babel-27b-sft, un ajuste fino supervisado (SFT) sobre una base de la familia Qwen 3.5 orientado a metodos formales y demostracion automatica de teoremas. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de conversiones GGUF para llama.cpp y ecosistemas compatibles, mientras que el modelo original procede del usuario theostos. El resultado es un artefacto listo para inferencia local en hardware de consumo, con licencia Apache 2.0 y pesos en once variantes de cuantizacion.

El modelo cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) en precision completa, lo que lo situa en la categoria de modelos densos de gran tamano. Su especializacion declarada son los asistentes de prueba formal en Lean y Rocq (antes Coq), un nicho donde los modelos generalistas suelen fallar por falta de sintaxis correcta y de tacticas validas. La model card del repositorio cuantizado no documenta la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks.

La relevancia de esta ficha radica en que permite desplegar un modelo especializado en verificacion formal sin depender de GPUs de centro de datos: las cuantizaciones Q4_K_M (16,6 GB) y Q5_K_M (19,3 GB) caben en GPUs consumer de gama alta con 24 GB de VRAM. No obstante, la informacion publicada es escasa y gran parte de las especificaciones tecnicas debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen 3.5 y su naturaleza de transformer decoder-only. El modelo original theostos/qwen-3.5-babel-27b-sft se describe como un ajuste fino supervisado (SFT) sobre una base Qwen 3.5 de 27B, con etiquetas que apuntan a metodos formales, demostracion de teoremas, Lean y Rocq. No se especifica el numero de tokens de entrenamiento, la composicion del dataset SFT ni si hubo etapas posteriores de RLHF o DPO.

El repositorio cuantizado emplea el pipeline de conversion de mradermacher (convert_type hf, quantize_version 2, output_tensor_quantised 1), que genera cuantizaciones estaticas a partir del modelo en transformers. La model card indica que en el momento de la publicacion no habia cuantizaciones ponderadas con imatrix disponibles, lo que implica que las variantes IQ4_XS y las K-quants se generaron sin matriz de importancia y, por tanto, pueden presentar una degradacion algo mayor que sus equivalentes ponderadas.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat (tag conversational).
- Razonamiento y escritura de codigo orientados a asistentes de prueba formal.
- Generacion de scripts y tacticas en Lean y Rocq, segun la especializacion declarada del ajuste fino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a la formalizacion en Lean: el modelo puede proponer enunciados y esbozos de prueba a partir de una descripcion informal, reduciendo el trabajo inicial de traduccion de matematicas a codigo verificable.
- Reparacion de pruebas en Rocq: dado un script que falla, el modelo puede sugerir tacticas alternativas o reescribir pasos, aprovechando su ajuste especifico sobre el lenguaje.
- Generacion de lemas auxiliares: en un flujo de trabajo interactivo, el modelo propone lemas intermedios que el usuario valida con el comprobador de tipos del asistente de prueba.
- Docencia de metodos formales: sirve como tutor que explica paso a paso una prueba existente y justifica cada tactica aplicada, en ingles.
- Preprocesado en pipelines de verificacion: integrado via llama.cpp u Ollama, puede generar candidatos de prueba que despues se filtran automaticamente con Lean o Rocq, descartando los que no compilan.
- Experimentacion local en investigacion: con la cuantizacion Q4_K_M (16,6 GB) se puede ejecutar en una RTX 4090 o similar para prototipar asistentes de prueba sin coste de API.
- Generacion de documentacion tecnica: el modelo puede redactar explicaciones en ingles de definiciones y teoremas formales ya verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB con Q2_K, 16-17 GB con Q4_K_M, 19-20 GB con Q5_K_M y 29 GB con Q8_0, mas overhead de contexto KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; GPUs de 16 GB quedan limitadas a Q3_K_M o IQ4_XS con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con cuantizaciones bajas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| qwen-3.5-babel-27b-sft-GGUF | ~26,9 B | no disponible | Lean / Rocq (SFT) | Apache 2.0 | GGUF |
| Modelo base Qwen 3.5 27B (upstream) | ~27 B | no disponible | Generalista | no disponible | safetensors |
| DeepSeek-Prover (familia) | no disponible | no disponible | Demostracion formal | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay garantias sobre el comportamiento en dominios ajenos a los metodos formales.
- Riesgo de alucinacion relevante en un dominio donde una prueba incorrecta puede parecer plausible: toda salida debe validarse con el comprobador de tipos de Lean o Rocq.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para trabajo formal se recomienda Q4_K_M o superior.
- No hay cuantizaciones imatrix publicadas por el autor, lo que limita la calidad de las variantes IQ y K frente a alternativas ponderadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base upstream debe verificarse por si impone condiciones adicionales.
- El repositorio tiene muy poca traccion (193 descargas, 0 likes) y no hay evidencia de validacion independiente de su calidad.
- El modelo base no documenta longitud de contexto; no debe asumirse una ventana larga sin verificacion empirica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/qwen-3.5-babel-27b-sft-GGUF
- Modelo base: https://huggingface.co/theostos/qwen-3.5-babel-27b-sft
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#qwen-3.5-babel-27b-sft-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
