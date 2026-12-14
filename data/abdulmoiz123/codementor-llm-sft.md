# Abdulmoiz123/codementor-llm-sft

## Resumen

CodeMentor-LLM SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario Abdulmoiz123 en Hugging Face. Se trata de un modelo de portafolio orientado a tareas de generacion de codigo, entrenado sobre una revision fijada del modelo base de Meta (commit 0cb88a4f764b7a12671c53f0838cd831a0843b95). El autor lo presenta explicitamente como un ejercicio de ajuste fino, no como un modelo de produccion.

La relevancia de esta ficha es principalmente documental: el propio autor reconoce en la model card que el modelo ajustado no supera al baseline sin ajuste (prompt-only) en la comparacion registrada sobre HumanEval. Es, por tanto, un caso util para estudiar el flujo completo de SFT con perdida solo sobre turnos del asistente y de DPO con pares de preferencia verificados funcionalmente, mas que un candidato para despliegue real.

El repositorio ocupa aproximadamente 0,2 GB, lo que es coherente con pesos en safetensors de un modelo de 3B parametros en precision reducida. No se dispone de informacion sobre licencia propia, idiomas declarados ni pipeline de inferencia en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3B (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia propia; sujeta a la licencia del modelo original Llama |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y vocabulario multilingue heredado de la familia Llama 3. Sobre esa base se aplica un ajuste fino supervisado (SFT) con perdida calculada unicamente sobre los turnos del asistente (assistant-only loss), lo que evita que el modelo aprenda a reproducir los turnos del usuario y concentra el gradiente en las respuestas objetivo.

La model card menciona tambien el uso de DPO (Direct Preference Optimization) con pares de preferencia verificados funcionalmente, es decir, pares donde la respuesta preferida ha pasado alguna comprobacion de ejecucion o test. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del ajuste. El autor fija una revision concreta del modelo base, lo que facilita la reproducibilidad del entrenamiento.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del modelo base Llama 3.2 3B Instruct, orientadas a completar, explicar y refactorizar codigo.
- Razonamiento basico y matematicas: limitadas por el tamano de 3B parametros del modelo base.
- Soporte de tool calling: no confirmado en la informacion proporcionada; el modelo base Llama 3.2 3B Instruct incluye soporte de function calling, pero no hay evidencia de que el ajuste lo preserve o lo mejore.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Estudio de pipelines de SFT: el modelo sirve como referencia para reproducir un flujo de ajuste fino con perdida solo en turnos del asistente sobre un modelo pequeno, util en docencia o en formacion de equipos.
- Experimentacion con DPO: los pares de preferencia verificados funcionalmente documentados por el autor permiten analizar como afecta el DPO a un modelo de 3B en tareas de codigo.
- Generacion de codigo asistida en local: con 3B parametros y pesos en safetensors, puede ejecutarse en una GPU de consumo para prototipos de autocompletado o explicacion de fragmentos de codigo, siempre que se acepte su calidad limitada.
- Base para comparaciones academicas: util como punto de partida en estudios que midan la diferencia entre un modelo ajustado y su baseline prompt-only en HumanEval y tareas similares.
- Evaluacion de riesgos de sobreajuste: al no superar al baseline en la comparacion registrada, es un caso practico para estudiar como el SFT puede degradar el rendimiento si el dataset es pequeno o poco diverso.
- Docencia sobre licencias de modelos abiertos: permite ilustrar como un modelo derivado hereda las restricciones de la licencia Llama original y como declarar correctamente la autoria y la procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el modelo ajustado no supera al baseline prompt-only en la comparacion registrada sobre HumanEval, sin aportar cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6-7 GB en fp16 para 3B parametros; aproximadamente 2-3 GB en cuantizacion de 4 bits (estimacion a partir del tamano del modelo base, no verificada para este ajuste).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o A100 para mayor throughput; una GPU de 8 GB es suficiente en fp16 para el modelo completo.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 8 GB o mas en fp16 y en GPU con 4-6 GB usando cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y vLLM son compatibles con pesos safetensors o convertibles a GGUF; TGI tambien es viable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeMentor-LLM SFT | 3B | no disponible | No supera al baseline prompt-only en HumanEval (segun el autor) | Sujeta a licencia Llama | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k tokens | Baseline de referencia del ajuste | Llama 3.2 Community License | Hugging Face, ampliamente desplegado |
| Qwen2.5-Coder-3B-Instruct | 3B | 32k tokens (ampliable) | Buen rendimiento en HumanEval y tareas de codigo | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16k tokens | Competitivo para su tamano en generacion de codigo | DeepSeek License | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de cifras de benchmark del modelo evaluado para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El autor reconoce que el modelo ajustado no supera al baseline prompt-only en la comparacion registrada sobre HumanEval, por lo que no aporta mejora medible en esa tarea.
- Sesgos conocidos: no documentados; hereda los sesgos del corpus de entrenamiento de Llama 3.2.
- Riesgo de alucinacion: alto en tareas de codigo, como en cualquier modelo de 3B; no se han publicado evaluaciones especificas.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base y del dataset de ajuste, que no se describe.
- Restricciones de licencia: el uso comercial queda sujeto a la licencia original de Llama; no se declara una licencia propia en el repositorio.
- Caveat para produccion: es un modelo de portafolio con cero descargas y sin pipeline declarado; no se recomienda su uso en produccion sin una evaluacion propia y sin verificar la integridad y procedencia de los pesos.
- No se especifican los datos de entrenamiento ni los hiperparametros, lo que dificulta la reproducibilidad y la auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdulmoiz123/codementor-llm-sft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Revision fijada del modelo base: 0cb88a4f764b7a12671c53f0838cd831a0843b95
- Informe de fase del proyecto CodeMentor-LLM: no disponible como enlace directo en la informacion proporcionada
- Paper de referencia del modelo base (Llama 3.2): no disponible en la informacion proporcionada
