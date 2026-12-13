# mradermacher/basal-cortex-1.0-expert-edge-GGUF

## Resumen

basal-cortex-1.0-expert-edge-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo basal-cortex-1.0-expert-edge, publicado originalmente por el usuario Remek en Hugging Face y convertido a GGUF por mradermacher. El repositorio no contiene un modelo entrenado desde cero por mradermacher, sino una distribucion de pesos cuantizados pensada para inferencia local con llama.cpp y herramientas compatibles, lo que explica que el autor lo etiquete como "static quants".

El modelo base cuenta con 25.233.142.046 parametros (aproximadamente 25,2 mil millones), un tamano que lo situa en la gama de modelos densos de gran formato, aunque la model card no especifica si emplea una arquitectura MoE con parametros activos reducidos. La informacion disponible no detalla la arquitectura interna, el contexto maximo, los idiomas soportados ni la licencia, por lo que muchos de los datos tecnicos deben tratarse como no disponibles.

La relevancia de esta ficha radica en que ofrece un punto de entrada para evaluar el modelo en entornos con recursos limitados: al estar cuantizado en multiples niveles (desde Q2_K hasta Q8_0 y F16), permite desplegarlo en GPUs de consumo y en CPU, aunque con las limitaciones propias de un modelo de 25B. La fecha de creacion (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de una publicacion muy reciente y practicamente sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 25.233.142.046 (aprox. 25,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El dato de 25.233.142.046 parametros totales proviene del recuento de safetensors del modelo original, pero no se especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Respecto al proceso de cuantizacion, la model card indica que se trata de "static quants" generados con quantize_version 2 y output_tensor_quantised 1, a partir del modelo Remek/basal-cortex-1.0-expert-edge. Se ofrecen doce variantes de cuantizacion que cubren desde la precision casi completa (F16) hasta la compresion agresiva (Q2_K), pasando por el formato IQ4_XS de llama.cpp. No se detalla la metodologia de calibracion ni el dataset de calibracion empleado para las cuantizaciones de tipo K.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" sugiere un modelo ajustado para dialogos multi-turno, aunque no se documentan capacidades especificas.
- Razonamiento y conocimiento general: no confirmado en la informacion disponible.
- Generacion de codigo: no confirmado en la informacion disponible.
- Matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU unica: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs con 16-24 GB de VRAM, lo que permite probar un modelo de 25B en hardware de consumo sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes, lo que facilita medir la degradacion de calidad entre Q2_K y Q8_0 sobre el mismo modelo base en tareas de generacion conversacional.
- Prototipado de asistentes conversacionales: el tag "conversational" y la compatibilidad con endpoints sugieren su uso en pruebas de chatbots y agentes de dialogo antes de pasar a produccion con el modelo en mayor precision.
- Inferencia en CPU con llama.cpp: las variantes Q3_K_S y Q2_K permiten ejecutar el modelo en servidores sin GPU, aunque con latencia elevada, para tareas de procesamiento por lotes no interactivas.
- Integracion en pipelines con Ollama o llama.cpp: al ser GGUF, el modelo puede cargarse directamente en herramientas de inferencia local ampliamente adoptadas, lo que simplifica su inclusion en flujos de experimentacion.
- Analisis de robustez frente a cuantizacion: investigadores pueden usar este repositorio para estudiar como afecta la cuantizacion estatica a un modelo de 25B en tareas de razonamiento y generacion abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el numero de parametros y la cuantizacion):
  - F16: aproximadamente 50 GB (no cabe en GPUs de consumo).
  - Q8_0: aproximadamente 27 GB.
  - Q6_K: aproximadamente 21 GB.
  - Q5_K_M: aproximadamente 18 GB.
  - Q4_K_M: aproximadamente 15 GB.
  - Q3_K_M: aproximadamente 12 GB.
  - Q2_K: aproximadamente 9 GB.
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q6_K y Q5_K_M; RTX 4080/4070 Ti (16 GB) para Q4_K_M; GPUs de 12 GB o menos para Q3_K_M y Q2_K.
- Cabe en GPU de consumo: si, en las cuantizaciones Q4_K_M y superiores con GPUs de 16-24 GB; las variantes Q2_K y Q3_K_M caben en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para el modelo en safetensors, vLLM o TGI si la arquitectura es compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia no esta especificada, lo que impide confirmar si se permite el uso comercial. Es imprescindible contactar con el autor del modelo base antes de usarlo en produccion.
- No se documentan los idiomas soportados; el rendimiento en castellano es desconocido y podria ser deficiente si el modelo base se entreno principalmente en ingles.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_S; no se recomienda su uso en tareas que requieran precision numerica o razonamiento complejo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni datos de evaluacion de seguridad.
- El repositorio no tiene descargas ni likes, y fue creado en diciembre de 2026; no existe validacion comunitaria de su calidad ni de la fidelidad de la cuantizacion.
- La ausencia de datos sobre la arquitectura y el entrenamiento impide anticipar comportamientos en contextos largos o en tareas de tool calling.
- El modelo base podria tener restricciones de uso no reflejadas en la model card del repositorio GGUF; verificar siempre la licencia del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/basal-cortex-1.0-expert-edge-GGUF
- Modelo base: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
