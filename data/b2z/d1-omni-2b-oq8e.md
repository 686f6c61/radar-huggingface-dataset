# b2z/d1-Omni-2B-oQ8e

## Resumen

d1-Omni-2B-oQ8e es una cuantizacion mixta del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario b2z el 14 de diciembre de 2026. El checkpoint original es un modelo omni (texto, vision y audio) de aproximadamente 2.167B parametros logicos, y esta version lo reempaqueta en formato MLX para su ejecucion en Apple Silicon con una precision efectiva media de 10.018 bits por peso.

La cuantizacion se ha realizado con oQ (oMLX v0.8.9), una herramienta de cuantizacion de precision mixta que combina capas en 8 bits afines con grupo 64 y capas mantenidas en BF16. El resultado ocupa 2.527 GiB en disco (2.713 GB), con un 79,763 % de los pesos en 8 bits y un 20,237 % en BF16.

Su relevancia es practica: permite ejecutar un modelo omni de 2B en equipos con memoria unificada (portatiles y Mac mini con Apple Silicon) sin renunciar por completo a la precision en las capas mas sensibles, algo habitual en cuantizaciones uniformes de 8 o 4 bits. No obstante, la informacion publicada es escasa: no hay model card funcional, ni licencia declarada, ni datos de idiomas, benchmarks o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de la libreria: lfm3_omni, modelo base LiquidAI/d1-Omni-2B) |
| Parametros totales | 2.167B (pesos logicos; 1.868B en el modelo de lenguaje, 0.189B en vision, 0.110B en audio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines con grupo 64 (79,763 % de los pesos) y BF16 (20,237 %); precision efectiva media de 10,018 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, con `custom_code`) |

Detalle del reparto de almacenamiento:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 1.868B | 2.116 GB / 1.970 GiB |
| Vision | 0.189B | 0.379 GB / 0.353 GiB |
| Audio | 0.110B | 0.219 GB / 0.204 GiB |
| Total | 2.167B | 2.713 GB / 2.527 GiB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LiquidAI/d1-Omni-2B. Los metadatos indican unicamente el tag `lfm3_omni`, que apunta a la familia omni de Liquid AI, y el desglose de parametros muestra tres componentes diferenciados: un modelo de lenguaje de 1.868B parametros logicos, un codificador de vision de 0.189B y un codificador de audio de 0.110B. El repositorio requiere `custom_code`, lo que implica que la carga depende de codigo personalizado incluido en el propio repositorio o en la libreria MLX.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo ajuste con RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa u otras). La contribucion propia de esta ficha es la cuantizacion: oQ (oMLX v0.8.9) aplica cuantizacion de precision mixta que asigna 8 bits afines con grupo de 64 a la mayoria de tensores (1.728B pesos) y conserva en BF16 los 0.439B restantes, previsiblemente capas o modulos sensibles a la degradacion numerica. Esto contrasta con una cuantizacion uniforme a 8 bits, cuyo tamano seria menor pero con mayor riesgo de perdida de calidad.

## Capacidades

- Generacion de texto en el componente de lenguaje (1.868B parametros).
- Procesamiento visual y de audio por la presencia explicita de torres de vision (0.189B) y audio (0.110B), si bien la model card no documenta las tareas concretas soportadas (captioning, VQA, ASR, etc.).
- Capacidad multimodal omni de forma nominal, segun el tag `lfm3_omni` y el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision, audio, etc.: vision y audio presentes por arquitectura; modo thinking no disponible.

## Casos de uso

- Ejecucion local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 2.527 GiB, por lo que se puede cargar en un Mac con 16 GB de memoria unificada (o incluso 8 GB con margen ajustado) usando `mlx-lm` o `mlx-vlm` segun el tipo de entrada, sin depender de CUDA.
- Prototipado de asistentes multimodales en portatil: para experimentos de investigacion con entrada de texto, imagen y audio en un mismo flujo, el modelo ofrece las tres modalidades en un paquete de 2,7 GB, lo que permite iterar rapido en local.
- Procesamiento de audio corto en local: la torre de audio de 0.110B permite abordar tareas de transcripcion o descripcion de clips en entornos sin GPU dedicada, siempre que se valide la tarea real soportada por el modelo base.
- Evaluacion de calidad de cuantizacion mixta: este checkpoint sirve como referencia para comparar la precision efectiva de 10,018 bits/peso frente a cuantizaciones uniformes de 8 o 4 bits sobre el mismo modelo base, midiendo perplejidad o calidad de generacion.
- Integracion en aplicaciones de escritorio para macOS: al ser un formato MLX nativo, se puede embeber en apps Swift/Python usando el runtime de Apple, con latencias razonables para un modelo de 2B.
- Pipeline de clasificacion o descripcion de imagenes en local: el codificador de vision de 0.189B es pequeno y adecuado para tareas de etiquetado rapido en lotes pequenos sobre hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la distribucion de bits y el desglose de almacenamiento; no hay cifras de MMLU, HumanEval, GSM8K, MMMU ni de calidad tras cuantizacion.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 2.527 GiB (2.713 GB) en disco; en inferencia, con overhead de cache KV y buffers, se estima un consumo de memoria unificado de entre 3,5 y 5 GB segun longitud de contexto, aunque no hay datos publicados que lo confirmen.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX. En GPUs NVIDIA no se ejecuta directamente sin reconvertir el formato.
- Compatibilidad con GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada (16 GB recomendable para contexto amplio). En tarjetas dedicadas NVIDIA no es aplicable sin conversion previa a GGUF/safetensors estandar.
- Opciones de despliegue: `mlx-lm` para el componente de texto, `mlx-vlm` o el cargador de oMLX para el modelo completo con vision y audio. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la informacion. Como referencia cualitativa, un modelo de 2B en MLX con 10 bits/peso efectivos suele generar decenas de tokens por segundo en chips M-series, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b2z/d1-Omni-2B-oQ8e | 2.167B (10,018 bits/peso ef.) | no disponible | MLX safetensors | no disponible | Hugging Face, 50 descargas |
| LiquidAI/d1-Omni-2B | ~2.167B | no disponible | safetensors | no disponible en esta ficha | Modelo base en Hugging Face |
| Cuantizaciones uniformes 8-bit del mismo base | ~2.167B | no disponible | MLX/safetensors | depende del base | No verificadas en la informacion disponible |

La comparativa se limita al modelo base y a versiones cuantizadas del mismo; no se dispone de datos de benchmarks ni de modelos de tamano equivalente (por ejemplo, otros omni de 2B) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base no publica informacion sobre sesgos en esta ficha.
- Riesgo de alucinacion: no evaluado. Ademas, la cuantizacion mixta puede introducir degradacion en tareas sensibles a la precision, sin datos publicados que la cuantifiquen.
- Limitaciones de contexto e idioma: no disponible. No se especifica ventana de contexto ni idiomas soportados, lo que impide garantizar su uso en produccion multilingue.
- Restricciones de licencia: la licencia no esta declarada en los metadatos ni en la model card. Antes de cualquier uso comercial debe verificarse la licencia del modelo base LiquidAI/d1-Omni-2B, que es la que rige la redistribucion.
- Formato propietario de runtime: al ser MLX, el despliegue en servidores Linux con GPUs NVIDIA requiere conversion previa, con el riesgo de perdida de precision o de codigo personalizado (`custom_code`).
- Repositorio con muy baja traccion: 50 descargas y 0 likes, sin model card descriptiva del modelo base ni pipeline declarado, lo que limita la trazabilidad y el soporte comunitario.
- El recuento de parametros no esta verificado segun los metadatos; el tamano en disco (2,7 GB) debe tomarse como referencia mas fiable para planificar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b2z/d1-Omni-2B-oQ8e
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
