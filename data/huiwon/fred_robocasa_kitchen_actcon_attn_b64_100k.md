# huiwon/fred_robocasa_kitchen_actcon_attn_b64_100k

## Resumen

`fred_robocasa_kitchen_actcon_attn_b64_100k` es un checkpoint de FRED (un modelo de mundo y accion, o *world-action model*) entrenado sobre el conjunto de tareas de cocina de RoboCasa (`robocasa_mg_gr00t_300`). Lo publica el usuario de Hugging Face `huiwon` y combina un DiT de vídeo Wan2.2-TI2V-5B con un DiT de acción, de modo que el modelo aprende a predecir tanto observaciones visuales futuras como las acciones de un robot manipulador en un entorno de cocina simulado.

El entrenamiento se realizó con un lote global de 64 durante 100.000 pasos sobre 4 GPU H200 (16 clips por rango, sin acumulación de gradientes). La variante publicada incorpora un término contrastivo de distancia entre acciones y *attention pooling*, según indica la model card. El repositorio ocupa 32,8 GB e incluye el checkpoint tal como lo escribió el entrenador (sin `optimizer.pt`), la configuración resuelta del experimento, estadísticas del conjunto de datos, la configuración del modelo y el procesador.

Es relevante ahora porque los modelos de mundo con salida de acción se están posicionando como sustrato para planificación y aprendizaje por imitación en robótica, y este checkpoint documenta de forma explícita la receta de entrenamiento, los hiperparámetros y las métricas de entrenamiento registradas (uso de prototipos, entropía de estudiante y profesor, KL), lo que facilita su reproducción y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de vídeo Wan2.2-TI2V-5B + DiT de acción (world-action model, difusión de vídeo) |
| Parametros totales | no disponible (el backbone de vídeo es Wan2.2-TI2V-5B, ~5B; el tamaño del DiT de acción no se detalla) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint de entrenador en `checkpoint-100000/`, sin `optimizer.pt`) |

## Arquitectura y entrenamiento

FRED se compone de dos bloques de difusión basados en transformers (DiT): un DiT de vídeo derivado de Wan2.2-TI2V-5B, que modela la dinámica visual del entorno, y un DiT de acción que genera las acciones del robot condicionadas por las observaciones y el estado de la tarea. La variante publicada añade un término contrastivo de distancia entre acciones y *attention pooling*, según la model card.

El entrenamiento se llevó a cabo sobre `robocasa_mg_gr00t_300`, un conjunto de tareas de cocina de RoboCasa, con lote global de 64 repartido en 4 GPU H200 (16 clips por rango) y sin acumulación de gradientes, durante 100.000 pasos. Se registraron métricas de uso de prototipos, entropía del estudiante y del profesor, y divergencia KL; estos datos apuntan a un esquema de destilación o regularización entre estudiante y profesor, aunque la model card no detalla el procedimiento completo. El código de referencia se encuentra en el repositorio `huiwon-jang/FRED` (privado, basado en `suhyeok-jang/FRED`), rama `huiwon/robodojo`, commit `cd938dd`.

## Capacidades

- Generación de vídeo futuro condicionada por observaciones (difusión de vídeo con backbone Wan2.2-TI2V-5B).
- Predicción de acciones de robot manipulador en entornos de cocina simulados (RoboCasa).
- Modelado conjunto de mundo y acción (*world-action model*): permite planificar acciones a partir de la dinámica visual aprendida.
- Entrenamiento con término contrastivo de distancia entre acciones, orientado a separar acciones distintas en el espacio latente.
- *Attention pooling* como mecanismo de agregación de información temporal o de condiciones.
- Soporte multilingüe: no aplica; el modelo no es de lenguaje natural.
- Tool calling, agentes basados en texto y razonamiento simbólico: no disponibles en esta variante.
- Modo de pensamiento (*thinking mode*): no disponible.

## Casos de uso

- Planificación de manipulación en simulación: dado un estado inicial de la cocina y una instrucción de tarea, el modelo genera una secuencia de acciones y la predicción visual asociada, útil para evaluar políticas antes de desplegarlas en robot real.
- Aprendizaje por imitación en RoboCasa: el checkpoint sirve como inicialización para *fine-tuning* de políticas de manipulación en tareas de cocina, aprovechando el entrenamiento previo sobre `robocasa_mg_gr00t_300`.
- Generación de datos sintéticos de entrenamiento: el DiT de vídeo puede producir rollouts visuales que augmentan conjuntos de datos de demostraciones para otras políticas.
- Evaluación de modelos de mundo: permite medir la coherencia entre la acción predicha y la evolución visual esperada, útil como banco de pruebas de *world models* en robótica.
- Investigación en destilación estudiante-profesor: las métricas registradas (entropía de estudiante y profesor, KL) hacen del checkpoint un punto de partida para estudiar esquemas de regularización en modelos de acción.
- Reproducción de la receta de entrenamiento: al incluir `experiment_cfg/` con la configuración resuelta, estadísticas del conjunto de datos y configuración del modelo, sirve para replicar el experimento a lote 64 y 100K pasos.
- *Benchmarking* interno de variantes de FRED: al ser una variante con término contrastivo y *attention pooling*, permite comparar frente a versiones sin esas componentes en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 32,8 GB, lo que sugiere que el checkpoint completo en precisión de entrenamiento requiere del orden de decenas de GB de VRAM. El backbone de vídeo Wan2.2-TI2V-5B por sí solo ronda los 10 GB en bf16.
- GPU recomendadas: el entrenamiento se realizó en 4 x H200; para inferencia se espera que una A100 80 GB o una H100 sea el entorno natural. No se documenta soporte para GPU de consumo.
- GPU de consumo: no disponible; no hay evidencia de que el checkpoint quepa en tarjetas de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de difusión de vídeo y acción, el despliegue habitual sería mediante el código de FRED.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fred_robocasa_kitchen_actcon_attn_b64_100k | no disponible (~5B en el backbone de vídeo) | no disponible | no disponible | other | Hugging Face |
| Wan2.2-TI2V-5B | ~5B | no disponible | no disponible | no disponible | no disponible |
| FRED base (`suhyeok-jang/FRED`) | no disponible | no disponible | no disponible | no disponible | repositorio privado/derivado |
| Otros world-action models para RoboCasa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado exclusivamente en entornos de cocina simulados de RoboCasa, su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación visual: como modelo de difusión de vídeo, puede generar rollouts visualmente plausibles pero físicamente inconsistentes; no se documentan métricas de fidelidad física.
- Limitaciones de contexto o idioma: no aplica idioma; no se especifica la ventana temporal máxima de clips soportada.
- Restricciones de licencia: la licencia es `other`; no se detallan los términos, por lo que el uso comercial requiere consultar el texto de licencia del repositorio antes de cualquier despliegue.
- Caveats para producción: el checkpoint se publica sin `optimizer.pt` y tal como lo escribió el entrenador, por lo que no está empaquetado para inferencia directa; el código de FRED es privado en la rama referenciada, lo que dificulta la reproducción sin acceso al repositorio.
- El modelo no es un modelo de lenguaje: no soporta tool calling, agentes textuales ni razonamiento simbólico.
- No se documentan tipos de cuantización ni formatos alternativos (GGUF, etc.), lo que limita su despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_actcon_attn_b64_100k
- Repositorio de código referenciado (privado): huiwon-jang/FRED, rama `huiwon/robodojo`, commit `cd938dd`
- Repositorio base referenciado: suhyeok-jang/FRED
