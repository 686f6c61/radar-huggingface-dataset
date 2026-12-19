# mradermacher/Sage-Decision-1.5-9B-GGUF

## Resumen

Sage-Decision-1.5-9B-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-9B, un modelo multimodal de 8.953.803.264 parametros (aproximadamente 9B) orientado a toma de decisiones y prediccion estructurada. La cuantizacion ha sido realizada por mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face, y se distribuye bajo licencia Apache 2.0.

El modelo destaca por su enfoque especifico en tareas de decision-making y structured prediction, con soporte multimodal (incluye archivos mmproj para el proyector visual). Al estar disponible en GGUF, puede ejecutarse en hardware de consumo mediante llama.cpp y herramientas compatibles, lo que lo hace accesible para despliegues locales sin necesidad de GPUs de datacenter.

La relevancia actual radica en la combinacion de un modelo de ~9B con capacidades multimodales y especializacion en decisiones estructuradas, ofreciendo una alternativa ejecutable localmente frente a modelos propietarios para casos de uso donde la privacidad y el coste de inferencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo transformer, detalles no especificados en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para el proyector multimodal |
| Idiomas soportados | ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original esta en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base internlm/Sage-Decision-1.5-9B. Los tags indican que se trata de un modelo multimodal con capacidades de decision-making y structured prediction, lo que sugiere un transformer con un proyector multimodal (evidenciado por los archivos mmproj incluidos en la cuantizacion GGUF). El numero de parametros (8.953.803.264) corresponde a un modelo denso de aproximadamente 9B.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion realizada por mradermacher es de tipo estatico (static quants), y segun la model card no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en la model card).
- Toma de decisiones (decision-making), segun los tags del modelo.
- Prediccion estructurada (structured-prediction).
- Capacidades multimodales: el repositorio incluye archivos mmproj (proyector multimodal) en Q8_0 y f16, lo que indica soporte de entrada visual.
- Modo conversacional (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- No se especifica soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No se mencionan capacidades de audio ni modo "thinking".

## Casos de uso

- Toma de decisiones automatizada en entornos empresariales: el modelo puede evaluar opciones y emitir decisiones estructuradas en formato predecible, aprovechando su especializacion en structured prediction para integrarse en pipelines de automatizacion de procesos.
- Clasificacion y enrutamiento de solicitudes: con capacidad conversacional y de prediccion estructurada, puede clasificar tickets, correos o peticiones y asignarlos a la categoria o departamento correspondiente de forma local.
- Analisis de documentos con componente visual: gracias al proyector multimodal (mmproj), puede procesar imagenes junto con texto para extraer informacion y tomar decisiones sobre el contenido, por ejemplo en revision de formularios o capturas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en GGUF mediante llama.cpp, puede correr en infraestructura propia sin enviar datos a servicios externos, adecuado para sectores regulados.
- Prototipado rapido en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (5,5-5,8 GB) permiten ejecutar el modelo en GPUs de consumo como una RTX 4090 o incluso en equipos con 8 GB de VRAM en cuantizaciones bajas.
- Evaluacion comparativa de modelos de decision: investigadores pueden desplegar localmente el modelo para comparar su comportamiento en tareas de decision estructurada frente a alternativas, con coste de inferencia minimo.
- Generacion asistida en aplicaciones de escritorio: integrable en herramientas locales que requieran un asistente conversacional con capacidad de analisis de imagen y salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF):
  - Q2_K: ~4,0 GB
  - Q3_K_S: ~4,4 GB
  - Q3_K_M: ~4,8 GB
  - Q3_K_L: ~5,1 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_S: ~5,5 GB (recomendado por el autor como rapido)
  - Q4_K_M: ~5,8 GB (recomendado por el autor como rapido)
  - Q5_K_S: ~6,4 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
  - Proyector multimodal: mmproj-Q8_0 (~0,7 GB) o mmproj-f16 (~1,0 GB)
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones Q4-Q5 caben en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090); Q8_0 y f16 requieren GPUs de 12-24 GB o superiores (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 6-8 GB o superiores; Q6_K y Q8_0 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF. No se menciona soporte especifico de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables explicitamente mencionados en la informacion proporcionada. La comparativa se limita a datos estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-Decision-1.5-9B-GGUF | ~9B | no disponible | Apache 2.0 | GGUF | Multimodal, decision-making, structured prediction |
| internlm/Sage-Decision-1.5-9B (base) | ~9B | no disponible | Apache 2.0 | transformers | Modelo original sin cuantizar |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo, existe riesgo, pero no hay evaluaciones publicadas en la informacion disponible.
- Limitaciones de contexto o idioma: el unico idioma declarado es ingles; la longitud de contexto no esta especificada, lo que impide valorar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, deben revisarse las condiciones del modelo base original.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio rapido/calidad. No hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar la calidad en comparacion con cuantizaciones ponderadas. La falta de datos de benchmarks y de contexto limita la evaluacion rigurosa antes de desplegar en produccion. El modelo esta especializado en decision-making y structured prediction, por lo que su rendimiento en tareas generales de generacion podria ser inferior a modelos generalistas del mismo tamano.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Sage-Decision-1.5-9B-GGUF
- Modelo base original: https://huggingface.co/internlm/Sage-Decision-1.5-9B
- Pagina de vision general y descargas del autor: https://hf.tst.eu/model#Sage-Decision-1.5-9B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
