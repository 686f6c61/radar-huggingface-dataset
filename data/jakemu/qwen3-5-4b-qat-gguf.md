# Jakemu/Qwen3.5-4B-QAT-GGUF

## Resumen

Jakemu/Qwen3.5-4B-QAT-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen/Qwen3.5-4B, realizada mediante quantization-aware training (QAT) sobre una base Q4_K_M. El autor, Jakemu, parte de la conversion oficial de ggml-org y sustituye las matrices de feed-forward y la matriz de embeddings compartida por pesos entrenados con GPTQ y un estimador straight-through, manteniendo las proyecciones de atencion y de espacio de estados en su valor original Q8_0. El resultado ocupa 3.032.091.584 bytes (aproximadamente 3 GB) y conserva tokenizer, plantilla de chat, formas de tensor y tipos de almacenamiento del modelo original.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion QAT reproducible para modelos de 4.205.751.296 parametros ejecutables en llama.cpp, con una perdida de fidelidad respecto al profesor BF16 medida en un KL medio de 0,023961 y una perplejidad de 6,364 frente a 6,300 del profesor. No es un modelo nuevo: es una variante cuantizada de Qwen3.5-4B, distribuida bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones de espacio de estados (state-space projections), 32 bloques; no se detalla la configuracion completa |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (QAT en 31 bloques, GPTQ en 1); proyecciones de atencion y state-space en Q8_0 |
| Idiomas soportados | no disponible (el entrenamiento QAT uso C4 en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 3.032.091.584 bytes |
| SHA-256 | `726b05814bb4e1ed3094efd737245c1581f0c2b9073f677c1762d87f595798cd` |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-4B original: 32 bloques con proyecciones de atencion y de espacio de estados que permanecen en Q8_0, mientras que las 96 matrices de feed-forward (tres por bloque) y la matriz de embedding/salida compartida se recuantizan. El proceso de QAT parte del profesor en BF16 y del punto de inicio Q4_K_M, ambos de la misma revision de ggml-org. La matriz de embedding ligada se cuantiza con GPTQ sobre la rejilla Q4_K; para cada bloque, las tres matrices FFN se inicializan con GPTQ y se entrenan con un estimador straight-through y escalas y minimos de bloque fijos. La funcion de perdida por capa mide la diferencia cuadratica relativa entre las salidas del bloque estudiante y del profesor, y un split de validacion retenido selecciona el candidato de menor error en cada capa.

El entrenamiento se ejecuto en una NVIDIA L4 con 400 pasos de optimizador por bloque, tamano de lote 8 y longitud de secuencia 512. Se uso Adam con tasa de aprendizaje maxima de 0,005 en pasos de cuantizacion, 20 pasos de calentamiento y decaimiento lineal. Las secuencias de 512 tokens se barajaron con semilla 0 y las ultimas 32 se reservaron para validacion. El conjunto de datos combino 192 secuencias de shards de validacion de C4 en ingles y 192 en coreano, 96 de archivos fuente de llama.cpp (MIT) y 32 del split de entrenamiento principal de GSM8K (MIT). WikiText se excluyo del entrenamiento. El entrenamiento selecciono pesos QAT en 31 bloques y conservo la inicializacion GPTQ en 1; el archivo resultante tiene el mismo tamano que el Q4_K_M de partida.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas basicas: el entrenamiento QAT incluyo muestras de GSM8K, aunque la model card no certifica mejoras generales en razonamiento.
- Generacion de codigo: se incluyeron 96 secuencias de archivos fuente de llama.cpp en el dataset de calibracion.
- Capacidades multilingues limitadas: el calibrado cubre ingles y coreano; no hay evaluacion de calidad multilingue.
- No incluye proyector de vision ni cabeza de prediccion multi-token, segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y ejecucion con llama.cpp.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: el archivo de 3 GB cabe en tarjetas con 8 GB de VRAM o mas y se ejecuta con `llama-cli` o `llama-server`, lo que permite prototipar asistentes conversacionales sin infraestructura en la nube.
- Servicio de chat de baja latencia en una unica NVIDIA L4: el autor midio 72,28 tokens/s en decodificacion nativa CUDA y 63,32 tokens/s con el profiler de llama.cpp, cifras adecuadas para atencion al cliente automatizada con respuestas cortas.
- Generacion asistida de codigo en entornos con recursos limitados: el modelo fue calibrado con codigo fuente real de llama.cpp y puede integrarse en editores o scripts de revision local.
- Evaluacion de pipelines de cuantizacion: el repositorio sirve como referencia reproducible de QAT con GPTQ y straight-through estimator para investigadores que quieran replicar el metodo en otros modelos de 4B.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido de 3 GB con licencia Apache 2.0, puede distribuirse en infraestructura sin conexion externa.
- Tareas de resolucion de problemas matematicos sencillos en lotes: la inclusion de GSM8K en el calibrado sugiere un comportamiento razonable en aritmetica de varios pasos, aunque requiere validacion propia.
- Benchmarking de fidelidad de cuantizacion: las metricas de KL, acuerdo top-1 y perplejidad permiten comparar variantes Q4_K_M de Qwen3.5-4B frente al profesor BF16.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA L4, sobre la segunda mitad de cuatro fragmentos de 1.024 tokens de WikiText-2 raw validation (2.044 predicciones de siguiente token), con referencia generada por llama.cpp desde el GGUF BF16:

| Metrica | Resultado |
|---|---:|
| KL medio respecto al profesor | 0,023961 |
| Acuerdo top-1 con el profesor | 93,54 % |
| Perplejidad | 6,364 |
| Perplejidad del profesor | 6,300 |
| Decodificacion nativa CUDA | 72,28 tokens/s |
| Decodificacion con profiler de llama.cpp | 63,32 tokens/s |

La medicion de velocidad nativa uso una entrada de 2.048 tokens, lote 1 y 256 pasos de decodificacion greedy, excluyendo el procesamiento del prompt y promediando dos ejecuciones. El profiler de llama.cpp uso 8 pasos de calentamiento seguidos de 256 pasos teacher-forced con argmax en CPU, tambien promediados sobre dos ejecuciones. No se midio throughput en Jetson ni Raspberry Pi.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para los pesos en Q4_K_M; con overhead de contexto y buffers de llama.cpp, entre 4 y 6 GB para ventanas de 2.048 a 4.096 tokens.
- GPU recomendadas: NVIDIA L4 (medida por el autor), A100, H100 o RTX 4090 para mayor throughput; cualquier GPU con al menos 6-8 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, 3070, 4060 Ti, 4070 y superiores).
- Opciones de despliegue: llama.cpp (requiere un build con soporte para Qwen3.5; el autor uso el commit `a4d4f2f`), `llama-cli` y `llama-server`; no se mencionan otras herramientas como vLLM, Ollama o TGI.
- Latencia y throughput: 72,28 tokens/s en decodificacion nativa CUDA y 63,32 tokens/s con el profiler de llama.cpp en una NVIDIA L4, con lote 1 y 256 pasos greedy.
- Comando de ejemplo: `llama-cli -m Qwen3.5-4B-QAT-Q4_K_M.gguf -c 2048 -n 128 -p "Explain why the sky looks blue."`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakemu/Qwen3.5-4B-QAT-GGUF | 4.205.751.296 | no disponible | GGUF Q4_K_M | Apache 2.0 | Cuantizacion QAT comunitaria; KL 0,023961 y perplejidad 6,364 frente al profesor |
| Qwen/Qwen3.5-4B | 4.205.751.296 | no disponible | BF16 (original) | Apache 2.0 | Modelo base de referencia; perplejidad 6,300 en la misma evaluacion |
| ggml-org/Qwen3.5-4B-GGUF | no disponible | no disponible | GGUF | no disponible en la informacion | Conversion oficial usada como punto de partida Q4_K_M |
| Otras cuantizaciones Q4_K_M de Qwen3.5-4B | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card advierte que una muestra corta de validacion en ingles no permite establecer mejoras generales en razonamiento, calidad multilingue ni comportamiento en contextos largos.
- Los pesos QAT pueden alterar el texto generado respecto al modelo original; es necesario evaluar en la carga de trabajo concreta antes de desplegar.
- El calibrado solo cubre ingles y coreano, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion.
- Sesgos conocidos: no se han documentado sesgos en la informacion disponible; al derivar de Qwen3.5-4B hereda los del modelo base.
- El throughput depende del runtime, la longitud del prompt y el muestreo; las cifras publicadas corresponden a una L4 con procedimientos de medicion distintos entre si.
- No se midio rendimiento en dispositivos de borde como Jetson o Raspberry Pi.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y avisos de licencia; el autor indica que la cuantizacion es independiente y que el modelo original es de Qwen.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakemu/Qwen3.5-4B-QAT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversion GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF/tree/8d43d974efc48399cb58957ad49c8b26bf5a109c
- Commit de llama.cpp usado en la evaluacion: https://github.com/ggml-org/llama.cpp/commit/a4d4f2fd4ec85ec6a0a9ece4870416c1b6cc24f5
- Dataset C4 (AllenAI): https://huggingface.co/datasets/allenai/c4/tree/1588ec454efa1a09f29cd18ddd04fe05fc8653a2
- Dataset GSM8K (OpenAI): https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
- WikiText-2 raw validation (Salesforce): https://huggingface.co/datasets/Salesforce/wikitext
