# mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-32B-Qwen3-Unslop-v2, un fine-tune quirurgico de Qwen/Qwen3-32B orientado a la eliminacion de rechazos excesivos y de "slop" (relleno estilistico) en las respuestas. Lo desarrolla mr-andrey-isachenko dentro del proyecto Tenet Lab y se distribuye bajo licencia Apache 2.0. La cuantizacion se ha realizado con la receta CKA-protected de precision mixta en lugar de un pase uniforme de llama-quantize, lo que preserva mejor determinadas capas criticas.

El modelo base Qwen3-32B aporta una arquitectura transformer densa de 32.762.123.264 parametros, con soporte nativo de etiquetas think para razonamiento y una ventana de contexto larga. El fine-tune se apoya en tres datasets propios del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) para ajustar comportamiento conversacional, agentico y de uso de herramientas.

Su relevancia practica radica en que ofrece una alternativa lista para llama.cpp, Ollama, LM Studio y Jan, con pesos GGUF cuantizados y un pipeline de evaluacion abierto (Tenet OpenEvals). El repositorio ocupa 123,9 GB e incluye multiples niveles de cuantizacion, lo que permite desplegarlo desde GPUs de consumo hasta servidores con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta CKA-protected de precision mixta (niveles disponibles no detallados; se cita Q4_K_M en el ejemplo de Ollama) |
| Idiomas soportados | Ingles, chino, ruso (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del checkpoint BF16 padre disponible en el repo del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-32B, un transformer denso de aproximadamente 32,8 mil millones de parametros con soporte de modo de razonamiento mediante etiquetas think. Sobre esa base, el autor aplica un proceso denominado "Lancet engine", descrito como un fine-tune quirurgico de de-refusal y de-slop, es decir, orientado a reducir negativas innecesarias y a eliminar patrones de relleno en la generacion.

El ajuste utiliza tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere una combinacion de datos contrastivos, datos de evaluacion conversacional y datos de refuerzo con verificacion (RLVR) aplicados a tareas de SQL e incidentes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO adicionales.

La innovacion tecnica destacada en esta distribucion es la cuantizacion CKA-protected, que aplica precision mixta para proteger capas o tensores sensibles frente a la perdida de calidad que produce un pase uniforme de cuantizacion. El autor la presenta como parte del ecosistema CKA-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento con etiquetas think heredadas de Qwen3, lo que permite activar o desactivar el modo de pensamiento segun el caso.
- Generacion de codigo, segun las etiquetas del repositorio (coding) y el dataset de RLVR sobre SQL.
- Uso de herramientas y function calling, segun las etiquetas agentic y tool-use.
- Comportamiento agentico y razonamiento multi-paso, orientado a tareas con varios turnos y llamadas a herramientas.
- Reduccion de rechazos excesivos (de-refusal) y de respuestas con relleno (de-slop), que es el objetivo declarado del fine-tune.
- Capacidades multilingues limitadas a los tres idiomas indicados en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un estilo mas directo y menos plantillas de rechazo, gracias al ajuste de de-refusal y de-slop. Es adecuado para flujos donde el modelo base rechazaba peticiones legitimas por exceso de cautela.
- Generacion de codigo en produccion: la etiqueta coding y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revision de cambios o generacion de scripts, con la ventaja de que los pesos GGUF se ejecutan en infraestructura local.
- Asistentes agenticos con herramientas: el modelo puede encadenar llamadas a APIs y razonamiento multi-paso, lo que lo hace util para agentes que consultan bases de datos, ejecutan consultas SQL o resuelven incidentes tecnicos.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR apunta a tareas de diagnostico y consulta sobre datos, por lo que encaja en herramientas internas de observabilidad o soporte de bases de datos.
- Despliegue en estaciones de trabajo con Ollama o LM Studio: al estar en GGUF, se puede ejecutar en un portatil o una estacion con GPU de consumo usando Q4_K_M, sin depender de servicios en la nube.
- Evaluacion de instrucciones y matemáticas: los resultados en IFEval, GSM8K y MATH-500 lo hacen apto para tareas de seguimiento de instrucciones y resolucion de problemas numericos en entornos controlados.
- Experimentacion en investigacion: el pipeline Tenet OpenEvals y los datasets publicos permiten reproducir las metricas y comparar variantes de cuantizacion sobre el mismo checkpoint.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (medidos sobre el checkpoint BF16 padre con Tenet OpenEvals en vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni mediciones especificas sobre los pesos GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de 32,8 mil millones de parametros en GGUF, la huella depende del nivel de cuantizacion elegido (el ejemplo de Ollama usa Q4_K_M).
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el autor menciona una notebook de Colab para T4 en el repositorio tenet-lab, pero no se detalla el nivel de cuantizacion usado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Jan (segun las etiquetas del repositorio); el autor cita tambien vLLM para la evaluacion del checkpoint BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF | 32,8 B (denso) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-32B (base) | 32,8 B (denso) | No disponible | Apache 2.0 | Safetensors y GGUF oficiales |
| Tenet-32B-Qwen3-Unslop-v2 (BF16 padre) | 32,8 B (denso) | No disponible | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste de de-refusal puede aumentar la probabilidad de que el modelo responda a peticiones para las que el modelo base aplicaba salvaguardas; conviene revisar politicas de uso antes de desplegarlo en produccion.
- Los benchmarks declarados por el autor no estan verificados de forma independiente y se midieron sobre el checkpoint BF16, no sobre los pesos GGUF.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El soporte multilingue se limita a ingles, chino y ruso; no se garantiza calidad en castellano.
- La longitud de contexto no se especifica en la informacion proporcionada, por lo que no se puede confirmar el limite real de la ventana.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- El tamano del repositorio (123,9 GB) implica requisitos de almacenamiento considerables si se descargan todos los niveles de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Checkpoint BF16 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
