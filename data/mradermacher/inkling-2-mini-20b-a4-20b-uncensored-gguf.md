# mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF

## Resumen

Inkling-2-Mini-20B-A4.20B-Uncensored es un modelo de lenguaje de tipo mezcla de expertos (MoE) con aproximadamente 19.950 millones de parametros totales y unos 4.200 millones de parametros activos por token, segun se deduce de su denominacion "A4.20B". El modelo original fue desarrollado por Nitral-AI y esta disponible en Hugging Face bajo licencia Apache 2.0. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que incluye tanto cuantizaciones estaticas como un proyector multimodal (mmproj) para capacidades de vision.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de ~20B en hardware de consumo gracias a su bajo numero de parametros activos y a la disponibilidad de cuantizaciones desde Q2_K (8,5 GB) hasta Q8_0 (21,4 GB). Ademas, el modelo ha sido sometido a un proceso de poda de expertos (expert pruning) mediante la tecnica REAP, lo que reduce el tamano manteniendo el rendimiento, y se distribuye en una variante "uncensored" sin los filtros de alineamiento habituales.

La informacion disponible sobre contexto, idiomas, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador se centra en los aspectos practicos de las cuantizaciones y remite al modelo base para los detalles tecnicos. Esta ficha refleja unicamente los datos verificables a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con poda de expertos (REAP) |
| Parametros totales | 19.953.319.680 (~19,95B) |
| Parametros activos | ~4,20B (segun denominacion A4.20B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles; no se detallan otros) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer, identificada en los tags como "inkling2_loop" y "mixture-of-experts". La variante concreta ha sido sometida a un proceso de poda de expertos mediante la tecnica REAP (expert pruning), que elimina expertos redundantes para reducir el tamano del modelo conservando la mayor parte de la capacidad. El resultado es un modelo de ~20B parametros totales con ~4,2B activos por token, lo que abarata considerablemente la inferencia frente a un modelo denso del mismo tamano.

Incluye componentes multimodales: el repositorio proporciona archivos mmproj (proyector multimodal) en Q8_0 y f16, lo que indica soporte de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La variante "uncensored" sugiere que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Razonamiento y respuesta multi-turno.
- Procesamiento de imagenes mediante el proyector multimodal incluido (mmproj), lo que habilita tareas de vision-lenguaje.
- Ejecucion eficiente en hardware modesto gracias a la arquitectura MoE con ~4,2B parametros activos.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Variante sin censura (uncensored): menor rechazo a peticiones que los modelos alineados convencionales rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Asistente conversacional autoalojado: al ser un MoE de ~4,2B activos, puede desplegarse en una sola GPU de consumo con cuantizacion Q4_K_M (13,5 GB) y mantener conversaciones multi-turno sin coste de API.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj, puede extraer informacion de capturas, formularios escaneados o graficos combinando vision y texto en un mismo pipeline.
- Generacion de contenido creativo sin restricciones: la variante uncensored resulta adecuada para escritura de ficcion, guiones o material editorial donde los filtros de seguridad convencionales resultan limitantes.
- Prototipado e investigacion en entornos con recursos limitados: permite experimentar con arquitecturas MoE podadas (REAP) en una workstation sin necesidad de cluster.
- Despliegue en edge o servidores modestos: las cuantizaciones Q2_K (8,5 GB) y Q3_K (9,8-11 GB) caben en GPUs de 12 GB o incluso en configuraciones con RAM unificada.
- Evaluacion comparativa de tecnicas de poda: util para investigadores que quieran medir el impacto de REAP sobre un modelo base frente a su version sin podar.
- Fine-tuning ligero o adaptacion de dominio: el formato GGUF no es ideal para entrenamiento, pero el modelo base en safetensors (Apache 2.0) permite ajuste fino y posterior cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~8,5 GB
  - Q3_K_S: ~9,8 GB
  - Q3_K_M: ~10,6 GB
  - Q3_K_L: ~11,0 GB
  - IQ4_XS: ~11,4 GB
  - Q4_K_S: ~12,4 GB
  - Q4_K_M: ~13,5 GB
  - Q5_K_S: ~14,4 GB
  - Q5_K_M: ~15,3 GB
  - Q6_K: ~18,1 GB
  - Q8_0: ~21,4 GB
  - Proyector multimodal: mmproj-Q8_0 (0,4 GB) o mmproj-f16 (0,7 GB)
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB (Q2_K a Q3_K_L), RTX 4070 Ti / 4080 16 GB (hasta Q5_K_M), RTX 4090 24 GB (Q8_0 con margen).
  - Profesional: A100 40/80 GB, H100 para despliegue concurrente con contexto largo y multiples peticiones.
- Cabe en GPU de consumo: si, desde 12 GB con cuantizaciones bajas; 16 GB permiten Q4_K_M y Q5_K_M con holgura; 24 GB permiten Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque la informacion no confirma compatibilidad explicita con estas herramientas para la variante MoE podada.
- Latencia y throughput estimados: no disponible. Al tratarse de un MoE con ~4,2B activos, el throughput deberia ser notablemente superior al de un modelo denso de 20B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A4.20B-Uncensored (este) | ~19,95B | ~4,20B | no disponible | Apache 2.0 | GGUF / safetensors |
| Modelo base sin podar (Nitral-AI) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables directos ni de datos de rendimiento que permitan una comparacion cuantitativa fiable. La unica referencia clara es el modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Informacion tecnica incompleta: no se publican datos sobre contexto, composicion del dataset, fases de alineamiento ni benchmarks, lo que dificulta una evaluacion rigurosa.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, especialmente sin datos de evaluacion publicados, puede producir contenido facticamente incorrecto con alta confianza.
- Variante uncensored: al haberse reducido los filtros de seguridad, puede generar contenido inapropiado, ofensivo o danino; requiere moderacion adicional en produccion.
- Sesgos: no se documentan los sesgos del modelo base ni del proceso de poda; es previsible que herede sesgos de los datos de entrenamiento originales.
- Poda de expertos (REAP): la eliminacion de expertos puede degradar capacidades especificas no documentadas; conviene validar en el dominio de uso concreto.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo derivado conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Formato GGUF: optimizado para inferencia, no para entrenamiento; para fine-tuning hay que recurrir al modelo base en safetensors.
- Fecha de publicacion: el repositorio figura creado en diciembre de 2026, lo que puede indicar poca madurez del ecosistema de herramientas en torno al modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
