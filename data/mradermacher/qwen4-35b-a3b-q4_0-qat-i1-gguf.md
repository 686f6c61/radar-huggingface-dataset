# mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF` es una coleccion de cuantizaciones GGUF con imatrix (metodo i1) generadas por mradermacher a partir del modelo base `Tiiny/Qwen4-35B-A3B-Q4_0-QAT`, un Qwen4 de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura A3B, ya cuantizado a Q4_0 mediante quantization-aware training (QAT) y destilacion on-policy.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware con memoria limitada: al partir de un checkpoint entrenado para tolerar cuantizacion Q4_0, las perdidas de calidad respecto al modelo en precision completa son menores que las de una cuantizacion post-entrenamiento convencional. La ficha incluye variantes desde IQ1_S (19,9 GB) hasta Q4_K_M (36,1 GB), lo que permite ajustar el equilibrio entre calidad y huella de memoria.

Es relevante ahora porque combina tres tendencias tecnicas: arquitecturas MoE de activacion dispersa, QAT para cuantizacion agresiva y distribucion en formato GGUF compatible con llama.cpp, Ollama y servidores de inferencia locales. El repositorio acumula 37.850 descargas y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cuantizacion QAT |
| Parametros totales | 55.518.065.792 (metadatos del Hub); la nomenclatura del modelo indica 35B-A3B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | 3.000 millones (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M (mas archivo imatrix de 0,5 GB) |
| Idiomas soportados | ingles (`en` en los metadatos); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion con imatrix, metodo i1); el modelo base esta en formato transformers |
| Tamano del repositorio | 546,1 GB (conjunto completo de cuantizaciones) |
| Modelo base | `Tiiny/Qwen4-35B-A3B-Q4_0-QAT` |
| Vision | El autor indica que es un modelo de vision; los archivos mmproj, si existen, estan en el repositorio estatico `mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos (MoE), identificada en los tags como `qwen4_moe`. El checkpoint base `Tiiny/Qwen4-35B-A3B-Q4_0-QAT` se ha entrenado con quantization-aware training (QAT) para pesos Q4_0 y, segun los tags de la model card, con destilacion on-policy. Esta combinacion implica que el modelo aprendio a operar con pesos de 4 bits durante el entrenamiento, en lugar de cuantizarse a posteriori.

Las cuantizaciones de esta ficha son cuantizaciones ponderadas con imatrix (importancia de matriz calculada sobre un corpus de calibracion) generadas por mradermacher con su pipeline i1, a partir del checkpoint QAT. Los detalles del dataset de calibracion, el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en los metadatos).
- Razonamiento y respuesta a instrucciones propias de un modelo base Qwen4, aunque no se documentan capacidades especificas en la informacion disponible.
- Capacidad de vision: el autor indica que es un modelo de vision y remite a los archivos mmproj del repositorio estatico para habilitarla.
- Soporte de cuantizacion QAT en Q4_0, lo que permite ejecutar el modelo en 4 bits con menor degradacion que una cuantizacion post-entrenamiento.
- Compatibilidad con `endpoints_compatible` (tag del Hub) y con el ecosistema GGUF (llama.cpp, Ollama y derivados).
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados en la informacion disponible.
- Capacidades multilingues: solo consta ingles (`en`); no se documentan otros idiomas.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: la variante i1-Q4_K_M (36,1 GB) o i1-Q4_K_S (34,8 GB) permite ejecutar un MoE de gran tamano con activacion de 3B en GPUs de 48 GB o, con offload parcial a CPU, en GPUs de 24 GB mediante llama.cpp.
- Servidores de bajo coste con multiples usuarios: al activar solo una fraccion de los parametros por token, el modelo puede servir peticiones concurrentes con throughput mayor que un modelo denso del mismo tamano total, usando vLLM o llama.cpp server con el GGUF.
- Prototipado rapido de aplicaciones conversacionales: la variante i1-Q4_0 (32,2 GB) o i1-IQ4_XS (31,1 GB) reduce el tiempo de carga y el espacio en disco para entornos de desarrollo donde la latencia importa mas que la calidad maxima.
- Despliegue en entornos con memoria muy restringida: las variantes IQ2_XXS (21,9 GB) e IQ2_XS (22,9 GB) permiten ejecutar el modelo en GPUs de 24 GB, aceptando perdida de calidad a cambio de viabilidad.
- Tareas de vision en local: usando los archivos mmproj del repositorio estatico junto con el GGUF, se puede construir un asistente multimodal que procese imagenes sin enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: el archivo imatrix (0,5 GB) y el rango completo de cuantizaciones permiten medir el impacto de cada nivel de compresion sobre las tareas del usuario antes de fijar una variante en produccion.
- Fine-tuning o adaptacion ligera sobre el checkpoint QAT: al estar bajo Apache 2.0 y en formato transformers el modelo base, se puede partir de el para ajustes especificos y despues recuantizar con el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un grafico externo de ikawrakow sobre calidad relativa de tipos de cuantizacion (perplejidad) y una referencia a las notas de Artefact2, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead de contexto. Orientativamente: 20-25 GB para IQ1/IQ2, 26-31 GB para IQ3/Q3, 31-36 GB para IQ4/Q4, y 36-40 GB para Q4_K_M con contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para las variantes Q4_K_M y Q4_K_S; RTX 4090 (24 GB) solo para las variantes IQ2 y, con offload parcial a CPU, para IQ3.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con las cuantizaciones IQ2_XXS a IQ2_M (21,9-24,1 GB) y con offload parcial en cuantizaciones mayores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de VRAM suficiente (el checkpoint QAT completo ocupa del orden de 40-55 GB en funcion de la precision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con 3B parametros activos, se espera un throughput por token superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la ficha.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4_0-QAT (i1-GGUF) | 55,5B (metadatos) / 3B activos | no disponible | Apache 2.0 | GGUF (i1, imatrix) | QAT en Q4_0, destilacion on-policy, vision segun el autor |
| Checkpoint base `Tiiny/Qwen4-35B-A3B-Q4_0-QAT` | 55,5B / 3B activos | no disponible | Apache 2.0 | transformers | Fuente de las cuantizaciones; mismo entrenamiento QAT |
| Cuantizaciones estaticas `mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF` | 55,5B / 3B activos | no disponible | Apache 2.0 | GGUF (estaticas) | Incluye archivos mmproj para vision; sin imatrix |
| Otros MoE de la familia Qwen (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados para comparar |

No se han proporcionado modelos comparables con cifras de rendimiento, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 55.518.065.792 parametros, mientras que el nombre del modelo sugiere 35B totales con 3B activos. Conviene verificar el checkpoint base antes de dimensionar hardware.
- Calidad variable segun cuantizacion: el propio autor etiqueta las variantes IQ1 como "for the desperate" y Q2_K_S como "very low quality"; las cuantizaciones por debajo de IQ3 no son recomendables para produccion.
- El modelo esta entrenado en Q4_0: usar cuantizaciones distintas (IQ2, Q3, Q4_K_M) implica una doble cuantizacion respecto al entrenamiento QAT, con posible degradacion adicional no medida en la ficha.
- Idiomas: solo consta ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Vision: los archivos mmproj no estan en este repositorio sino en el estatico; sin ellos no hay capacidad multimodal.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Contexto: la longitud de contexto no esta especificada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Repositorio de 546,1 GB: descargar el conjunto completo es inviable en muchos entornos; conviene bajar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF
- Modelo base: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH (empresa del autor): https://www.nethype.de/
