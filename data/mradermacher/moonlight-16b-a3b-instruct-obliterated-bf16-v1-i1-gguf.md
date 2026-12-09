# mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF es una cuantizacion GGUF en formato imatrix del modelo Moonlight-16B-A3B-Instruct, publicado por mradermacher a partir de la version "abliterated" (sin censura) creada por OBLITERATUS. El modelo original Moonlight-16B-A3B-Instruct fue desarrollado por Moonshot AI como un transformer de tipo Mixture of Experts (MoE) con 16.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de instruccion y conversacion en ingles.

La particularidad de esta ficha es que el modelo base ha sido sometido a un proceso de "abliteration", una tecnica que modifica los pesos para eliminar los mecanismos de rechazo y censura aprendidos durante el alineamiento, de modo que el modelo responde a practicamente cualquier peticion sin negativas. Sobre esa version, mradermacher ha generado una bateria completa de cuantizaciones GGUF con ficheros imatrix, desde IQ1_S (5,2 GB) hasta Q6_K, lo que permite ejecutar el modelo en hardware de consumo.

La relevancia de esta publicacion es doble: por un lado, ofrece una via practica para desplegar un MoE de 16B en GPU de consumo gracias a la baja activacion de parametros; por otro, documenta el ecosistema de modelos "abliterated" y sus implicaciones eticas y de licencia. El repositorio ocupa 197,5 GB e incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 15.960.110.208 (aprox. 16B) |
| Parametros activos | Aprox. 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix i1) |
| Idiomas soportados | Ingles (segun model card del autor) |
| Licencia | other (ver LICENSE del modelo base MoonshotAI/Moonlight-16B-A3B-Instruct) |
| Formato de pesos | GGUF (cuantizado), base en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo original Moonlight-16B-A3B-Instruct emplea una arquitectura de tipo Mixture of Experts con 16.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un denso del mismo tamano. Esta version concreta parte de un proceso de abliteration aplicado por OBLITERATUS sobre los pesos en BF16, que modifica las direcciones de activacion asociadas al rechazo para eliminar el comportamiento de negativa del modelo alineado.

Sobre esa version abliterated, mradermacher ha generado cuantizaciones GGUF de tipo i1 (imatrix) usando una matriz de importancia calculada con datos de calibracion. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento original, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta en esta ficha ninguna innovacion de decodificacion especulativa o atencion lineal especifica.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones.
- Razonamiento multi-paso y respuesta a preguntas.
- Generacion de codigo y matematicas (capacidad heredada del modelo base, no verificada en esta cuantizacion).
- Comportamiento sin rechazo: al estar abliterated, no aplica negativas de seguridad ante peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente al original, comparando tasas de rechazo y respuestas en dominios sensibles en entornos controlados.
- Despliegue en hardware de consumo: gracias a la baja activacion de parametros (~3B) y a las cuantizaciones desde 5,2 GB, puede ejecutarse en GPUs consumer con llama.cpp u Ollama para prototipos de chat en ingles.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion, guiones o contenido donde el modelo alineado aplicaria filtros, siempre con revision humana posterior.
- Experimentacion con cuantizaciones: el repositorio incluye imatrix y todas las variantes i1, lo que permite comparar calidad y velocidad entre IQ2, Q3, Q4 y Q6 en el mismo modelo.
- Evaluacion de degradacion por cuantizacion: investigadores pueden medir como afecta cada nivel de cuantizacion a un MoE de 16B con activacion dispersa.
- Base para fine-tuning posterior: los ficheros GGUF no son directamente entrenables, pero el modelo BF16 de origen (OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1) sirve como punto de partida para adaptaciones con LoRA.
- Analisis de sesgos y robustez: estudiar como el proceso de abliteration afecta a la coherencia, la factualidad y los sesgos del modelo en tareas de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~6 GB con IQ1/IQ2 (calidad muy degradada), ~9-10 GB con Q4_K_S/IQ4_XS, ~13-14 GB con Q6_K.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4; RTX 4090 24 GB para Q6_K con contexto amplio; A100/H100 para BF16 o despliegues concurrentes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8-16 GB usando cuantizaciones IQ3 a Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no consumen GGUF directamente, requeririan la version BF16.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 16B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED (esta ficha) | 16B | ~3B | no disponible | other | GGUF |
| Moonlight-16B-A3B-Instruct (original Moonshot AI) | 16B | ~3B | no disponible | other | safetensors |
| Mixtral-8x7B-Instruct | 46,7B | ~12,9B | 32k | Apache 2.0 | safetensors/GGUF |
| Qwen1.5-MoE-A2.7B | 14,3B | ~2,7B | 32k | Apache 2.0 | safetensors/GGUF |

La comparativa con Mixtral y Qwen-MoE se ofrece como referencia de categoria MoE; no se dispone de datos de rendimiento comparativo del modelo de esta ficha en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado deliberadamente el comportamiento de rechazo, por lo que puede generar contenido danino, ilegal o inseguro sin filtros. No apto para produccion orientada al publico sin capas de moderacion externas.
- Licencia "other": es imprescindible revisar el LICENSE del modelo base (MoonshotAI/Moonlight-16B-A3B-Instruct) antes de cualquier uso comercial; la abliteration puede no estar cubierta por los terminos originales.
- Solo ingles: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por la cuantizacion agresiva (IQ1, IQ2) y por el proceso de abliteration.
- Degradacion por cuantizacion: las variantes IQ1_S e IQ2 son de calidad muy baja; para uso practico se recomienda Q4_K_S o superior.
- Sin datos de benchmarks ni de contexto: no se puede verificar la calidad real de esta version frente al original.
- Sesgos: no documentados en la informacion disponible; se recomienda evaluacion propia antes de cualquier despliegue.
- Formato GGUF: no entrenable directamente; para fine-tuning hay que partir del BF16 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo base (abliterated BF16): https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo original Moonshot AI: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
