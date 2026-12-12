# mradermacher/ProtScribe-SoT-RL-i1-GGUF

## Resumen

ProtScribe-SoT-RL-i1-GGUF es una cuantizacion en formato GGUF del modelo ProtScribe-SoT-RL, publicado por el usuario mradermacher. El modelo base fue desarrollado por Hanlard y, por el nombre y el contexto de publicacion, esta orientado a tareas de anotacion y descripcion de proteinas (Protein Scribe con esquema de razonamiento "SoT" y ajuste por refuerzo "RL"). El repositorio contiene unicamente los pesos cuantizados, no el modelo original ni su model card completa.

El modelo cuenta con aproximadamente 9.019 millones de parametros (9,02 B) segun los datos de safetensors del autor, lo que lo situa en la categoria de modelos de tamano medio-grande. El repositorio pesa 4,0 GB, coherente con las cuantizaciones de baja y media precision incluidas. La fecha de creacion indicada (2026-12-11) es la del propio repositorio de cuantizacion.

La relevancia de esta ficha es doble: por un lado, documenta una familia de cuantizaciones GGUF (generadas con imatrix) que permiten ejecutar un modelo de ~9 B en hardware de consumo; por otro, advierte de que la informacion disponible sobre el modelo base es muy limitada, por lo que muchos parametros tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado) |
| Parametros totales | 9.019.339.264 (~9,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |
| Metodo de cuantizacion | quants con imatrix / weighted |
| Tamano del repositorio | 4,0 GB |
| Etiquetas | gguf, endpoints_compatible, imatrix, conversational |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ProtScribe-SoT-RL. Por la nomenclatura ("SoT", "RL") y el dominio de aplicacion (proteinas), se puede inferir que el modelo base ha sido sometido a un ajuste por refuerzo (RL) sobre una tarea de razonamiento estructurado, probablemente con esquema de "sketch of thought" o similar, pero esta interpretacion no esta confirmada en la informacion proporcionada.

Respecto a los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), no hay informacion disponible. El unico dato tecnico cierto es el proceso de cuantizacion: mradermacher ha generado las cuantizaciones GGUF a partir de los pesos en safetensors del modelo original de Hanlard, utilizando cuantizacion con imatrix (matriz de importancia) y pesos ponderados, lo que suele mejorar la calidad de las cuantizaciones de baja precision respecto a la cuantizacion estandar.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" sugiere soporte de dialogos multi-turno, aunque no se detalla el formato de prompt.
- Razonamiento estructurado: el sufijo "SoT" y "RL" apunta a un modelo entrenado para producir cadenas de razonamiento, pero no se especifica el formato exacto.
- Dominio de proteinas: por el nombre "ProtScribe", se espera capacidad para describir o anotar secuencias de proteinas, si bien no hay documentacion que lo confirme.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Anotacion y descripcion de proteinas en pipelines bioinformaticos: si el modelo cumple su proposito nominal, podria generar descripciones funcionales de secuencias proteicas, integrandose en flujos de anotacion automatizada. La cuantizacion GGUF permite desplegarlo en servidores modestos.
- Prototipado local de modelos de ~9 B: gracias a las cuantizaciones Q4_K_M e IQ4_XS, el modelo puede ejecutarse en una GPU de consumo para experimentar con el modelo base antes de invertir en infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye una bateria amplia de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite estudiar la degradacion de calidad segun la precision en tareas de dominio cientifico.
- Generacion de texto asistida en investigacion: para redactar borradores de descripciones tecnicas o resumenes de resultados, siempre con supervision humana dado el riesgo de alucinacion.
- Despliegue en entornos con recursos limitados: las variantes Q2_K y Q3_K permiten ejecutar el modelo en CPU o GPUs con poca VRAM, util para demos o pruebas de concepto.
- Base para fine-tuning o destilacion: al ser un modelo de ~9 B, puede servir como punto de partida para ajustes especificos en dominios cientificos, aunque la licencia no confirmada es un riesgo a evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,02 B de parametros):
  - Cuantizacion Q2_K / IQ2: aproximadamente 3-4 GB.
  - Cuantizacion Q3_K / IQ3: aproximadamente 4-5 GB.
  - Cuantizacion Q4_K_M / IQ4_XS: aproximadamente 5-6 GB.
  - Cuantizacion Q5_K_M: aproximadamente 6-7 GB.
  - Cuantizacion Q6_K: aproximadamente 7-8 GB.
  - FP16 (modelo base): aproximadamente 18 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB para cuantizaciones medias y altas; A100 o H100 para FP16 o despliegues con mucho paralelismo.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 y Q5 con GPUs de 8-12 GB; las variantes Q2 y Q3 caben incluso en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ProtScribe-SoT-RL (este) | ~9,02 B | no disponible | no disponible | GGUF / safetensors | Orientado a proteinas y razonamiento, informacion escasa |
| Modelos generalistas de ~7-9 B (p. ej. familias tipo Llama, Mistral o Qwen) | 7-9 B | 8k-128k segun variante | generalmente permisiva o con restricciones | safetensors, GGUF | Alternativas conocidas y documentadas, pero sin especializacion en proteinas |
| Modelos cientificos especializados (p. ej. ESM-2, ProtGPT2) | variable (hasta cientos de M) | variable | variable | safetensors | Especificos de proteinas, pero no conversacionales ni con razonamiento general |

La comparacion directa con alternativas es dificil porque no se dispone de datos de rendimiento del modelo base. Los modelos generalistas de ~7-9 B ofrecen documentacion y comunidad mucho mayores; los modelos cientificos especializados suelen ser mas pequenos y no estan pensados para conversacion.

## Limitaciones y advertencias

- Informacion del modelo base muy limitada: no se dispone de model card completa, licencia ni idiomas, lo que impide garantizar su uso comercial.
- Riesgo de alucinacion: en tareas cientificas (descripcion de proteinas) cualquier salida debe validarse con fuentes experimentales; no hay evidencia de que el modelo este calibrado.
- Cuantizaciones agresivas: las variantes IQ1_S, IQ2_XXS y Q2_K pueden degradar notablemente la calidad en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Sin datos de benchmarks: no es posible comparar su rendimiento con alternativas de forma objetiva.
- Fecha de creacion futura en los metadatos: el repositorio indica 2026-12-11, lo que sugiere un posible error de metadatos o una fecha de publicacion planificada; conviene verificar la procedencia.
- Licencia no disponible: no se puede asumir uso comercial libre; hay que contactar con el autor original (Hanlard) antes de desplegar en produccion.
- Dependencia del repositorio de cuantizacion: si el autor elimina el repositorio base, estas cuantizaciones quedan huerfanas de documentacion.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/ProtScribe-SoT-RL-i1-GGUF
- Modelo base: https://huggingface.co/Hanlard/ProtScribe-SoT-RL
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
