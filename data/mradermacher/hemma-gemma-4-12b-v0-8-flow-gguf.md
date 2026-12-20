# mradermacher/hemma-gemma-4-12b-v0.8-flow-GGUF

## Resumen

`mradermacher/hemma-gemma-4-12b-v0.8-flow-GGUF` es la version cuantizada en formato GGUF del modelo `naiss-se/hemma-gemma-4-12b-v0.8-flow`, un modelo de lenguaje de 11.907.350.576 parametros (~11,9 mil millones) orientado a sueco y a la normalizacion linguistica del sueco (klarsprak), desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden). El modelo esta construido sobre la familia Gemma 4 de Google y ha sido ajustado mediante tecnicas de aprendizaje por refuerzo con recompensa verificable (RLVR) y GRPO, empleando una recompensa especifica de "flow" para mejorar la calidad de generacion.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo afinado especificamente para sueco en hardware de consumo, gracias a la disponibilidad de cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), ademas de suplementos multimodales (mmproj) que sugieren capacidad de vision. El repositorio GGUF ocupa 83,7 GB en total y ha acumulado 1.938 descargas desde su publicacion en diciembre de 2026.

La ficha se centra en la version cuantizada, aunque describe el modelo base subyacente cuando la informacion esta disponible. La licencia es Gemma, lo que impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles especificos no disponibles) |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base `naiss-se/hemma-gemma-4-12b-v0.8-flow` parte de la arquitectura Gemma 4 de Google, un transformer denso con aproximadamente 11,9 mil millones de parametros. Los metadatos de la model card indican que el ajuste se realizo mediante GRPO (Group Relative Policy Optimization) con RLVR (Reinforcement Learning with Verifiable Rewards) y una recompensa denominada "flow-reward", una combinacion tipica en modelos orientados a mejorar la calidad y fluidez de la generacion en tareas verificables. La model card tambien incluye la etiqueta `klarsprak`, que en Suecia designa el lenguaje claro o simplificado, lo que sugiere que el ajuste busca producir texto sueco mas accesible y legible.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. La presencia de archivos `mmproj` (multi-modal supplement) en el repositorio GGUF indica que el modelo base incorpora un componente multimodal, probablemente de vision, aunque la model card no detalla su arquitectura. La cuantizacion fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, generando cuantizaciones estaticas; existe tambien una version con cuantizaciones ponderadas/imatrix en `mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con enfasis en sueco claro (klarsprak).
- Razonamiento y generacion de texto asistida por ajuste RLVR/GRPO, orientada a tareas con recompensa verificable.
- Capacidad multimodal probable (archivos mmproj-f16 y mmproj-Q8_0 presentes en el repositorio), aunque no se detalla el tipo exacto de modalidad.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Generacion de texto en sueco claro para administracion publica: el modelo puede redactar comunicaciones, avisos y documentos administrativos en sueco simplificado (klarsprak), un requisito legal en Suecia para organismos publicos, aprovechando el ajuste especifico con la etiqueta klarsprak.
- Atencion al cliente en sueco: despliegue de un asistente conversacional multi-turno para empresas suecas, ejecutable en hardware local mediante GGUF Q4_K_M (7,5 GB) en una GPU de consumo, con la ventaja de no depender de APIs externas.
- Traduccion y adaptacion ingles-sueco: el modelo soporta ambos idiomas y puede emplearse en tareas de traduccion o adaptacion de contenido, aunque no se han publicado benchmarks de calidad de traduccion.
- Procesamiento de documentos con componente visual: si el componente mmproj corresponde a vision, el modelo podria usarse para extraer texto o describir imagenes en flujos documentales suecos, cargando el mmproj junto al GGUF principal.
- Prototipado e investigacion en PLN sueco: investigadores que necesiten un modelo afinado para sueco pueden ejecutarlo localmente con llama.cpp u Ollama para experimentos de evaluacion y ajuste adicional.
- Educacion y accesibilidad linguistica: generacion de materiales didacticos o textos adaptados a lectores con dificultades de comprension, aprovechando el enfoque en lenguaje claro.
- Inferencia en entornos con requisitos de privacidad: al ser un GGUF ejecutable localmente, permite procesar datos sensibles en sueco sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo mas overhead de contexto):
  - Q2_K: ~4,9 GB de pesos; ~6-7 GB de VRAM con contexto moderado.
  - Q4_K_S / Q4_K_M: ~7,1-7,5 GB de pesos; ~8-10 GB de VRAM.
  - Q5_K_M: ~8,6 GB de pesos; ~10-12 GB de VRAM.
  - Q6_K: ~9,9 GB de pesos; ~11-13 GB de VRAM.
  - Q8_0: ~12,8 GB de pesos; ~14-16 GB de VRAM.
  - mmproj-f16 (~0,2 GB) o mmproj-Q8_0 (~0,3 GB) adicionales si se usa la modalidad multimodal.
- GPU recomendadas: RTX 4090 (24 GB) ejecuta con holgura hasta Q8_0; RTX 4080/4070 Ti (16 GB) admiten Q6_K o Q8_0 con contexto limitado; RTX 4060 Ti 16 GB o RTX 4070 (12 GB) admiten Q4_K_M o Q5_K_M; GPUs de 8 GB solo admiten Q2_K o Q3_K_S con contexto reducido. En datacenter, A100 (40/80 GB) y H100 permiten Q8_0 con contexto largo y mayor throughput.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones bajas (Q2_K, Q3_K_S) hasta GPUs de 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.8-flow-GGUF | ~11,9 B | no disponible | sv, en | Gemma | GGUF | Afinado RLVR/GRPO para sueco claro; multimodal probable |
| Gemma 4 12B (base) | ~12 B | no disponible | multilingue | Gemma | safetensors/GGUF | Modelo original de Google sin ajuste especifico para sueco |
| Modelos suecos tipo GPT-SW3 | no disponible | no disponible | sv, en | no disponible | safetensors | Familia sueca de AI Sweden; no se dispone de datos comparativos en esta informacion |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los datos de rendimiento de los modelos citados no se incluyen en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Gemma 4, hereda los sesgos del modelo base y de los datos de ajuste, no evaluados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente fuera de su dominio de ajuste (sueco claro).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a sueco e ingles segun la model card, por lo que el rendimiento en otros idiomas (incluido el castellano) no esta garantizado.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluida la politica de uso prohibido de Google; es obligatorio revisar los terminos antes de cualquier despliegue comercial.
- Caveats para produccion: las cuantizaciones bajas (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad; la model card recomienda Q4_K_S, Q4_K_M, Q6_K y Q8_0. La modalidad multimodal requiere cargar los archivos mmproj y no esta documentada en detalle. El repositorio ocupa 83,7 GB, por lo que conviene descargar solo la cuantizacion necesaria. No hay benchmarks publicados que permitan validar el rendimiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.8-flow-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8-flow
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.8-flow-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
