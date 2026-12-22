# mradermacher/wag-2b-i1-GGUF

## Resumen

`mradermacher/wag-2b-i1-GGUF` es la version cuantizada en formato GGUF del modelo `skyuu72/wag-2b`, un modelo de lenguaje conversacional de aproximadamente 1.881 millones de parametros (1,88 B) orientado a roleplay y personajes, con etiquetas que lo vinculan a la familia Qwen 3.5. La ficha corresponde al repositorio de cuantizaciones creado por mradermacher, que no desarrolla el modelo original sino que genera versiones comprimidas con tecnicas de cuantizacion con imatrix para facilitar su ejecucion en hardware de consumo.

El modelo esta disenado para conversacion con personalidad (tags como puppygirl, femboy, transfem, uwu, sillytavern) y emplea formato de chat ChatML. Su relevancia radica en que ofrece una alternativa ligera y ejecutable localmente para aplicaciones de roleplay y personajes conversacionales, con un rango amplio de cuantizaciones que van desde 0,9 GB (IQ1_S) hasta 1,7 GB (Q6_K), lo que permite desplegarlo en GPUs de gama media o incluso en CPU.

La licencia es `wtfpup-1.0`, una licencia personalizada publicada en el repositorio GitHub del autor original, por lo que su uso comercial requiere revision directa de los terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | Ingles (en) |
| Licencia | wtfpup-1.0 (other) |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base `skyuu72/wag-2b` es un transformer de aproximadamente 1,88 B de parametros, etiquetado como perteneciente a la familia Qwen 3.5, lo que sugiere una arquitectura derivada de Qwen. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal) ni sobre innovaciones tecnicas especificas del modelo original en la informacion proporcionada.

En cuanto a los datos de entrenamiento, la model card indica el uso de los datasets `OpenAssistant/oasst1` y `yahma/alpaca-cleaned`, ambos en ingles. No se especifica el numero total de tokens, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. La cuantizacion i1 (imatrix) realizada por mradermacher emplea ficheros imatrix para mejorar la calidad de las cuantizaciones de baja precision, una tecnica estandar del ecosistema llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de personaje.
- Roleplay y simulacion de personajes (puppygirl, femboy, transfem, uwu), segun los tags del modelo.
- Formato de chat ChatML, compatible con interfaces como SillyTavern.
- Conversacion multi-turno.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico `mradermacher/wag-2b-GGUF`. No obstante, no se detallan las capacidades visuales concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Roleplay conversacional local en SillyTavern: el modelo esta etiquetado especificamente para este caso, con formato ChatML y personalidad de personaje (puppygirl, uwu), ejecutable en GPU de consumo gracias a sus cuantizaciones de 1,3-1,5 GB.
- Chatbots de personaje para comunidades y demos: al ser un modelo de 1,88 B con cuantizaciones pequenas, permite desplegar multiples instancias en un solo servidor o incluso en portatiles para demos interactivas de personajes.
- Prototipado rapido de asistentes conversacionales en ingles: util para validar prompts de sistema y flujos de ChatML antes de migrar a modelos mayores, con coste de inferencia minimo.
- Experimentacion academica con cuantizacion imatrix: el repositorio incluye ficheros imatrix y multiples niveles de cuantizacion, lo que lo convierte en un caso practico para estudiar el impacto de la cuantizacion en calidad (perplejidad) en modelos pequenos.
- Inferencia en CPU y dispositivos de bajos recursos: las variantes IQ1_S e IQ2 (0,9-1,0 GB) permiten ejecucion en CPU o en GPUs integradas, adecuadas para entornos sin acelerador dedicado.
- Integracion en pipelines de generacion creativa: generacion de dialogos y narrativa interactiva en ingles para juegos o ficcion, donde el modelo actua como motor de respuestas de personaje.
- Evaluacion de modelos pequenos de la familia Qwen 3.5: permite comparar el comportamiento de un fine-tune de 1,88 B frente al modelo base en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 0,9 GB con IQ1_S/IQ2, 1,3-1,4 GB con Q4_K_S/Q4_K_M, y 1,7 GB con Q6_K. A esto hay que sumar el contexto KV cache, no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) puede ejecutar las cuantizaciones Q4/Q5 con contexto moderado. GPUs de datacenter (A100, H100) no son necesarias y resultarian sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; las variantes IQ1/IQ2 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/wag-2b-i1-GGUF | 1,88 B | no disponible | wtfpup-1.0 | GGUF | Fine-tune conversacional/roleplay en ingles |
| skyuu72/wag-2b (base) | 1,88 B | no disponible | wtfpup-1.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/wag-2b-GGUF | 1,88 B | no disponible | wtfpup-1.0 | GGUF | Cuantizaciones estaticas (sin imatrix) |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a otras alternativas de la misma categoria (modelos conversacionales de ~2 B como Qwen2.5-1.5B o Gemma-2-2B), por lo que la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Es un fine-tune orientado a roleplay con contenido de personaje (puppygirl, femboy, uwu); puede producir respuestas con sesgos de estilo o contenido no apto para entornos profesionales.
- Riesgo de alucinacion propio de un modelo de 1,88 B: la capacidad de razonamiento y factualidad es limitada en comparacion con modelos de mayor tamano.
- La licencia `wtfpup-1.0` es personalizada y no estandar; es imprescindible revisar el texto en el repositorio GitHub antes de cualquier uso comercial.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con conversaciones largas.
- El modelo es de vision segun la model card, pero los ficheros mmproj no estan en este repositorio; habria que descargarlos del repositorio estatico.
- El repositorio ocupa 26,1 GB en total debido a la gran cantidad de variantes de cuantizacion; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/wag-2b-i1-GGUF
- Modelo base: https://huggingface.co/skyuu72/wag-2b
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/wag-2b-GGUF
- Pagina de descargas del modelo: https://hf.tst.eu/model#wag-2b-i1-GGUF
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
