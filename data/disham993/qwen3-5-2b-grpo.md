# disham993/Qwen3.5-2B-GRPO

## Resumen

Qwen3.5-2B-GRPO es un modelo de 2.213.241.664 parámetros derivado de Qwen/Qwen3.5-2B, ajustado mediante aprendizaje por refuerzo con GRPO sobre episodios completos de análisis de datos. Lo publica el usuario disham993 en Hugging Face como trabajo de certificación del curso Training Agents de Hugging Face, siguiendo sus unidades 5 y 7.

El modelo resuelve tareas de análisis de datos: recibe una pregunta y ficheros de datos (CSV, TSV, JSON de Kaggle) y debe explorarlos mediante una sesión de Python en vivo con la herramienta `run_python`, corregir sus propios errores y entregar la respuesta con `submit_answer`. La recompensa se asigna una sola vez al final del episodio, de modo que el ajuste cubre inspección de datos, recuperación de errores de herramienta y decisión de cuándo responder.

Su relevancia radica en la mejora medida frente al modelo base: la puntuación media en 61 tareas reservadas pasa de 0,1906 a 0,3361 (ganancia emparejada de +0,1455), con un 63 % de respuestas correctas frente al 32 % del base y un 31 % de aciertos tras un error de herramienta frente al 17 % del base. Todo el pipeline se ejecutó localmente en una NVIDIA DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 2.213.241.664 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la receta de servicio de vLLM usa --max-model-len 32768 |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) y codigo Python |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | safetensors (float32, repositorio de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, una arquitectura de la familia Qwen3.5 de 2B parámetros con pipeline image-text-to-text según los metadatos del Hub, aunque la model card describe la tarea como generación de texto con llamadas a herramientas. No se detalla la composición interna de capas, mecanismos de atención ni innovaciones específicas de la arquitectura del modelo base.

El ajuste se realizó con TRL `GRPOTrainer` (script `scripts/unit5/train_grpo_data.py` del curso) sobre el modelo completo, sin LoRA. Los rollouts son episodios completos de hasta 10 turnos de `run_python` seguidos de `submit_answer`, con recompensa binaria del evaluador del conjunto de datos (1 si la respuesta final es correcta, 0 si no) aplicada al episodio entero. Hiperparámetros: 4 tareas por paso × 8 episodios por tarea, 40 pasos máximos, tasa de aprendizaje 1e-6, precisión bf16, 191 minutos de entrenamiento (unos 4,8 minutos por paso), pico de memoria de unos 100 GB y unos 142 Wh de consumo, sobre 1× NVIDIA DGX Spark (GB10 Grace Blackwell, 128 GB de memoria unificada). Datos de entrenamiento: 160 tareas del split de entrenamiento de 885 tareas de FineEnvs/SmolDataEnvs v1.1, con un máximo de 6 tareas por conjunto de Kaggle, sin solapamiento con las 61 tareas `eval_verified` usadas en evaluación. Las respuestas permanecen en el servidor del entorno y el modelo solo ve la recompensa.

## Capacidades

- Generación de texto en inglés orientada a análisis de datos y a la escritura de código Python.
- Llamada a herramientas (tool calling) con dos funciones del entorno: `run_python` (sesión de Python en vivo con pandas y numpy) y `submit_answer`.
- Razonamiento multi-paso en episodios de hasta 10 turnos, incluyendo corrección de errores propios y de errores devueltos por la herramienta.
- Flujo de agente con estado persistente de variables entre llamadas a `run_python`.
- Capacidad declarada en los metadatos del Hub como image-text-to-text (pipeline multimodal en la etiqueta), aunque el ajuste GRPO y la evaluación se centran en texto y código; no hay evidencia en la model card de evaluación de visión.
- Multilingüismo limitado al inglés y a código Python.
- No se documenta modo de razonamiento explícito ni etiquetas think en la evaluación del modelo (la evaluación se hizo con thinking desactivado).

## Casos de uso

- Automatización de respuestas sobre tablas CSV y TSV: el modelo inspecciona el fichero en una sesión de Python persistente, calcula agregados con pandas y entrega una respuesta corta; es adecuado porque el entrenamiento replica exactamente ese bucle de herramienta y evaluación.
- Limpieza y diagnóstico de conjuntos de datos tabulares: el agente detecta formatos, valores ausentes y tipos antes de responder, corrigiendo los errores que devuelve el intérprete de Python.
- Consultas analíticas sobre ficheros JSON con estructuras anidadas: la persistencia de variables entre llamadas a `run_python` permite explorar paso a paso sin recargar el fichero.
- Prototipado de agentes de datos en investigación: sirve como punto de partida reproducible (licencia Apache 2.0, pesos safetensors, receta GRPO documentada) para experimentar con aprendizaje por refuerzo sobre episodios completos.
- Integración en pipelines de evaluación de agentes: el modelo sigue el protocolo de dos herramientas del curso, por lo que puede sustituir al modelo base en harness existentes sin cambiar la interfaz.
- Generación de scripts de análisis como primer borrador: con un 63 % de respuestas correctas en tareas reservadas, es útil para propuestas iniciales que un humano revisa, no para respuestas finales sin verificación.
- Despliegue en infraestructura local con memoria unificada: cabe en una DGX Spark o en una GPU de 24 GB en cuantización de 8 bits, lo que permite usarlo en entornos sin acceso a la nube.

## Benchmarks y rendimiento

Evaluación con `scripts/unit5/evaluate_data.py` del curso: 61 tareas reservadas (`eval_verified`), 8 ejecuciones por tarea, temperatura 1.0, hasta 10 turnos, thinking desactivado. La puntuación es la recompensa media (proporción de ejecuciones respondidas correctamente). Los tres modelos se ejecutaron en el mismo job y las ganancias se emparejan tarea a tarea con bootstrap.

| Modelo | Score [IC 95 %] | Ganancia emparejada vs base [IC 95 %] | Tareas mejor/peor/empate | Dio respuesta | Respuestas correctas | Agotó turnos | Correcto tras error de herramienta | Tokens por turno |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B | 0,1906 [0,127; 0,258] | — | — | 41 % | 32 % | 59 % | 17 % | 376 |
| Qwen3.5-2B-GRPO (este modelo) | 0,3361 [0,244; 0,432] | +0,1455 [+0,0943; +0,2008] | 32/3/26 | 47 % | 63 % | 52 % | 31 % | 195 |
| Qwen3.5-2B-GRPO-FirstTurn (control) | 0,2561 [0,180; 0,340] | +0,0656 [+0,0246; +0,1086] | 25/8/28 | 67 % | 31 % | 33 % | 24 % | 387 |

El entrenamiento sobre episodios completos supera al control de primer turno en 0,080 [0,037; 0,129]. Re-puntuación propia para el certificado final (unidad 7, mismas 61 tareas × 8 ejecuciones, base en el mismo job): base 0,1824, este modelo 0,3135, con ganancia de +0,1311 [+0,0779; +0,1885], proporción de emparejamientos por encima de 0 de 1,000 y 27/7/27 tareas mejor/peor/empate. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,5 GB en bf16 para los 2,213 millardos de parámetros, más memoria KV; los pesos publicados en float32 ocupan unos 8,9 GB, por lo que cargarlos tal cual exige unos 9-10 GB de memoria.
- El entrenamiento GRPO requirió unos 100 GB de pico, pero la inferencia es mucho menos exigente.
- GPU recomendadas: NVIDIA DGX Spark (GB10 Grace Blackwell, 128 GB de memoria unificada) es el hardware usado por el autor; también es razonable en A100, H100 o L40S para servicio con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se cuantice o se cargue en bf16/fp16 y se limite la longitud de contexto; la model card no documenta cuantizaciones publicadas.
- Opciones de despliegue: vLLM con API compatible con OpenAI es la opción documentada: `vllm serve disham993/Qwen3.5-2B-GRPO --tokenizer Qwen/Qwen3.5-2B --enable-auto-tool-choice --tool-call-parser qwen3_coder --max-model-len 32768 --port 8000`. También es compatible con transformers (librería declarada); no se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones de inferencia. Como referencia de eficiencia de entrenamiento, el autor indica un consumo de unos 142 Wh para 191 minutos de ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SmolDataEnvs (61 tareas × 8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO (este) | 2,21 B | no disponible (receta con 32 768) | 0,3361 [0,244; 0,432] | Apache 2.0 | Hugging Face, weights safetensors |
| Qwen/Qwen3.5-2B (base) | 2 B | no disponible en la información | 0,1906 [0,127; 0,258] | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-GRPO-FirstTurn (control del autor) | 2,21 B | no disponible | 0,2561 [0,180; 0,340] | Apache 2.0 | no subido por el autor |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada; la comparación con alternativas generales de 2B fuera de este conjunto de evaluación no está disponible.

## Limitaciones y advertencias

- El modelo está ajustado específicamente al bucle de dos herramientas (`run_python` y `submit_answer`) y al formato de tareas de SmolDataEnvs; su rendimiento fuera de ese protocolo no está medido.
- Idioma limitado al inglés y a código Python; no se evalúa ni se declara soporte multilingüe.
- Tasa de acierto del 63 % en las tareas reservadas: uno de cada tres episodios termina con respuesta incorrecta, y el 52 % de los episodios agota los 10 turnos, por lo que no es apto para respuestas finales sin verificación humana.
- Riesgo de alucinación en respuestas numéricas: el modelo puede entregar cifras no derivadas de los datos si no invoca `run_python` o si el resultado del código se interpreta de forma errónea; la evaluación usa el evaluador del entorno como red de seguridad.
- Sesgos: no hay análisis publicado de sesgos de género, raza o dominio; los datos de entrenamiento son ficheros de Kaggle en inglés, lo que puede sesgar el comportamiento hacia ese tipo de esquemas.
- Licencia Apache 2.0, heredada del modelo base: permite uso comercial con las obligaciones estándar de atribución y aviso de cambios; no hay restricciones adicionales documentadas por el autor.
- Los metadatos declaran image-text-to-text en la etiqueta de pipeline, pero no hay evaluación de capacidades de visión en la model card; no conviene asumir multimodalidad en producción.
- El modelo no ha sido validado por terceros y tiene 0 descargas; es un artefacto de curso con una única evaluación del autor.
- Advertencia técnica: la evaluación se hizo con thinking desactivado; activar un modo de razonamiento cambiaría el presupuesto de tokens por turno (el modelo usa 195 tokens por turno frente a 376 del base) y no está documentado cómo afecta a la puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disham993/Qwen3.5-2B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- Curso Training Agents de Hugging Face: https://huggingface.co/learn/training-agents-course
- Script de evaluación: https://github.com/huggingface/training-agents-course/blob/main/scripts/unit5/evaluate_data.py
- Repositorio del curso: https://github.com/huggingface/training-agents-course
