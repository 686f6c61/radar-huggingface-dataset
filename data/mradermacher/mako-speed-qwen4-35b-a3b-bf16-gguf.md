# mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-GGUF

## Resumen

Mako-Speed-Qwen4-35B-A3B-BF16-GGUF es una coleccion de cuantizaciones GGUF estaticas generadas por mradermacher a partir del modelo SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16. El nombre indica que el modelo base es una variante de Qwen con arquitectura Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, aunque los metadatos del Hub informan de 56.376.690.560 parametros totales en los pesos, una cifra que no coincide con la nomenclatura del checkpoint y que conviene verificar.

El repositorio no incluye model card tecnica, licencia, idiomas ni datos de entrenamiento: es un espejo de cuantizaciones orientado a usuarios de llama.cpp, Ollama y otros runtimes compatibles con GGUF que necesitan ejecutar el modelo en hardware con memoria limitada. El repo ocupa 339,8 GB y ofrece 13 variantes de cuantizacion (desde Q2_K hasta x-f16, pasando por Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS), lo que permite desde despliegues muy comprimidos hasta copias casi sin perdida.

Su relevancia es practica mas que tecnica: facilita el acceso a un modelo MoE de gran tamano total pero bajo coste por token activo, con una amplia matriz de cuantizaciones que cubre desde GPUs de consumo hasta servidores con multiples aceleradores. Sin embargo, la ausencia de documentacion sobre el modelo original limita la evaluacion rigurosa de sus capacidades y su licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura del checkpoint (no confirmado en model card) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; 35B segun el nombre del checkpoint (dato discrepante) |
| Parametros activos | 3B segun el nombre del checkpoint (A3B); no confirmado en model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2) |
| Tamano del repositorio | 339,8 GB (conjunto completo de cuantizaciones) |
| Conversor | convert_type: hf |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura, los datos de entrenamiento ni el proceso de alineacion (RLHF, DPO o similar) en la model card de este repositorio. El identificador del checkpoint sugiere una arquitectura Mixture-of-Experts derivada de la familia Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que explicaria la designacion A3B, pero se trata de una inferencia a partir del nombre y no de un dato documentado.

Los unicos detalles tecnicos verificables son los del proceso de cuantizacion: las cuantizaciones se generaron con quantize_version 2, tipo de conversion hf y output_tensor_quantised 1, a partir del modelo SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni tecnicas hibridas.

## Capacidades

- Generacion de texto conversacional: la etiqueta conversational del Hub indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere soporte para despliegue mediante la infraestructura de Inference Endpoints del Hub.
- Razonamiento, codigo, matematicas, vision y audio: no documentados en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo thinking: no documentado.

## Casos de uso

- Despliegue local en estaciones de trabajo: las variantes Q4_K_M, Q4_K_S e IQ4_XS permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 24-48 GB de VRAM o con descarga a RAM, manteniendo un coste por token reducido gracias a los parametros activos del MoE.
- Servicio conversacional en produccion: la etiqueta conversational y la compatibilidad con endpoints permiten montar una API de chat multi-turno mediante vLLM o TGI si el runtime soporta la arquitectura MoE del checkpoint.
- Prototipado rapido de aplicaciones con GGUF: la disponibilidad de 13 cuantizaciones permite ajustar el compromiso entre calidad y memoria sin cambiar de modelo, util para iterar en entornos de desarrollo con recursos variables.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como banco de pruebas para medir la degradacion de calidad entre Q2_K, Q4_K_M y Q8_0 en una misma arquitectura MoE, algo interesante para investigacion sobre cuantizacion.
- Inferencia en servidores con multiples GPUs: las variantes x-f16 y Q8_0, con cientos de GB de peso, estan pensadas para nodos con A100/H100 y paralelismo de tensores en vLLM o llama.cpp.
- Integracion en pipelines de generacion de texto por lotes: la naturaleza estatica de las cuantizaciones facilita el empaquetado en contenedores reproducibles para tareas offline de resumen o clasificacion, siempre que se valide previamente la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun el tamano de los pesos; los datos exactos no estan publicados):
  - x-f16: aproximadamente 112 GB de pesos (56.376.690.560 parametros en BF16), mas KV cache.
  - Q8_0: aproximadamente 60 GB.
  - Q6_K: aproximadamente 46 GB.
  - Q5_K_M / Q5_K_S: aproximadamente 39-40 GB.
  - Q4_K_M / Q4_K_S: aproximadamente 33-34 GB.
  - IQ4_XS: aproximadamente 30 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: aproximadamente 26-27 GB, 25-26 GB y 23-24 GB respectivamente.
  - Q2_K: aproximadamente 19-20 GB.
- GPU recomendadas:
  - x-f16 y Q8_0: nodos con 2-4x H100 80 GB o A100 80 GB.
  - Q6_K y Q5_K: 2x A100 40 GB o 1x H100 80 GB con holgura.
  - Q4_K_M e IQ4_XS: 1x A100 40 GB o 1x RTX 6000 Ada / RTX 5090 32 GB.
  - Q3_K y Q2_K: RTX 4090 24 GB o RTX 3090 24 GB, con KV cache reducida.
- Cabe en GPU de consumo: si, en las cuantizaciones Q2_K y Q3_K sobre RTX 4090 o RTX 3090 de 24 GB, y en Q4 con GPUs de 32 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI solo si soportan la arquitectura MoE concreta del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas del modelo base, por lo que la comparativa con alternativas de la misma categoria (por ejemplo, otros MoE de la familia Qwen o Mixtral) no puede establecerse con rigor. Los unicos datos comparables son estructurales:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mako-Speed-Qwen4-35B-A3B-BF16-GGUF | 56.376.690.560 (metadatos) / 35B (nombre) | 3B (nombre) | No disponible | No disponible | GGUF |
| Alternativas MoE de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |
| Mixtral 8x7B | 46.700.000.000 | 12.900.000.000 | 32.768 tokens | Apache 2.0 | safetensors, GGUF |

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones; cualquier uso en produccion exige una evaluacion propia.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo SharkQuant original antes de desplegarlo.
- Discrepancia en el numero de parametros: los metadatos del Hub indican 56.376.690.560 parametros frente a los 35B del nombre del checkpoint, lo que puede deberse a pesos duplicados, embeddings no compartidos o a un error de metadatos; debe verificarse antes de dimensionar hardware.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni documentacion sobre alineacion no puede estimarse su fiabilidad factual.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los usados en el entrenamiento original.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente de las cuantizaciones.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad en modelos MoE, donde los expertos poco activados son especialmente sensibles a la cuantizacion agresiva.
- Fecha de creacion en los metadatos (2026-12-19): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
