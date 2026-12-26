# mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF

## Resumen

Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF es una coleccion de cuantizaciones GGUF con imatrix generadas por mradermacher a partir del modelo SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16. El modelo subyacente es un Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token (35B-A3B), derivado mediante fusion (merge) y transplante de deltas sobre Qwen4, segun las etiquetas de la model card. El paquete cubre todo el abanico de niveles de cuantizacion para inferencia local en CPU y GPU, desde IQ1_S (20,1 GB) hasta Q6_K, y conserva los archivos mmproj en el repositorio estatico para el modo vision.

La relevancia practica de esta ficha reside en que el MoE subyacente activa solo una fraccion de sus parametros, lo que combina capacidad de 35B con coste de inferencia cercano al de un modelo de 3B activos. Existen ademas etiquetas de "token-efficient", "thinkingcap" (modo de razonamiento), "coding" y "multimodal", lo que situa al modelo en el segmento de agentes, generacion de codigo y asistencia multimodal con despliegue local.

Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos y un tamano de repositorio de 687,6 GB, coherente con los multiples archivos GGUF y el imatrix incluidos. La licencia es Apache 2.0 y el idioma declarado en la model card es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen4 (etiqueta qwen4_moe) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; 35.000 millones segun el nombre del modelo (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL, Q4_1, IQ3_XXS/IQ3_XS/IQ3_S variables; version estatica aparte |
| Idiomas soportados | Ingles (campo language de la model card); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) y BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts basado en Qwen4, con 35B de parametros totales y 3B activos por token, segun la nomenclatura 35B-A3B y la etiqueta qwen4_moe. La model card incluye las etiquetas "merge" y "delta-transplant", lo que indica que el modelo se obtuvo combinando pesos o transplante de deltas sobre un modelo Qwen4, y las etiquetas "thinkingcap" y "unbound" apuntan a una variante con modo de razonamiento y sin restricciones de alineamiento estandar. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otros ajustes.

La contribucion de mradermacher se limita a la cuantizacion: genera archivos GGUF con calibracion imatrix (calculada con el propio modelo o con un corpus de calibracion) a partir de los pesos BF16 del modelo base. El repositorio mantiene los archivos mmproj en el repositorio estatico, de modo que el modelo puede operarse en modo vision con llama.cpp y sus clientes compatibles. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Modo de razonamiento (etiquetas think) segun la etiqueta "thinkingcap".
- Generacion de codigo, segun la etiqueta "coding".
- Capacidad multimodal (vision) con archivos mmproj en el repositorio estatico.
- Eficiencia de tokens declarada ("token-efficient"), adecuada para contextos de agente.
- Fusion y transplante de deltas en el modelo base (etiquetas "merge", "delta-transplant").
- Compatibilidad con endpoints (tag endpoints_compatible), es decir, puede servirse mediante APIs compatibles con OpenAI o similares.
- No se documentan explicitamente tool calling, function calling ni soporte de audio.

## Casos de uso

- Asistente de codigo local: el MoE activa solo 3B parametros, por lo que un Q4_K_M de 35 GB aprox. puede ejecutarse en una GPU de 24 GB con offloading parcial o en dos GPU de consumo, permitiendo autocompletado y explicacion de codigo sin dependencia de nube.
- Agente conversacional autoalojado: la combinacion de modo de razonamiento, etiqueta token-efficient y compatibilidad con endpoints permite desplegar un agente multi-paso en infraestructura propia que gestiona tareas encadenadas.
- Analisis de imagenes con instrucciones: usando los mmproj del repositorio estatico en llama.cpp, el modelo puede describir capturas, extraer texto de imagenes y generar respuestas combinando vision y texto.
- Prototipado de investigacion en cuantizacion: los archivos i1-IQ2/IQ3/IQ4 permiten estudiar la degradacion de calidad del modelo en distintos anchos de bits sin entrenar, algo relevante para quienes evaluan tecnicas de compresion.
- Asistencia tecnica en entornos aislados: al tener licencia Apache 2.0 y pesos descargables, se puede desplegar en redes air-gapped para soporte interno de desarrolladores con documentacion sensible.
- Evaluacion de modelos de razonamiento: el modo "thinkingcap" permite comparar trazas de razonamiento frente a variantes sin modo think en tareas de matematicas y logica.
- Educacion y demostraciones: la amplia coleccion de cuantizaciones (de 20 GB a Q6_K) facilita ejecutar el modelo en portatiles y estaciones de trabajo modestas para talleres y sesiones formativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S 20,1 GB; IQ2_XXS 22,2 GB; Q3_K_S 27,9 GB; Q4_K_S 35,3 GB; Q4_K_M en el entorno de 38 GB; Q6_K por encima de 50 GB (valores tomados de los tamano/GB de los archivos listados).
- En GPU consumer: los archivos IQ1/IQ2 caben en una GPU de 24 GB (RTX 4090, RTX 5090, RX 7900 XTX) con margen para contexto; Q4_K_S 35,3 GB requiere offloading parcial o dos GPU de 24 GB.
- GPU profesionales recomendadas: A100 80 GB, H100 80 GB y H200 para cuantizaciones Q5/Q6 y contexto largo.
- Despliegue: llama.cpp, llama-cpp-python, Ollama y clientes GGUF compatibles; para el modo vision se necesita el mmproj del repositorio estatico. vLLM y TGI no son compatibles directamente con GGUF i1 sin conversion a safetensors BF16 del modelo base.
- Latencia y throughput estimados: no disponibles; el coste por token esta dominado por los 3B parametros activos del MoE, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF | 35B total, 3B activos | no disponible | Apache 2.0 | GGUF imatrix (este repo) | sin benchmarks publicados |
| SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16 | 35B total, 3B activos | no disponible | Apache 2.0 | BF16 en Hugging Face | sin benchmarks publicados |
| mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF | 35B total, 3B activos | no disponible | Apache 2.0 | GGUF estatico (incluye mmproj) | sin benchmarks publicados |
| Qwen4 MoE 35B-A3B original | 35B total, 3B activos | no disponible en la busqueda | Apache 2.0 (familia Qwen) | Hugging Face | no disponible en la informacion proporcionada |

Las alternativas directas son el modelo base BF16 de SharkQuant y la version estatica de cuantizaciones del propio mradermacher; no se dispone de datos comparativos de rendimiento con otros MoE de tamano similar.

## Limitaciones y advertencias

- Modelo derivado por merge y transplante de deltas: no es un entrenamiento completo, por lo que conviene validar calidad y coherencia en el dominio de uso.
- Riesgo de alucinacion tipico de modelos de lenguaje; el modo de razonamiento puede producir trazas erroneas que parecen coherentes.
- Idioma declarado unicamente ingles; el rendimiento en castellano probablemente sea inferior y no hay evaluacion publicada.
- La etiqueta "unbound" sugiere un modelo sin las restricciones de alineamiento habituales; conviene revisar el comportamiento en produccion y aplicar filtros.
- No se publican datos de contexto maximo, por lo que no se garantiza soporte de ventanas largas en agentes.
- Licencia Apache 2.0 permite uso comercial, pero las etiquetas de "unbound" y la procedencia via merge exigen comprobar las obligaciones de la licencia del modelo base original.
- Las cuantizaciones IQ1/IQ2/Q2_K_S tienen calidad reducida (indicaciones del autor: "for the desperate", "very low quality"); no son aptas para produccion.
- El tamano de repositorio (687,6 GB) y la cantidad de archivos pueden complicar la descarga y la gestion de disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Lista de descargas del autor: https://hf.tst.eu/model#Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
