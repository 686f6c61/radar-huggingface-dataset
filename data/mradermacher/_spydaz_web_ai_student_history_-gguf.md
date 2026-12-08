# mradermacher/_Spydaz_Web_AI_Student_History_-GGUF

## Resumen

`mradermacher/_Spydaz_Web_AI_Student_History_-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `LeroyDyer/_Spydaz_Web_AI_Student_History_`, un transformer de aproximadamente 7.240 millones de parametros afinado mediante SFT (supervised fine-tuning) con la libreria Unsloth sobre una arquitectura de la familia Mistral. El trabajo de cuantizacion lo firma mradermacher, un colaborador habitual de la comunidad que publica versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo resuelve el problema de ejecutar un LLM de ~7B en hardware de consumo sin necesidad de GPU de datacenter: ofrece desde una cuantizacion Q2_K de 2,8 GB hasta un f16 de 14,6 GB, cubriendo todo el espectro de memoria disponible. Esta pensado para generacion de texto conversacional en ingles y hereda la licencia Apache 2.0 del modelo base.

La relevancia actual es limitada: se trata de un modelo de nicho con 24 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni model card detallada mas alla de la informacion de cuantizacion. Es util como ejemplo de pipeline de cuantizacion comunitaria y para experimentacion local, no como modelo de produccion contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, segun tags del autor) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de ~7,24 B de parametros, etiquetado por el autor con los tags `mistral`, `unsloth`, `trl` y `sft`. Esto sugiere una arquitectura derivada de Mistral (atencion con sliding window y posiblemente GQA, aunque no se confirma en la informacion disponible) y un proceso de ajuste supervisado realizado con Unsloth y la libreria TRL de Hugging Face. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica relevante en este repositorio no esta en el modelo sino en el pipeline de cuantizacion: mradermacher aplica cuantizacion estatica (sin imatrix, segun indica la propia model card) sobre los pesos en formato HF, generando 12 variantes GGUF. La ausencia de cuantizaciones ponderadas/imatrix se señala explicitamente como limitacion, lo que implica que las versiones IQ disponibles (solo IQ4_XS) no aprovechan la mejora de calidad que aporta el calibrado con imatrix.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (tag `conversational`).
- Ajuste fino supervisado (SFT) orientado presumiblemente a dialogo, aunque no se detalla la tarea concreta.
- Compatibilidad con text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- Ejecucion en llama.cpp y derivados gracias al formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Experimentacion local en hardware de consumo: cargar la cuantizacion Q4_K_M (4,5 GB) en una GPU con 6-8 GB de VRAM para probar el modelo sin infraestructura cloud.
- Prototipado de chatbots en ingles: usar la variante Q5_K_M o Q6_K en llama.cpp para iterar sobre prompts conversacionales antes de comprometerse con un modelo mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de salida sobre una misma base.
- Despliegue en CPU: la Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permiten inferencia en equipos sin GPU, util para demos o entornos embebidos.
- Fine-tuning posterior sobre la base: al ser Apache 2.0 y estar disponible en safetensors el modelo original, se puede reajustar y luego recuantizar con el mismo pipeline.
- Docencia y formacion: sirve como ejemplo practico de como se publica un modelo abierto con cuantizaciones comunitarias y como se elige el nivel de cuantizacion segun el compromiso tamano/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - Q2_K: ~3,5 GB
  - Q3_K_M: ~4,5 GB
  - Q4_K_M: ~5,5 GB
  - Q5_K_M: ~6,5 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9 GB
  - f16: ~16 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q5/Q6/Q8; RTX 4090 24 GB para f16 con contexto amplio; A100/H100 solo si se necesita throughput alto o contexto muy largo.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q4_K_S) hasta una RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-inference (si se sirve el modelo base en safetensors), LM Studio, koboldcpp.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| _Spydaz_Web_AI_Student_History_ (este) | 7,24 B | no disponible | Apache 2.0 | GGUF, safetensors | SFT con Unsloth, solo ingles, sin benchmarks |
| Mistral 7B Instruct v0.3 | 7,24 B | 32k | Apache 2.0 | safetensors, GGUF | Base ampliamente validada, multilingue, benchmarks publicos |
| Llama 3.1 8B Instruct | 8,03 B | 128k | Llama 3.1 Community | safetensors, GGUF | Mayor contexto, multilingue, ecosistema amplio |
| Qwen2.5 7B Instruct | 7,62 B | 128k | Apache 2.0 | safetensors, GGUF | Multilingue, buenos resultados en codigo y matematicas |

La comparacion es desfavorable para este modelo en contexto, idiomas y evidencia de rendimiento; su unico diferenciador es la disponibilidad de cuantizaciones comunitarias y la licencia permisiva.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No hay benchmarks publicados: imposible estimar su calidad frente a alternativas.
- Modelo de nicho con 24 descargas y 0 likes; sin validacion de la comunidad.
- Cuantizaciones estaticas sin imatrix (salvo IQ4_XS): las variantes IQ no aprovechan calibrado, por lo que la perdida de calidad en cuantizaciones bajas puede ser mayor de lo habitual.
- Longitud de contexto no documentada; asumir el valor por defecto del modelo base (probablemente 4k-8k si es Mistral clasico) y verificar antes de usarlo en produccion.
- Riesgo de alucinacion inherente a modelos de 7B sin benchmarks de fidelidad; no apto para tareas criticas sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de Mistral conviene revisar la cadena de licencias del modelo base original.
- El nombre del repositorio incluye caracteres especiales (`_Spydaz_Web_AI_Student_History_`) que pueden causar problemas en scripts de descarga; conviene URL-encodearlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/_Spydaz_Web_AI_Student_History_-GGUF
- Modelo base: https://huggingface.co/LeroyDyer/_Spydaz_Web_AI_Student_History_
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#_Spydaz_Web_AI_Student_History_-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
