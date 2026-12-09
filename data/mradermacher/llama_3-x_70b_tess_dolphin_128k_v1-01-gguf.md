# mradermacher/Llama_3.x_70b_Tess_Dolphin_128K_v1.01-GGUF

## Resumen
Llama_3.x_70b_Tess_Dolphin_128K_v1.01-GGUF es la version cuantizada en formato GGUF del modelo NexesMess/Llama_3.x_70b_Tess_Dolphin_128K_v1.01, un merge de modelos de la familia Llama 3.x de 70.000 millones de parametros. Lo publica mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local, y esta pensado para ejecutar el modelo en hardware de consumo o servidores sin GPU de gama alta mediante llama.cpp, Ollama u otros motores compatibles con GGUF.

El modelo base es un merge generado con mergekit, lo que significa que combina pesos de varios modelos derivados de Llama 3.x para intentar aunar capacidades conversacionales y de razonamiento. El nombre sugiere una ventana de contexto extendida a 128K tokens, aunque esta caracteristica procede del modelo base y no esta verificada de forma independiente en la informacion disponible. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, con tamanos que van de 26,5 GB a 75,1 GB.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 70B en entornos con recursos limitados, a costa de cierta perdida de calidad en las cuantizaciones mas agresivas. La licencia no esta declarada en la informacion disponible, lo que supone un caveat importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.x), modelo fusionado con mergekit |
| Parametros totales | 70.553.788.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens segun el nombre del modelo; no verificado de forma independiente |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base es un merge creado con mergekit a partir de modelos derivados de Llama 3.x de 70B. No se dispone de informacion detallada sobre la receta de fusion (que modelos concretos se combinaron, con que pesos o metodo de merge), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Al tratarse de un merge, no hay un entrenamiento adicional propio: los pesos resultan de la combinacion de los modelos de origen.

La arquitectura subyacente es la de Llama 3.x, un transformer decoder-only con atencion por cabezas agrupadas (GQA) y tokenizador BPE. El sufijo 128K del nombre indica una extension de contexto respecto a la ventana original de Llama 3, presumiblemente mediante tecnicas de escalado de posiciones, aunque no se documenta el metodo. La cuantizacion la realiza mradermacher con las herramientas estandar de llama.cpp, generando variantes K-quant e IQ-quant; existe ademas una version con cuantizacion ponderada/imatrix en un repositorio separado.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones, heredado de los modelos de origen del merge.
- Generacion de codigo y matematicas basicas, sin datos de benchmarks que lo confirmen.
- Ventana de contexto potencialmente amplia (128K tokens segun el nombre), sujeta a verificacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en una maquina con suficiente VRAM o RAM, gracias a las cuantizaciones Q4_K_M (42,6 GB) que reducen los requisitos frente a los pesos completos en fp16.
- Procesamiento de documentos largos: si se confirma la ventana de 128K tokens, seria adecuado para resumir o analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo en entornos sin conectividad: desplegado con llama.cpp u Ollama en estaciones de trabajo con GPU de 48 GB o configuraciones multi-GPU, permite autocompletar y explicar codigo sin enviar datos a la nube.
- Prototipado de agentes conversacionales: util para experimentar con pipelines de razonamiento multi-paso en ingles antes de pasar a modelos con soporte documentado de tool calling.
- Investigacion sobre fusion de modelos: sirve como caso de estudio para evaluar como se comportan los merges de Llama 3.x 70B tras cuantizacion, comparando variantes Q4, Q5 y Q6.
- Fine-tuning ligero sobre cuantizaciones: aunque el GGUF no es el formato ideal para entrenar, la existencia del modelo base en safetensors permite adaptarlo con LoRA y luego cuantizar de nuevo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada segun cuantizacion: Q2_K 26,5 GB; Q3_K_M 34,4 GB; IQ4_XS 38,4 GB; Q4_K_M 42,6 GB; Q5_K_M 50,0 GB; Q6_K 58,0 GB; Q8_0 75,1 GB.
- GPU recomendadas: A100 80 GB para Q6_K y Q8_0; A100 40 GB o dos RTX 4090 para Q4_K_M y Q5_K_M; H100 80 GB para maxima calidad y contexto largo.
- GPU de consumo: una RTX 4090 (24 GB) no basta para ninguna cuantizacion completa; es necesario repartir capas entre GPU y RAM del sistema (offloading) o usar varias GPU. Con 64 GB de RAM y una GPU de 24 GB se puede ejecutar Q4_K_M con rendimiento moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y del grado de offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama_3.x_70b_Tess_Dolphin_128K_v1.01-GGUF | 70,5B | 128K (segun nombre) | no disponible | GGUF | Merge cuantizado, solo ingles |
| Llama 3.3 70B Instruct | 70,6B | 128K | Llama 3.3 Community License | safetensors, GGUF | Modelo oficial de Meta, multilingue, benchmarks publicados |
| Qwen2.5 72B Instruct | 72,7B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa abierta con licencia permisiva y buen rendimiento en codigo |
| Mistral Large 2 | 123B | 128K | Mistral Research License | safetensors | Mayor tamano y contexto, licencia restrictiva para uso comercial |

## Limitaciones y advertencias
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; hay que remitirse al modelo base y a la licencia de Llama 3.x de Meta.
- Al ser un merge sin benchmarks publicados, el rendimiento real es incierto y puede degradarse respecto a los modelos de origen.
- Las cuantizaciones Q2_K y Q3_K_S pierden calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de 70B sin datos de evaluacion especificos.
- La ventana de 128K no esta verificada de forma independiente y puede requerir configuracion adicional en llama.cpp.
- El repositorio ocupa 481,3 GB y algunos ficheros estan partidos en dos partes (Q6_K y Q8_0), lo que complica la descarga y el despliegue.
- No hay evidencia de soporte de tool calling ni de modo de razonamiento explicito.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_Tess_Dolphin_128K_v1.01-GGUF
- Modelo base: https://huggingface.co/NexesMess/Llama_3.x_70b_Tess_Dolphin_128K_v1.01
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_Tess_Dolphin_128K_v1.01-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_Tess_Dolphin_128K_v1.01-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
