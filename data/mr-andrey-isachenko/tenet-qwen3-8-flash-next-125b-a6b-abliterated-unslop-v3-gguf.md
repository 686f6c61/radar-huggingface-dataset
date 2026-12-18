# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial de Tenet-125B-A6B-Qwen3.8-Unslop-v3, un fine-tune del modelo base Qwen/Qwen3.8-Flash-Next realizado por mr-andrey-isachenko mediante su pipeline "Lancet" de de-refusal y "de-slop" quirurgico. El modelo conserva la arquitectura MoE del original, con 179.551.050.368 parametros totales segun los metadatos del Hub y una designacion comercial de 125B con 6B activos (A6B).

El aspecto diferencial de esta publicacion es la receta de cuantizacion: en lugar de un pase uniforme de `llama-quantize`, se emplea una receta de precision mixta protegida por CKA (CKA-protected), orientada a preservar las representaciones internas de las capas criticas durante la compresion. El repositorio incluye tambien soporte para decodificacion especulativa mediante MTP (multi-token prediction), vision (pipeline image-text-to-text) y tool calling/agentes.

Es relevante ahora porque permite ejecutar un modelo de escala 125B-A6B en hardware de consumo o estaciones de trabajo con llama.cpp, Ollama, LM Studio o Jan, manteniendo capacidades de razonamiento, codigo y agentes que normalmente requieren infraestructura de servidor. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, con MTP para decodificacion especulativa |
| Parametros totales | 179.551.050.368 (metadatos del Hub); designacion comercial 125B |
| Parametros activos | A6B (aproximadamente 6B activos, segun la denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA; se cita Q4_K_M en el ejemplo de Ollama; el resto de niveles no disponible |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3.8-Flash-Next (relacion: quantized) |
| Tamano del repositorio | 1056.9 GB |
| Pipeline | image-text-to-text (vision) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer de tipo mixture of experts con atencion estandar y un modulo MTP (multi-token prediction) que habilita decodificacion especulativa en llama.cpp. La designacion 125B-A6B indica un total de 125B parametros con aproximadamente 6B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Los metadatos del Hub reportan 179.551.050.368 parametros de pesos completos, cifra que puede incluir embeddings, cabezas de salida y modulos auxiliares ademas de los expertos.

Sobre el modelo base se aplica el pipeline Tenet "Lancet", descrito por el autor como un fine-tune quirurgico de de-refusal y de-slop (eliminacion de respuestas genericas o evasivas). El autor referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento contrastivo, evaluacion de estilo conversacional y RLVR (reinforcement learning with verifiable rewards) sobre tareas de SQL e incidentes. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

La innovacion tecnica destacable en esta publicacion concreta es la cuantizacion CKA-protected: una receta de precision mixta que asigna bits de forma no uniforme segun la sensibilidad de cada capa medida con CKA (centered kernel alignment), en lugar de aplicar un esquema homogeneo. El repo incluye tambien la etiqueta speculative-decoding, coherente con el modulo MTP del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y matematicas: el autor reporta 96,9 % de precision en GSM8K y 53,2 % en MATH-500.
- Generacion de codigo y tareas de programacion (etiqueta coding en el repo).
- Tool calling y function calling (etiqueta tool-use).
- Comportamiento agentico y razonamiento multi-paso (etiqueta agentic).
- Vision: el pipeline declarado es image-text-to-text, con etiqueta vision.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Modo conversacional con estilo "unslop": el autor indica que el fine-tune reduce respuestas evasivas o genericas.
- Etiquetas think: el modelo base Qwen3.8 emplea etiquetas de razonamiento; la model card no detalla su comportamiento tras el fine-tune.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta). La ventana de contexto no esta publicada, por lo que conviene validar el limite real antes de desplegar en produccion.
- Asistente de codigo en IDE o CI/CD: con soporte de tool calling y comportamiento agentico, puede integrarse en pipelines para revisar diffs, generar tests o ejecutar comandos a traves de herramientas expuestas por el orquestador.
- Analisis de imagenes y documentos: al declarar pipeline image-text-to-text, es adecuado para tareas de extraccion de informacion de capturas, diagramas o documentos escaneados combinadas con texto.
- Agentes de operaciones e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y resolucion de incidentes, util para asistentes de SRE o analistas de datos que traducen preguntas en lenguaje natural a consultas.
- Razonamiento matematico asistido: con 96,9 % en GSM8K, es viable para tutoria o resolucion de problemas aritmeticos de nivel escolar y comprobacion de calculos en hojas de calculo.
- Despliegue local en estacion de trabajo: al estar cuantizado en GGUF con receta CKA, puede ejecutarse con Ollama o LM Studio en equipos con GPU consumer o Apple Silicon, sirviendo como asistente personal sin salida a la nube.
- Evaluacion de estilo conversacional: el pipeline "unslop" lo hace adecuado para prototipos donde se quiere evitar respuestas genericas o excesivamente cautelosas, siempre que se revise el cumplimiento de politicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fuente: Tenet OpenEvals sobre vLLM, metrica `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6654 |
| IFEval | Instruction-level Strict Accuracy | 0,6499 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,9689 |
| GSM8K | Accuracy | 0,9697 |
| GSM8K | Flexible Extract | 0,9697 |
| GPQA Diamond | Accuracy | 0,3485 |
| GPQA Diamond | Zero-shot Accuracy | 0,3485 |
| MMLU-Pro | Accuracy | 0,5129 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 1056.9 GB en total, lo que corresponde a la suma de todos los niveles de cuantizacion publicados; un unico fichero Q4_K_M de un modelo de 125B-A6B suele situarse en el entorno de 70-80 GB, pero el dato exacto no esta en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del modelo, el despliegue completo requiere multiples GPU de clase servidor (A100/H100 de 80 GB) o el uso de cuantizaciones bajas en configuraciones multi-GPU.
- GPU consumer: el autor promociona ejecucion con Ollama y menciona el ecosistema llama.cpp/Ollama/LM Studio/Jan, pero no confirma que las cuantizaciones de este modelo 125B-A6B quepan en una sola GPU consumer. Las variantes "Compact/Edge" enlazadas en la model card (Qwen4-16B, Qwen4-12B, Qwen3.6-16B, Gemma-4-14B, Gemma-4-E4B, Qwen3.5-4B) estan pensadas para 4-16 GB de GPU o Mac.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan, y vLLM para la evaluacion (Tenet OpenEvals se ejecuto sobre vLLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-GGUF | 125B-A6B (179,5B en metadatos) | no disponible | Apache 2.0 | GGUF | Fine-tune Lancet + cuantizacion CKA |
| Qwen/Qwen3.8-Flash-Next | 125B-A6B | no disponible | Apache 2.0 (heredada) | safetensors | Modelo base del que deriva |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 125B-A6B | no disponible | Apache 2.0 | no disponible | Version sin cuantizar del mismo fine-tune |
| Variantes Compact/Edge de Tenet (Qwen4-16B, Gemma-4-14B, etc.) | 4B-16B | no disponible | Apache 2.0 | GGUF | Alternativas para 4-16 GB de VRAM |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de benchmarks.

## Limitaciones y advertencias

- El fine-tune "Abliterated" aplica una tecnica de de-refusal: puede reducir el comportamiento de rechazo del modelo base, lo que traslada al operador la responsabilidad de filtrar contenido inapropiado en produccion.
- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- El rendimiento en GPQA Diamond (0,3485) y MMLU-Pro (0,5129) es bajo en relacion con modelos frontera, por lo que no es adecuado para tareas de razonamiento cientifico avanzado sin validacion.
- Idiomas soportados limitados a en, zh y ru; el castellano no figura como idioma oficial, por lo que la calidad en espanol no esta garantizada.
- La longitud de contexto no esta publicada; es imprescindible medirla antes de disenar aplicaciones que dependan de ventanas largas.
- El tamano del repositorio (1056.9 GB) implica un coste de almacenamiento y descarga elevado si se quieren todos los niveles de cuantizacion.
- El modelo base Qwen3.8 puede emplear etiquetas think para razonamiento; el efecto del fine-tune sobre ese comportamiento no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento propios del autor, que no se detallan en la model card.
- Existen enlaces promocionales a servicios de pago (AppSec Pro Pack, creditos de GPU) en la model card; no afectan a la licencia del modelo pero deben considerarse al evaluar el ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
