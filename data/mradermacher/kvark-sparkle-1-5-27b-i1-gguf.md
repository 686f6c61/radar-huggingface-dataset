# mradermacher/Kvark-Sparkle-1.5-27B-i1-GGUF

## Resumen

Kvark-Sparkle-1.5-27B-i1-GGUF es una cuantizacion en formato GGUF del modelo base Egzakta/Kvark-Sparkle-1.5-27B, publicada por el usuario mradermacher, conocido en Hugging Face por generar versiones cuantizadas de modelos de terceros. No se trata de un modelo original, sino de una distribucion derivada pensada para inferencia local en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio contiene unicamente pesos cuantizados con metodo imatrix (importance matrix), no los pesos originales en precision completa.

El modelo subyacente cuenta con 27.320.697.856 parametros totales (aproximadamente 27,3 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano. La model card no aporta informacion sobre arquitectura, contexto, datos de entrenamiento ni licencia del modelo original, por lo que muchos de los datos tecnicos de esta ficha quedan marcados como no disponibles. El repositorio ocupa 11,3 GB, coherente con una cuantizacion agresiva de un modelo de 27B.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 27B en equipos con VRAM limitada gracias a las multiples cuantizaciones incluidas (desde IQ1_S hasta Q6_K). Sin embargo, la ausencia de documentacion sobre el modelo base limita seriamente su evaluacion para produccion. El pipeline no esta declarado y el modelo figura como conversacional segun los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado, imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. Por el numero de parametros (27,3B) y el tag "conversational", se trata presumiblemente de un transformer denso ajustado para dialogo, pero no se confirma en la model card. Tampoco hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

Lo unico documentado es el proceso de cuantizacion: mradermacher ha generado las versiones GGUF a partir de los pesos originales en formato Hugging Face (convert_type: hf) aplicando cuantizacion con importance matrix (imatrix) y cuantizacion de tensores de salida (output_tensor_quantised: 1). El proceso usa la version 2 del pipeline de cuantizacion del autor y cubre un espectro amplio de niveles de compresion, desde 1 bit por peso (IQ1_S) hasta aproximadamente 6 bits (Q6_K).

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones IQ2/IQ3 (aproximadamente 10-13 GB) permiten cargar el modelo en GPUs con 12-16 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama, lo que facilita probar un modelo de 27B sin infraestructura de datacenter.
- Experimentacion e investigacion: util para investigadores que quieran evaluar el comportamiento del modelo base Kvark-Sparkle-1.5-27B sin descargar los pesos completos en fp16 (que ocuparian en torno a 55 GB).
- Despliegue en estaciones de trabajo con una sola GPU: la version Q4_K_M o Q5_K_M encaja en GPUs de 24 GB (RTX 3090/4090) y permite servir un asistente conversacional local con buena calidad de cuantizacion.
- Prototipado de asistentes conversacionales: al estar etiquetado como conversacional, puede usarse para construir demos de chat multi-turno en local antes de decidir si merece la pena desplegar el modelo completo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes, lo que permite medir la degradacion de calidad frente al nivel de compresion en un mismo modelo, un caso de uso util para estudiar el impacto de la cuantizacion.
- Pipelines offline o con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, adecuado para entornos donde no se permite enviar informacion a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (aproximada, calculada a partir de los 27,3B de parametros):
  - IQ1_S / IQ2_XXS: en torno a 6-8 GB.
  - IQ2_M / Q2_K: en torno a 9-11 GB.
  - IQ3_XS / Q3_K_M: en torno a 11-13 GB.
  - Q4_K_M / IQ4_XS: en torno a 15-17 GB.
  - Q5_K_M: en torno a 18-20 GB.
  - Q6_K: en torno a 21-23 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para Q6_K con contextos largos; GPUs de 12-16 GB (RTX 4070 Ti Super, RTX 4080) para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones; las versiones Q4_K_M y superiores requieren 24 GB o repartir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que requeririan los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa, ya que se desconoce la arquitectura, el contexto y el rendimiento del modelo base. A modo orientativo por tamano:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B (este, cuantizado) | 27,3B | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B (referencia de tamano similar, MoE) | 30,5B totales / 3,3B activos | 32k-128k segun variante | Apache 2.0 | safetensors, GGUF |
| Gemma 2 27B (referencia densa de tamano equivalente) | 27B | 8k | Gemma license | safetensors, GGUF |

La comparacion con Qwen3-30B-A3B y Gemma 2 27B es solo por rango de parametros; no implica equivalencia de calidad ni de licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo original (Egzakta/Kvark-Sparkle-1.5-27B) antes de cualquier despliegue en produccion.
- Documentacion practicamente inexistente: sin datos de arquitectura, contexto, idiomas ni entrenamiento, es imposible evaluar sesgos, calidad o idoneidad para tareas concretas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas no hay forma de cuantificarlo.
- Perdida de calidad por cuantizacion: las variantes IQ1/IQ2 introducen degradacion notable; para uso serio se recomienda Q4_K_M o superior.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden anticipar sesgos de genero, idioma o dominio.
- Modelo derivado no oficial: mradermacher no es el autor del modelo base; los errores de conversion o cuantizacion no estarian respaldados por el desarrollador original.
- Idiomas no declarados: no se garantiza un rendimiento correcto en castellano ni en otros idiomas distintos del que se uso en el entrenamiento original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-1.5-27B-i1-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones del autor: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
