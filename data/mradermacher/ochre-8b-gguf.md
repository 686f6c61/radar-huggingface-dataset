# mradermacher/OCHRE-8B-GGUF

## Resumen

OCHRE-8B-GGUF es la version cuantizada en formato GGUF de OCHRE-8B, un modelo de lenguaje de 8.190.735.360 parametros orientado a radiologia y generacion de informes radiologicos, desarrollado por lbuess. Las cuantizaciones han sido producidas por mradermacher (nethype GmbH) a partir del modelo base original en Hugging Face, y se distribuyen bajo licencia Apache 2.0.

El modelo esta etiquetado para tareas de evaluacion medica, radiologia y generacion de informes radiologicos, y figura como modelo conversacional compatible con endpoints de inferencia. Su relevancia practica radica en que ofrece una version ejecutable localmente mediante GGUF, lo que permite desplegar un modelo de ambito clinico en hardware de consumo sin depender de servicios en la nube, algo especialmente sensible en entornos sanitarios por los requisitos de privacidad de datos de pacientes.

El repositorio ocupa 73,4 GB e incluye doce variantes de cuantizacion que van desde 3,4 GB (Q2_K) hasta 16,5 GB (f16), lo que cubre desde equipos con poca VRAM hasta servidores con GPU dedicada. Toda la informacion sobre arquitectura interna, ventana de contexto o datos de entrenamiento no esta disponible en la ficha del repositorio cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en formato compatible con transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada: la ficha de mradermacher solo indica que se trata de cuantizaciones estaticas de lbuess/OCHRE-8B, generadas con quantize_version 2 y convert_type hf, con output_tensor_quantised activado. El recuento de parametros (8.190.735.360) es consistente con un transformer denso de la familia de 8.000 millones de parametros, pero no se confirma el tipo exacto de arquitectura, el numero de capas, la dimension oculta ni si emplea atencion lineal u otras variantes.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, presencia de datos radiologicos anotados), ni sobre tecnicas de alineacion como RLHF o DPO. El modelo base es de lbuess, y su model card original no esta incluida en la informacion disponible. Las cuantizaciones de mradermacher no son ponderadas por imatrix: el autor indica que este tipo de cuantizaciones no estaban disponibles en el momento de publicar las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte para el formato de chat del modelo base (tag conversational en el Hub).
- Generacion de informes radiologicos y tareas de evaluacion radiologica, segun las etiquetas del repositorio (radiology, radiology-report-generation, evaluation, medical).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible), lo que permite servir el modelo a traves de APIs compatibles con transformers.
- Capacidad multilingue: limitada al ingles (language: en).
- Tool calling o function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking, vision, audio u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Borrador de informes radiologicos en entornos con requisitos de privacidad: el modelo puede desplegarse localmente en formato GGUF dentro de la red del hospital, de modo que las imagenes y los datos del paciente no salgan a servicios externos. Se usaria como generador de borradores de texto a partir de hallazgos estructurados o transcripciones, con revision obligatoria del radiologo.
- Asistente de dictado y estructuraccion para radiologos: integrado en una aplicacion clinica mediante llama.cpp o un servidor local, convertiria notas libres o hallazgos desordenados en el formato estandar de un informe, aprovechando las etiquetas de generacion de informes del modelo.
- Ejecucion en hardware de consumo para prototipado e investigacion: las variantes Q4_K_S (4,9 GB) y Q4_K_M (5,1 GB) caben en GPUs consumer de 8 GB o en un Apple Silicon con 16 GB, lo que permite a grupos de investigacion validar tareas radiologicas sin infraestructura de datacenter.
- Evaluacion y comparacion de pipelines de reporting: el modelo esta etiquetado para evaluation, por lo que puede usarse como linea base generando informes de referencia sobre un conjunto de casos anotados y midiendo su calidad frente a otros modelos.
- Despliegue en README o en servidores sin GPU: las variantes Q2_K (3,4 GB) y Q3_K_S (3,9 GB) permiten inferencia en CPU con llama.cpp u Ollama, util para entornos de desarrollo, pruebas de integracion o armarios tecnicos sin acelerador.
- Fine-tuning y adaptacion con LoRA sobre el modelo base: aunque el repositorio contiene las cuantizaciones, el modelo base lbuess/OCHRE-8B permite ajuste adicional con transformers y PEFT; las cuantizaciones sirven despues para desplegar la version ajustada en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de pesos en memoria, sin contar el KV cache):
  - Q2_K: ~3,4 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~3,9-4,5 GB.
  - IQ4_XS: ~4,7 GB.
  - Q4_K_S / Q4_K_M: ~4,9-5,1 GB (recomendadas por el autor como rapidas).
  - Q5_K_S / Q5_K_M: ~5,8-6,0 GB.
  - Q6_K: ~6,8 GB (calidad muy buena, segun el autor).
  - Q8_0: ~8,8 GB (calidad maxima y rapida).
  - f16: ~16,5 GB (el autor lo califica de excesivo para uso practico).
  - Hay que sumar aparte el KV cache, que depende de la longitud de contexto; como la longitud de contexto no esta disponible, no se puede calcular exactamente.
- GPUs recomendadas: las cuantizaciones Q4 y Q5 caben con holgura en RTX 4060 Ti 16 GB, RTX 4070 Ti y superiores; Q8_0 y f16 requieren GPUs de 12-24 GB (RTX 3090, RTX 4090, A5000). Para servidor, el modelo completo en f16 encaja en A100 40 GB o H100.
- Cabe en GPU consumer: si, en las cuantizaciones Q2 a Q6 en tarjetas de 8 GB, y hasta Q8_0 en tarjetas de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es posible servir el modelo base con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Se puede senalar, a grandes rasgos, que existen otros modelos 8B en GGUF (por ejemplo en la familia Llama 3 8B o Mistral 7B) con cuantizaciones similares, pero no hay datos verificados en esta ficha para establecer una comparativa de calidad, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| OCHRE-8B (base) | 8,19 B | no disponible | Apache 2.0 | si (este repo) |
| Llama 3 8B | 8 B | no disponible en esta ficha | licencia Llama | si |
| Mistral 7B | 7,2 B | no disponible en esta ficha | Apache 2.0 | si |
| Qwen2 7B | 7 B | no disponible en esta ficha | Apache 2.0 | si |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada en esta ficha y se incluyen solo como referencia de categoria; no hay numeros de benchmarks que permitan comparar el rendimiento relativo de OCHRE-8B.

## Limitaciones y advertencias

- Ambito idiomatico: el modelo solo declara ingles; su uso en castellano u otros idiomas no esta soportado oficialmente y la calidad no esta garantizada.
- No es un dispositivo medico: el modelo esta etiquetado como herramienta de investigacion y evaluacion en radiologia, no como producto sanitario regulado. No debe usarse en diagnostico o decisiones clinicas sin supervision de personal facultativo y validacion regulatoria.
- Riesgo de alucinacion: como modelo generativo de 8B sin informacion publicada sobre evaluacion clinica, puede inventar hallazgos, medidas o terminologia radiologica. Cualquier texto generado requiere revision profesional.
- Sesgos y datos de entrenamiento desconocidos: no se ha publicado la composicion del corpus, por lo que se desconocen sesgos demograficos o de poblacion que podrian afectar a la interpretacion de estudios de grupos concretos.
- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni de evaluaciones clinicas, lo que impide estimar su calidad objetiva frente a alternativas.
- Contexto y arquitectura no documentados: la longitud de contexto es desconocida, lo que limita el diseno de aplicaciones con historiales largos o informes extensos.
- Cuantizaciones de baja calidad: las variantes Q2_K, Q3_K_S y especialmente Q3_K_M (el propio autor la marca como lower quality) pueden degradar significativamente la coherencia y la fidelidad terminologica, algo critico en texto medico.
- Licencia Apache 2.0: permisiva y apta para uso comercial, pero la responsabilidad legal y regulatoria sobre el uso clinico recae integramente en el usuario del modelo.
- Cuantizaciones no ponderadas: el autor indica que no estan disponibles cuantizaciones con imatrix/weighted, por lo que las estaticas son la unica opcion publicada en este repositorio.
- Repositorio con cero descargas en el momento de la consulta: no hay datos de uso en produccion que permitan validar su comportamiento en escenarios reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OCHRE-8B-GGUF
- Modelo base: https://huggingface.co/lbuess/OCHRE-8B
- Pagina de descargas y vision general de cuantizaciones: https://hf.tst.eu/model#OCHRE-8B-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa propietaria de la infraestructura de cuantizacion: https://www.nethype.de/
