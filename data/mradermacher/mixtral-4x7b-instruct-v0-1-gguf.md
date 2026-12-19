# mradermacher/Mixtral-4x7B-Instruct-v0.1-GGUF

## Resumen

Mixtral-4x7B-Instruct-v0.1-GGUF es la version cuantizada en formato GGUF del modelo fxmeng/Mixtral-4x7B-Instruct-v0.1, una adaptacion de tipo mezcla de expertos (MoE) con 24.153.690.112 parametros totales orientada a instrucciones y conversacion en ingles. El trabajo de cuantizacion lo firma mradermacher, que publica un conjunto de cuantizaciones estaticas K-quant e IQ-quant para ejecucion local con llama.cpp y derivados.

El modelo resulta relevante porque permite desplegar una arquitectura MoE de aproximadamente 24.000 millones de parametros totales en hardware de consumo, gracias a las cuantizaciones desde Q2_K (8,9 GB) hasta Q8_0 (25,8 GB). La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines propios.

No se dispone de informacion detallada sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada; los apartados correspondientes lo indican de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura Mixtral-4x7B; detalles internos no disponibles |
| Parametros totales | 24.153.690.112 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (cuantizaciones estaticas; existen variantes imatrix en el repo i1-GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base usa transformers |

## Arquitectura y entrenamiento

La informacion proporcionada identifica el modelo como Mixtral-4x7B-Instruct-v0.1, lo que sugiere una arquitectura de mezcla de expertos con cuatro bloques de aproximadamente 7.000 millones de parametros cada uno, coherente con el total de 24.153.690.112 parametros registrado en los metadatos del Hub. No se dispone de datos sobre el numero de expertos activos por token, la dimension de las capas, el mecanismo de atencion ni la ventana de contexto efectiva.

Tampoco se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La variante -Instruct indica que el modelo base fue ajustado para seguir instrucciones y mantener conversaciones, pero no se especifica el metodo de ajuste. El repositorio de mradermacher solo documenta el proceso de cuantizacion estatica a GGUF, no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, segun la etiqueta conversational del repositorio.
- Seguimiento de instrucciones, por su condicion de variante Instruct.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que permite servir el modelo mediante APIs compatibles con OpenAI.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision, audio ni capacidades matematicas o de codigo especificas.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en una estacion de trabajo con GPU de consumo usando la cuantizacion Q4_K_M (14,7 GB), que mradermacher marca como rapida y recomendada.
- Prototipado de aplicaciones de IA sin coste de API: al publicarse bajo Apache 2.0 y en GGUF, puede integrarse en entornos de desarrollo con llama.cpp u Ollama para validar flujos de generacion de texto antes de pasar a modelos mayores.
- Despliegue en servidores con VRAM limitada: la cuantizacion Q2_K (8,9 GB) permite ejecutar el modelo en GPUs de 12 GB o incluso en CPU con memoria RAM suficiente, a costa de menor calidad.
- Generacion de texto por lotes en pipelines internos: la etiqueta endpoints_compatible facilita exponer el modelo como servicio compatible con OpenAI para tareas de redaccion o resumen en ingles.
- Investigacion sobre cuantizacion: el repositorio incluye once variantes de cuantizacion estatica y enlaza a un repo i1-GGUF con variantes imatrix, lo que lo convierte en un banco de pruebas para comparar calidad y tamano entre Q2_K y Q8_0.
- Evaluacion de arquitecturas MoE en local: con 24.153.690.112 parametros totales y cuantizaciones desde 8,9 GB, permite estudiar el comportamiento de un modelo MoE en hardware modesto sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion elegida: Q2_K 8,9 GB; Q3_K_S 10,5 GB; Q3_K_M 11,7 GB; Q3_K_L 12,6 GB; IQ4_XS 13,1 GB; Q4_K_S 13,8 GB; Q4_K_M 14,7 GB; Q5_K_S 16,7 GB; Q5_K_M 17,2 GB; Q6_K 19,9 GB; Q8_0 25,8 GB. A estas cifras hay que sumar la memoria para el contexto KV.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de las cuantizaciones, Q4_K_M (14,7 GB) encaja en GPUs de 16 GB o superiores, y Q8_0 (25,8 GB) requiere GPUs de 24 GB o mas.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion. Q2_K y Q3_K_S caben en GPUs de 12 GB; Q4_K_M en GPUs de 16 GB; Q5_K_M y Q6_K en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, entre otros). La model card no menciona vLLM ni TGI para este repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, parametros activos) que permitan una comparativa rigurosa con alternativas. La informacion proporcionada solo permite comparar el propio modelo consigo mismo en distintas cuantizaciones:

| Variante | Tipo | Tamano (GB) | Notas de la model card |
|---|---|---|---|
| Mixtral-4x7B-Instruct-v0.1 | Q2_K | 8,9 | - |
| Mixtral-4x7B-Instruct-v0.1 | Q4_K_M | 14,7 | rapida, recomendada |
| Mixtral-4x7B-Instruct-v0.1 | Q8_0 | 25,8 | rapida, mejor calidad |

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma del repositorio; no hay evidencia de capacidades multilingues.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo.
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que impide garantizar conversaciones o documentos largos.
- Las cuantizaciones de menor tamano (Q2_K, Q3_K_M) pueden degradar la calidad; la propia model card marca Q3_K_M como "lower quality".
- El repositorio tiene un uso muy bajo (120 descargas, 0 likes) y no cuenta con validacion de la comunidad, por lo que conviene evaluar el modelo antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, el modelo base fxmeng/Mixtral-4x7B-Instruct-v0.1 deberia revisarse por si impone condiciones adicionales; no se dispone de esa informacion.
- El tamano del repo (164,0 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mixtral-4x7B-Instruct-v0.1-GGUF
- Modelo base: https://huggingface.co/fxmeng/Mixtral-4x7B-Instruct-v0.1
- Variantes imatrix: https://huggingface.co/mradermacher/Mixtral-4x7B-Instruct-v0.1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mixtral-4x7B-Instruct-v0.1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
