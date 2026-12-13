# mradermacher/Kosei-4-4B-GGUF

## Resumen

Kosei-4-4B-GGUF es la distribucion en formato GGUF del modelo Kosei-4-4B, desarrollado originalmente por K-Ai-Official y cuantizado por mradermacher. Se trata de un modelo de lenguaje multilingue afinado mediante QLoRA sobre una base de la familia Gemma 4, orientado a tareas de conversacion, uso de herramientas (tool-use) y razonamiento en indonesio, ingles y japones. La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo declara 7.518.069.290 parametros totales segun los pesos en safetensors del modelo base, aunque su nombre comercial lo etiqueta como "4B". Esta discrepancia es relevante a la hora de planificar recursos. El repositorio GGUF ocupa 76,7 GB e incluye un conjunto amplio de cuantizaciones estaticas, desde Q2_K hasta f16, ademas de ficheros mmproj que sugieren soporte multimodal en el modelo base.

La relevancia actual del modelo radica en su combinacion de licencia Apache 2.0, soporte declarado de tool-use y cobertura de tres idiomas (incluido el japones, menos frecuente en modelos abiertos de este tamano). No obstante, la informacion publica disponible es escasa: no se detallan longitudes de contexto, composicion exacta del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Gemma 4, segun tags del autor); detalles no disponibles |
| Parametros totales | 7.518.069.290 (pesos en safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Kosei-4-4B se presenta como un transformer de la familia Gemma 4, afinado mediante QLoRA. Los tags del autor incluyen "gemma4", "qlora", "multilingual" y "tool-use", lo que indica un ajuste supervisado orientado a conversacion y uso de herramientas sobre una base preentrenada de Google. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo se listan los datasets utilizados.

Los datasets declarados cubren varias capacidades: CohereLabs/aya_dataset y google-research-datasets/tydiqa para multilingue y comprension lectora; openai/gsm8k y EleutherAI/hendrycks_math para matematicas; google-research-datasets/mbpp y nvidia/OpenCodeInstruct para codigo; y Keanualfahd/Kai-JP-V1 para japones. La presencia de ficheros mmproj en el repositorio GGUF sugiere que el modelo base podria tener capacidad multimodal (vision), aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en indonesio, ingles y japones.
- Razonamiento matematico, respaldado por el uso de GSM8K y Hendrycks MATH en el ajuste.
- Generacion y comprension de codigo, con MBPP y OpenCodeInstruct como datasets de entrenamiento.
- Uso de herramientas (tool-use / function calling), segun los tags del autor.
- Comprension lectora y respuesta a preguntas, apoyada en TydiQA.
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj, no confirmado en la documentacion.
- Capacidad multilingue limitada a los tres idiomas declarados; no se garantiza cobertura de otros idiomas.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Atencion al cliente en indonesio y japones: el modelo puede gestionar conversaciones multi-turno en estos idiomas, un nicho poco cubierto por modelos abiertos de tamano similar. La ventana de contexto no esta documentada, por lo que conviene validar la longitud efectiva antes de desplegarlo.
- Asistentes de codigo para equipos en el sudeste asiatico: al haber sido ajustado con MBPP y OpenCodeInstruct, puede emplearse para autocompletado y explicacion de codigo en entornos de desarrollo locales, ejecutandose con llama.cpp en estaciones de trabajo sin GPU dedicada de gama alta.
- Traduccion y localizacion entre ingles, indonesio y japones: el ajuste con aya_dataset y TydiQA lo hace util para tareas de traduccion asistida y respuesta a preguntas sobre documentacion en estos idiomas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K a Q4_K_M (4,5-5,4 GB) permiten ejecutar el modelo en portatiles y mini-PC con CPU, lo que facilita prototipado rapido y demos sin infraestructura cloud.
- Procesamiento de documentos con preguntas y respuestas: el entrenamiento en TydiQA sugiere capacidad para extraer respuestas de pasajes; puede integrarse en pipelines de RAG ligeros en indonesio o japones.
- Educacion y tutoria en matematicas: el ajuste con GSM8K y Hendrycks MATH permite construir tutores que resuelvan problemas paso a paso, con la advertencia de validar la exactitud de los resultados.
- Pruebas de concepto de agentes con tool-use: los tags indican soporte de llamadas a funciones, lo que permite experimentar con flujos de agente simples en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~4,5 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones Q4-Q8; A100 o H100 solo necesarias para f16 o despliegues con alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El tag endpoints_compatible sugiere integracion con endpoints de Hugging Face.
- Latencia y throughput: no disponibles. Como referencia orientativa, un modelo de ~7,5B en Q4_K_M suele generar entre 10 y 30 tokens/s en GPU de consumo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kosei-4-4B (este) | 7,52B (segun safetensors) | no disponible | id, en, ja | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-7B-Instruct | 7,6B | 32K (128K en variantes) | multilingue amplio | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B Instruct | 8B | 128K | multilingue | Llama 3.1 Community | safetensors, GGUF |
| Gemma 2 9B Instruct | 9B | 8K | multilingue | Gemma Terms | safetensors, GGUF |

La comparativa es orientativa: no hay datos de rendimiento publicados para Kosei-4-4B que permitan una comparacion cuantitativa. Su ventaja diferencial es la cobertura especifica de indonesio y japones con licencia Apache 2.0, frente a licencias mas restrictivas como la de Gemma o Llama.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real es desconocido y debe validarse en el caso de uso concreto.
- La longitud de contexto no esta documentada; planificar con cautela y probar la ventana efectiva.
- Cobertura linguistica limitada a indonesio, ingles y japones; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de este tamano, especialmente en matematicas y codigo; requiere validacion en produccion.
- La discrepancia entre el nombre "4B" y los 7,52B reales de parametros puede llevar a infraestimar los requisitos de memoria.
- El ajuste QLoRA sobre una base Gemma 4 implica que hereda los sesgos del preentrenamiento original, no documentados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la base Gemma 4 subyacente, ya que los terminos de uso de la familia Gemma pueden imponer restricciones adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un modelo practicamente sin validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kosei-4-4B-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-4-4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Kosei-4-4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kosei-4-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
