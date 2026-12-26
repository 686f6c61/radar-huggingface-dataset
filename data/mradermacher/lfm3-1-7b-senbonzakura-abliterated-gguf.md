# mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

LFM3-1.7B-Senbonzakura-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated, un modelo de lenguaje de 1.728.801.600 parametros (~1,7B) derivado de la familia Liquid Foundation Models (LFM3) de Liquid AI. El modelo original ha sido sometido a un proceso de "abliteration", es decir, la eliminacion selectiva de las direcciones de activacion asociadas a los mecanismos de rechazo (refusal) entrenados mediante alineamiento, lo que produce un modelo sin censura (uncensored) orientado a generacion de texto conversacional y razonamiento.

Las cuantizaciones han sido generadas por mradermacher, autor especializado en la distribucion de pesos GGUF para llama.cpp y Ollama, e incluye doce variantes que abarcan desde Q2_K (0,9 GB) hasta f16 (3,6 GB), lo que permite ejecutar el modelo en hardware de consumo modesto. El modelo soporta 16 idiomas (incluido el castellano), presenta una arquitectura de tipo "liquid" con atencion lineal (linear attention) segun los tags de la model card, y se distribuye bajo la licencia lfm1.0 del modelo base.

Su relevancia actual reside en la combinacion de tres factores: un tamano muy reducido (1,7B) que lo hace desplegable en una GPU consumer o incluso en CPU, una ventana de contexto amplia propia de la familia LFM3, y la ausencia de capas de rechazo que permite utilizarlo en aplicaciones creativas, de roleplay o de investigacion sin los filtros habituales de los modelos alineados comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3), atencion lineal / tipo hybrid, codigo personalizado (custom_code) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16) |
| Licencia | lfm1.0 (modelo base); licencia "other" con enlace a LICENSE |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo deriva de la arquitectura LFM3 (Liquid Foundation Model) de Liquid AI, caracterizada por un diseno de atencion lineal y capas hibridas que reducen la complejidad computacional frente a la atencion cuadratica estandar de los transformers clasicos. La model card etiqueta el modelo con `custom_code` y `liquid`, lo que indica que la implementacion requiere codigo personalizado (los modelos LFM de Liquid AI no funcionan con el stack estandar de `transformers` sin soporte especifico). El modelo base original pesa 1.728.801.600 parametros en bf16.

El proceso de abliteration aplicado por senbonzakura-ai consiste en la identificacion de la diferencia de medias de activaciones entre prompts maliciosos y benignos, y la eliminacion (ablacion) de esa direccion en los tensores de proyeccion del modelo. Este procedimiento no requiere reentrenamiento completo, sino que modifica quirurgicamente los pesos de atencion y de las capas MLP responsables de la negativa. Como resultado, el modelo produce respuestas sin los rechazos aprendidos mediante alineamiento, manteniendo el resto de capacidades de generacion, razonamiento y conversacion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas, incluido el castellano.
- Razonamiento y capacidades de "thinking" segun los tags del autor (reasoning, aunque sin detalles tecnicos del modo de pensamiento en la informacion disponible).
- Generacion de codigo y matematicas derivada de las capacidades generales de la familia LFM3.
- Respuestas sin censura (uncensored/decensored) gracias al proceso de abliteration, util para investigacion y experimentacion creativa.
- Soporte de conversation templates y chat (pipeline text-generation, tag conversational).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Multiidioma amplio: 16 idiomas que cubren las principales familias linguisticas, incluido el arabe, chino, japones, coreano, hindi y castellano.

No se dispone de informacion especifica sobre tool calling, function calling, capacidades de agente, vision o audio en la model card proporcionada.

## Casos de uso

- Inferencia local en portatil o mini-PC: con la cuantizacion Q4_K_M (1,2 GB), el modelo cabe en cualquier GPU consumer con 4 GB de VRAM o incluso se ejecuta en CPU mediante llama.cpp u Ollama, lo que permite un chatbot privado sin datos saliendo del dispositivo.
- Investigacion en alineacion y seguridad: investigadores que estudian los mecanismos de rechazo pueden comparar sistematicamente las respuestas del modelo abliterado con las del modelo alineado original para evaluar el impacto de la ablacion sobre la utilidad y el sesgo.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o roleplay donde los filtros comerciales resultan demasiado restrictivos, aprovechando la ausencia de mecanismos de rechazo.
- Chatbot multilingue ligero: gracias a su cobertura de 16 idiomas, puede servir como asistente de atencion al cliente en pequenas empresas para consultas en castellano, ingles, frances, aleman o arabe, con un despliegue de bajo coste en CPU/GPU.
- Prototipado rapido de pipelines de generacion: por su reducido tamano y formato GGUF, es adecuado para experimentar con tecnicas de prompting, decodificacion especulativa o cuantizacion antes de escalar a modelos mayores.
- Educacion y laboratorios de universidad: estudiantes que necesitan ejecutar un LLM completo en una maquina sin GPU dedicada pueden usar las cuantizaciones Q2_K o Q3_K_S (0,9-1,0 GB) para practicar inferencia, fine-tuning ligero o analisis de pesos.
- Aplicaciones de bajo consumo energetico: escenarios embebidos o de borde (edge) donde el presupuesto de memoria y energia es limitado y se requiere generacion de texto sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en Q2_K hasta 3,6 GB en f16 (mas ~0,5-1 GB de overhead para contexto y runtime de llama.cpp).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 6GB, RTX 4060 8GB, RTX 4090, Apple M1/M2/M3 con Metal). En GPU de datacenter (A100, H100) funcionaria con holgura pero es sobredimensionada para un modelo de 1,7B.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con 4 GB o mas de VRAM; tambien en Raspberry Pi 5 y dispositivos ARM modestos con cuantizaciones Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base original (safetensors) puede servirse con vLLM si se dispone del soporte custom_code para LFM3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por bracket de tamano se esperan velocidades de decenas a cientos de tokens por segundo en GPU consumer, pero son estimaciones no confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Senbonzakura-Abliterated-GGUF | 1,7B | No disponible | lfm1.0 | Version sin censura, 12 cuantizaciones GGUF |
| senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated | 1,7B | No disponible | lfm1.0 | Modelo base original en safetensors |
| Modelos LFM3 de Liquid AI (familia base) | 1,7B aprox. | No disponible | lfm1.0 | Version alineada con filtros de rechazo |
| Otros modelos 1-2B abliterados (p. ej. Qwen2.5-1.5B-Instruct abliterado) | 1,5B | 32K aprox. | Apache 2.0 / Qwen | Alternativa sin restricciones, contexto mayor conocido |

No se dispone de datos comparativos de benchmarks en la informacion proporcionada. La comparativa con la familia Qwen se ofrece como referencia de categoria, pero los datos de contexto y rendimiento de ese modelo no se han aportado en el material fuente y deben verificarse antes de usarse.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar ligeramente la calidad de las respuestas, la coherencia y la utilidad en tareas de razonamiento; no se han publicado evaluaciones cuantitativas del impacto.
- Al ser un modelo uncensored, puede generar contenido sensible, ofensivo, ilegal o danino; el operador asume la responsabilidad legal y etica de su uso en produccion.
- Riesgo de alucinacion alto por el tamano reducido (1,7B) y por la modificacion de pesos; no es adecuado para tareas que requieran precision factual sin verificacion humana.
- La licencia lfm1.0 del modelo base puede imponer restricciones al uso comercial o al reentrenamiento; es necesario revisar el texto completo de la licencia antes de desplegarlo en produccion.
- El modelo requiere `custom_code` para ejecutarse en transformers; las versiones GGUF pueden presentar incompatibilidades con runtimes que no soporten la arquitectura LFM3.
- La longitud de contexto no esta documentada en la informacion proporcionada; no se debe asumir que soporta ventanas largas sin verificarlo en el modelo base.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha; no existe evidencia de comunidad que valide su calidad.
- El creador de las cuantizaciones (mradermacher) no ha generado cuantizaciones imatrix/weighted en el momento de la publicacion, por lo que la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) puede ser inferior a la de alternativas con imatrix.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/LFM3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo base original: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Pagina de resumen y descargas: https://hf.tst.eu/model#LFM3-1.7B-Senbonzakura-Abliterated-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa responsable del hosting (nethype GmbH): https://www.nethype.de/
