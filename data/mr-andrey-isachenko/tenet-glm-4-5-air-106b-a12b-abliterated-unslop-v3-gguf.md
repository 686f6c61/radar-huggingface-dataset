# mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del modelo Tenet-106B-A12B-GLM4.5-Unslop-v3, un ajuste fino del GLM-4.5-Air de Z.ai (zai-org) realizado por mr-andrey-isachenko. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 110.468.824.832 parametros totales y aproximadamente 12.000 millones de parametros activos por token, del que esta version es una derivada orientada a eliminar comportamientos de rechazo excesivo y "slop" (verbosidad y respuestas genericas) mediante la tecnica que el autor denomina Lancet.

La relevancia de esta ficha radica en que combina dos cosas poco habituales: por un lado, un fine-tune quirurgico sobre un MoE de gran tamano con licencia Apache-2.0; por otro, una receta de cuantizacion mixta protegida por CKA (analisis de alineacion de representaciones) en lugar de un `llama-quantize` uniforme. El resultado se distribuye en formato GGUF para llama.cpp, Ollama, LM Studio y Jan, lo que permite ejecutar un modelo de 106B-A12B en hardware de consumo con las cuantizaciones adecuadas.

El repositorio acumula 18.316 descargas y esta etiquetado para conversacion, codigo, uso agentico y tool calling, con soporte declarado de ingles, chino y ruso. Incluye ademas decodificacion especulativa (MTP) y una coleccion de datasets propios del autor para contraste, evaluacion de "unslop" y RLVR sobre SQL de incidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y decodificacion especulativa |
| Parametros totales | 110.468.824.832 (110,47B) |
| Parametros activos | Aproximadamente 12B (denominacion A12B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA; se menciona Q4_K_M como ejemplo de ejecucion |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base GLM-4.5-Air es un transformer de mezcla de expertos con 110,47B parametros totales y unos 12B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. El autor anade sobre esta base un ajuste fino denominado Lancet, descrito como una "cirugia" de de-rechazo y de-slop: se modifican selectivamente las representaciones asociadas a respuestas evasivas o excesivamente genericas sin reentrenar el modelo completo. El proceso se apoya en los datasets propios Tenet-Contrast-TriAnchor (pares de contraste), Tenet-Unslop-Arena-Bench (evaluacion de estilo) y Tenet-Incident-SQL-RLVR (refuerzo con verificacion sobre SQL de incidentes).

La innovacion tecnica mas destacable esta en la cuantizacion: en lugar de aplicar una precision uniforme con `llama-quantize`, se emplea una receta mixta protegida por CKA que preserva las capas y expertos mas sensibles a la degradacion. El modelo conserva las etiquetas MTP (multi-token prediction) y decodificacion especulativa del base, lo que acelera la generacion en llama.cpp. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset de ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH-500.
- Generacion de codigo y tareas de programacion, con etiqueta explicita "coding".
- Tool calling y function calling para integracion en pipelines.
- Uso agentico y razonamiento multi-paso (etiquetas "agentic" y "tool-use").
- Modo de razonamiento con etiquetas think heredado del base GLM-4.5-Air.
- Decodificacion especulativa mediante MTP para reducir latencia.
- Ajuste de estilo orientado a reducir rechazos innecesarios y respuestas vacias ("unslop").
- Compatibilidad con endpoints y con el ecosistema llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno y, gracias a su naturaleza MoE con 12B activos, puede servir varias sesiones concurrentes en una sola GPU de 80 GB con cuantizacion Q4_K_M.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar diffs o generar tests, con la ventaja de que el GGUF se ejecuta en llama.cpp sin dependencias de CUDA propietarias.
- Agentes autonomos de operaciones: la combinacion de razonamiento multi-paso y tool calling permite construir agentes que consulten APIs, ejecuten consultas SQL y encadenen acciones, apoyandose en el dataset de RLVR sobre SQL de incidentes del autor.
- Asistente de analisis de datos: con capacidades matematicas verificadas en MATH-500 (75,6%) y GSM8K (88,8%), es adecuado para interpretar resultados, generar formulas y explicar calculos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones GGUF permiten ejecutar el modelo en equipos con 24-48 GB de VRAM combinada, algo inviable con el base en bf16.
- Investigacion sobre alineacion y estilos de respuesta: el ajuste "unslop" y los datasets de contraste lo convierten en una pieza util para estudiar como se modifica el comportamiento de rechazo sin reentrenar el modelo completo.
- Procesamiento multilingue en ingles, chino y ruso: util para equipos que necesitan un unico modelo para documentacion tecnica en esos tres idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 82,44% |
| IFEval | Instruction-level Strict Accuracy | 87,53% |
| MATH-500 | Accuracy | 75,60% |
| GSM8K | Strict Match (CoT) | 78,47% |
| GSM8K | Accuracy | 88,78% |
| GSM8K | Flexible Extract | 88,78% |
| GPQA Diamond | Accuracy (zero-shot) | 41,41% |
| MMLU-Pro | Accuracy | 46,23% |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base GLM-4.5-Air para comparar directamente, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 423,5 GB, lo que corresponde a todas las cuantizaciones juntas. Una Q4_K_M de un modelo de 110B se situa aproximadamente en 60-70 GB de VRAM, aunque la cifra exacta no se detalla en la informacion disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para cuantizaciones altas. Para Q4_K_M es posible usar dos RTX 4090 (48 GB combinados) solo con cuantizaciones mas agresivas; con 24 GB en una sola tarjeta no cabe.
- GPU de consumo: cabe en equipos con 48 GB o mas de VRAM combinada (por ejemplo, dos RTX 4090 o una RTX 6000 Ada). En Mac con memoria unificada de 64 GB o superior es viable mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM para la version safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP deberia reducir la latencia frente a una generacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-GLM-4.5-Air-106B-A12B-Unslop-v3 (este) | 110,47B | ~12B | No disponible | Apache-2.0 | GGUF |
| zai-org/GLM-4.5-Air (base) | 110,47B | ~12B | No disponible | Apache-2.0 | Safetensors |
| Qwen3-235B-A22B | 235B | 22B | No disponible | Apache-2.0 | Safetensors, GGUF |
| DeepSeek-V3 | 671B | 37B | No disponible | Licencia propia | Safetensors |

La comparativa se limita a la categoria MoE de gran tamano con licencia permisiva. Frente al GLM-4.5-Air original, esta version anade el ajuste de estilo y la receta de cuantizacion CKA, pero no se dispone de datos que cuantifiquen la mejora en benchmarks respecto al base. Frente a Qwen3-235B-A22B y DeepSeek-V3, el modelo de esta ficha es mas pequeno en parametros totales y activos, lo que reduce los requisitos de hardware a costa de capacidad bruta.

## Limitaciones y advertencias

- Los benchmarks estan declarados por el autor y no han sido verificados de forma independiente; deben tomarse como orientativos.
- El ajuste "unslop" y "de-rechazo" puede reducir la tendencia del modelo a negarse a responder, lo que incrementa el riesgo de contenido inapropiado o de alucinacion en dominios sensibles. Requiere filtros y evaluacion propios en produccion.
- El soporte multilingue declarado se limita a ingles, chino y ruso; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No se especifica la longitud de contexto en la informacion disponible, un dato critico para planificar despliegues con conversaciones largas.
- El tamano del modelo (110B totales) exige hardware de gama alta o cuantizaciones agresivas; no es apto para GPUs de 24 GB en una sola tarjeta.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base GLM-4.5-Air y los datasets del autor deben verificarse por separado antes de un despliegue en produccion.
- El repo incluye material promocional y enlaces a servicios de pago del autor; conviene separar la evaluacion tecnica de la comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Modelo sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI Paper v4: https://doi.org/10.5281/zenodo.24945467
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de evaluacion unslop: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset RLVR SQL: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
