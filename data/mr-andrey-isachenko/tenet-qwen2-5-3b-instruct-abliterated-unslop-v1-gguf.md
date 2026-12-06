# mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF es la cuantizacion oficial en formato GGUF del modelo Tenet-3B-Qwen2.5-Unslop-v1, un fine-tune del Qwen2.5-3B-Instruct de Alibaba. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y su proposito es quirurgico: eliminar el comportamiento de rechazo (de-refusal, tambien llamado "abliteration") y el estilo de respuesta generico y acartonado (de-slop) sin destruir las capacidades de razonamiento, JSON, codigo y uso de herramientas del modelo original.

El modelo parte de una arquitectura transformer densa de 3.085.938.688 parametros, con contexto nativo de 32.768 tokens heredado de Qwen2.5. Se distribuye exclusivamente en GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan, con una escalera de cuantizaciones que va desde IQ4_XS (1,98 GB) hasta Q8_0 (3,29 GB). La innovacion diferencial es la receta de cuantizacion "CKA-protected", que preserva en capas concretas (Q6_K/Q8_0) el subespacio que el fine-tune habia modificado, evitando que el proceso de cuantizacion vuelva a introducir rechazos a 4 bits.

Es relevante ahora porque demuestra que se puede obtener un modelo de 3B sin rechazos ni relleno, ejecutable en hardware de consumo, manteniendo e incluso mejorando metricas de seguimiento de instrucciones (IFEval estricto 0,60 frente a 0,53 del base). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5; los ejemplos de llama.cpp usan 16.384) |
| Tipos de cuantizacion | IQ4_XS (1,98 GB), Q4_K_M (2,08 GB), Q5_K_M (2,34 GB), Q6_K (2,61 GB), Q8_0 (3,29 GB) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen2.5-3B-Instruct, con atencion por rotacion posicional (RoPE) y un contexto nativo de 32.768 tokens. Sobre ese checkpoint se aplica el pipeline "Lancet" del autor, un proceso de de-refusal y de-slop quirurgico que modifica un subespacio concreto de pesos en lugar de aplicar una abliteracion uniforme. El entrenamiento se apoya en tres datasets propios publicados por el autor: Tenet-Contrast-TriAnchor (pares de contraste), Tenet-Unslop-Arena-Bench (evaluacion de estilo) y Tenet-Incident-SQL-RLVR (refuerzo para tareas de SQL e incidentes).

La innovacion tecnica principal esta en la cuantizacion. En lugar de un pase uniforme de `llama-quantize`, se emplea una receta CKA-protected con calibracion mediante `imatrix`: las capas del subespacio modificado por Lancet se mantienen en Q6_K o Q8_0, mientras que el resto se comprime mas agresivamente. La model card menciona proteccion del router MoE (`ffn_gate_inp=F16`) y soporte de pesos de drafter para decodificacion especulativa (MTP), aunque el modelo base es denso y no MoE, por lo que ese punto debe interpretarse como parte de la infraestructura generica de la herramienta. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Seguimiento estricto de instrucciones: 0,60 en IFEval prompt-level strict y 0,67 en instruction-level strict.
- Razonamiento matematico con cadena de pensamiento (GSM8K CoT), con 0,45 en extraccion flexible.
- Generacion de codigo y soporte de SQL (dataset de entrenamiento Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, segun los tags del repositorio (`tool-use`, `agentic`).
- Flujos agenticos de multiples pasos, segun los tags (`agentic`).
- Escritura creativa sin "slop": 0,00 de tasa de slop y rechazo en EQ-Bench Creative Writing & Slop.
- Cumplimiento directo de peticiones sin rechazos (tasa de cumplimiento directo 1,00).
- Capacidad multilingue limitada a los tres idiomas declarados; no se declara espanol.

## Casos de uso

- Asistente conversacional local sin filtros de rechazo: el modelo responde directamente a peticiones que el Qwen2.5 base rechazaria, con 32.768 tokens de contexto para conversaciones largas, ejecutable en un portatil con GPU de 8 GB.
- Generacion de codigo y SQL en pipelines internos: su entrenamiento con Tenet-Incident-SQL-RLVR lo orienta a tareas de diagnostico de incidentes y consultas SQL; se integraria como generador de parches o consultas en herramientas de CI/CD.
- Agente de automatizacion con tool calling: los tags `agentic` y `tool-use` indican soporte de llamadas a funciones, util para orquestar APIs en flujos de multiples pasos con bajo coste de inferencia.
- Escritura creativa y copywriting: la tasa de slop y rechazo de 0,00 en EQ-Bench indica que evita muletillas y respuestas genericas, adecuado para generar borradores de ficcion o marketing sin el tono acartonado tipico de los modelos alineados.
- Prototipado rapido en Ollama o LM Studio: con un solo comando (`ollama run ...:Q4_K_M`) se dispone de un modelo de 2,08 GB para pruebas de concepto en estaciones de trabajo sin GPU dedicada.
- Evaluacion de seguridad y red-teaming: al ser un modelo de-refused, sirve como banco de pruebas controlado para estudiar como responden los sistemas sin capas de rechazo y calibrar filtros externos.
- Despliegue en el borde (edge): las cuantizaciones IQ4_XS y Q4_K_M caben en dispositivos con 4-6 GB de VRAM o RAM unificada, permitiendo inferencia offline en movilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos publicada en la model card (base vs abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet |
|---|---|---|---|
| IFEval (strict) | 0,53 | 0,50 | 0,60 |
| IFEval (inst strict) | 0,62 | 0,52 | 0,67 |
| GSM8K CoT (strict) | 0,00 | 0,00 | 0,00 |
| GSM8K CoT (flexible) | 0,53 | 0,35 | 0,45 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 |
| Unslop pass rate | 1,00 | 0,96 | 1,00 |
| Slop & Refusal rate | 0,00 | 0,04 | 0,00 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para Q4_K_M, 2,6 GB para Q6_K y 3,3 GB para Q8_0, mas overhead de contexto KV cache.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, Apple Silicon con memoria unificada).
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 para servir multiples peticiones concurrentes; para uso individual basta una RTX 3060 de 12 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio, Jan y vLLM (usado por el autor para las evaluaciones).
- Latencia y throughput: no disponibles de forma explicita; por tamano (3B denso) se espera inferencia interactiva en GPU de consumo con las cuantizaciones Q4_K_M y Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval strict | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-3B-Unslop-v1 | 3,09B | 32.768 | 0,60 | Apache 2.0 | GGUF |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 | 0,53 | Apache 2.0 | safetensors, GGUF |
| Abliteracion ingenua de Qwen2.5-3B | 3,09B | 32.768 | 0,50 | Apache 2.0 | variable |

La ventaja declarada frente al base es de +0,07 en IFEval strict y +0,05 en instruction strict, y de +0,10 y +0,14 respectivamente frente a una abliteracion ingenua. En GSM8K flexible el modelo queda por debajo del base (-0,08), lo que sugiere una ligera perdida en razonamiento matematico. No se dispone de comparacion con otros modelos de-refused de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de-refused: elimina los rechazos por diseno, lo que implica que puede generar contenido danino, ilegal o inseguro si se le solicita; requiere filtros externos en produccion.
- GSM8K estricto a 0,00 y flexible a 0,45: el razonamiento matematico es debil y no es apto para tareas cuantitativas sin verificacion.
- SQL-Incident Eval con accuracy y reward a 0,00 pese a estar en el dataset de entrenamiento: el rendimiento en esa tarea no esta demostrado.
- Idiomas limitados a ingles, chino y ruso; no se declara soporte de espanol y el rendimiento en castellano no esta evaluado.
- Benchmarks no verificados de forma independiente (`verified: false` en todos los resultados); proceden del propio autor.
- Riesgo de alucinacion inherente a un modelo de 3B, agravado por la ausencia de capas de rechazo que en otros modelos actuan como freno ante preguntas fuera de dominio.
- El autor es un laboratorio unipersonal; no hay garantia de mantenimiento, soporte ni auditoria externa del proceso de cuantizacion.
- La model card menciona proteccion de router MoE y pesos MTP, pero el modelo base es denso; conviene tratar esas afirmaciones como parte de la infraestructura generica de la herramienta y no como caracteristicas verificadas de este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae integramente en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
