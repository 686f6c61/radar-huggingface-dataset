# mradermacher/roleplay-chat-GETWgHou-GGUF

## Resumen

El repositorio `mradermacher/roleplay-chat-GETWgHou-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `burmoo/roleplay-chat-GETWgHou`, un modelo de lenguaje de aproximadamente 32.700 millones de parametros orientado a conversacion y roleplay en ingles. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, mientras que el modelo original procede del usuario burmoo. La relevancia de esta ficha radica en que permite desplegar un modelo de ~32B en hardware de consumo mediante cuantizaciones que van desde los 12,4 GB (Q2_K) hasta los 34,9 GB (Q8_0).

El modelo base no dispone de una model card publica detallada en la informacion proporcionada: no se especifican arquitectura concreta, longitud de contexto, composicion del dataset de entrenamiento ni proceso de alineacion. Lo que si se conoce es el recuento real de parametros a partir de los pesos en safetensors (32.763.876.352) y que el idioma declarado es unicamente el ingles. La licencia no aparece indicada en los metadatos del repositorio.

Esta ficha describe, por tanto, el artefacto cuantizado y sus opciones de despliegue, y senala explicitamente los vacios de informacion del modelo original. Es importante remarcar que las cuantizaciones son de tipo estatico: el autor indica que no ha generado versiones con imatrix ni ponderadas, por lo que la calidad relativa de cada cuantizacion sigue el comportamiento estandar de las tablas de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base sin model card detallada) |
| Parametros totales | 32.763.876.352 (~32,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye presumiblemente en safetensors |
| Tamano del repositorio | 224,0 GB |
| Modelo base | burmoo/roleplay-chat-GETWgHou |
| Cuantizador | mradermacher |
| Fecha de creacion | 2025-04-04 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `burmoo/roleplay-chat-GETWgHou`: la model card del repositorio cuantizado no incluye detalles sobre si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni sobre el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado.

Lo unico verificable es el recuento de parametros a partir de los tensores en safetensors (~32,7B) y la orientacion declarada a conversacion y roleplay en ingles. El nombre del repositorio sugiere un ajuste fino especifico para dialogos de rol, pero no hay evidencia publica en la informacion disponible sobre la metodologia empleada. El trabajo de mradermacher consiste exclusivamente en la conversion a GGUF con cuantizacion estatica (sin imatrix), por lo que no anade informacion sobre el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en roleplay y dialogo multi-turno.
- Presumiblemente mantiene las capacidades generales de generacion del modelo base, aunque no estan documentadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Despliegue local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta etiquetado como conversacional y su nombre indica especializacion en roleplay; con cuantizaciones Q4_K_M (~20 GB) puede ejecutarse en una GPU de 24 GB y sostener sesiones de ficcion interactiva multi-turno.
- Prototipado de chatbots de personaje: util para experimentar con personalidades y guiones sin depender de APIs externas, usando Q5_K_M o Q6_K si se dispone de 24-32 GB de VRAM.
- Investigacion sobre cuantizacion: el repositorio ofrece 11 variantes de cuantizacion del mismo modelo, lo que permite medir el impacto de Q2_K frente a Q8_0 en perplejidad y coherencia conversacional.
- Despliegue en estaciones de trabajo con GPU consumer: la variante IQ4_XS (18 GB) o Q4_K_S (18,9 GB) cabe en una RTX 4090 de 24 GB, permitiendo inferencia local con latencia aceptable.
- Generacion de dialogos para videojuegos o mods: al ser un modelo de ~32B especializado en conversacion, puede alimentar NPCs con respuestas contextuales en ingles dentro de un motor de juego que invoque llama.cpp.
- Evaluacion comparativa de modelos de rol: sirve como referencia para comparar calidad de dialogo frente a otros modelos ajustados para roleplay, siempre que se respete la licencia (no disponible, verificar antes de uso comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos + overhead de contexto):
  - Q2_K (12,4 GB): ~14 GB en adelante.
  - Q3_K_M (16,0 GB): ~18 GB.
  - IQ4_XS (18,0 GB) y Q4_K_S (18,9 GB): ~20-21 GB.
  - Q4_K_M (20,0 GB): ~22 GB.
  - Q5_K_M (23,4 GB): ~25-26 GB.
  - Q6_K (27,0 GB): ~29 GB.
  - Q8_0 (34,9 GB): ~37 GB.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_XS, Q4_K_S y Q4_K_M; A100 40 GB o H100 para Q6_K y Q8_0; configuraciones multi-GPU para las variantes grandes.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones de 4 bits; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para vLLM o TGI seria necesario convertir o usar el modelo base en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria (modelos de ~32B orientados a roleplay o conversacion). Se recomienda consultar la model card del modelo base `burmoo/roleplay-chat-GETWgHou` para obtener contexto adicional antes de comparar.

## Limitaciones y advertencias

- Ausencia de model card detallada del modelo base: no se conocen arquitectura, datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar sesgos y fiabilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; verificar en el repositorio del modelo base antes de cualquier despliegue en produccion.
- Idioma limitado al ingles: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Cuantizaciones estaticas sin imatrix: las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia en dialogos largos.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones de muchos turnos.
- Modelo especializado en roleplay: su uso para tareas tecnicas (codigo, matematicas, razonamiento formal) no esta documentado y probablemente sea limitado.
- Repositorio con muy poca traccion (22 descargas, 0 likes): senal de escasa validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/roleplay-chat-GETWgHou-GGUF
- Modelo base: https://huggingface.co/burmoo/roleplay-chat-GETWgHou
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#roleplay-chat-GETWgHou-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
