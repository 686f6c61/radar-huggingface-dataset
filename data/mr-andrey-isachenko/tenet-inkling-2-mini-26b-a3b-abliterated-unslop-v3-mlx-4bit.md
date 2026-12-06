# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un ajuste fino quirurgico de de-refusal y de-slop (eliminacion de sesgos de rechazo y de respuestas excesivamente prolijas) sobre thinkingmachines/Inkling-2-Mini. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y se distribuye bajo licencia Apache 2.0.

El modelo es un transformer de tipo Mixture of Experts (MoE) con 26.388.641.280 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B del nombre lo indica). Mantiene capacidades multimodales de tipo image-text-to-text, con soporte declarado para ingles, chino y ruso. La relevancia actual reside en que ofrece una alternativa sin censura y con respuestas mas concisas, ejecutable de forma nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm, y con una receta de cuantizacion mixta (Strata-MLX) que preserva routers MoE y capas sensibles en BF16 o 8 bits.

La cuantizacion no es uniforme: en lugar de aplicar un pase estandar de mlx_lm.convert a 4 bits, emplea la receta Strata-MLX, que mantiene a mayor precision las partes fragiles del checkpoint y comprime solo la capacidad menos critica. El repo ocupa 19,6 GB y acumula 955 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 26.388.641.280 |
| Parametros activos | Aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX, receta mixta Strata-MLX); existe escalera GGUF oficial en repo separado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo independiente |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un transformer MoE con 26.388.641.280 parametros totales y unos 3.000 millones activos por token, con capacidad multimodal (procesa imagen y texto). Sobre ese checkpoint se aplica el ajuste Tenet Lancet, descrito por el autor como una cirugia de de-refusal y de-slop: elimina los patrones de rechazo aprendidos y reduce la verbosidad excesiva de las respuestas. El proceso se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a generacion SQL con RLVR (reinforcement learning with verifiable rewards).

La innovacion tecnica principal de esta ficha es la receta de cuantizacion Strata-MLX, que congela los routers MoE en BF16 o 8 bits y mantiene a mayor precision las capas fragiles, comprimiendo unicamente la capacidad menos sensible. Esto contrasta con el pase uniforme de 4 bits de mlx_lm.convert y busca preservar el razonamiento y la integridad del JSON tras la cuantizacion. El autor declara que la conversion MLX 4 bits mantiene las puntuaciones del checkpoint padre FP8 dentro del ruido de medida. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO mas alla de la mencion al RLVR del dataset SQL.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas, con resultados medidos en GSM8K, MATH-500 y GPQA Diamond.
- Generacion de codigo y SQL (dataset Tenet-Incident-SQL-RLVR orientado a consultas SQL verificables).
- Capacidades multimodales image-text-to-text: descripcion de imagenes y graficos.
- Modo sin censura (abliterated) y respuestas concisas (unslop): reduce rechazos y verbosidad.
- Soporte multilingue en ingles, chino y ruso.
- Compatibilidad con LM Studio y con el ecosistema MLX (mlx, mlx-lm, mlx-vlm).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se ejecuta de forma nativa con mlx-vlm y mlx-lm en equipos Mac con chip de la serie M, lo que permite desplegar un asistente de 26B totales y 3B activos sin GPU dedicada.
- Descripcion y analisis de graficos e imagenes: el pipeline image-text-to-text permite enviar una imagen junto a una instruccion de texto y obtener una descripcion o extraccion de datos, util en herramientas de analisis documental.
- Generacion y revision de SQL: el ajuste incluye un dataset especifico de incidentes SQL con RLVR, lo que lo hace adecuado para asistentes de bases de datos y generacion de consultas en pipelines de datos.
- Razonamiento matematico asistido: con un 89,9 % de precision en GSM8K y un 32,6 % en MATH-500, sirve para resolver problemas aritmeticos de varios pasos en entornos educativos o de validacion.
- Evaluacion de instrucciones y formato estricto: con un 62,3 % de precision estricta en IFEval, es util en tareas que exigen seguir formatos de salida concretos, como generacion de JSON o plantillas.
- Investigacion sobre alineacion y censura: al ser un modelo abliterated y unslop, permite estudiar el comportamiento de modelos sin rechazos y comparar con el checkpoint base en experimentos de seguridad y evaluacion de sesgos.
- Prototipado rapido en LM Studio: el modelo se puede cargar directamente buscandolo por nombre en LM Studio con los pesos MLX de 4 bits, lo que facilita pruebas sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts). Las puntuaciones se midieron sobre el checkpoint padre FP8 y el autor afirma que la conversion MLX 4 bits las mantiene dentro del ruido de medida.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy | 0,4192 |
| GPQA Diamond | Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 19,6 GB en pesos MLX de 4 bits; en Apple Silicon la memoria unificada debe cubrir ese tamano mas el overhead de contexto y del procesador de vision.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (serie M con 24 GB o mas para margen comodo). Para CUDA, Linux o Windows se debe usar la escalera GGUF oficial del repo independiente con llama.cpp u Ollama.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; en GPU NVIDIA consumer no se indica soporte nativo MLX y habria que recurrir a la version GGUF.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm, LM Studio y, mediante la version GGUF, llama.cpp u Ollama. vLLM se menciona solo como herramienta de evaluacion del autor, no como opcion de despliegue de estos pesos MLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit | 26,4B totales, ~3B activos | no disponible | Apache 2.0 | MLX 4 bits en Hugging Face; GGUF en repo aparte |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales, ~3B activos | no disponible | no disponible | Hugging Face |
| Tenet-26B-A3B-Inkling2-Unslop-v3 (padre FP8) | 26,4B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado deliberadamente el comportamiento de rechazo, por lo que puede generar contenido que otros modelos declinarian; requiere filtros y supervision propios en produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar datos; los benchmarks de MATH-500 (32,6 %) y GPQA Diamond (41,9 %) indican un rendimiento moderado en razonamiento complejo, lo que aumenta el riesgo en dominios tecnicos.
- Cobertura de idiomas limitada a ingles, chino y ruso; el castellano no figura entre los idiomas soportados.
- Longitud de contexto no declarada en la informacion disponible, lo que impide planificar cargas de contexto largo con garantias.
- Pesos en formato MLX: no son directamente utilizables en CUDA, Linux o Windows sin recurrir a la version GGUF del autor.
- Resultados de benchmarks no verificados (verified: false) y medidos por el propio autor sobre el checkpoint padre, no sobre esta cuantizacion concreta.
- Licencia Apache 2.0 permite uso comercial, pero el caracter sin censura del ajuste puede implicar obligaciones adicionales de moderacion segun el contexto de despliegue.
- Proyecto mantenido por una sola persona: el soporte, las actualizaciones y la trazabilidad son limitados en comparacion con modelos de laboratorios grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Escalera GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
