# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B es un modelo de lenguaje desarrollado por NVIDIA, distribuido originalmente en precision BF16 y cuantizado a formato GGUF por el usuario mradermacher. El identificador "E2B" sugiere una variante de la familia Nemotron orientada a eficiencia, con aproximadamente 4.650 millones de parametros totales segun los pesos en safetensors del modelo base. El modelo esta disenado para conversacion multi-turno y cubre 33 idiomas, incluido el castellano.

Esta ficha documenta la version GGUF, que incluye cuantizaciones estaticas desde Q2_K hasta Q8_0 y F16, ademas de ficheros mmproj (multi-modal supplement) que apuntan a capacidades de vision. La licencia es OpenMDW 1.1, una licencia abierta especifica para modelos de IA. El modelo se publico en diciembre de 2026 y esta pensado para despliegue local en entornos con recursos limitados gracias a su tamano contenido.

La relevancia de esta version radica en que permite ejecutar un modelo de la familia Nemotron en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF, manteniendo el soporte multilingue amplio y las capacidades conversacionales del modelo original. Al tratarse de una cuantizacion de un modelo de NVIDIA, conviene verificar la model card del modelo base para detalles completos de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle especifico no disponible en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (~4,65 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | 33 idiomas: en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | openmdw-1.1 (OpenMDW 1.1) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se distribuye mediante la libreria transformers y que la familia se denomina Nemotron-3.5. Los parametros totales ascienden a 4.647.450.147 segun los pesos en safetensors del modelo base. No se especifica si emplea atencion lineal, mezcla de expertos (MoE) u otras innovaciones, ni el numero de tokens de entrenamiento.

Los datasets referenciados en las etiquetas son nvidia/nemotron-post-training-datasets y nvidia/nemotron-pre-training-datasets, lo que indica que el modelo paso por fases de preentrenamiento y postentrenamiento (probablemente con RLHF o DPO, aunque el detalle no se confirma). La presencia de ficheros mmproj en la cuantizacion sugiere que el modelo base incorpora un componente multimodal (vision). No se dispone de informacion sobre la composicion exacta del dataset ni sobre tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline etiquetado como conversational).
- Soporte multilingue en 33 idiomas, incluidos castellano, aleman, frances, portugues, chino, japones, arabe y hindi, entre otros.
- Capacidades multimodales: la presencia de ficheros mmproj (multi-modal supplement) indica soporte de vision en el modelo base, aunque el detalle de las tareas visuales no esta disponible.
- Integracion con transformers y con el ecosistema GGUF (llama.cpp y derivados).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en castellano y otros 32 idiomas, desplegado en estaciones de trabajo con GPU de consumo mediante las cuantizaciones Q4_K_M o Q5_K_M, que reducen el uso de memoria manteniendo calidad aceptable.
- Traduccion y atencion al cliente multilingue: con soporte para 33 idiomas, es adecuado para sistemas de soporte que atiendan usuarios en varias lenguas desde un unico modelo desplegado en local, evitando dependencias de API externas.
- Procesamiento de documentos con imagenes: los ficheros mmproj permiten combinar el modelo con un proyector multimodal para tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados, aunque conviene validar la calidad real del componente visual.
- Prototipado e investigacion: al ser un modelo de ~4,65 B parametros con cuantizaciones desde Q2_K, permite experimentar en portatiles y equipos sin GPU dedicada, facilitando pruebas de prompts y evaluaciones rapidas.
- Generacion de texto en entornos con restricciones de privacidad: el despliegue local con llama.cpp u Ollama mantiene los datos dentro de la infraestructura del usuario, adecuado para sectores con requisitos de confidencialidad.
- Educacion y tutoria automatizada: el modelo puede mantener conversaciones explicativas en varios idiomas con un coste de inferencia bajo, apropiado para plataformas educativas que necesiten desplegar muchos nodos de inferencia.
- Generacion de codigo y tareas tecnicas: aunque no se confirma un entrenamiento especifico en codigo, un modelo de este tamano puede asistir en tareas basicas de programacion; conviene validar su rendimiento antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, para ~4,65 B parametros): Q4_K_M ~3 GB, Q5_K_M ~3,5 GB, Q6_K ~4 GB, Q8_0 ~5 GB, F16 ~9,3 GB. Los ficheros mmproj anaden entre 0,7 GB (Q8_0) y 1,1 GB (f16) si se usa el componente multimodal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4-Q5; RTX 3060, RTX 4060, RTX 4070 y superiores son suficientes. Para F16 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas usando cuantizaciones Q4_K_M o Q5_K_M. Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y otros motores compatibles con GGUF. Para el modelo base en BF16, vLLM o TGI con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B (esta ficha) | ~4,65 B | no disponible | openmdw-1.1 | GGUF / BF16 | 33 idiomas, multimodal (mmproj) |
| Qwen2.5-3B | ~3,1 B | 32k (tipico) | Apache 2.0 | safetensors / GGUF | Referencia de tamano similar; datos de contexto segun model card publica |
| Llama-3.2-3B | ~3,2 B | 128k | Llama 3.2 Community | safetensors / GGUF | Multilingue limitado oficialmente |
| Phi-3.5-mini | ~3,8 B | 128k | MIT | safetensors / GGUF | Enfocado en razonamiento y codigo |

Nota: los datos de los modelos comparables provienen de conocimiento general y deben verificarse en sus model cards oficiales; no se dispone de benchmarks del modelo Nemotron para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No se han publicado benchmarks en la informacion disponible; el rendimiento real en tareas concretas debe evaluarse empiricamente antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; conviene aplicar verificacion y filtros en aplicaciones criticas.
- La licencia OpenMDW 1.1 debe revisarse con detalle antes de uso comercial; no es una licencia permisiva estandar como Apache 2.0 o MIT y puede incluir condiciones especificas.
- Esta ficha documenta una cuantizacion de terceros (mradermacher); la calidad puede diferir del modelo base BF16. Para maxima fidelidad, usar el modelo original de NVIDIA.
- El soporte multimodal depende de los ficheros mmproj y de que el motor de inferencia los soporte correctamente; no se detalla la calidad del componente visual.
- No se confirma soporte de tool calling ni de razonamiento multi-paso; verificar en la model card del modelo base.
- La longitud de contexto no esta disponible; asumir un contexto limitado hasta confirmarlo.
- El modelo se publico en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Los sesgos conocidos no estan documentados en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
