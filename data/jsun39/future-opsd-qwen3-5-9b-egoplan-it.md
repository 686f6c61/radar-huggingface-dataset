# jsun39/Future-OPSD-Qwen3.5-9B-EgoPlan-IT

## Resumen

Future-OPSD-Qwen3.5-9B-EgoPlan-IT es un modelo vision-lenguaje (VLM) para comprension de video y prediccion de acciones futuras, desarrollado por Jingchen Sun y colaboradores y publicado por el usuario jsun39 en Hugging Face. Se construye sobre Qwen/Qwen3.5-9B mediante un proceso de ajuste fino con Future-OPSD (On-Policy Self-Distillation), una tecnica descrita en el articulo "Learning Video Foresight Reasoning from Unlabeled Videos via On-Policy Self-Distillation" (arXiv:2611.26954).

El modelo resuelve el problema de entrenar razonamiento prospectivo sobre video sin etiquetas de respuesta: el estudiante observa solo el video pasado y genera su propio razonamiento y respuesta, mientras un profesor congelado (copia del mismo modelo) ve ademas los fotogramas futuros reales y los de un video no relacionado. La ventaja por token combina el contraste entre futuro real y futuro ajeno con el termino de destilacion profesor-estudiante.

La relevancia actual radica en que demuestra que es posible mejorar la planificacion de siguiente accion en video sin anotaciones humanas ni modelos de recompensa externos. El modelo tiene 9.409.813.744 parametros, se distribuye en safetensors con licencia Apache-2.0 y esta pensado para inferencia con transformers (>= 5.x) y vLLM 0.30.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal capaz de procesar imagen y video junto con texto. Sobre esa base se aplica Future-OPSD, un esquema de aprendizaje por auto-destilacion on-policy: el alumno ve unicamente el video observado y muestrea su propio razonamiento y respuesta; un profesor congelado (copia identica del modelo) ve ademas los fotogramas futuros reales como contexto privilegiado y, en paralelo, los fotogramas futuros de un video no relacionado. La ventaja por token combina el contraste entre futuro real y futuro ajeno con el termino de destilacion profesor-alumno, con lambda = 0.75 y baseline de media por batch.

El entrenamiento usa EgoPlan-IT (construido a partir de los datos de entrenamiento de SEED-Bench-R1), con los fotogramas futuros como contexto privilegiado y sin etiquetas de respuesta, sin trazas de razonamiento ni modelos de recompensa externos. El schedule es de 100 pasos x 256 consultas (25.6K consultas), un rollout on-policy por consulta, learning rate 1e-6 y 8 GPUs B200. La semilla de datos y rollout es 31, elegida entre 30, 31 y 32 por minimizar el numero de puntuaciones por debajo del modelo base en TwiFF-Bench (CoT, Ans., Avg), SEED-Bench-R1 (L1, L2, L3) y la media general. El formato de salida entrenado usa etiquetas reason y answer, con un system prompt especifico que debe reutilizarse en inferencia.

## Capacidades

- Comprension de video: procesa clips de video (32 fotogramas en el protocolo de evaluacion) y responde preguntas sobre su contenido.
- Prediccion de siguiente accion: dado un video de acciones pasadas, anticipa lo que hara la persona a continuacion.
- Razonamiento prospectivo explicito: genera primero una cadena de razonamiento (etiquetas reason) y despues la respuesta final (etiquetas answer).
- Comprension de imagenes y texto: pipeline image-text-to-text, heredado de la base Qwen3.5-9B.
- Planificacion cerrada de siguiente accion en dominios de cocina y actividades cotidianas (EgoPlan-IT, EPIC-KITCHENS).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card usa `enable_thinking=False` en los ejemplos; el razonamiento se emite dentro de las etiquetas reason.

## Casos de uso

- Prediccion de siguiente accion en video egocentrico: dado un clip de EPIC-KITCHENS o similar, el modelo razona sobre el estado actual y predice la accion inmediata siguiente; es adecuado porque fue entrenado especificamente en EgoPlan-IT con ese objetivo.
- Asistencia a personas con discapacidad o tareas de cocina: el modelo puede describir el paso siguiente en una receta o procedimiento a partir de un video de la preparacion, aprovechando su capacidad de razonamiento prospectivo.
- Analisis de videos de entrenamiento deportivo o industrial: revisar secuencias de acciones y anticipar el movimiento siguiente para generar feedback automatico, gracias a la comprension temporal de 32 fotogramas.
- Anotacion asistida de datasets de video: usar el modelo para proponer etiquetas de siguiente accion y razonamientos que un humano revisa y corrige, reduciendo el coste de anotacion.
- Investigacion en aprendizaje sin etiquetas: servir como referencia reproducible del metodo Future-OPSD para experimentos de auto-destilacion on-policy sobre video, con codigo y scripts publicados.
- Evaluacion comparativa de VLMs en benchmarks temporales: el modelo incluye protocolo de evaluacion en TwiFF-Bench, SEED-Bench-R1, TempCompass, TemporalBench, Video-MME y MVBench, util para medir progreso en razonamiento temporal.
- Sistemas de vigilancia o monitorizacion de procesos: anticipar la accion siguiente en una secuencia de video para disparar alertas o automatizaciones, siempre que el dominio se parezca al de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los benchmarks evaluados (TwiFF-Bench, SEED-Bench-R1 L1/L2/L3, TempCompass, TemporalBench, Video-MME, MVBench) y el protocolo (vLLM, decodificacion greedy, 32 fotogramas, system prompt especifico, presupuesto de razonamiento de 512 tokens, juez Qwen3.6-27B para TwiFF-Bench), pero no incluye las cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros, en bf16 se necesitan aproximadamente 18.8 GB solo para pesos, mas overhead de activaciones y cache KV para video (32 fotogramas), por lo que se recomienda al menos 24 GB en bf16.
- GPU recomendadas: el entrenamiento uso 8 x B200; para inferencia se puede emplear A100 (40/80 GB), H100 (80 GB) o GPUs consumer de gama alta.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16, siempre que la longitud de video y el presupuesto de tokens lo permitan; cuantizaciones de 4 bits no estan documentadas en la model card.
- Opciones de despliegue: vLLM 0.30 (version usada en la evaluacion) y transformers >= 5.x con `AutoModelForImageTextToText` y `AutoProcessor`; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos numericos de benchmarks ni comparaciones directas con otros VLMs de tamano o tarea similar, por lo que no es posible construir una tabla comparativa fiable sin inventar cifras.

## Limitaciones y advertencias

- Entrenado solo para planificacion cerrada de siguiente accion en EgoPlan-IT; el rendimiento fuera de ese dominio (otras tareas de video o de imagen) no esta documentado.
- No se han publicado cifras de benchmarks en la informacion disponible, por lo que no se puede verificar su ventaja frente al modelo base.
- Riesgo de alucinacion en la prediccion de acciones futuras: el modelo genera razonamientos y respuestas sin garantia de correccion sobre el futuro real.
- Sesgos conocidos: no disponibles; los videos de EgoPlan-IT provienen de EPIC-KITCHENS, lo que puede introducir sesgo de dominio (cocina, entorno domestico, demografia concreta).
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento conservan sus terminos; los videos de EgoPlan-IT provienen de EPIC-KITCHENS con licencia CC BY-NC 4.0, lo que puede limitar el uso comercial derivado de esos datos.
- Requiere el system prompt especifico y el formato de etiquetas reason/answer para funcionar como fue entrenado; usarlo con otro prompt puede degradar el rendimiento.
- Dependencia de versiones concretas: transformers 5.17 y vLLM 0.30.0 en la evaluacion; versiones anteriores pueden no soportar la arquitectura qwen3_5.
- El modelo se publica con 74 descargas y 0 likes en el momento de la ficha; es un artefacto de investigacion, no un modelo con validacion amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jsun39/Future-OPSD-Qwen3.5-9B-EgoPlan-IT
- Paper: https://arxiv.org/abs/2611.26954
- Codigo: https://github.com/Jingchensun/future-opsd
- Pagina del proyecto: https://jingchensun.github.io/future-opsd/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluacion: https://huggingface.co/datasets/TencentARC/SEED-Bench-R1
