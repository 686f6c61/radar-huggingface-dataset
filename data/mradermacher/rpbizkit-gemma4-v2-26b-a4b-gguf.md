# mradermacher/RPBizkit-Gemma4-v2-26B-A4B-GGUF

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo RPBizkit-Gemma4-v2-26B-A4B, un merge creado por el usuario RicardoEstep mediante la herramienta mergekit. El modelo resultante combina componentes de la familia Gemma y presenta una arquitectura de tipo Mixture of Experts (MoE), tal como sugiere el sufijo "A4B" (aproximadamente 4 mil millones de parametros activos) y el nombre "Gemma4". El encargado de la cuantizacion es mradermacher, un conocido publicador de versiones GGUF de modelos de la comunidad.

El modelo cuenta con 25.233.142.046 parametros totales (segun los datos reales de safetensors) y esta orientado a tareas conversacionales en ingles. La version GGUF incluida en este repositorio ofrece un conjunto completo de cuantizaciones estaticas que van desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), ademas de dos ficheros mmproj para capacidades multimodales (Q8_0 y f16).

La relevancia de esta ficha radica en que se trata de un modelo de la comunidad, sin documentacion tecnica oficial publicada por el autor original, por lo que muchos datos de arquitectura, entrenamiento y rendimiento no estan disponibles. Se recomienda precaucion antes de usarlo en produccion, especialmente por la etiqueta "not-for-all-audiences" y la ausencia de licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), inferida del sufijo "A4B" y del nombre "Gemma4"; no confirmada oficialmente |
| Parametros totales | 25.233.142.046 (25,2 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (inferido del sufijo "A4B"; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la informacion disponible. El nombre del modelo base (RPBizkit-Gemma4-v2-26B-A4B) y la etiqueta "ht-mergekit" indican que se trata de un merge de modelos realizado con mergekit, probablemente combinando componentes de la familia Gemma. El sufijo "A4B" sugiere una arquitectura MoE con aproximadamente 4 mil millones de parametros activos sobre un total de 25,2 mil millones, pero este dato no esta confirmado por el autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas especificas mas alla de las propias del merge. La cuantizacion fue realizada por mradermacher con la herramienta de cuantizacion estandar para GGUF, generando versiones estaticas (no imatrix) y una version separada con cuantizaciones ponderadas por imatrix en el repositorio RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la model card.
- Capacidades multimodales: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de vision, aunque no se detalla su alcance.
- Razonamiento y generacion de codigo: no confirmado oficialmente, pero plausible dado el tamano y la familia del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de pensamiento (thinking): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno gracias a su naturaleza conversacional, aunque se desconoce la ventana de contexto exacta.
- Experimentacion con modelos MoE en hardware de consumo: al tener aproximadamente 4 mil millones de parametros activos, las cuantizaciones Q4_K_M (16,9 GB) o IQ4_XS (14,2 GB) permiten ejecucion en GPUs consumer de gama alta con suficiente VRAM.
- Investigacion sobre merges de modelos: util para estudiar el comportamiento de modelos combinados mediante mergekit y comparar su rendimiento frente a los modelos originales.
- Procesamiento de imagenes con modelos multimodales: los ficheros mmproj permiten cargar el modelo en entornos como llama.cpp para tareas de vision, aunque la calidad no esta documentada.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el cuantizador, lo que las hace adecuadas para inferencia local rapida.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta Q8_0, lo que permite estudiar el impacto de la cuantizacion en la calidad de salida para un mismo modelo.
- Fine-tuning posterior sobre dominio especifico: el modelo base en safetensors (25,2 mil millones de parametros) puede servir como punto de partida, aunque la falta de licencia clara es un riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~10,7 GB
  - Q3_K_S: ~12,3 GB
  - Q3_K_M: ~13,4 GB
  - Q3_K_L: ~13,9 GB
  - IQ4_XS: ~14,2 GB
  - Q4_K_S: ~15,6 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,1 GB
  - Q5_K_M: ~19,2 GB
  - Q6_K: ~22,7 GB
  - Q8_0: ~27,0 GB
- GPU recomendadas: para Q4_K_M o Q5_K_M se recomienda una RTX 4090 (24 GB) o superior; para Q8_0 se necesita una A100 40 GB, H100 o similar.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 5090 y GPUs con 24 GB o mas para cuantizaciones hasta Q5_K_M; Q6_K y Q8_0 requieren mas de 24 GB o uso de memoria del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura es compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones confirmadas de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "not-for-all-audiences" indica que el modelo puede generar contenido no apto para todos los publicos; se recomienda filtrar salidas en produccion.
- No hay licencia explicita, lo que impide confirmar si el uso comercial esta permitido. Contactar con el autor original antes de cualquier despliegue comercial.
- La model card no documenta sesgos conocidos, pero al ser un merge de modelos de la comunidad sin evaluacion publicada, el riesgo de sesgos y alucinaciones es alto e impredecible.
- El soporte de idiomas se limita al ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con contextos largos.
- Al ser un merge sin benchmarks publicados, no hay evidencia de calidad frente a los modelos originales.
- La fecha de creacion (2026-11-26) es futura respecto a la fecha actual, lo que sugiere que los metadatos pueden ser inconsistentes o que el modelo es experimental.
- El tamano del repositorio (184,9 GB) implica una descarga considerable; se recomienda descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RPBizkit-Gemma4-v2-26B-A4B-GGUF
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/RPBizkit-Gemma4-v2-26B-A4B-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#RPBizkit-Gemma4-v2-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
