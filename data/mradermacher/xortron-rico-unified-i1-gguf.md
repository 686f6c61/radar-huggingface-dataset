# mradermacher/XORTRON-RICO-UNIFIED-i1-GGUF

## Resumen

XORTRON-RICO-UNIFIED-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo XORTRON-RICO-UNIFIED, publicadas por el usuario mradermacher. El repositorio no entrena un modelo nuevo: redistribuye pesos cuantizados del modelo original de darkc0de/XORTRON-RICO-UNIFIED, generados con calibracion por imatrix y pesos ponderados, lo que permite ejecutar el modelo en hardware con recursos limitados mediante llama.cpp y derivados.

El modelo subyacente tiene 27.320.697.856 parametros segun los metadatos del Hub (aproximadamente 27,3 mil millones), lo que lo situa en la categoria de modelos medianos-grandes con arquitectura transformer densa, si bien la model card no detalla la arquitectura. El repositorio ocupa 82,6 GB e incluye 24 variantes de cuantizacion distintas, desde IQ1_S e IQ1_M hasta Q6_K, lo que cubre un rango muy amplio de compromisos entre calidad y consumo de memoria.

Su relevancia practica radica en que facilita la ejecucion local del modelo en GPU de consumo y en servidores modestos, con opciones tan comprimidas como IQ1_S o Q2_K para entornos muy restringidos y variantes Q4_K_M, Q5_K_M o Q6_K para despliegues con mayor presupuesto de VRAM. La informacion disponible sobre licencia, idiomas y benchmarks es muy limitada y se indica explicitamente en cada apartado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la model card) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, Q4_NL (small-IQ4_NL), Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (convertido desde Hugging Face, segun `convert_type: hf`), safetensors no confirmado en este repo |

## Arquitectura y entrenamiento

La model card del repositorio no aporta informacion sobre la arquitectura interna, el numero de capas, la dimension de los embeddings, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Los unicos metadatos tecnicos disponibles de la cuantizacion son `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que los pesos se generaron a partir del checkpoint original de darkc0de/XORTRON-RICO-UNIFIED en formato Hugging Face.

El proceso de cuantizacion se realizo con pesos ponderados mediante imatrix (`weighted/imatrix quants`), lo que implica que se uso una matriz de importancia calculada con un dataset de calibracion para mejorar la fidelidad de las cuantizaciones de baja precision. No se especifica que dataset de calibracion se utilizo ni si hubo ajuste por RLHF, DPO o SFT en el modelo original. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto de caracter conversacional, segun la etiqueta «conversational» del repositorio y la etiqueta interna `nicoboss`.
- Ejecucion local mediante llama.cpp y runtimes compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta «endpoints_compatible» del Hub).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas soportados.

## Casos de uso

- Inferencia conversacional local en estacion de trabajo con GPU de consumo: emplear la cuantizacion Q4_K_M con llama.cpp o Ollama para mantener un equilibrio razonable entre calidad y consumo de VRAM (en torno a 16-17 GB para 27,3 B en Q4).
- Despliegue en servidores con VRAM limitada: usar las variantes IQ3_S, IQ3_M o Q2_K para reducir el consumo por debajo de los 12 GB y ejecutar el modelo en una unica GPU RTX 4090 o similar.
- Experimentacion en portatiles con GPU integrada o sin GPU: emplear IQ2_S, IQ2_M o IQ1_S y descargar capas a la CPU para hacer inferencia lenta pero funcional en entornos de investigacion sin infraestructura dedicada.
- Pipelines con API compatible OpenAI: aprovechar la etiqueta endpoints_compatible para integrar el modelo en servidores que exponen endpoints compatibles (por ejemplo, llama.cpp server o vLLM con soporte GGUF) y consumirlo desde aplicaciones existentes sin reescribir el codigo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes, lo que permite medir la degradacion de perplejidad y calidad entre IQ1_S y Q6_K con un mismo modelo base.
- Prototipado de chatbots internos o asistentes de documentacion: usar Q5_K_M o Q6_K cuando se disponga de 24-32 GB de VRAM para maximizar la fidelidad respecto al modelo original en tareas de conversacion multi-turno.
- Preparacion de datasets de investigacion sobre eficiencia de cuantizaciones imatrix: usar las variantes IQ1/IQ2/IQ3 para analizar el comportamiento de tecnicas de cuantizacion de muy baja precision en modelos de ~27 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (27,3 B en GGUF, sin overhead de contexto):
  - Q6_K: aproximadamente 22-23 GB.
  - Q5_K_M: aproximadamente 19-20 GB.
  - Q4_K_M y Q4_K_S: aproximadamente 16-17 GB.
  - Q3_K_M y Q3_K_L: aproximadamente 13-14 GB.
  - Q2_K: aproximadamente 10-11 GB.
  - IQ1_S e IQ1_M: aproximadamente 6-8 GB (con perdida notable de calidad esperada).
- GPUs recomendadas: A100 40/80 GB o H100 para Q5/Q6 con contexto largo; RTX 4090 (24 GB) para Q4_K_M en contexto moderado; RTX 3090/4080 (16-24 GB) para Q3/Q4; GPUs de 8-12 GB para IQ1/IQ2/IQ3 en contextos cortos.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o inferiores en RTX 4090/3090; las variantes IQ1 a IQ3 pueden caber en GPUs de 8 a 12 GB.
- Opciones de despliegue: llama.cpp, Ollama (via importacion de GGUF), llama-cpp-python, servidores compatibles con endpoints OpenAI, vLLM solo si soporta GGUF en la version usada.
- Latencia y throughput estimados: no disponibles; el repositorio no publica mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye benchmarks ni datos de comparacion con alternativas de la misma categoria. Como referencia de tamano, los modelos con ~27 B de parametros son comparables en memoria a la familia Mistral Small o Qwen2.5-32B, pero no se dispone de datos de rendimiento publicados en este repositorio para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; el uso comercial queda sin garantia hasta consultar la licencia del modelo original darkc0de/XORTRON-RICO-UNIFIED.
- No se declaran idiomas soportados; no puede asumirse un rendimiento fiable en castellano u otros idiomas distintos del ingles sin evaluacion previa.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_S, IQ2_XXS, IQ2_XS, Q2_K_S) degradan la calidad de forma notable y no deberian usarse en produccion sin evaluacion especifica.
- No hay informacion sobre sesgos, tasas de alucinacion o comportamientos de seguridad del modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica muy baja validacion comunitaria; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La cifra de parametros proviene de los metadatos del Hub (27.320.697.856); el tamanio del repo (82,6 GB) corresponde al conjunto de 24 cuantizaciones, no a una sola.
- No se documenta el dataset de calibracion empleado para las matrices de importancia (imatrix), lo que limita la reproducibilidad de las cuantizaciones.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/XORTRON-RICO-UNIFIED-i1-GGUF
- Modelo original: https://huggingface.co/darkc0de/XORTRON-RICO-UNIFIED
- Perfil del cuantizador: https://huggingface.co/mradermacher
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
