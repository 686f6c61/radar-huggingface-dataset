# mradermacher/ZGCM-1.5-27B-GGUF

## Resumen

ZGCM-1.5-27B-GGUF es la version cuantizada en formato GGUF del modelo ZGCM-1.5-27B, publicado por el usuario mradermacher a partir de los pesos originales del repositorio zgcagi/ZGCM-1.5-27B. Se trata de una conversion estatica orientada a inferencia local, con un conjunto de cuantizaciones que abarca desde Q2_K hasta Q8_0 e incluye variantes IQ4_XS y f16. El modelo original cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones), lo que lo situa en la franja de modelos densos de tamano medio-grande.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~27B en hardware de consumo o en servidores con GPU unica mediante llama.cpp y ecosistemas compatibles, sin necesidad de disponer de los pesos completos en precision original. El repositorio ocupa 56,9 GB, lo que refleja la suma de todas las variantes de cuantizacion incluidas.

No se dispone de informacion sobre la arquitectura interna del modelo base, el proceso de entrenamiento, los idiomas soportados ni la licencia en la informacion proporcionada. La model card del repositorio cuantizado se limita a declarar que se trata de cuantizaciones estaticas del modelo original y a listar las variantes generadas, sin aportar detalles tecnicos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (origen en safetensors) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base ZGCM-1.5-27B en los datos disponibles. El recuento de parametros (26,9B) es compatible con un transformer denso, pero no se confirma ni el tipo de atencion, ni si emplea mezcla de expertos, ni detalles sobre capas, dimensiones ocultas o vocabulario.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones multilingues), ni sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO. La unica informacion tecnica concreta del repositorio es la relativa al proceso de cuantizacion: se indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversion desde pesos Hugging Face con cuantizacion de tensores de salida. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica que el modelo esta orientado a dialogos, aunque no se detalla el formato de prompt.
- Razonamiento y generacion general: por el tamano (27B) es plausible que cubra tareas de comprension y generacion, pero no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el formato GGUF es apto para despliegue en plataformas de inferencia compatibles.

## Casos de uso

- Asistente conversacional local: al estar en GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en una maquina de sobremesa con GPU de 24 GB usando cuantizaciones Q4_K_M o inferiores, ofreciendo un chatbot privado sin dependencia de la nube.
- Prototipado de aplicaciones de chat: el tag `conversational` y la disponibilidad de multiples cuantizaciones permiten iterar rapidamente en el desarrollo de interfaces conversacionales antes de decidir si se escala a un modelo mayor.
- Despliegue en servidores con GPU unica: las variantes Q5_K_M, Q6_K y Q8_0 caben en GPUs de 48 GB (A6000, L40S) y permiten servir el modelo con vLLM o llama.cpp server para cargas moderadas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta Q8_0, lo que facilita estudios internos sobre la perdida de calidad frente al ahorro de VRAM en un modelo de 27B.
- Procesamiento de texto por lotes en local: tareas de resumen, reescritura o clasificacion sobre documentos pueden ejecutarse en estaciones de trabajo sin enviar datos a terceros, siempre que se valide la calidad del modelo base.
- Educacion e investigacion: sirve como caso de estudio de conversion HF a GGUF y de gestion de un catalogo amplio de cuantizaciones para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K: ~10-12 GB
  - Q3_K_M: ~14-16 GB
  - Q4_K_M: ~17-19 GB
  - Q5_K_M: ~20-22 GB
  - Q6_K: ~23-25 GB
  - Q8_0: ~29-31 GB
  - f16: ~54-56 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4; A6000 o L40S (48 GB) para Q6_K y Q8_0; A100 80 GB o H100 para f16 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, solo Q2_K/Q3_K_S con contexto reducido) y GPUs AMD equivalentes con suficiente VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI requieren conversion o soporte GGUF y no estan confirmados para este modelo.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparacion fiable con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial es imprescindible consultar el repositorio original zgcagi/ZGCM-1.5-27B.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; no se puede garantizar un comportamiento alineado en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; sin benchmarks publicados no es posible cuantificarlo.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable en modelos de este tamano; se recomienda Q4_K_M o superior para uso real.
- El contexto maximo no esta documentado; no se debe asumir una ventana larga sin verificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- La fecha de creacion indicada (2026-12-10) resulta anomala y conviene verificarla en la pagina del repositorio.
- Al ser una conversion de terceros, pueden existir diferencias con los pesos originales; conviene contrastar con el repositorio fuente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ZGCM-1.5-27B-GGUF
- Modelo original: https://huggingface.co/zgcagi/ZGCM-1.5-27B
