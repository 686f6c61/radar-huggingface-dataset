# mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1. El modelo original pertenece a la familia Qwen4 y emplea una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, segun indica su denominacion. La modificacion "SwiftCut" sugiere una edicion de pesos orientada a recortar o podar componentes del modelo original, aunque la model card no detalla el procedimiento.

La relevancia de este repositorio es practica: ofrece versiones cuantizadas con imatrix (metodo i1) en un amplio rango de precisiones, desde Q2_K hasta Q6_K, lo que permite ejecutar un modelo MoE de gran tamano total en hardware de consumo. El repositorio ocupa 54,1 GB e incluye el fichero imatrix para generar cuantizaciones propias. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun el nombre del modelo |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (cuantizaciones i1 con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de la familia Qwen4 con 35B de parametros totales y 3B activos, segun la nomenclatura del repositorio. Los metadatos del Hub registran 56.376.690.560 parametros de pesos completos, cifra que no coincide con los 35B del nombre; no hay informacion en la model card que explique esta discrepancia. La variante "SwiftCut" y la etiqueta "weight-editing" indican que se trata de un modelo con pesos editados, probablemente mediante poda o recorte de expertos, pero no se documenta el metodo, el numero de tokens de entrenamiento ni si hubo ajuste posterior con RLHF o DPO.

El repositorio de mradermacher no contiene entrenamiento propio: es un proceso de cuantizacion GGUF con imatrix (calibracion de importancia por capas) a partir del modelo base. La model card menciona que el modelo es de vision y que los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags "conversational" y "en".
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen, aunque no se documentan explicitamente en la model card.
- Soporte de vision: la model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Ejecucion local mediante GGUF: compatible con llama.cpp y derivados.
- Capacidades de agente, tool calling y modo de razonamiento: no disponibles en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo language.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M e i1-Q5_K_M permiten ejecutar un MoE de 35B totales y 3B activos en GPUs de consumo con 24 GB de VRAM, aprovechando que solo se activan 3B parametros por token.
- Prototipado de investigacion sobre edicion de pesos: el repositorio permite evaluar el impacto de la poda "SwiftCut" frente al modelo Qwen4 original en tareas de generacion y razonamiento.
- Despliegue en servidores sin GPU dedicada: las cuantizaciones Q2_K e IQ3_XXS (25,7 GB la primera) permiten ejecucion en CPU con llama.cpp, aunque con perdida de calidad.
- Generacion de cuantizaciones propias: el fichero imatrix incluido (0,5 GB) permite crear cuantizaciones personalizadas con calibracion de importancia.
- Evaluacion comparativa de cuantizaciones: el rango de 24 tipos de cuantizacion facilita estudios de trade-off entre tamano y perplejidad.
- Integracion en pipelines de texto en ingles: el modelo es conversational y puede usarse en tareas de generacion de texto en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25,7 GB para i1-Q2_K; el resto de cuantizaciones no tienen tamano publicado en la model card, aunque el rango Q2 a Q6 sugiere entre 25 GB y mas de 45 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: las cuantizaciones de menor tamano (Q2_K, IQ2_XXS, IQ3_XXS) podrian caber en GPUs de 24 GB como la RTX 4090, segun el tamano de 25,7 GB de i1-Q2_K; no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; la model card remite a las guias de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF | 35B totales / 3B activos (nombre); 56,4B en metadatos | no disponible | Apache 2.0 | GGUF |
| SwiftCut-Qwen4-35B-A3B-v0.2.1 (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors |
| SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF (estatico) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Al ser un modelo con pesos editados ("weight-editing"), el rendimiento puede degradarse respecto al Qwen4 original; no se documenta la magnitud de la degradacion.
- La discrepancia entre 35B (nombre) y 56,4B (metadatos del Hub) no esta explicada y debe verificarse antes de planificar recursos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Las cuantizaciones de baja precision (Q2, IQ2, IQ3) sacrifican calidad; la propia model card recomienda IQ3_XXS frente a Q2_K.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la edicion de pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- La model card advierte de que los ficheros mmproj de vision, si existen, no estan en este repositorio sino en el de cuantizaciones estaticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF
- Modelo base: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
