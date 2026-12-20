# Kingpin139/expressive-routing-theory

## Resumen

Expressive Routing Theory es una propuesta de investigacion, en fase de pre-prototipo, publicada por Tanvir Mahtab (usuario Kingpin139 en Hugging Face) bajo el identificador `Kingpin139/expressive-routing-theory`. No se trata de un modelo entrenado ni de un conjunto de pesos descargables: la propia model card indica explicitamente que no existen pesos, tokenizer ni resultados de evaluacion, y que todas las metricas son marcadores de posicion pendientes. El repositorio funciona como documento de hipotesis y plan de trabajo, no como artefacto utilizable en produccion.

La hipotesis central plantea que, en lugar de forzar toda la entrada a traves de un unico tokenizer centrado en ingles, un modelo puede enrutar cada concepto semantico hacia el sistema de escritura que lo exprese con mayor densidad: caracteres Han para densidad semantica, glifos conjunct de bangla para apilamiento morfologico e ingles para abstraccion. El enrutamiento se realizaria por concepto y no por documento, con una capa de segmentacion conceptual, tokenizers expertos por escritura y un backbone de mezcla de expertos (MoE) que procesa la secuencia mixta resultante y reconstruye la salida en el idioma destino.

Su relevancia actual es exclusivamente investigadora: propone un marco para medir eficiencia de tokenizacion multilingue, paridad entre escrituras y consumo energetico de inferencia, con un pipeline de construccion orquestado por agentes de IA. Cualquier cifra de arquitectura, parametros o contexto esta sin definir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificada: capa de enrutamiento por concepto + tokenizers expertos por escritura (Han, bengali, latin) + backbone MoE; no implementada |
| Parametros totales | no disponible (marcado como TBD en la model card) |
| Parametros activos | no disponible (MoE planificado, sin cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Planificados: bangla (bn), chino (zh), ingles (en); multilingue extensible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no existen pesos publicados) |

## Arquitectura y entrenamiento

La arquitectura propuesta consta de tres capas modulares. La primera es una capa de enrutamiento que segmenta la entrada en conceptos y elige, para cada uno, la escritura que minimiza el coste efectivo en tokens o energia sujeto a un umbral de fidelidad semantica, formalizado como una minimizacion de coste con restriccion de fidelidad. La segunda son tokenizers expertos por escritura: un experto chino con segmentacion consciente de caracteres Han, un experto bangla con tokenizacion consciente de morfologia y conjuncts, y un experto ingles/latin basado en BPE estandar o con paridad. La tercera es un backbone MoE de pesos abiertos, adaptado en lugar de preentrenado desde cero para el primer prototipo, que procesa la secuencia mixta y cuya salida se reconstruye en el idioma destino del usuario.

No hay datos de entrenamiento: no se especifica numero de tokens, composicion del dataset, ni si habra RLHF o DPO. El plan de construccion se describe como un pipeline orquestado por agentes de IA en cuatro pasos con criterios go/no-go: un harness de benchmark de tokenizers, un perfilador automatico de fertilidad por concepto y escritura, un router ligero entrenado para predecir las elecciones del oraculo, y la integracion de adaptadores sobre un MoE abierto con evaluacion de precision y energia. Ninguno de estos pasos tiene resultados publicados.

## Capacidades

- Generacion de texto: planificada como tarea principal (`pipeline_tag: text-generation`), sin implementacion.
- Enrutamiento por concepto entre escrituras: capacidad central de la hipotesis, no verificada.
- Tokenizacion multilingue con expertos por escritura: diseno planificado para bangla, chino e ingles.
- Evaluacion de fertilidad de tokenizacion (tokens por palabra, tokens por concepto, ratio de paridad entre escrituras, tasa de fragmentacion): metricas planificadas, sin valores.
- Telemetria de energia en inferencia: objetivo declarado del pipeline de evaluacion.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible; no se mencionan en la informacion proporcionada.
- Capacidades multilingues reales: no disponibles; solo se listan idiomas planificados.

## Casos de uso

- Investigacion sobre eficiencia de tokenizacion multilingue: el marco permite comparar, mediante el harness planificado, la fertilidad de tokenizers existentes sobre corpus paralelos en bangla, chino e ingles, y medir si el enrutamiento por concepto reduce el numero de tokens frente a una linea base de una sola escritura.
- Estudio de paridad entre escrituras: el perfilador de fertilidad por concepto permitiria construir una matriz de coste concepto-escritura y calcular el limite superior que ofrece el enrutamiento oraculo, util para analizar sesgos de tokenizacion contra idiomas no latinos.
- Analisis de consumo energetico en inferencia: el pipeline de evaluacion contempla medir energia por peticion y comparar el coste neto del enrutamiento frente a baselines monoescriptura, un caso de uso relevante para equipos que optimizan coste de despliegue.
- Formulacion de hipotesis para modelos MoE multilingues: los criterios go/no-go del plan sirven como plantilla metodologica para otros grupos que quieran validar routers ligeros sobre backbones MoE abiertos.
- Diseno de routers de bajo coste: el paso 3 del pipeline plantea entrenar un router pequeno que prediga las elecciones del oraculo con baja latencia, aplicable como componente de preprocesado en sistemas de traduccion o generacion multilingue.
- Referencia metodologica para revision por pares: la model card explicita que no debe citarse como evidencia de rendimiento, por lo que su uso realista es como documento de planificacion y discusion en foros de investigacion, no como componente desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara que todas las metricas (fertilidad por palabra en bn/zh/en, tokens por concepto, ratio de paridad entre escrituras, tasa de fragmentacion, ganancia del enrutamiento oraculo) estan marcadas como pendientes de prototipo y que no existe evaluacion alguna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos ni tamano de modelo definido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no existe artefacto desplegable.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Al tratarse de una propuesta en fase de hipotesis sin pesos, parametros ni evaluaciones, no existe una comparativa tecnica significativa con modelos MoE o tokenizers multilingues existentes. La propia model card prohibe explicitamente afirmar superioridad sobre tokenizers o modelos actuales hasta que haya evaluacion publicada.

## Limitaciones y advertencias

- No existen pesos, tokenizer ni resultados: el repositorio es un documento de planificacion, no un modelo utilizable.
- Todas las metricas son marcadores de posicion; no deben citarse como evidencia de rendimiento.
- La licencia no esta definida, por lo que no hay permisos claros para uso comercial ni redistribucion.
- El backbone MoE, el numero de parametros y la longitud de contexto estan sin especificar.
- Los idiomas listados (bn, zh, en) son planificados, no capacidades verificadas.
- La hipotesis de enrutamiento por concepto no ha sido validada empiricamente; el propio plan incluye criterios go/no-go que podrian no superarse.
- Riesgo de sesgo y alucinacion: no evaluable al no existir modelo entrenado.
- Uso en produccion o en sistemas criticos: explicitamente fuera de alcance segun la model card.
- El identificador del repositorio (`expressive-routing-theory`) difiere del nombre planificado en la model card (`expressive-routing-prototype`), lo que anade ambiguedad sobre el artefacto previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kingpin139/expressive-routing-theory
- Perfil del autor: https://huggingface.co/Kingpin139
- Referencias arXiv citadas en los tags (sin titulo ni contenido proporcionado): arxiv:2305.15425, arxiv:2612.18774, arxiv:2612.28351, arxiv:2612.21574, arxiv:2508.04796
