# mradermacher/DAX-v1-27B-GGUF

## Resumen

DAX-v1-27B es un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) desarrollado por DAXZEIT. Se presenta como un modelo orientado a tareas de edicion de pesos (weight-editing) e interpretabilidad (interpretability), segun las etiquetas declaradas por el autor. Esta ficha describe concretamente la version cuantizada en formato GGUF publicada por mradermacher, un conocido generador de cuantizaciones estaticas y con imatrix para la comunidad open source.

El modelo base es DAXZEIT/DAX-v1-27B, distribuido bajo licencia Apache 2.0 y entrenado principalmente para ingles. La version GGUF que nos ocupa ofrece un abanico de cuantizaciones que van desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que sugieren capacidades multimodales en el modelo original. El repositorio ocupa 192,3 GB en total por la suma de todas las variantes.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizacion, algo imposible con los pesos originales en safetensors. No obstante, la informacion publica sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador es generica y no incluye detalles tecnicos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido por el formato y el tamano; sin confirmacion del autor) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base DAXZEIT/DAX-v1-27B. Por el numero de parametros (27,3 B) y el formato de publicacion (transformers con safetensors, ademas de GGUF), se trata con alta probabilidad de un transformer decoder-only, pero el autor no especifica si emplea atencion completa, atencion lineal, arquitectura hibrida o alguna variante MoE. Tampoco se documenta la longitud de contexto nativa.

Respecto al entrenamiento, la model card no aporta datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Las etiquetas "weight-editing" e "interpretability" sugieren que el modelo esta disenado o ha sido modificado mediante tecnicas de edicion de pesos orientadas a interpretabilidad, pero se desconoce el metodo concreto (por ejemplo, edicion de activaciones, ablacion de direcciones o ajuste de componentes especificos). La presencia de ficheros mmproj en la distribucion GGUF indica que el modelo base incorpora un proyector multimodal, aunque no se detalla que modalidad cubre (probablemente vision).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Capacidades multimodales inferidas de la presencia de ficheros mmproj (Q8_0 y f16); la modalidad concreta no esta documentada.
- Orientacion a tareas de interpretabilidad y edicion de pesos, segun las etiquetas del autor.
- Soporte de tool calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible (no confirmado, salvo el indicio multimodal de mmproj).

## Casos de uso

- Investigacion en interpretabilidad: el modelo esta etiquetado explicitamente para interpretability y weight-editing, por lo que puede emplearse como sujeto de estudio en experimentos de analisis de representaciones internas, ablacion de direcciones o edicion de conocimiento, ejecutandose localmente en formato GGUF.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,7 GB) puede ejecutarse en GPUs con 24 GB de VRAM, lo que permite prototipar aplicaciones de chat sin depender de la nube.
- Generacion de texto conversacional en ingles: util para asistentes de chat, resumenes y redaccion en entornos donde la privacidad exige inferencia local.
- Experimentos de cuantizacion comparada: al ofrecer 11 variantes de cuantizacion, sirve para estudiar el impacto de la cuantizacion en la calidad (perplejidad, coherencia) sobre un mismo modelo base.
- Evaluacion de modelos multimodales con mmproj: los ficheros mmproj permiten probar pipelines de vision-lenguaje en llama.cpp, aunque la modalidad exacta debe validarse empiricamente.
- Base para fine-tuning o edicion de pesos: al estar bajo Apache 2.0, puede modificarse y redistribuirse, lo que facilita su uso como punto de partida en proyectos de investigacion aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11,3 GB; Q3_K_M ~13,8 GB; IQ4_XS ~15,8 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Anadir entre 1 y 4 GB adicionales para KV cache segun contexto.
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con margen; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 para Q4_K_M y Q5_K_M; en GPUs de 16 GB para cuantizaciones Q2_K/Q3_K_S; en GPUs de 12 GB solo con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa (requeririan los safetensors originales).
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DAX-v1-27B (esta ficha) | 27,3 B | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque en interpretabilidad y edicion de pesos |
| Mistral Small 24B | ~24 B | 128k | Apache 2.0 | safetensors, GGUF | Referencia generalista open source de tamano similar |
| Gemma 2 27B | 27 B | 8k | Gemma license | safetensors, GGUF | Tamano casi identico, licencia mas restrictiva |
| Qwen2.5 32B | 32 B | 128k | Apache 2.0 | safetensors, GGUF | Algo mayor, multilingue y ampliamente benchmarkeado |

La comparacion de rendimiento no puede realizarse porque no hay benchmarks publicados para DAX-v1-27B. Los modelos alternativos citados son referencias de la misma categoria por tamano, no necesariamente equivalentes en proposito.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Documentacion tecnica muy escasa: se desconocen contexto nativo, composicion del dataset, tecnicas de alineacion y metodo de edicion de pesos.
- Idioma limitado al ingles: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de alineacion no puede estimarse su magnitud.
- Sesgos: no documentados; al desconocerse el dataset de entrenamiento, no pueden evaluarse sesgos de genero, raza o dominio.
- Capacidad multimodal incierta: los ficheros mmproj sugieren vision, pero no se especifica la modalidad ni se ofrecen ejemplos de uso.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el cuantizador no ofrece garantias sobre el modelo base; conviene verificar la licencia en el repositorio original DAXZEIT/DAX-v1-27B.
- Repositorio de 192,3 GB: descargar todas las variantes es costoso; conviene seleccionar una sola cuantizacion.
- Fecha de creacion futura (2026-11-30): dato anomalo en los metadatos de Hugging Face que conviene contrastar antes de confiar en la vigencia del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DAX-v1-27B-GGUF
- Modelo base: https://huggingface.co/DAXZEIT/DAX-v1-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DAX-v1-27B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DAX-v1-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
