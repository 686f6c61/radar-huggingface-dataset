# cyankiwi/K2-Horizon-7B-AWQ-INT4

## Resumen

K2-Horizon-7B es un modelo de lenguaje denso de tipo decoder-only desarrollado por IFM, presentado como el miembro medio de la familia K2-Horizon. Se distribuye como pesos abiertos bajo licencia Apache 2.0 y su rasgo más distintivo es una ventana de contexto nativa de 524.288 tokens (512K), fijada desde las etapas de midtraining. La versión documentada aquí es una cuantización AWQ de 4 bits realizada por cyankiwi, que reduce el peso del repositorio a 8,1 GB frente a los aproximadamente 15 GB que ocuparían los pesos en bf16.

El modelo se posiciona como una base densa de clase 7B orientada a tareas agénticas, generación de código, razonamiento y contexto largo. IFM publica junto al modelo los datos de preentrenamiento y midtraining, la receta de entrenamiento, el código y los recursos de evaluación, además de checkpoints intermedios para estudiar la evolución de capacidades a lo largo del entrenamiento. Esa apertura lo hace útil tanto para despliegue en producción como para investigación sobre dinámica de entrenamiento.

La ficha se centra en la variante cuantizada AWQ-INT4 alojada por cyankiwi, calibrada con un dataset de contenido STEM y agéntico. El dato de parámetros en safetensors del repositorio cuantizado es de 3.165.819.384, coherente con un empaquetado de pesos de 4 bits sobre un modelo de núcleo 7B; el modelo base sin cuantizar declara 7B en su nombre y en sus etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (custom_code, clase k2_horizon) |
| Parametros totales | 7B en el modelo base; 3.165.819.384 en el repositorio cuantizado AWQ-INT4 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K), nativa desde midtraining |
| Tipos de cuantizacion | AWQ INT4 (compressed-tensors); el modelo base admite bf16 |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

K2-Horizon-7B es un transformer decoder-only denso de aproximadamente 7B parametros, sin mezcla de expertos ni componentes de estado recurrente. La innovacion principal es la extension de contexto: el modelo alcanza 524.288 tokens de forma nativa a partir de las etapas de midtraining, no mediante un parche posterior de RoPE. IFM publica los datasets de preentrenamiento y midtraining (IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data) junto con la receta y el codigo de entrenamiento, lo que permite reproducir y auditar el proceso.

La model card menciona tambien unos adaptadores de difusion para acelerar la inferencia, publicados en un repositorio separado (IFM/K2-Horizon-7B-Uno), y la liberacion de checkpoints intermedios para estudiar cambios de capacidad durante el entrenamiento. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La variante aqui documentada aplica cuantizacion AWQ de 4 bits con calibracion sobre un conjunto de datos STEM y agentico, una eleccion que prioriza preservar el rendimiento en matematicas, codigo y uso de herramientas frente a una calibracion generica.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas de formato propias del modelo para turnos de usuario y asistente.
- Razonamiento matematico de competicion: obtiene 73,3 en HMMT Feb 2026 segun la model card.
- Generacion y comprension de codigo, evaluada en el conjunto de benchmarks de la familia.
- Contexto largo real de 512K tokens, adecuado para documentos extensos, repositorios completos o historiales de conversacion muy largos.
- Capacidades agenticas y de razonamiento multi-paso, segun la orientacion declarada del modelo y la calibracion STEM/agentic de la cuantizacion.
- Inferencia acelerada mediante adaptadores de difusion opcionales.
- No se declara soporte de vision, audio ni tool calling nativo en la informacion disponible; el soporte de function calling no aparece confirmado en la model card.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens de contexto, el modelo puede ingerir varios ficheros de codigo y documentacion en una sola pasada para tareas de revision, refactorizacion o explicacion de arquitectura sin trocear el material.
- Razonamiento matematico asistido: su resultado en HMMT Feb 2026 (73,3) lo hace adecuado para tutoria de problemas de competicion, verificacion de demostraciones y generacion de ejercicios con solucion.
- Procesamiento de documentacion legal o tecnica extensa: contratos, manuales o normativas de cientos de paginas caben en la ventana de contexto, permitiendo preguntas transversales que requieren cruzar secciones distantes.
- Investigacion sobre entrenamiento de LLM: al publicarse checkpoints intermedios, datos y receta, sirve para estudiar como emergen capacidades a lo largo del preentrenamiento y el midtraining.
- Despliegue en hardware modesto: la version AWQ-INT4 de 8,1 GB permite servir el modelo en una unica GPU de consumo con 12-16 GB de VRAM, lo que abarata prototipos y entornos de desarrollo.
- Agentes de codigo en local: combinado con un runtime de inferencia compatible con compressed-tensors, puede ejecutarse en estaciones de trabajo sin GPU de datacenter para tareas de autocompletado, generacion de tests o explicacion de errores.
- Pipeline de resumen de historiales largos: conversaciones de atencion al cliente o logs de incidencias que superan el millon de caracteres pueden resumirse en una sola llamada gracias al contexto de 512K.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados con modelos de referencia no identificados en el extracto disponible. El unico dato numerico completo es el de HMMT Feb 2026.

| Benchmark | K2-Horizon-7B | Referencia 1 | Referencia 2 | Referencia 3 |
|---|---|---|---|---|
| HMMT Feb 2026 (matematicas de competicion) | 73,3 | 63,1 (modelo no identificado en el extracto) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados completos de MMLU, HumanEval, GSM8K ni de los benchmarks agenticos y de contexto largo citados en la model card; la tabla original esta renderizada como imagen y tablas HTML parciales.

## Requisitos de hardware

- VRAM estimada para la variante AWQ-INT4: en torno a 8-9 GB para pesos mas overhead de activaciones y cache KV; el repositorio pesa 8,1 GB.
- VRAM estimada para el modelo base en bf16: aproximadamente 15-16 GB de pesos, mas cache KV, que con 512K tokens de contexto puede crecer de forma significativa.
- GPU de consumo: la version INT4 cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y previsiblemente en RTX 4070 Ti Super (16 GB); en tarjetas de 12 GB el margen es ajustado y depende de la longitud de contexto efectiva.
- GPU de datacenter: A100 40/80 GB, H100 y L40S son adecuadas, especialmente para explotar contextos muy largos donde la cache KV domina el consumo.
- Despliegue: la libreria declarada es transformers con codigo custom (k2_horizon) y pesos en formato compressed-tensors, lo que encaja con vLLM y con el ecosistema de cuantizacion de Neural Magic; llama.cpp y Ollama requeririan conversion a GGUF, no publicada en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B (AWQ-INT4) | 7B (3,17B en safetensors cuantizados) | 512K | Apache 2.0 | safetensors compressed-tensors | Pesos, datos y receta abiertos; checkpoints intermedios |
| Gemma 4-12B | 12B | no disponible | licencia Gemma | safetensors, GGUF | Citado como referencia en HMMT Feb 2026 con 63,1 |
| Modelos densos de 7-8B de proposito general | 7-8B | 32K-128K tipico | variable | safetensors, GGUF | Contexto muy inferior al de K2-Horizon; comparativa detallada no disponible |

La comparativa con alternativas concretas queda limitada porque la model card no identifica la mayoria de los modelos de referencia de su tabla. El dato verificable es la ventaja de 10,2 puntos sobre Gemma 4-12B en HMMT Feb 2026, pese a tener menos parametros.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Alucinacion: como todo modelo generativo sin verificacion factual integrada, puede producir contenido plausible pero incorrecto, especialmente en contextos muy largos donde la recuperacion de detalles es mas fragil.
- Contexto largo: aunque la ventana nativa es de 512K tokens, el rendimiento efectivo en recuperacion de informacion en posiciones intermedias no esta documentado en la informacion disponible.
- Cuantizacion: la variante AWQ-INT4 puede degradar ligeramente tareas sensibles a precision numerica, como matematicas o codigo, respecto al modelo en bf16; la calibracion STEM/agentic mitiga pero no elimina este efecto.
- Tool calling: no se confirma soporte nativo de function calling en la model card, por lo que los pipelines agenticos deben validarse empiricamente antes de produccion.
- Codigo custom: el modelo requiere `trust_remote_code` y una version de transformers compatible con la clase k2_horizon; versiones antiguas pueden fallar al cargar.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar las licencias de los datasets de entrenamiento publicados por IFM si se redistribuyen derivados.
- Fecha de referencia: la model card cita benchmarks de 2026 (HMMT Feb 2026) y una version de cuantizacion 26.05.01, coherente con el ciclo de publicacion del repositorio.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/cyankiwi/K2-Horizon-7B-AWQ-INT4
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Adaptadores de difusion para inferencia rapida: https://huggingface.co/IFM/K2-Horizon-7B-Uno
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- Dataset de calibracion de la cuantizacion: https://huggingface.co/datasets/cyankiwi/calibration
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
