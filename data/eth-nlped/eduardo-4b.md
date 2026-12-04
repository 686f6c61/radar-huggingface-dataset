# eth-nlped/Eduardo-4b

## Resumen

Eduardo-4B es un modelo de lenguaje de 4 mil millones de parametros especializado en tutoria matematica, desarrollado por el grupo eth-nlped (ETH Zurich, Laboratory for Learning and Reasoning). Se obtiene mediante un ajuste fino por aprendizaje por refuerzo multi-turno sobre Qwen/Qwen3.5-4B, con el objetivo explicito de ensenar al estudiante a resolver un problema en lugar de resolverlo por el. Fue presentado en el articulo *The Assistance Dilemma: Learning to Teach via Multi-Turn Reinforcement Learning* (arXiv:2610.06446).

El modelo aborda el llamado "dilema de la asistencia": un tutor que da la solucion demasiado pronto maximiza el exito inmediato pero reduce el aprendizaje transferible. Eduardo-4B se entrena en un aula simulada con dialogos de hasta 22 turnos frente a un estudiante congelado (Llama-3.1-8B-Instruct), sin anotaciones humanas, optimizando la ganancia de aprendizaje normalizada del estudiante en un post-test de transferencia cercana enmascarado.

Es relevante porque demuestra que el RL multi-turno con recompensas pedagogicas verificables puede inducir comportamiento docente (no revelar la respuesta, no nombrar el metodo antes de un intento del alumno) en un modelo pequeno de 4B. La arquitectura subyacente es la de Qwen3.5-4B, de tipo transformer multimodal, con un total real de 5.174.964.736 parametros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B, familia qwen3_5, multimodal image-text-to-text) |
| Parametros totales | 5.174.964.736 (aprox. 5,17B; la model card indica "4B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 10,4 GB) |
| Idiomas soportados | en (solo ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia qwen3_5 (la model card emplea `AutoModelForImageTextToText` y `AutoProcessor` para cargarlo). Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo multi-turno usando DPPO sobre veRL, durante 75 pasos. El entorno de entrenamiento es un aula simulada: el modelo tutoria a un estudiante congelado (Llama-3.1-8B-Instruct) en dialogos de hasta 22 turnos sobre problemas de Big-Math.

La recompensa es la ganancia de aprendizaje normalizada del estudiante en un post-test de transferencia cercana enmascarado: el estudiante resuelve una variante no vista del problema viendo solo sus propios turnos previos. Esta recompensa esta protegida por dos compuertas binarias evaluadas con Qwen3.6-27B: correccion factual y ausencia de entrega de la solucion. Los datos de entrenamiento son 10.000 problemas de Big-Math, de los cuales 9.876 cuentan con una variante de transferencia cercana validada. No se usan anotaciones humanas. El modelo emplea etiquetas think para razonamiento privado que el estudiante no ve.

## Capacidades

- Tutoria matematica multi-turno: guia al estudiante paso a paso sin resolver el problema por el.
- Razonamiento pedagogico: decide cuando dar una pista, cuando pedir un intento y cuando demostrar la idea clave en un ejemplo distinto.
- Razonamiento privado mediante etiquetas think, oculto al estudiante.
- Cumplimiento de restricciones explicitas: no revelar la respuesta final ni nombrar el metodo antes de un intento del alumno.
- Cierre controlado de la conversacion mediante el token `<end_of_conversation>`.
- Generacion de texto en ingles; capacidades multilingues no disponibles (solo ingles declarado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: limitado al bucle de tutoria; no se documenta soporte generico de agentes.
- Vision: la clase de carga es image-text-to-text por herencia de la base, pero no se documenta uso de vision en este ajuste.

## Casos de uso

- Tutoria matematica supervisada en entornos educativos: el modelo gestiona dialogos de hasta 22 turnos con un estudiante, aplicando la politica aprendida de no entregar la solucion. Adecuado porque su recompensa de entrenamiento premia explicitamente la transferencia de aprendizaje, no el exito inmediato.
- Investigacion en RL para educacion: sirve como referencia reproducible (codigo en GitHub, dataset de transferencia publico) para estudiar el dilema de la asistencia y disenar nuevas recompensas pedagogicas.
- Generacion de dialogos sinteticos de tutoria: puede producir conversaciones docente-alumno etiquetadas para entrenar o evaluar otros sistemas educativos, dado que opera sin anotaciones humanas en su pipeline.
- Evaluacion de asistentes educativos: util como linea base para medir si un asistente revela soluciones demasiado pronto o comete errores factuales, gracias a sus compuertas de correccion y no-entrega.
- Prototipado de sistemas de ayuda al estudio con oversight humano: desplegable via vLLM con la plantilla de system prompt documentada, mostrando solo la respuesta final al estudiante y manteniendo el razonamiento privado.
- Estudio del comportamiento pedagogico en modelos pequenos: permite analizar como un modelo de 4B adquiere conductas docentes complejas mediante RL multi-turno, comparandolo con la variante Eduardo-27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2610.06446 para detalles completos y benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,4 GB en bf16 (coincide con el tamano del repo); en cuantizacion a 8 bits rondaria 5-6 GB y a 4 bits unos 3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para bf16 con margen para contexto largo; RTX 4090 (24 GB) suficiente para bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB para bf16 (RTX 4080, 4090) y en tarjetas de 8 GB con cuantizacion, aunque esta no este publicada oficialmente.
- Opciones de despliegue: vLLM (comando documentado `vllm serve eth-nlped/Eduardo-4b`), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eduardo-4B | 5,17B | no disponible | Tutoria matematica por RL multi-turno | CC BY 4.0 | Hugging Face |
| Eduardo-27B | no disponible | no disponible | Misma receta sobre base mayor | no disponible | Hugging Face (eth-nlped/Eduardo-27b) |
| Qwen/Qwen3.5-4B | 4B (nominal) | no disponible | Modelo base generalista | no disponible | Hugging Face |

La comparativa con alternativas de tutoria matematica de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card advierte explicitamente de que no debe desplegarse con estudiantes reales sin supervision humana.
- Solo matematicas en ingles: entrenado y evaluado unicamente con problemas de matematicas en ingles y con un unico estudiante simulado congelado (Llama-3.1-8B-Instruct); la generalizacion a otros perfiles de estudiante no esta validada.
- Errores y filtraciones: el modelo puede cometer errores matematicos o entregar ocasionalmente la solucion, pese a las compuertas de entrenamiento.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion fuera del dominio matematico.
- Sesgos conocidos: no disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero la advertencia de artefacto de investigacion limita su idoneidad para produccion educativa real.
- Dependencia de la plantilla de system prompt: el comportamiento pedagogico se entrena con un prompt concreto; desviarse de el puede degradar la conducta docente.
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada, lo que complica el dimensionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eth-nlped/Eduardo-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo: https://arxiv.org/abs/2610.06446
- Codigo: https://github.com/eth-lre/EduardoRL
- Dataset de transferencia cercana: https://huggingface.co/datasets/dmacjam/eduardoRL-transfer-dataset
- Variante Eduardo-27B: https://huggingface.co/eth-nlped/Eduardo-27b
