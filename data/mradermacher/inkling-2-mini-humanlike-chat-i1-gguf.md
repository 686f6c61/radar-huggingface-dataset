# mradermacher/Inkling-2-Mini-Humanlike-Chat-i1-GGUF

## Resumen

Inkling-2-Mini-Humanlike-Chat-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher, del modelo base LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat. Se trata de un modelo conversacional de tipo MoE (mixture of experts) afinado con LoRA/PEFT para ofrecer respuestas con estilo humano, orientado a rol, personajes y llamadas a herramientas. El repositorio incluye cuantizaciones con importancia (imatrix) en casi todos los niveles, desde IQ1_S hasta Q6_K.

El modelo esta etiquetado para ingles y ruso, con licencia Apache 2.0 y soporte para transformers y vLLM. Su relevancia practica reside en que permite ejecutar el modelo base en hardware de consumo mediante cuantizaciones GGUF de bajo bit, manteniendo capacidades conversacionales, de tool calling y de roleplay.

El repositorio ocupa 311,6 GB debido al gran numero de variantes GGUF; no es un modelo de ese tamano real. No se dispone de informacion sobre parametros, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), con adaptadores LoRA/PEFT sobre modelo base Inkling-2-Mini-Humanlike-Chat |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; tambien imatrix file |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors (vllm, nvfp4, mxfp8 segun tags) |

## Arquitectura y entrenamiento

Segun las etiquetas del repositorio, el modelo base emplea una arquitectura MoE y ha sido afinado mediante LoRA/PEFT. Las etiquetas incluyen "inkling2" e "inkling2-loop", lo que sugiere variantes o mecanismos de bucle en la arquitectura, aunque no se detalla su funcionamiento. Se menciona tambien que el modelo es de vision, con ficheros mmproj disponibles en el repositorio de cuantizaciones estaticas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones i1 han sido generadas a partir de un fichero imatrix para mejorar la calidad en niveles bajos de bit.

## Capacidades

- Generacion de texto conversacional con estilo humano ("humanlike").
- Roleplay y simulacion de personajes ("roleplay", "character").
- Tool calling y function calling.
- Razonamiento multi-step y comportamiento de agente (segun etiquetas de la model card del base).
- Capacidad de vision (el repositorio indica que es un modelo de vision; los mmproj estan en el repo estatico).
- Idiomas: ingles y ruso.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener dialogos multi-turno con un estilo natural y usar function calling para consultar APIs o sistemas internos; su caracter humanlike reduce la rigidez de las respuestas.
- Personajes conversacionales y asistentes de rol: el etiquetado roleplay/character permite desplegar bots de personajes con personalidad consistente mediante prompting sistematico.
- Despliegue local en hardware de consumo: las cuantizaciones de 10-18 GB (IQ2 a Q4_K_M) permiten ejecutar el modelo en GPUs con 12-24 GB de VRAM usando llama.cpp u Ollama.
- Prototipado rapido de agentes con herramientas: la combinacion de tool calling y formato GGUF facilita integrar el modelo en entornos de desarrollo sin necesidad de infraestructura de servidor de alta gama.
- Bots bilingues ingles/ruso: adecuado para aplicaciones de chat que atiendan usuarios en ambos idiomas.
- Analisis de imagenes conversacional: con los ficheros mmproj del repositorio estatico, puede combinarse en flujos de vision-lenguaje para descripcion de imagenes o moderacion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun el tamano de los ficheros GGUF:
  - IQ1_S / IQ1_M: aproximadamente 8,7-9,1 GB.
  - IQ2 / Q2: aproximadamente 9,7-11,2 GB.
  - IQ3 / Q3: aproximadamente 11,8-14,3 GB.
  - IQ4_XS / Q4: aproximadamente 14,5-17,6 GB.
  - Q5: aproximadamente 18,7-20,0 GB.
  - Q6_K: aproximadamente 23,6 GB.
- GPU recomendadas: las cuantizaciones Q4_K_M (17,6 GB) caben en una RTX 4090 (24 GB) o en una RTX 3090 (24 GB); las cuantizaciones IQ2/IQ3 pueden caber en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Modelos de centro de datos: A100, H100 o L40S para cuantizaciones Q5/Q6 o para el modelo base sin cuantizar.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM (el modelo base tiene soporte por tags). Los ficheros GGUF son compatibles con endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria y no se dispone de datos de rendimiento para establecer una comparativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente a los modelos generativos; las cuantizaciones de muy bajo bit (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad, como advierte el propio autor ("for the desperate", "very low quality").
- Idiomas: solo ingles y ruso; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los adaptadores.
- El modelo es de vision, pero los ficheros mmproj no estan en este repositorio, sino en el repositorio de cuantizaciones estaticas.
- No se dispone de informacion sobre la longitud de contexto; planificar en consecuencia para conversaciones largas.
- Conviene validar el comportamiento en produccion, ya que no hay benchmarks publicados.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Inkling-2-Mini-Humanlike-Chat-i1-GGUF
- Modelo base: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-Humanlike-Chat-GGUF
- Pagina de vision general del modelo: https://hf.tst.eu/model#Inkling-2-Mini-Humanlike-Chat-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
