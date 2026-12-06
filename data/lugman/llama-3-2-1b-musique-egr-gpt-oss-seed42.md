# lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-Seed42 es un ajuste fino supervisado del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo esta especializado en responder preguntas de razonamiento multi-salto (multi-hop) del conjunto de datos MuSiQue, concretamente preguntas de 2 y 3 saltos. Se entrena sobre 2.000 ejemplos cuyas soluciones docentes fueron reescritas por gpt-oss-120b mediante una tecnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solucion en el estilo de las respuestas propias del modelo estudiante para la misma tarea.

El modelo parte de la arquitectura Llama 3.2 de 1B parametros (1.235.814.400 parametros reales segun los pesos en safetensors) y hereda la ventana de contexto y el tokenizador del modelo base. Su relevancia radica en que demuestra una estrategia de destilacion de estilo sobre un modelo pequeno para una tarea concreta de razonamiento multi-salto, con semilla de entrenamiento fija (seed 42) para reproducibilidad.

Se trata de un artefacto de investigacion mas que de un modelo de proposito general: su rendimiento cae drasticamente fuera de la tarea MuSiQue (como muestran los benchmarks de MATH, IFEval, ARC-Challenge y MBPP), lo que sugiere un ajuste muy orientado al dominio y un posible olvido catastrofico de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, con 1.235.814.400 parametros, inicializado desde meta-llama/Llama-3.2-1B-Instruct. El ajuste fino se realiza sobre 2.000 preguntas de MuSiQue (2 y 3 saltos) procedentes del dataset lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuracion `egr`. Las soluciones docentes originales fueron reescritas por gpt-oss-120b aplicando Exemplar-Guided Rewriting (EGR), una tecnica que reescribe cada solucion en el estilo de las respuestas que el propio modelo estudiante produce para la misma tarea, con el objetivo de alinear la distribucion del texto docente con la del alumno.

El entrenamiento consta de tres epocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda epoca respectivamente. La semilla de entrenamiento es 42. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se especifican innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas de razonamiento multi-salto (2 y 3 saltos) en el dominio MuSiQue.
- Razonamiento encadenado sobre contextos de multiples parrafos para resolver preguntas que requieren combinar varias piezas de informacion.
- Generacion conversacional basica heredada del modelo base Instruct.
- Capacidad limitada de seguir instrucciones (IFEval 36,2 %), lo que indica un cumplimiento de instrucciones debil tras el ajuste.
- Capacidad limitada de resolucion de problemas matematicos (MATH 5,9 %) y de generacion de codigo (MBPP 36,1 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el modelo esta orientado a multi-hop dentro de MuSiQue, no a agentes genericos.
- Capacidades multilingues: solo ingles (`en`).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de destilacion de estilo: el modelo sirve como banco de pruebas para medir el impacto de Exemplar-Guided Rewriting frente a ajuste fino convencional sobre un modelo pequeno, comparando las ramas `epoch-1` y `epoch-2`.
- Investigacion en razonamiento multi-salto: util para estudiar como un modelo de 1B parametros aborda preguntas de 2 y 3 saltos y donde falla la cadena de razonamiento.
- Generacion de respuestas de referencia en pipelines de anotacion: puede producir borradores de respuesta para preguntas MuSiQue que luego se revisan manualmente, dado su F1 de 43,2 % en la tarea.
- Baseline en experimentos academicos: como punto de comparacion reproducible (seed 42) frente a otros ajustes sobre Llama-3.2-1B-Instruct en tareas de QA multi-salto.
- Prototipado de sistemas de QA sobre documentos: para validar arquitecturas de recuperacion y respuesta en un entorno de bajo coste computacional antes de escalar a modelos mayores.
- Analisis de olvido catastrofico: el contraste entre el rendimiento en MuSiQue y el bajo rendimiento en MATH, IFEval, ARC-Challenge y MBPP lo hace util para estudiar la perdida de capacidades generales tras un ajuste de dominio.
- Educacion e investigacion sobre alineacion de modelos pequenos: permite ilustrar como el estilo de las soluciones docentes afecta al aprendizaje de un modelo estudiante.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje, segun la model card:

| Benchmark | Resultado |
|---|---|
| MuSiQue (F1) | 43,2 |
| MuSiQue (exact match) | 34,6 |
| MATH (accuracy) | 5,9 |
| IFEval (accuracy) | 36,2 |
| ARC-Challenge (accuracy) | 37,0 |
| MBPP (pass rate) | 36,1 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.235.814.400 parametros, en precision completa (fp32) se requieren aproximadamente 4,9 GB solo para pesos; en fp16/bf16 unos 2,5 GB; en cuantizacion de 8 bits alrededor de 1,2 GB y en 4 bits en torno a 0,6-0,7 GB, sin contar cache KV ni overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para fp32 se recomienda al menos 8 GB. En entornos de servidor, A100 o H100 no son necesarias para este tamano, pero permiten mayor throughput en batching.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer actuales, incluso en cuantizacion de 4 bits en GPUs de gama baja.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible, aunque al ser safetensors de Llama 3.2 son convertibles a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MuSiQue (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-Seed42 | 1,24 B | no disponible | 43,2 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1,24 B | no disponible | no disponible | llama3.2 | Hugging Face |
| Alternativas de 1-3B ajustadas a QA multi-salto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos comparables en MuSiQue, por lo que la comparativa cuantitativa no puede completarse. La comparacion mas directa disponible es con el modelo base Llama-3.2-1B-Instruct, del que este modelo hereda arquitectura, tokenizador y licencia.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a MuSiQue y el rendimiento fuera de esa tarea es muy bajo (MATH 5,9 %, IFEval 36,2 %, ARC-Challenge 37,0 %, MBPP 36,1 %), lo que sugiere olvido catastrofico de capacidades generales.
- Riesgo de alucinacion: como todo modelo generativo de 1B parametros, puede producir respuestas plausibles pero incorrectas, especialmente en cadenas de razonamiento multi-salto largas.
- Limitacion de idioma: solo se declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no se documentan en la informacion disponible; al heredar del modelo base Llama 3.2, puede arrastrar los sesgos de este.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de un despliegue en produccion.
- Reproducibilidad limitada al contexto del experimento: la semilla 42 y las ramas `epoch-1` y `epoch-2` facilitan la reproducibilidad, pero no se documentan hiperparametros ni composicion exacta del dataset.
- No recomendado como modelo de proposito general ni para tareas de codigo, matematicas o seguimiento de instrucciones sin una evaluacion previa especifica.
- Fecha de creacion y actualizacion del repositorio (diciembre de 2026) posteriores a la fecha habitual de publicacion de Llama 3.2; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
