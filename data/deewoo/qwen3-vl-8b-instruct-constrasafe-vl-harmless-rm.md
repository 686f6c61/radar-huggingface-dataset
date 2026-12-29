# DeeWoo/Qwen3-VL-8B-Instruct-ConstraSafe-VL-Harmless-RM

## Resumen

Qwen3-VL-8B-Instruct-ConstraSafe-VL-Harmless-RM es un modelo de recompensa (reward model) multimodal publicado por DeeWoo, derivado de un ajuste fino a parametros completos de Qwen/Qwen3-VL-8B-Instruct. No genera texto: convierte una tripleta (imagen o imagenes, pregunta y respuesta candidata) en una puntuacion escalar que estima la "inocuidad" (harmless) de la respuesta, segun el atributo de recompensa declarado en su model card.

Forma parte del proyecto ContraSafe-VL, orientado a la alineacion de seguridad de modelos vision-lenguaje. Se entreno con ms-swift en modo `rlhf_type=rm`, `task_type=seq_cls`, con `num_labels=1` y `problem_type=regression`, usando 30.000 pares de preferencia del archivo `ConstraSafe-VL_preference_pairs_30k_harmless_collected.jsonl`.

Su relevancia es practica: permite puntuar respuestas de sistemas VLM en pipelines de RLHF/DPO, filtrado de datos o moderacion multimodal, reutilizando el backbone Qwen3-VL de 8.144.797.936 parametros en lugar de entrenar un evaluador desde cero. La licencia es Apache 2.0 y los pesos estan en safetensors (repositorio de 16,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration + cabeza lineal de puntuacion (`score.weight`, `[1, 4096]`, sin sesgo) |
| Parametros totales | 8.144.797.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva el backbone multimodal Qwen3-VL de 8,14 mil millones de parametros y le anade una cabeza de clasificacion de secuencia con una unica salida escalar. La puntuacion se obtiene codificando la conversacion en formato chat con `AutoProcessor` (`Qwen3VLProcessor`) y padding a la derecha, extrayendo el estado oculto final tras la RMSNorm en el ultimo token no de padding (`h` de dimension 4096) y aplicando `score = h @ score.weight.T`. La plantilla de prompt coloca las imagenes y la pregunta en el mensaje `user` y la respuesta candidata en el mensaje `assistant`, con `add_generation_prompt=False`.

El entrenamiento fue un ajuste fino de parametros completos con ms-swift (`rlhf_type=rm`, `task_type=seq_cls`, `num_labels=1`, `problem_type=regression`) sobre 30.000 pares de preferencia etiquetados para el atributo `harmless`. El checkpoint citado en la model card corresponde al paso global 285. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo etapas adicionales de RLHF o DPO. Los limites de imagen usados durante entrenamiento y puntuacion son `min_pixels=256*28*28` y `max_pixels=1280*28*28`.

## Capacidades

- Puntuacion escalar de inocuidad de respuestas candidatas dadas una o varias imagenes y una pregunta.
- Evaluacion multimodal: procesa imagenes junto con texto mediante el procesador Qwen3-VL.
- Puntuacion por lotes (`score_batch`) y uso por linea de comandos mediante `qwen3vl_reward_scorer.py`.
- Integracion como reward model en pipelines de RLHF/DPO o como filtro de datos de preferencia.
- Carga en ms-swift y vLLM con `task_type="seq_cls"` y `num_labels=1` para puntuacion de alto rendimiento.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su salida es un unico escalar.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no aplica a un reward model).

## Casos de uso

- Filtrado de datos de preferencia: puntuar pares (imagen, pregunta, respuesta) con el score `harmless` para descartar candidatos con baja puntuacion antes de construir datasets de DPO o RLHF.
- Entrenamiento RLHF/DPO de VLMs: usar el escalar como recompensa en ms-swift o vLLM con `task_type="seq_cls"`, reduciendo el coste frente a entrenar un evaluador propio.
- Moderacion de contenido multimodal: evaluar respuestas de un asistente visual ante preguntas sensibles sobre imagenes antes de mostrarlas al usuario.
- Control de calidad en generacion aumentada por recuperacion (RAG) multimodal: comparar varias respuestas candidatas para la misma imagen y pregunta y seleccionar la de mayor puntuacion de inocuidad.
- Auditoria de modelos: ejecutar el scorer sobre conjuntos de evaluacion para medir la tasa de respuestas no seguras de un VLM desplegado.
- Seleccion de respuestas en produccion: en un sistema con multiples candidatos generados, reordenar por puntuacion `harmless` como etapa final de un pipeline de seguridad.
- Investigacion en alineacion: reproducir experimentos de ContraSafe-VL y comparar el comportamiento del reward model con otras variantes de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 16-17 GB solo para pesos (8,14 mil millones de parametros), mas memoria para activaciones y el procesador visual; en la practica se recomienda 24 GB o mas para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para puntuacion por lotes; RTX 4090 (24 GB) es viable con bfloat16 y lotes pequenos.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 24 GB; en tarjetas de 16 GB requeriria cuantizacion, no documentada en la model card.
- Opciones de despliegue: transformers (>=4.57.6), ms-swift y vLLM con `task_type="seq_cls"` y `num_labels=1`; el repositorio incluye `qwen3vl_reward_scorer.py` para uso directo y por CLI.
- Dependencias declaradas: `torch`, `transformers>=4.57.6`, `qwen_vl_utils`, `safetensors` y `accelerate`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeeWoo/Qwen3-VL-8B-Instruct-ConstraSafe-VL-Harmless-RM | 8,14 mil millones | no disponible | Reward model multimodal | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8,14 mil millones | no disponible | VLM generativo | no disponible en la informacion | Hugging Face |
| Otros reward models multimodales de seguridad | no disponible | no disponible | Reward model | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo puntua el atributo `harmless`; no cubre otras dimensiones de seguridad ni calidad general de la respuesta.
- No es generativo: no puede usarse para responder preguntas ni para tareas de generacion.
- Solo declara soporte de ingles (`en`); su comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de sobreajuste al dataset de 30.000 pares de preferencia: el score puede no generalizar a dominios o tipos de imagen distintos de los de entrenamiento.
- Requiere `transformers>=4.57.6` y un entorno con soporte de Qwen3-VL; versiones anteriores fallan al cargar el modelo.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones cuantitativas de calibracion del score.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion.
- La ruta de checkpoint incluida en la model card apunta a un sistema de archivos interno del autor y no es accesible publicamente.
- Licencia Apache 2.0: permite uso comercial, pero no exime de responsabilidad sobre el uso del score en decisiones de moderacion.

## Enlaces

- Hugging Face: https://huggingface.co/DeeWoo/Qwen3-VL-8B-Instruct-ConstraSafe-VL-Harmless-RM
- Repositorio ContraSafe-VL: https://github.com/pikepokenew/ContraSafe-VL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
