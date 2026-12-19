# IFM/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B es un modelo de lenguaje denso de tipo decoder-only de la familia K2-Horizon, desarrollado por IFM. Se trata del miembro de tamano medio de la familia, con un nucleo de 7B parametros (6,9B sin las capas de embedding de entrada y de salida, 9,0B contandolas) y una ventana de contexto nativa de 512K tokens (524.288). El repositorio reseñado, IFM/K2-Horizon-7B-GGUF, contiene las versiones cuantizadas en formato GGUF del modelo base IFM/K2-Horizon-7B para su uso con llama.cpp.

El modelo esta disenado como una linea base densa de referencia para tareas agenticas, de programacion, de razonamiento y de contexto largo. Su relevancia actual radica en la combinacion de un tamano manejable en GPU de consumo con un contexto de medio millon de tokens, ademas de una apuesta por la apertura total: datos de entrenamiento, receta, codigo de entrenamiento y recursos de evaluacion publicos, bajo licencia Apache 2.0. El repositorio GGUF acumula mas de 43.000 descargas y 95 likes, lo que indica una adopcion activa en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia K2-Horizon) |
| Parametros totales | 9,0B con embedding y LM head; 6,9B sin ellas (el "7B" del nombre es aproximado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativos; el midtraining extiende el contexto a 512K y todos los checkpoints posteriores lo soportan |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base IFM/K2-Horizon-7B esta disponible por separado |

## Arquitectura y entrenamiento

K2-Horizon-7B es un transformer decoder-only denso, sin mezcla de expertos (MoE). El contexto nativo es de 524.288 tokens, ampliado durante la fase de midtraining; segun la model card, todos los checkpoints desde el final del midtraining soportan esa ventana completa. El modelo se entreno sobre los datasets publicados IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, lo que sugiere una mezcla de datos generales, de codigo, de matematicas y de comportamiento para preentrenamiento. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

Como innovacion destacable en la gestion del ciclo de vida del modelo, IFM publica checkpoints intermedios para que los cambios de capacidad puedan estudiarse a lo largo del entrenamiento y no solo en un unico checkpoint final. La model card tambien indica que la receta de entrenamiento, los datos, el codigo de entrenamiento y los recursos de evaluacion son publicos. La integracion de la arquitectura K2 Horizon en llama.cpp se incorporo en la release b11454, lo que permite ejecutar estos GGUF en la linea principal de la herramienta.

## Capacidades

- Generacion de texto en ingles con soporte conversacional (chat template compatible con llama.cpp incluida en los ficheros GGUF).
- Razonamiento matematico de nivel de competicion: la model card reporta 73,3 en HMMT Feb 2026.
- Ingenieria de software: 70,6 en SWE-bench Verified, orientado a tareas de resolucion de issues en repositorios reales.
- Razonamiento de multiples pasos y tareas agenticas, evaluado en benchmarks de la familia agentic segun la model card.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos, repositorios de codigo completos o conversaciones muy prolongadas.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo (language: en).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento con etiquetas think.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens de contexto, el modelo puede recibir varios ficheros de codigo simultaneamente y resolver tareas de tipo SWE-bench (localizar el fallo, proponer un parche) sin trocear el contexto en exceso.
- Asistentes de programacion en local: las cuantizaciones Q4_K_M y Q5_K_M permiten desplegar el modelo en una GPU de consumo con llama.cpp, ofreciendo un asistente de codigo privado sin dependencia de API externas.
- Razonamiento matematico asistido: su rendimiento en HMMT Feb 2026 (73,3) lo hace util para tutoria o resolucion de problemas de competicion, siempre con verificacion humana de los pasos.
- Procesamiento de documentos largos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o libros tecnicos que superan ampliamente la ventana de modelos de 128K.
- Agentes de multiples pasos: la model card lo evalua en benchmarks agenticos, por lo que puede integrarse en bucles de planificacion y ejecucion de tareas con contexto acumulado largo.
- Evaluacion de investigacion sobre entrenamiento: al publicarse checkpoints intermedios, datos y receta, sirve como banco de pruebas para estudiar como emergen capacidades a lo largo del entrenamiento de un modelo denso de 7B.
- Despliegue en entornos con requisitos de soberania de datos: la licencia Apache 2.0 y el formato GGUF facilitan ejecucion on-premise sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos de referencia. Los datos disponibles en la informacion proporcionada son los siguientes (la tabla original fue truncada, por lo que solo se recogen las filas completas):

| Benchmark | K2-Horizon-7B | Gemma 4-12B | Qwen3.5-9B | Granite 4.2-8B |
|---|---|---|---|---|
| HMMT Feb 2026 (matematicas de competicion) | 73,3 | 63,1 | 65,7 | 66,5 |
| SWE-bench Verified (ingenieria de software) | 70,6 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se han proporcionado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni los valores de los modelos de referencia en SWE-bench Verified, ya que la tabla de la model card aparece cortada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,0B parametros totales, en BF16 se necesitan aproximadamente 18 GB solo para pesos; en Q8_0 unos 9-10 GB; en Q6_K unos 7-8 GB; en Q5_K_M unos 6-7 GB; en Q4_K_M unos 5-6 GB. A esto hay que sumar la cache KV, que con contexto de 512K puede ser muy elevada y exige tecnicas de cuantizacion de cache o atencion eficiente.
- GPU recomendadas: para BF16, A100 40GB/80GB o H100; para cuantizaciones Q4/Q5, RTX 4090 (24 GB) o RTX 3090 con margen amplio para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8-12 GB para cuantizaciones Q4_K_M o Q5_0 con contextos reducidos.
- Opciones de despliegue: llama.cpp (requiere la release b11454 o posterior con soporte de la arquitectura K2 Horizon), y cualquier frontend compatible con GGUF como Ollama o LM Studio. No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HMMT Feb 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-7B | 9,0B (6,9B sin embedding/LM head) | 512K | 73,3 | Apache 2.0 | Pesos abiertos (base + GGUF) |
| Gemma 4-12B | 12B (aprox.) | no disponible | 63,1 | no disponible en la informacion | no disponible en la informacion |
| Qwen3.5-9B | 9B (aprox.) | no disponible | 65,7 | no disponible en la informacion | no disponible en la informacion |
| Granite 4.2-8B | 8B (aprox.) | no disponible | 66,5 | no disponible en la informacion | no disponible en la informacion |

Los datos de contexto, licencia y disponibilidad de los modelos de referencia no aparecen en la informacion proporcionada; solo se dispone de sus resultados en HMMT Feb 2026, donde K2-Horizon-7B supera a los tres por entre 6,8 y 10,2 puntos. En SWE-bench Verified solo se conoce el valor de K2-Horizon-7B (70,6), sin cifras comparables en la informacion disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles segun los metadatos; su rendimiento en castellano u otros idiomas no esta garantizado ni evaluado en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto; en tareas de codigo y matematicas conviene validar las salidas con tests o comprobaciones formales.
- Sesgos: no se documentan analisis de sesgos en la informacion proporcionada; los datos de entrenamiento (TxT360-v2, Code-Reasoning, Math-Reasoning, Pretrain-Behaviors) pueden introducir sesgos propios de sus fuentes.
- Contexto: aunque la ventana nativa es de 512K tokens, el uso practico de contextos muy largos incrementa mucho el consumo de memoria de la cache KV y puede degradar la calidad en los extremos de la ventana.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y los datos de entrenamiento deben revisarse por separado si se redistribuyen.
- Despliegue: los GGUF requieren una version de llama.cpp con soporte de la arquitectura K2 Horizon (release b11454 o posterior); versiones anteriores no cargaran el modelo.
- Parametros: el "7B" del nombre es aproximado; el recuento real con embedding y LM head es de 9,0B, lo que afecta al calculo de VRAM.
- Capacidades no documentadas: no hay evidencia en la informacion disponible de soporte de tool calling, vision, audio ni modo de razonamiento explicito, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IFM/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Paper (arXiv): https://arxiv.org/abs/2611.21003
- Release de llama.cpp con soporte de la arquitectura: https://github.com/ggml-org/llama.cpp/releases?page=5#release-b11454
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset IFM/Code-Reasoning: https://huggingface.co/datasets/IFM/Code-Reasoning
- Dataset IFM/Math-Reasoning: https://huggingface.co/datasets/IFM/Math-Reasoning
- Dataset IFM/Pretrain-Behaviors: https://huggingface.co/datasets/IFM/Pretrain-Behaviors
