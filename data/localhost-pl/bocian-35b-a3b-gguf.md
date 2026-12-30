# localhost-pl/Bocian-35B-A3B-GGUF

## Resumen

Bocian-35B-A3B-GGUF es la distribucion en formato GGUF del modelo Bocian-35B-A3B (version 1.02), desarrollado por el usuario localhost-pl y publicado el 16 de diciembre de 2026. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) orientado a generacion de texto, conversacion y uso como agente, con soporte nativo de polaco e ingles. Los metadatos del Hub registran 56.376.752.500 parametros totales, de los cuales 35B corresponden al nombre comercial y A3B indica aproximadamente 3B parametros activos por token.

El modelo resulta relevante ahora porque la revision 1.02 corrige un problema de rango de activacion de los canales de expertos que en la version 1.01 provocaba texto corrupto sin un parche previo, y anade una cabeza MTP (multi-token prediction) entrenada sobre Bocian para decodificacion especulativa con 2 tokens de borrador. El resultado es que el modelo funciona en llama.cpp estandar sin modificaciones y alcanza unos 62 tokens/s en un Mac con M4 Pro de 24 GB, frente a los 40 tokens/s de la version anterior. La cuantizacion combina expertos en IQ3_S, capas densas en NVFP4 nativo y cabeza MTP en Q4_K, con un variante Q8F que sustituye las capas densas por Q8_0.

El repositorio ocupa 151,1 GB por incluir multiples versiones y variantes, aunque el peso descargado para la configuracion principal ronda los 29,2 GB repartidos en dos ficheros. La licencia es Apache 2.0 y el modelo esta disponible tambien en formatos NVFP4 safetensors, Basalt y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas densas y embeddings por capa (PLE) y cabeza MTP |
| Parametros totales | 56.376.752.500 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: expertos IQ3_S, capas densas NVFP4 (variante base) o Q8_0 (variante Q8F), cabeza MTP Q4_K; cuantizacion con imatrix |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), en dos ficheros por variante |

## Arquitectura y entrenamiento

Bocian-35B-A3B emplea una arquitectura MoE con capas densas preservadas en precision nativa NVFP4 y expertos cuantizados a IQ3_S en esta distribucion GGUF. Incluye PLE (per-layer embeddings), que en el repositorio se entregan como segundo fichero GGUF que llama.cpp carga automaticamente, y una cabeza MTP entrenada sobre Bocian que predice 2 tokens por adelantado para decodificacion especulativa. La cuantizacion se realizo con imatrix. La version 1.02 reescala los canales de expertos que excedian el rango de activacion aprendido durante el entrenamiento en NVFP4, lo que elimina la necesidad de parchear llama.cpp.

No se dispone de datos detallados sobre el volume de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion, ya que esa informacion no aparece en la model card suministrada. La model card remite a la pagina principal del modelo base para resultados, limitaciones y guia completa de eleccion de formato.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con etiquetas think embebidas en la plantilla de chat.
- Uso como agente: la model card lo etiqueta explicitamente como "agent" y "moe".
- Soporte de tool calling implicitamente derivado del formato de chat Jinja y de la compatibilidad con la API de OpenAI de llama-server; no se detalla en la informacion disponible.
- Decodificacion especulativa mediante cabeza MTP con 2 tokens de borrador, activable o desactivable con la variable BOCIAN_SPEC.
- Razonamiento multi-paso no documentado explicitamente en la informacion disponible.
- Capacidades de vision, audio y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en polaco: el modelo esta entrenado y evaluado principalmente en polaco e ingles, por lo que es adecuado para atencion al usuario y chat multi-turno en entornos polacos o bilingues.
- Despliegue local en Mac de 24 GB: con la variante IQ3_S-MTP y MTP activado alcanza unos 62 tokens/s en un M4 Pro, lo que permite usar el modelo como asistente personal sin GPU dedicada.
- Servidor de inferencia compatible con OpenAI: llama-server expone la API en el puerto 18080 con compatibilidad OpenAI, y la etiqueta "endpoints_compatible" indica que puede sustituirse como backend en aplicaciones existentes.
- Flujos de agentes con herramientas: la combinacion de formato de chat Jinja estandar y API OpenAI facilita integrar el modelo en frameworks de agentes que esperan ese contrato.
- Inferencia en GPU NVIDIA con offload parcial: con --n-cpu-moe 40 se pueden mantener los expertos en CPU y unos 2,5 GB en tarjeta, permitiendo ejecutar el modelo en GPUs con poca VRAM.
- Motor PolyStrata: la model card indica que el mismo fichero GGUF se lee con el motor strata-poly, que en RTX PRO 6000 reporta unos 153 tok/s con la variante base y unos 204 tok/s con la variante Q8F.
- Escenarios de investigacion comparativa de cuantizacion: el repositorio ofrece dos variantes (IQ3_S-MTP y Q8F) con datos de perplexity y throughput comparables, utiles para evaluar el impacto de cuantizar capas densas en NVFP4 frente a Q8_0.

## Benchmarks y rendimiento

Los datos publicados en la model card son medidas de perplexity y throughput, no benchmarks academicos tipo MMLU o HumanEval.

| Metrica | Variante base (IQ3_S-MTP) | Variante Q8F |
|---|---|---|
| Perplexity en Wikipedia polaca (llama.cpp CUDA, 40x512 tokens) | 5,46 | 5,39 |
| Perplexity en Wikipedia polaca (con y sin parche, v1.02) | 7,23 con parche / 7,24 sin parche | No disponible |
| llama.cpp CUDA en RTX PRO 6000, generacion sin MTP | ~172 tok/s | ~147 tok/s |
| PolyStrata en RTX PRO 6000, ajustes por defecto con MTP | ~153 tok/s | ~204 tok/s |
| PolyStrata, limite de 7,5 GB de memoria de tarjeta, MTP 2 | ~123 tok/s | ~127 tok/s |
| Mac M4 Pro 24 GB, con MTP | ~62 tok/s | No cabe en memoria de GPU |
| Mac M4 Pro 24 GB, sin MTP | ~48 tok/s | No cabe en memoria de GPU |
| Tamano fichero 1 | 17,7 GB | 18,4 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante base ocupa 17,7 GB (fichero 1) mas 11,5 GB (fichero 2, PLE), en total unos 29,2 GB entre disco y memoria. La variante Q8F ocupa 18,4 GB mas 11,5 GB.
- Mac con Apple Silicon: probado en M4 Pro con 24 GB de memoria unificada, donde la variante IQ3_S-MTP funciona a ~62 tok/s con MTP y ~48 tok/s sin MTP. La variante Q8F no cabe en GPU de 24 GB y llama.cpp devuelve "Insufficient Memory".
- GPU NVIDIA con VRAM suficiente: probado en RTX PRO 6000 con llama.cpp compilado con CUDA (DGGML_CUDA=ON), donde alcanza ~170 tok/s sin MTP en la variante base.
- GPU NVIDIA con poca VRAM: usar --n-cpu-moe 40 para dejar unos 2,5 GB en tarjeta y ejecutar los expertos en CPU; la velocidad dependera del procesador y la RAM.
- Tambien funciona integramente en CPU, segun la model card, aunque sin cifras de throughput publicadas.
- Opciones de despliegue: llama.cpp (compilacion estandar, sin parche en la version 1.02), llama-server con API compatible OpenAI, LM Studio y PolyStrata mediante el motor strata-poly.
- Nota de version: la model card cita compilaciones de llama.cpp probadas con los commits c873d177e151c955207439730fa5b6664d7ad5e0 y e7cf044 (29.12.2026). No se indica compatibilidad con vLLM, TGI u Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bocian-35B-A3B-GGUF (este repositorio) | 56,4B totales, ~3B activos | GGUF (llama.cpp), dos ficheros | No disponible | Perplexity 5,46 en Wikipedia polaca (variante base); ~62 tok/s en M4 Pro 24 GB | Apache 2.0 | Hugging Face, 5182 descargas, 11 likes |
| Bocian-35B-A3B (pagina principal) | 56,4B totales, ~3B activos | NVFP4 safetensors | No disponible | No detallado en la informacion disponible | Apache 2.0 | Hugging Face |
| Bocian-35B-A3B-Basalt | No disponible | .basalt | No disponible | No disponible | No disponible | Hugging Face |
| Bocian-35B-A3B-MLX | No disponible | MLX | No disponible | No disponible | No disponible | Hugging Face |

Las unicas alternativas comparables explicitamente mencionadas en la informacion disponible son las otras tres distribuciones del mismo modelo Bocian 1.02, cada una pensada para un hardware distinto (server Blackwell, RTX 50xx/RTX PRO, y Mac con Apple Silicon). No se dispone de informacion sobre modelos de terceros equivalente en parametros o tarea.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un modelo de generacion de texto sin datos de alineacion publicados, se recomienda validacion en produccion.
- Idioma: solo polaco e ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Cuantizacion agresiva: los expertos en IQ3_S pueden introducir perdida de calidad frente a la version NVFP4 original; la model card no reporta benchmarks academicos para la distribucion GGUF.
- Compatibilidad de llama.cpp: se recomienda usar los commits referenciados en la model card; otros commits no se han probado y podrian no cargar correctamente la segunda parte (PLE) o la cabeza MTP.
- Dependencia de dos ficheros: la parte 2 (embeddings PLE) debe estar en el mismo directorio que la parte 1; si falta, el modelo no funcional correctamente.
- Variante Q8F en Mac: no cabe en GPU de 24 GB; usar la variante IQ3_S-MTP en ese entorno.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se cumplan las condiciones de atribucion y aviso de la licencia.
- Sin datos de contexto maximo: no se puede garantizar el manejo de conversaciones o documentos largos sin pruebas propias.
- Valores de perplexity distintos segun referencia: la model card reporta 7,23/7,24 en un punto (prueba con y sin parche) y 5,46 en comparativa de variantes; conviene verificar la metodologia exacta antes de usar estas cifras como referencia.

## Enlaces

- Hugging Face: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Modelo base: https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Variante Basalt: https://huggingface.co/localhost-pl/Bocian-35B-A3B-Basalt
- Variante MLX: https://huggingface.co/localhost-pl/Bocian-35B-A3B-MLX
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de compilacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
