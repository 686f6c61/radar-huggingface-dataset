# militresearch/sarvam-30b-gguf

## Resumen

Sarvam-30B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Sarvam AI, orientado a generacion de texto en ingles y en las 22 lenguas programadas de la India. Esta ficha describe la version cuantizada a Q4_K_M en formato GGUF publicada por militresearch, que reduce el peso del modelo de 128,61 GB (float32) a 19,58 GB, lo que permite su ejecucion en una unica GPU de consumo.

El modelo cuenta con aproximadamente 32.150 millones de parametros totales, pero activa solo 6 expertos enrutados mas 1 compartido por token sobre un total de 128 expertos por capa, lo que reduce el coste computacional de inferencia. Su ventana de contexto alcanza los 131.072 tokens y emplea atencion con Grouped-Query Attention (64 cabezas Q, 4 cabezas KV), 19 capas de decoder y un vocabulario de 262.144 tokens.

La relevancia de esta publicacion reside en que hace accesible un modelo MoE multilingue de gran contexto en hardware asequible: la cuantizacion Q4_K_M permite carga completa en VRAM en tarjetas de 24 GB o superiores, con velocidades medidas de hasta 385 tokens por segundo en una RTX 5090. La licencia Apache 2.0 del modelo original facilita su uso comercial, si bien esta conversion concreta se distribuye con fines de investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SarvamMoEForCausalLM (Mixture-of-Experts, transformer decoder) |
| Parametros totales | ~32.150 millones (32,15 B) |
| Parametros activos | 6 expertos enrutados + 1 compartido por token (de 128 expertos por capa) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-Quant medio); tensores sensibles en q6_K; embeddings y normas en f32 |
| Idiomas soportados | Ingles y 22 lenguas programadas de la India (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punyabi, odia, assames, urdu, sanscrito, nepali, sindhi, konkani, maithili, dogri, manipuri, santali, cachemir, bodo) |
| Licencia | Apache 2.0 (modelo original); esta conversion se distribuye para investigacion y evaluacion |
| Formato de pesos | GGUF (archivo unico, Q4_K_M) |
| Capas del transformer | 19 capas decoder ocultas |
| Configuracion de atencion | 64 cabezas Q, 4 cabezas KV (Grouped-Query Attention) |
| Tamano oculto | 4.096 |
| Vocabulario | 262.144 tokens |
| Tamano del repositorio | 19,6 GB (19,58 GB de pesos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Mixture-of-Experts con 19 capas, tamano oculto de 4.096 y 128 expertos por capa, de los que se enrutan 6 mas un experto compartido en cada token. Emplea Grouped-Query Attention con 64 cabezas de consulta y 4 de clave-valor, lo que reduce el coste de memoria KV en contextos largos. El vocabulario de 262.144 tokens esta disenado para cubrir con eficiencia las escrituras de las lenguas indias junto con el ingles.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La publicacion aqui descrita es una conversion a GGUF realizada con llama.cpp (commit 8bf88ba93, build 12558) aplicando normalizacion de sesgo de expertos de media cero. La cuantizacion Q4_K_M aplica 4 bits por bloque a las capas de atencion y gating con escalas de 6 bits, mantiene en q6_K las proyecciones sensibles (`ffn_down`, `attn_qkv`) y conserva en f32 los embeddings y las normas para evitar deriva en contextos largos.

## Capacidades

- Generacion de texto conversacional en ingles y en las 22 lenguas programadas de la India.
- Razonamiento multilingue y comprension de contexto largo gracias a su ventana de 131.072 tokens.
- Generacion de codigo y texto tecnico, segun la arquitectura subyacente del modelo original.
- Capacidad de operar como modelo de chat multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte de despliegue local mediante llama.cpp y Ollama, lo que facilita su integracion en flujos de inferencia en maquina propia.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el repositorio).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente multilingue en el mercado indio: el modelo puede gestionar conversaciones multi-turno en hindi, bengali, tamil u otras lenguas programadas con una unica ventana de contexto de 128K, lo que permite mantener el historial completo de una sesion sin truncar.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o expedientes extensos que superan los 100.000 tokens, aprovechando la ventana de contexto completa.
- Traduccion y localizacion entre ingles y lenguas indias: generacion de contenido localizado para productos digitales destinados a varios estados de la India con un solo modelo.
- Asistentes de codigo en entornos con recursos limitados: despliegue en una estacion de trabajo con RTX 4090 (24 GB) para autocompletado y generacion de codigo sin depender de la nube.
- Investigacion sobre cuantizacion y eficiencia de MoE: el repositorio incluye mediciones de tamano, velocidad y matriz de compatibilidad de GPU que sirven de base para estudios de compresion de modelos.
- Prototipado rapido en local con Ollama: integracion del GGUF en flujos de desarrollo para experimentar con un modelo de 32B sin infraestructura de servidor dedicada.
- Evaluacion comparativa de modelos abiertos: uso como referencia en benchmarks internos de modelos multilingues de tamano medio en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta mediciones de rendimiento de inferencia en hardware concreto:

| Configuracion de GPU | VRAM | Descarga en GPU | Rendimiento medido/estimado |
|---|---|---|---|
| RTX 5090 | 32 GB | 100% completa | ~385 t/s (medido) |
| RTX 4090 / 3090 | 24 GB | 100% completa | ~120-180 t/s |
| RTX 4080 / 4070 Ti Super | 16 GB | Parcial (~12/19 capas) | Generacion interactiva fluida con >=32 GB de RAM |
| RTX 4070 / 3060 | 12 GB | Parcial (~8/19 capas) | Generacion interactiva usable con >=32 GB de RAM |
| Apple Silicon (>=32 GB unificada) | Unificada | 100% aceleracion Metal | ~60-110 t/s en M2/M3/M4 Max/Pro |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 19,58 GB, por lo que se recomienda un minimo de 24 GB de VRAM para carga completa; con 16 GB o 12 GB se requiere descarga parcial a RAM del sistema.
- GPU recomendadas: RTX 5090 (32 GB) para maxima velocidad; RTX 4090 o 3090 (24 GB) para carga completa; RTX 4080 o 4070 Ti Super (16 GB) y RTX 4070 o 3060 (12 GB) para descarga parcial.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con carga completa; en tarjetas de 12-16 GB con descarga parcial y al menos 32 GB de RAM del sistema.
- Apple Silicon: soporte Metal con al menos 32 GB de memoria unificada, con rendimiento de 60-110 t/s en chips M2/M3/M4 Max/Pro.
- Opciones de despliegue: llama.cpp (herramienta usada para la conversion), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: hasta 385 t/s medidos en RTX 5090 y 120-180 t/s estimados en RTX 4090/3090.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia de categoria, se trata de un MoE de ~32B con 128K de contexto y licencia Apache 2.0, pero no se aportan cifras de rendimiento comparables con otros modelos de la misma familia o tamano.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sarvam-30B (esta conversion GGUF) | ~32 B (MoE) | 131.072 | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o robustez en la informacion disponible; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos: la cuantizacion a 4 bits puede introducir degradacion adicional respecto a los pesos en precision completa, aunque la model card la describe como casi sin perdida en generacion practica.
- La cuantizacion no garantiza identidad matematica con los pesos originales; para tareas de alta precision puede ser preferible usar el modelo en safetensors.
- La cobertura linguistica se centra en ingles y lenguas indias; el rendimiento en castellano u otras lenguas no esta documentado.
- El repositorio de esta conversion declara fines de investigacion, experimentacion y evaluacion; los usuarios deben revisar la licencia del modelo original (Apache 2.0) antes de un uso comercial o de redistribucion.
- El rendimiento en contextos cercanos a los 128K puede degradarse y consumir mas memoria KV; se recomienda validar la calidad en la longitud real de uso.
- La informacion sobre datos de entrenamiento y alineacion no esta disponible, lo que limita la evaluacion de riesgos en produccion.

## Enlaces

- Repositorio de esta conversion GGUF: https://huggingface.co/militresearch/sarvam-30b-gguf
- Modelo original de Sarvam AI: https://huggingface.co/sarvamai/sarvam-30b
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
