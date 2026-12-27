# mradermacher/Qwen3.5-4B-HomeVoice-v1-i1-GGUF

## Resumen

Qwen3.5-4B-HomeVoice-v1-i1-GGUF es una recopilacion de cuantizaciones GGUF generadas por mradermacher a partir del modelo ajustado dinadur/Qwen3.5-4B-HomeVoice-v1, un fine-tuning con LoRA orientado a asistentes de voz para el hogar. El modelo base es Qwen3.5 en su variante de 4B de parametros, adaptado especificamente para function calling y tool calling en el contexto de Home Assistant y con soporte para sintesis de voz Kokoro TTS.

El interes de esta publicacion es practico: ofrece una bateria de cuantizaciones con imatrix (desde IQ1_S de 1,6 GB hasta Q6_K de 3,7 GB) que permiten ejecutar un asistente de voz con capacidad de invocar herramientas en hardware modesto, incluidos portatiles y mini-PC, manteniendo los pesos en formato GGUF compatible con llama.cpp, Ollama y LM Studio. El repositorio se publico el 24 de diciembre de 2026 y acumula 1695 descargas.

La relevancia inmediata radica en que el modelo esta etiquetado como vision model (existen archivos mmproj en el repositorio estatico hermano), aunque las capacidades multimodales dependen de dichos archivos auxiliares y no de los GGUF de texto aqui listados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con adaptador LoRA sobre el modelo base |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1) en rangos IQ1_S, IQ1_M, IQ2_XXS/XS/S/M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio hermano |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix), con archivo .imatrix.gguf para crear cuantizaciones propias |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B de la familia Qwen, sobre el que se aplico un ajuste fino mediante LoRA (etiqueta lora y fine-tuned en el repositorio original dinadur/Qwen3.5-4B-HomeVoice-v1). La especializacion se orienta a asistentes de voz domesticos: la model card etiqueta el modelo con voice-assistant, home-assistant, function-calling, tool-calling y kokoro-tts, lo que sugiere un entrenamiento sobre conversaciones multiturno con llamadas a funciones y salidas compatibles con el motor de sintesis Kokoro TTS.

Las cuantizaciones aqui publicadas se generaron con la metodologia imatrix de mradermacher, que emplea una matriz de importancia (archivo imatrix.gguf de 0,1 GB) para ponderar los tensores durante la cuantizacion. Esto permite obtener cuantizaciones de baja precision (IQ1/IQ2/IQ3) con menor degradacion de perplejidad que las cuantizaciones estaticas equivalentes. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el fine-tuning.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de asistente de voz.
- Soporte de function calling y tool calling, lo que permite invocar herramientas externas desde el modelo.
- Integracion esperada con Home Assistant y motores de sintesis Kokoro TTS (segun etiquetas de la model card).
- Compatibilidad con inferencia local en formato GGUF via llama.cpp, Ollama y ecosistemas similares.
- Se anuncia como vision model: el repositorio estatico hermano contiene archivos mmproj para modalidad visual.
- Capacidades de modelo multimodal y de agente multiturno (etiquetas conversational y home-assistant), aunque sin detalles tecnicos en la informacion disponible.

## Casos de uso

- Asistente de voz para el hogar con Home Assistant: el modelo recibe transcripciones de voz, decide llama a herramientas (encender luces, ajustar termostatos, consultar estados) mediante tool calling y devuelve texto que se sintetiza con Kokoro TTS. Encaja por su entrenamiento especifico en home-assistant y voice-assistant.
- Control domotico por voz en mini-PC o Raspberry Pi con aceleracion escasa: las cuantizaciones IQ3_S (2,3 GB) o Q4_K_S (2,7 GB) permiten mantener carpeta de modelos pequena y latencia baja en CPU con llama.cpp.
- Automatizacion de rutinas del hogar con agentes: el modelo puede encadenar varias llamadas a funciones en una sola conversacion (encender luz, ajustar persiana, programar riego) gracias al soporte de multi-step tool calling.
- Prototipado de interfaces conversacionales: investigadores y desarrolladores pueden probar rapidamente la variante GGUF con Ollama o LM Studio antes de pasar a una cuantizacion de mayor calidad en produccion.
- Integracion en pipelines de voz a texto a accion: recepcion de audio transcrito por un ASR, inferencia sobre el modelo GGUF y envio de la accion por MQTT o REST a Home Assistant, con la cuantizacion Q5_K_M (3,3 GB) como compromiso de calidad.
- Aplicaciones de accesibilidad: control por voz de dispositivos en entornos donde no se puede usar teclado, con el modelo ejecutandose en local y sin depender de servicios en la nube, siempre que la licencia Apache 2.0 sea compatible con el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,6 GB (IQ1_S) y 3,7 GB (Q6_K) solo por pesos; sumar overhead de contexto KV y buffers (del orden de 0,5-1,5 GB segun longitud de contexto y backend).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090 y A100/H100 como opciones sobradas; tambien funciona en CPU con llama.cpp para cuantizaciones IQ2/IQ3.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M (2,9 GB) y menores cabe incluso en GPUs de 6-8 GB (GTX 1660, RTX 3060 mobile); las cuantizaciones IQ2 permiten ejecucion en GPUs integradas o Apple Silicon con plenty de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui); el repo original dinadur admite transformers con la variante no cuantizada.
- Latencia y throughput estimados: no disponibles en la informacion facilitada; dependen fuertemente de la cuantizacion y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-HomeVoice-v1-i1-GGUF | 4B (no verificado) | no disponible | Apache 2.0 | Hugging Face (mradermacher) | Especializado en voice assistant / Home Assistant, cuantizaciones imatrix abundantes |
| Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | Hugging Face | Modelo generalista sin fine-tuning de voz/domotica |
| Qwen2.5-3B-Instruct GGUF | 3B | 32k (segun documentacion de Qwen2.5) | Apache 2.0 | Hugging Face | Alternativa generalista en espanol/ingles con tool calling, sin especializacion en domotica |
| Llama-3.2-3B-Instruct GGUF | 3B | 128k (segun model card) | Llama 3.2 Community License | Hugging Face | Buen tool calling, licencia mas restrictiva que Apache 2.0 |

La comparativa con Qwen3.5-4B y otros modelos de 3-4B es orientativa: no hay benchmarks publicados para el modelo HomeVoice que permitan afirmar ventaja cuantitativa sobre las alternativas.

## Limitaciones y advertencias

- Solo soporta ingles en las etiquetas del repositorio: no esta validado para espanol ni otros idiomas.
- Riesgo de alucinacion en la generacion de llamadas a funciones: el modelo puede proponer herramientas inexistentes o parametros fuera de rango, especialmente en cuantizaciones IQ1/IQ2.
- Las cuantizaciones IQ1_S (1,6 GB), IQ1_M (1,6 GB) e IQ2_XXS/XS/S (1,8-1,9 GB) tienen nota explicita de baja calidad ("for the desperate", "mostly desperate", "very low quality") en la model card; no son aptas para produccion.
- El recuento de parametros (4B) proviene del nombre del modelo y no esta verificado oficialmente; no se deben inferir tamanos de pesos ni VRAM desde el nombre sin precaucion.
- La naturaleza multimodal (vision) depende de archivos mmproj ubicados en el repositorio estatico hermano; las cuantizaciones listadas aqui corresponden al componente de texto.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin restricciones copyleft, pero conviene revisar la licencia del modelo base Qwen3.5 por si aplica alguna clausula adicional.
- El modelo fue publicado hace pocos dias (24 de diciembre de 2026) y no cuenta con evaluacion comunitaria ni likes; conviene validar en el caso de uso concreto antes de adoptarlo.
- No hay informacion sobre longitud de contexto, dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-i1-GGUF
- Modelo base: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-4B-HomeVoice-v1-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442
