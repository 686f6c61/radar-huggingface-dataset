# mradermacher/Nabu-27B-GGUF

## Resumen

Nabu-27B-GGUF es la version cuantizada en formato GGUF del modelo Nabu-27B, desarrollado por uncharted-intelligence y cuantizado por mradermacher. El modelo base esta especializado en demostracion de teoremas en Lean 4 y matematicas formales, segun las etiquetas de la model card (lean4, theorem-proving, formal-mathematics). Se publica bajo licencia Apache 2.0 y con un tamano de parametros de 26.895.998.464 (aproximadamente 26,9 mil millones).

La relevancia practica de esta publicacion radica en que ofrece pesos GGUF listos para ejecutar en entornos locales con llama.cpp, Ollama y herramientas similares, sin necesidad de cargar el modelo base completo en precision original. El repositorio ocupa 172,7 GB e incluye once cuantizaciones estaticas (de Q2_K a Q8_0), con tamanos que van de 11,2 GB a 28,7 GB, lo que permite desplegar el modelo en hardware muy diverso.

No se dispone en la informacion proporcionada de datos sobre arquitectura interna, longitud de contexto, composicion del entrenamiento ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors/transformers en el modelo base |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura del modelo base Nabu-27B (transformer, MoE, hibrida u otra), ni el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica explicita es la orientacion del modelo: demostracion de teoremas en Lean 4 y matematicas formales.

En cuanto al proceso de cuantizacion, la model card documenta cuantizaciones estaticas generadas con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. El autor indica que no ofrecia por el momento cuantizaciones ponderadas o con imatrix, y que estas podrian publicarse bajo peticion en la seccion de discusiones de la comunidad.

## Capacidades

- Generacion de texto en ingles con orientacion conversacional (la libreria y la configuracion del Hub indican `transformers` y `conversational`).
- Demostracion de teoremas y razonamiento en matematicas formales con Lean 4, segun las etiquetas del modelo.
- Despliegue local mediante pesos GGUF compatibles con llama.cpp y entornos similares.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible, el modelo declara unicamente ingles.
- Capacidades especiales (modo razonamiento, vision, audio): no disponibles segun la informacion proporcionada.

## Casos de uso

- Asistencia en demostracion de teoremas Lean 4: generar borradores de pruebas formales y sugerir tacticas a partir de un estado de objetivos, aprovechando la especializacion declarada del modelo en `lean4` y `theorem-proving`.
- Revisión y reparacion de pruebas formales: dada una prueba que no compila, el modelo puede proponer correcciones o completar pasos intermedios, con un ciclo iterativo sobre el comprobador de Lean.
- Formalizacion de enunciados matematicos: convertir enunciados en lenguaje natural en definiciones y lemas escritos en Lean 4, como primer paso de un pipeline de formalizacion.
- Autocompletado en editores especializados: integrar el modelo GGUF via llama.cpp en un flujo de autocompletado de tacticas dentro de un IDE con soporte de Lean, usando cuantizaciones Q4_K_M o Q5_K_M para reducir latencia.
- Generacion de ejercicios y material didactico de logica y matematicas formales: producir problemas con soluciones verificables por Lean, lo que garantiza la correccion del resultado frente a la alucinacion tipica de modelos de texto libre.
- Evaluacion de hipotesis en entornos de investigacion: ejecutar el modelo en local sobre una estacion de trabajo con una cuantizacion Q4_K_S (15,7 GB) para prototipar pipelines de agentes de demostracion sin depender de APIs externas.
- Procesamiento por lotes de bibliotecas de lemas: con cuantizaciones Q8_0 (28,7 GB) en GPUs con suficiente VRAM, generar descripciones o pruebas auxiliares para repositorios grandes de Lean de forma reproducible y sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la cuantizacion (solo pesos; anadir KV cache y overhead): Q2_K ~11,2 GB, Q3_K_S ~12,2 GB, Q3_K_M ~13,6 GB, Q3_K_L ~14,9 GB, Q4_K_S ~15,7 GB, Q4_K_M ~16,9 GB, Q5_K_S ~18,8 GB, Q5_K_M ~19,5 GB, Q6_K ~22,2 GB, Q8_0 ~28,7 GB.
- GPUs recomendadas: no disponibles en la informacion proporcionada. Como referencia de encaje por VRAM, las cuantizaciones Q4_K_S y Q4_K_M (15,7-16,9 GB) caben en GPUs consumer de 24 GB (por ejemplo, RTX 4090) y en GPUs de 20 GB; Q8_0 (28,7 GB) requiere una GPU de 32 GB o superior o repartir capas entre varias GPUs.
- En consumer GPU: las cuantizaciones Q2_K a Q3_K_L (11,2-14,9 GB) caben en GPUs de 16 GB (por ejemplo, RTX 4060 Ti 16 GB o RTX 4080 con margen); Q4_K_S y Q4_K_M caben en GPUs de 24 GB.
- Opciones de despliegue: GGUF compatible con llama.cpp, Ollama y servidores que acepten GGUF; el modelo base se distribuye para `transformers` (safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables en la misma categoria (especializacion en Lean 4 y matematicas formales con tamano similar) ni de datos de rendimiento propios. Los datos de parametros, contexto, licencia y resultados de benchmarks de alternativas no estan disponibles en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| Nabu-27B-GGUF (mradermacher) | 26.895.998.464 | no disponible | Apache 2.0 | Hugging Face (GGUF) | no disponible |
| Nabu-27B (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles; no hay evidencia de soporte multilingue, incluido el castellano.
- Riesgo de alucinacion: como cualquier modelo generativo aplicado a matematicas formales, sus salidas deben verificarse con el comprobador de Lean 4; una prueba propuesta no es valida hasta que compila.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cuantizacion: las versiones de baja precision (Q2_K, Q3_K) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S, Q4_K_M u Q8_0 para un mejor equilibrio. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.
- Contexto: la longitud de contexto no se documenta, por lo que no puede asumirse una ventana amplia en pipelines con prompts largos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base (uncharted-intelligence/Nabu-27B) para usos derivados.
- Adopcion: el repositorio registraba 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion comunitaria.
- Repositorio grande (172,7 GB): la descarga completa requiere planificacion de almacenamiento; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Modelo cuantizado GGUF: https://huggingface.co/mradermacher/Nabu-27B-GGUF
- Modelo base: https://huggingface.co/uncharted-intelligence/Nabu-27B
- Listado y descarga facilitada de cuantizaciones: https://hf.tst.eu/model#Nabu-27B-GGUF
- Peticiones y preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del colaborador citado: https://huggingface.co/nicoboss
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
