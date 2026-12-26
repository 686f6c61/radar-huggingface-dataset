# mradermacher/Poro-3-35B-A3B-GGUF

## Resumen

Poro-3-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por LumiOpen, distribuido en formato GGUF por mradermacher. Con 34.660.610.688 parametros totales, el sufijo A3B indica que activa aproximadamente 3.000 millones de parametros por token, lo que lo hace considerablemente mas eficiente en inferencia que un modelo denso del mismo tamano. Esta orientado a tareas de razonamiento y ha sido entrenado con tecnicas de aprendizaje por refuerzo (reinforcement learning).

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF estaticas de un modelo MoE grande para ejecucion local con llama.cpp y herramientas compatibles, algo critico cuando el modelo original en precision completa requiere recursos considerables. El repositorio incluye cuantizaciones desde Q2_K (13,1 GB) hasta Q8_0 (37,0 GB), ademas de ficheros mmproj para suplemento multimodal, lo que permite desplegar el modelo en un rango amplio de hardware.

El modelo soporta ingles y finlandes, se distribuye bajo licencia Apache 2.0 y esta etiquetado como conversacional, compatible con endpoints y con capacidades de razonamiento reforzado. Su ventana de contexto y detalles internos de arquitectura no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3.000 millones (segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; weihgted/imatrix en el repo i1-GGUF |
| Idiomas soportados | ingles, finlandes |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 34.660.610.688 parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. Esta configuracion permite mantener la capacidad de un modelo grande mientras se limita el coste computacional por inferencia a la fraccion de expertos activados en cada paso. Las etiquetas del modelo indican entrenamiento con tecnicas de aprendizaje por refuerzo (reinforcement-learning) orientadas al razonamiento.

Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO y las innovaciones tecnicas concretas de atencion no estan disponibles en la informacion proporcionada. El modelo base es LumiOpen/Poro-3-35B-A3B, del que esta publicacion es una cuantizacion estatica en GGUF realizada por mradermacher.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento avanzado, reforzado mediante tecnicas de reinforcement learning.
- Capacidades multimodales segun la presencia de los ficheros mmproj (Q8_0 y f16) en el repositorio; el alcance exacto (vision, audio u otro) no esta detallado.
- Soporte multilingue en ingles y finlandes.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Codigo, matematicas y tool calling: no documentados explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento local en servidor de desarrollo: el modelo se puede ejecutar con llama.cpp usando las cuantizaciones Q4_K_M (21,3 GB) o Q5_K_M (24,8 GB) en una GPU con 24-32 GB de VRAM, adecuado para tareas de razonamiento sin depender de APIs externas.
- Asistentes conversacionales en finlandes o ingles: los dos idiomas soportados hacen que el modelo sea util para productos orientados a mercados finlandeses o anglosajones, con cuantizaciones Q4_K_S como opcion rapida.
- Prototipado de agentes y flujos con refuerzo: las etiquetas de reasoning y reinforcement-learning indican que el modelo esta disenhado para tareas de razonamiento multi-paso, util en entornos de investigacion.
- Despliegue con endpoints compatibles: la etiqueta endpoints_compatible facilita integrar el modelo en infraestructuras que exponen una API de tipo OpenAI, usando los GGUF como backend.
- Aplicaciones multimodales: los ficheros mmproj permiten activar el suplemento multimodal en llama.cpp para tareas que combinen texto e imagen (si el modelo base lo soporta; el alcance no esta documentado).
- Evaluacion de cuantizaciones en investigacion: el repositorio cubre un rango amplio de tipos de cuantizacion (desde Q2_K hasta Q8_0), lo que permite comparar calidad frente a tamanio en experimentos controlados.
- Ejecucion en hardware consumer: las cuantizaciones Q2_K (13,1 GB) y Q3_K_S (15,3 GB) permiten explorar el modelo en configuraciones con 16-24 GB de memoria, aunque con degradacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13 GB con Q2_K, 20 GB con Q4_K_S, 21,3 GB con Q4_K_M, 24,8 GB con Q5_K_M, 28,6 GB con Q6_K y 37,0 GB con Q8_0. La activacion de solo aproximadamente 3.000 millones de parametros por token reduce la demanda de computo aunque el modelo completo deba residir en memoria.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 4090 (24 GB) cubre Q4_K_M; A100 (40/80 GB) o H100 permiten Q8_0 con margen sobrado. Para Q2_K y Q3_K_S, GPU con 16 GB o superiores.
- Cabe en GPU consumer: si, en RTX 4090 con Q4_K_M, y en tarjetas de 16-24 GB con cuantizaciones Q2_K a Q3_K_L, con las perdidas de calidad asociadas a esas cuantizaciones.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama mediante importacion de GGUF, y backends compatibles con endpoints. vLLM y TGI no estan confirmados para GGUF, aunque el modelo base en transformers podria usarse con vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Poro-3-35B-A3B (GGUF) | 34,66 GB | aprox. 3.000 M | no disponible | Apache 2.0 | GGUF, transformers |
| LumiOpen/Poro-3-35B-A3B | 34,66 GB | aprox. 3.000 M | no disponible | Apache 2.0 | transformers |
| Modelos MoE comparables (p. ej. Mixtral 8x7B, Qwen MoE) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otras comparativas documentadas en la informacion proporcionada; la unica referencia directa es el modelo base, del que este repositorio es una cuantizacion.

## Limitaciones y advertencias

- Sesgos: no documentados; al entrenarse en ingles y finlandes, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; los idiomas soportados se limitan a ingles y finlandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base LumiOpen/Poro-3-35B-A3B.
- Caveats de produccion: las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; Q3_K_M esta marcado como "lower quality" en la model card. El repositorio ocupa 238,9 GB, y los ficheros GGUF de mayor tamano requieren descargas grandes. La multimodalidad solo esta disponible si el modelo base la soporta y si se cargan los ficheros mmproj.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Poro-3-35B-A3B-GGUF
- Modelo base: https://huggingface.co/LumiOpen/Poro-3-35B-A3B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Poro-3-35B-A3B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Poro-3-35B-A3B-GGUF
- Guia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
