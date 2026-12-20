# genomechan/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312-DGX-Spark-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312-DGX-Spark-GGUF es una cuantizacion GGUF de muy baja precision (IQ2_XXS) de un modelo multimodal de tipo image-text-to-text derivado de DeepSeek-V4.1-Flash-1214. El modelo base es un MoE de gran escala: los metadatos del Hub indican 449.944.455.664 parametros totales (unos 450.000 millones), lo que lo situa en la categoria de modelos frontera. La variante ha sido podada por expertos mediante tecnicas GSQ-RCO y REAP (E312 indica la configuracion de expertos resultante), y esta orientada a ejecutarse en una estacion DGX Spark con GPU GB10 y 128 GB de memoria unificada.

El modelo resuelve el problema de ejecutar un MoE de ~450.000 millones de parametros en hardware de escritorio de gama alta con memoria compartida, a costa de una perdida de calidad propia de la cuantizacion a 2 bits. La ficha del autor reporta mediciones reales de prefill y decode en DGX Spark, con un contexto configurado de 262.144 tokens por slot y soporte de vision en BF16 junto con decodificacion especulativa DSpark en CPU. Es relevante ahora porque demuestra que es posible servir un modelo de este tamano con contexto de 256K en un equipo de 128 GB, aunque con tasas de generacion moderadas.

La distribucion es una cuantizacion de terceros (autor genomechan) sobre una version "uncensored" ya modificada por AtomicChat, con licencia MIT y acceso restringido (gated manual). No hay informacion publicada sobre el entrenamiento original, los datos o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con poda de expertos GSQ-RCO/REAP; multimodal image-text-to-text; no se detalla el tipo exacto de atencion |
| Parametros totales | 449.944.455.664 (~450.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por slot (configurado y medido); 524.288 con dos slots |
| Tipos de cuantizacion | IQ2_XXS (GGUF, con imatrix) |
| Idiomas soportados | no disponible (la model card muestra ejemplos en ingles y japones, pero no declara lista oficial) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf); repo de 113,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts de aproximadamente 450.000 millones de parametros totales, segun los metadatos del Hub. La variante concreta ha pasado por un proceso de poda de expertos identificado en las etiquetas como GSQ-RCO y REAP, con la designacion E312, que indica la configuracion de expertos conservada. Ademas, el pipeline es image-text-to-text, por lo que incorpora un componente de vision que el autor ejecuta en BF16. La decodificacion especulativa se realiza con DSpark en CPU, lo que permite acelerar la generacion sin consumir VRAM adicional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el mecanismo de atencion ni si se emplean tecnicas como attention linear o decodificacion especulativa nativa en el modelo base. La model card solo documenta el proceso de cuantizacion, la poda de expertos y los ajustes de inferencia en DGX Spark, no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional multilingue (se muestran ejemplos en ingles y japones).
- Razonamiento y resolucion de tareas de codigo y matematicas basicas (se miden tareas de codigo y secuencias numericas).
- Capacidad multimodal image-text-to-text: descripcion de facturas, graficos de barras, senales de estacion y llamadas a herramientas basadas en GUI con salida de coordenadas.
- Soporte de tool calling / function calling, evidenciado por la tarea "GUI tool call" con salida de coordenadas.
- Procesamiento de contexto largo: resumen de prompts de 15.090 tokens con ventana configurada de 262.144 tokens por slot.
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos, segun la denominacion del autor.
- No se documentan capacidades de audio ni modos de razonamiento explicitos con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens por slot, lo que permite mantener historiales largos de cliente y documentacion de producto en una sola ventana sin truncar.
- Analisis de documentos con imagenes: la capacidad image-text-to-text permite procesar facturas, graficos y senales; el autor mide tareas de factura (214 tokens de entrada, 45 de salida) y grafico de barras con TTFT de aproximadamente 1,3 s en DGX Spark.
- Automatizacion de interfaces graficas: la tarea de GUI tool call con salida de coordenadas indica que el modelo puede actuar como agente que localiza elementos en pantalla y emite llamadas a herramientas, util para RPA y testing de UI.
- Resumen de documentos extensos: con 262.144 tokens de contexto y un prefill medido de 370,76 tok/s en prompts de 15.090 tokens, es adecuado para resumir informes largos o contratos en una pasada.
- Generacion de codigo en pipelines de desarrollo: el modelo responde a tareas de codigo con decodificacion de 24,39 tok/s en texto corto, suficiente para asistencia interactiva en IDE o generacion de parches en CI/CD.
- Procesamiento por lotes en local con dos slots: la configuracion de dos peticiones concurrentes de 262.144 tokens cada una permite servir dos flujos simultaneos de texto corto o imagen, util en entornos de investigacion con un unico equipo DGX Spark.
- Evaluacion de seguridad defensiva y pruebas de inferencia local: el acceso gated y la licencia MIT estan orientados a investigacion, desarrollo y evaluacion de seguridad defensiva, segun el prompt de acceso del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor solo reporta mediciones de inferencia en DGX Spark (GB10, 128 GB) con DSpark en CPU y vision en BF16:

| Tarea | Entrada (tokens) | Salida (tokens) | TTFT (s) | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|---:|---:|
| Resumen de texto largo | 15.090 | 60 | 40,7104 | 370,76 | 15,92 |
| Codigo | 19 | 128 | 0,3061 | 59,36 | 24,39 |
| Japones | 25 | 128 | 0,5754 | 42,05 | 17,15 |
| Secuencia numerica | 21 | 128 | 0,3134 | 64,39 | 32,15 |
| Factura (imagen) | 214 | 45 | 1,3324 | 161,09 | 31,34 |
| Grafico de barras (imagen) | 214 | 25 | 1,2560 | 170,89 | 29,42 |
| Senal de estacion (imagen) | 218 | 122 | 1,2617 | 173,61 | 27,44 |
| GUI tool call (imagen) | 517 | 73 | 3,2181 | 190,83 | 29,57 |

Mediana de texto corto: TTFT 0,3134 s, prefill 59,36 tok/s, decode 24,39 tok/s. Mediana de imagen: TTFT 1,2971 s, prefill 172,25 tok/s, decode 29,50 tok/s. Cambiar `-ub` de 32 a 512 elevo el prefill de prompts largos de 151,18 a 370,76 tok/s (2,45x) y redujo el TTFT de 99,82 a 40,71 s. Con dos slots concurrentes, el primer resumen largo bajo a 1,32 tok/s de decode mientras se procesaba el segundo prompt, y la segunda respuesta comenzo a los 92,39 s.

## Requisitos de hardware

- VRAM/memoria estimada: el repo GGUF ocupa 113,6 GB; el autor lo ejecuta en DGX Spark con 128 GB de memoria unificada, con 5,916 GiB disponibles al arranque en modo un slot y 4,481 GiB en modo dos slots.
- GPU recomendadas: DGX Spark (GB10, 128 GB) es el objetivo documentado. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en GPUs consumer de 24 GB o 48 GB por el tamano del modelo; requiere memoria unificada o multi-GPU de gran capacidad.
- Opciones de despliegue: llama.cpp (el autor usa parametros `-c`, `-np`, `-b`, `-ub`), con DSpark en CPU y vision en BF16. No se documentan vLLM, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: prefill de 370,76 tok/s y decode de 15,92 tok/s en prompt largo; decode de 24,39 tok/s en texto corto; decode de 29,50 tok/s en imagen (medianas en DGX Spark, un slot).
- Memoria minima observada: 4,965 GiB disponibles durante las peticiones cronometradas en modo un slot; 3,593 GiB durante el calentamiento de imagen en modo dos slots, sin OOM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS (este) | ~450.000 M totales | 262.144 por slot | MIT | GGUF gated en HF | Cuantizacion IQ2_XXS, poda GSQ-RCO/REAP, multimodal |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF en HF | Modelo base directo de esta cuantizacion |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | HF | Modelo original sin modificaciones |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion de linaje y licencia.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS a 2 bits implica perdida de calidad frente al modelo en BF16 o en cuantizaciones superiores; no hay evaluaciones de calidad publicadas.
- El modelo ha sido modificado como "uncensored", lo que puede aumentar el riesgo de generar contenido inapropiado o no alineado con politicas de uso; el acceso es gated y exige aceptar condiciones de uso responsable.
- No se declara lista de idiomas soportados; los ejemplos en japones muestran un decode mas lento (17,15 tok/s) que en ingles.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad ni de tasas de error.
- El rendimiento medido corresponde a una unica configuracion (DGX Spark, DSpark en CPU, vision BF16) y no se ha probado con cargas multi-usuario sostenidas ni con prompts de longitud completa de 262.144 tokens.
- Con dos slots concurrentes y prompts largos, el decode del primer request cae a 1,32 tok/s; el autor recomienda un solo slot para prompts largos.
- La licencia MIT se aplica a esta cuantizacion, pero el modelo base y la version uncensored tienen sus propias condiciones; conviene revisar el acceso gated y los terminos de los modelos base antes de uso comercial.
- El modelo esta orientado a investigacion, desarrollo, evaluacion de seguridad defensiva e inferencia local; no hay garantia de soporte ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/genomechan/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-E312-DGX-Spark-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base cuantizado: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
