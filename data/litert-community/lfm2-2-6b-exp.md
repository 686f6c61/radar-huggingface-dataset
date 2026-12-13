# litert-community/LFM2-2.6B-Exp

## Resumen

LFM2-2.6B-Exp es un checkpoint experimental de Liquid AI construido sobre LFM2-2.6B mediante aprendizaje por refuerzo puro, orientado a seguimiento de instrucciones, conocimiento y matematicas. Este repositorio concreto, publicado por litert-community, no es el modelo original sino una conversion al formato LiteRT-LM (`.litertlm`) para el runtime on-device de Google, generada con litert-torch. El interes practico esta en que permite ejecutar un modelo de 2.570 millones de parametros en dispositivos de borde (moviles Android, portatiles Apple Silicon) con cuantizaciones int4 e int8 de entre 1,53 GB y 2,73 GB.

La arquitectura subyacente es un transformer hibrido con 30 capas, de las cuales 22 son convolucionales y 8 de atencion, con embeddings atados y un vocabulario de 65.536 tokens. El contexto nativo es de 32.768 tokens, aunque esta conversion declara un contexto efectivo de 4.096 tokens. Soporta ingles, arabe, chino, frances, aleman, japones, coreano y espanol.

Es relevante ahora porque demuestra la viabilidad de inferencia local de un modelo de casi 3.000 millones de parametros con rendimiento medido de 219,6 tok/s en GPU de un Mac M4 Max y 31,0 tok/s en la GPU de un Galaxy S26, lo que abre casos de uso de privacidad estricta y despliegue sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 30 capas (22 convolucionales + 8 de atencion), embeddings atados |
| Parametros totales | 2.569.272.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 4.096 tokens en esta conversion |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV, int4 con GPU composites, int8 dinamica en lineales + int8 en embedding |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano, espanol |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano de repo 18,6 GB con todos los ficheros |
| Vocabulario | 65.536 tokens |
| Tamano de ficheros | int4: 1,53 GB; int8: 2,72-2,73 GB |

## Arquitectura y entrenamiento

El modelo base LFM2-2.6B-Exp emplea una arquitectura hibrida que combina capas convolucionales (22) con capas de atencion (8), una eleccion de diseno orientada a reducir el coste computacional en inferencia manteniendo capacidad expresiva. Los embeddings estan atados, lo que reduce el numero de parametros efectivos. Liquid AI describe este checkpoint como experimental y entrenado con refuerzo puro (pure reinforcement learning) sobre LFM2-2.6B, con foco en seguimiento de instrucciones, conocimiento y matematicas. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

La conversion a LiteRT-LM aplica recetas de cuantizacion especificas: int4 blockwise con tamano de bloque 32 y OCTAV sobre las capas lineales, con lm_head y embedding en int8; o int8 dinamica sobre lineales mas embedding int8 manteniendo las convoluciones en coma flotante. Las exportaciones con GPU composites y ShortConv con estado en channels-last mejoran el rendimiento en GPU. Aunque la model card del checkpoint original no menciona traza de razonamiento, en las pruebas el modelo genero ocasionalmente trazas entre etiquetas think.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, entrenado especificamente para ello mediante RL.
- Razonamiento matematico basico y resolucion de problemas aritmeticos (evaluado en GSM8K).
- Extraccion de datos estructurados a partir de texto libre (fechas, entidades).
- Soporte de conversaciones multi-turno.
- Generacion para RAG (retrieval-augmented generation) segun las recomendaciones de Liquid AI.
- Escritura creativa.
- Capacidades multilingues en ocho idiomas, incluido el espanol.
- Traza de razonamiento ocasional entre etiquetas think, no documentada oficialmente.
- Inferencia on-device en CPU y GPU mediante LiteRT-LM.
- No esta recomendado por el autor para tareas intensivas en conocimiento ni para programacion.

## Casos de uso

- Extraccion de datos en el dispositivo: el modelo puede procesar texto local (correos, notas, documentos) y extraer campos estructurados como fechas o entidades sin enviar datos a la nube, gracias a sus 4.096 tokens de contexto y su tamano de 1,53 GB en int4.
- Asistentes de privacidad estricta en movil: integrado en una app Android via LiteRT-LM, gestiona conversaciones multi-turno en local, cumpliendo requisitos de RGPD al no transmitir datos personales.
- RAG ligero en el borde: combinado con un indice vectorial local pequeno, responde preguntas sobre documentacion corporativa en un portatil Apple Silicon a 219,6 tok/s en GPU.
- Automatizacion de atencion al cliente offline: para entornos sin conectividad (campo, industria, aviacion), gestiona respuestas y clasificacion de consultas en ocho idiomas.
- Procesamiento de formularios y tickets en quioscos o terminales de punto de venta: extraccion de campos y resumen de incidencias con latencia aceptable en CPU mediante el fichero int8.
- Generacion de borradores y escritura creativa asistida en aplicaciones de escritorio: el modelo produce texto en espanol, frances, aleman y otros idiomas soportados sin coste de API.
- Prototipado de agentes locales: aunque no se documenta tool calling explicito, su entrenamiento en seguimiento de instrucciones permite encadenar pasos simples en pipelines deterministas.

## Benchmarks y rendimiento

La model card reporta evaluaciones en GSM8K (n=100) e IFEval-lite (n=120), indicando que los ficheros int8 e int4 quedan a menos de dos items del modelo bf16. No se publican los valores absolutos de esas pruebas en la informacion disponible.

| Medicion | Entorno | Resultado |
|---|---|---|
| Decodificacion int4 v0200 | Mac M4 Max, GPU, litert-lm 0.20.0 | 219,6 tok/s |
| Decodificacion int8 v0200 | Mac M4 Max, GPU, litert-lm 0.20.0 | 149,1 tok/s |
| Decodificacion int4 GPU composite v0190 | Galaxy S26, GPU, LiteRT-LM 0.19.1 | 31,0 tok/s |
| Decodificacion int4 (version anterior a 2026-12-13) | Galaxy S26, GPU, LiteRT-LM 0.19.1 | 26,7 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: 1,53 GB para los ficheros int4 y 2,72-2,73 GB para los int8, mas overhead del runtime.
- GPU recomendadas: Apple Silicon (M4 Max validado), GPU de moviles de gama alta (Galaxy S26 validado). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en moviles: si, con los ficheros int4 e int8.
- Despliegue: exclusivamente mediante el runtime LiteRT-LM (PyPI, version 0.20.0 recomendada; binario Android precompilado para pruebas en telefono). No se soportan vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: 219,6 tok/s (int4, M4 Max GPU), 149,1 tok/s (int8, M4 Max GPU), 31,0 tok/s (int4 GPU composite, Galaxy S26 GPU).
- Requisito de Python: 3.10 o superior para litert-lm 0.20.0 desde PyPI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| LFM2-2.6B-Exp (LiteRT-LM) | 2.569 M | 4.096 (32.768 nativo) | lfm1.0 | `.litertlm` | On-device, hibrido conv/attention |
| LFM2-2.6B (original) | 2.569 M | 32.768 | lfm1.0 | safetensors | Base sin RL, mismo esqueleto |
| Alternativas de ~2-3B on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion directa con otros modelos de la misma categoria no esta disponible en la documentacion consultada. La referencia mas cercana es el checkpoint original LiquidAI/LFM2-2.6B-Exp, del que esta conversion hereda pesos y configuracion, diferenciandose solo en el formato y la cuantizacion.

## Limitaciones y advertencias

- Modelo experimental: Liquid AI lo etiqueta explicitamente como checkpoint de investigacion, no como modelo de produccion estable.
- No recomendado para tareas intensivas en conocimiento ni para programacion, segun el propio autor.
- Contexto reducido a 4.096 tokens en esta conversion, frente a los 32.768 del modelo original.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan tasas de error.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Incompatibilidades de runtime documentadas: en LiteRT-LM 0.19.2 los ficheros int4/int8 v0200 en GPU producen texto corrupto sin error (exit status 0); en 0.20.0 el fichero `_v0190` es rechazado en GPU. Es obligatorio emparejar fichero y version del runtime.
- El fichero int4 v0200 no se ha probado en iOS ni en telefonos; el int4 GPU composite v0190 solo se valido en Galaxy S26 y Mac M4 Max.
- Licencia lfm1.0: es necesario revisar los terminos en el enlace de licencia antes de uso comercial; la model card no aclara restricciones especificas.
- Generacion ocasional de trazas entre etiquetas think no documentadas, lo que puede romper parsers en produccion.
- Repositorio con 938 descargas y 2 likes: comunidad pequena, soporte limitado.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/litert-community/LFM2-2.6B-Exp
- Modelo base original: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
