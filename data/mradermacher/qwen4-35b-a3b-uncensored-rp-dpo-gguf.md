# mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF` es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo `Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO`, un fine-tuning de tipo roleplay y sin censura (etiquetado como "uncensored" y "abliterated") sobre una base Qwen4-35B-A3B de arquitectura MoE y modalidad vision-lenguaje. El modelo base declara 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del identificador, aunque el recuento de parametros del repositorio no esta verificado.

El fine-tuning combina LoRA fusionado y DPO (Direct Preference Optimization) para orientar el comportamiento hacia conversacion de rol y reducir los rechazos del modelo original. La relevancia practica de este repositorio es que ofrece los pesos ya convertidos a GGUF en un rango amplio de niveles de cuantizacion (de Q2_K a Q8_0, mas variantes IQ y los ficheros mmproj para la torre de vision), lo que permite ejecutar el modelo en llama.cpp y derivados sin pasar por el proceso de conversion.

El repositorio ocupa 413,0 GB e incluye 13 ficheros GGUF de pesos mas 2 ficheros mmproj. La licencia declarada es Apache 2.0 y el unico idioma soportado indicado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capacidad vision-lenguaje, segun las etiquetas del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 35B segun el identificador del modelo (recuento no verificado) |
| Parametros activos | 3B segun el identificador del modelo (recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; variantes imatrix (i1) en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con soporte multimodal, a juzgar por las etiquetas `moe` y `vision-language` y por la presencia de ficheros `mmproj` (proyector multimodal) en el repositorio. El identificador 35B-A3B indica 35.000 millones de parametros totales con 3.000 millones activos por token, un regimen de activacion dispersa tipico de los modelos MoE de la familia Qwen. No se dispone de informacion sobre numero de capas, dimensiones ocultas, numero de expertos, mecanismo de atencion ni longitud de contexto.

El proceso de entrenamiento documentado en la model card se limita a las etiquetas: `lora`, `merged` y `dpo`. Esto indica que el modelo se obtuvo aplicando un adaptador LoRA sobre la base Qwen4-35B-A3B, fusionandolo en los pesos y aplicando posteriormente una etapa de DPO para alinear las preferencias hacia respuestas de roleplay sin censura. Las etiquetas `uncensored` y `abliterated` sugieren que se elimino o redujo el comportamiento de rechazo del modelo original, aunque no se documenta el metodo concreto ni el dataset utilizado. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni hiperparametros.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y ficcion interactiva, con el comportamiento de rechazo reducido respecto al modelo base.
- Capacidad multimodal (vision-lenguaje) heredada de la base Qwen4-35B-A3B, siempre que se cargue el fichero `mmproj` correspondiente junto con los pesos.
- Razonamiento y generacion de codigo: no documentados en la model card; se heredarian parcialmente de la base, pero el fine-tuning de roleplay puede degradarlos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta especificamente afinado con DPO para conversaciones de rol sin las restricciones de rechazo del modelo base, por lo que es adecuado para motores de personajes y narrativa interactiva en ingles.
- Chat de personaje en local: al disponer de cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), puede desplegarse en estaciones de trabajo con GPU de 24-48 GB usando Q4_K_M (36,7 GB) o Q3_K_M (29,6 GB) para ajustar el presupuesto de memoria.
- Asistente conversacional multimodal: cargando el `mmproj-f16` o `mmproj-Q8_0` junto con los pesos, el modelo puede procesar imagenes en el contexto de una conversacion de rol o descripcion creativa.
- Generacion de narrativa larga y worldbuilding: util para autores que necesitan un modelo que mantenga personajes y tono sin filtros tematicos, siempre que la longitud de contexto lo permita (dato no disponible).
- Evaluacion de tecnicas de abliteration y DPO: el repositorio sirve como referencia para investigadores que comparan el efecto de LoRA fusionado mas DPO sobre el comportamiento de rechazo de un MoE multimodal.
- Prototipado de aplicaciones de chat en llama.cpp u Ollama: los GGUF permiten integracion rapida en pipelines de inferencia local sin conversion previa, con la advertencia de que el modelo solo esta validado para ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantizacion. Q2_K ocupa 25,7 GB, Q3_K_S 27,9 GB, Q3_K_M 29,6 GB, Q3_K_L 31,0 GB, IQ4_XS 31,8 GB, Q4_K_S 35,3 GB, Q4_K_M 36,7 GB, Q5_K_S 40,8 GB, Q5_K_M 41,6 GB, Q6_K 51,8 GB y Q8_0 60,4 GB. A estos hay que sumar el `mmproj` (0,7 GB en Q8_0 o 1,0 GB en f16) si se usa la modalidad vision y el espacio de contexto KV cache.
- GPU recomendadas: para Q4_K_M (36,7 GB) se necesita al menos una GPU de 48 GB (por ejemplo A6000, L40S o A100 80 GB) o repartir entre dos GPU de 24 GB. Para Q8_0 (60,4 GB) es necesario A100 80 GB, H100 80 GB o configuracion multi-GPU. Las cuantizaciones Q2_K y Q3_K_S (25,7-27,9 GB) pueden caber en una RTX 4090 de 24 GB solo con offload parcial o con contexto muy reducido.
- Cabe en consumer GPU: si, en el rango Q2_K a Q3_K_S con offload parcial de capas a CPU; en RTX 4090 (24 GB) no cabe integramente en VRAM con las cuantizaciones recomendadas (Q4_K_M, 36,7 GB).
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp) para los GGUF; tambien es posible usar el modelo base en formato transformers con vLLM o TGI, aunque no se documenta soporte especifico.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parametros activos, el coste por token deberia ser inferior al de un modelo denso de 35B, pero no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | GGUF | Fine-tuning roleplay sin censura con DPO, multimodal |
| Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | transformers | Modelo base del que derivan estas cuantizaciones |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | transformers | Modelo original sin fine-tuning de roleplay ni abliteration |
| mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas por imatrix, calidad superior a igual tamano |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored" y "abliterated": se ha reducido deliberadamente el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido sensible, ofensivo o inapropiado sin aviso. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el fine-tuning de roleplay con DPO puede favorecer respuestas creativas sobre respuestas factuales.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto: no disponible, por lo que no se puede planificar el uso en conversaciones largas sin verificar el limite real.
- El fine-tuning de roleplay puede degradar capacidades de razonamiento, codigo y tool calling respecto al modelo base Qwen4-35B-A3B.
- El recuento de parametros del repositorio no esta verificado; los tamanos de fichero GGUF son el dato fiable para planificar memoria.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B debe verificarse en el enlace de licencia enlazado en la model card antes de desplegar en produccion.
- El repositorio ocupa 413,0 GB: es necesario planificar el almacenamiento si se descargan todas las cuantizaciones.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF
- Modelo base: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF
- Licencia del modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
