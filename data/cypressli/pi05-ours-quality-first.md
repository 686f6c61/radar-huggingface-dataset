# CypressLI/pi05-ours-quality-first

## Resumen

`CypressLI/pi05-ours-quality-first` es una adaptación de despliegue del checkpoint robótico `maple0617/pi05-robot32-30k`, publicado por el usuario CypressLI en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tuning con nuevos pesos: los tensores almacenados son idénticos a los del checkpoint original y la modificación consiste en una técnica de *pruning* (poda) de tokens visuales aplicada en tiempo de inferencia. El repositorio distribuye un archivo ZIP de 12,5 GB que contiene el checkpoint, las estadísticas de normalización, el tokenizer, el código de inferencia, la configuración, ejemplos y registros de verificación.

La innovación declarada es una poda adaptativa de tokens visuales con enfoque en calidad ("quality-first"): el número de tokens se reduce de forma dinámica en torno a 480 → 432 → 384, sin un objetivo fijo de poda global, y se apoya en guiado por historial, refresco de referencia basado en consistencia y recuperación acotada. El modelo pertenece a la familia pi05 (policy de robótica) y trabaja con entradas RGB de tres cámaras (cabeza, muñeca izquierda y muñeca derecha), produciendo *action chunks* de 50 pasos con 10 pasos de denoising.

Es relevante ahora porque aborda un cuello de botella práctico en políticas robóticas basadas en transformers visuales: el coste computacional de procesar cientos de tokens visuales por paso de inferencia. Sin embargo, la validación publicada se limita a *replay* offline de demostraciones reales y comprobaciones de consistencia del paquete, sin evidencia de éxito en tareas en bucle cerrado sobre robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy de robótica pi05 (transformer visual-motor con poda adaptativa de tokens visuales en inferencia); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa tokens visuales en torno a 480 → 432 → 384 tras poda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | no disponible (las licencias del checkpoint upstream se conservan dentro del ZIP) |
| Formato de pesos | checkpoint dentro de ZIP `pi05_ours_quality_first.zip` (12.454.276.520 bytes); formato de tensor individual no especificado |

## Arquitectura y entrenamiento

El modelo base es `maple0617/pi05-robot32-30k`, un checkpoint de la familia pi05 orientado a control robótico, fijado en la revisión `5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d`. La adaptación de CypressLI no reentrena pesos: aplica poda de tokens visuales en tiempo de inferencia sobre el checkpoint original, por lo que la arquitectura subyacente y los datos de entrenamiento son los del modelo upstream, no documentados en la información disponible.

La contribución técnica es el esquema de poda "quality-first": en lugar de fijar una tasa de poda global, el número de tokens visuales se ajusta de forma adaptativa (aproximadamente 480 → 432 → 384) mediante guiado por historial, refresco de referencia basado en consistencia entre pasos y un mecanismo de recuperación acotada cuando la consistencia cae. La inferencia usa batch size 1, *action chunk* de 50 pasos y 10 pasos de denoising, manteniendo las convenciones de entrada y de coordenadas de acción del checkpoint puro de robótica. No se documentan datos de RLHF, DPO ni composición del dataset.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (*action chunks* de 50 pasos) a partir de observaciones visuales.
- Entrada multimodal visual: consume RGB de tres cámaras simultáneas (cabeza, muñeca izquierda, muñeca derecha).
- Poda adaptativa de tokens visuales en inferencia con recuperación acotada ante pérdida de consistencia.
- Inferencia offline reproducible mediante script `scripts/infer_npz.py` con entrada y salida en formato NPZ.
- Verificación de integridad del paquete mediante `scripts/verify_package.py` y `SHA256SUMS`.
- No se documentan capacidades de generación de texto, tool calling, agentes, matemáticas ni multilingüismo.

## Casos de uso

- Replay offline de demostraciones reales: el paquete incluye un ejemplo (`examples/input.npz`) que ejecuta inferencia sin enviar comandos a un robot físico, útil para reproducir predicciones y comparar con las acciones registradas.
- Evaluación de técnicas de poda de tokens visuales: investigadores pueden medir el efecto de reducir de 480 a 384 tokens sobre la fidelidad de las acciones predichas en sus propios datasets.
- Integración en pipelines de investigación robótica: el script `infer_npz.py` permite conectar el modelo a un harness propio que alimente observaciones de tres cámaras y consuma los *action chunks*.
- Prototipado de políticas de manipulación: con batch size 1 y 10 pasos de denoising, el modelo es adecuado para experimentos de laboratorio donde se prioriza la calidad de la acción sobre el throughput.
- Auditoría de despliegues: los registros de verificación y el hash SHA-256 permiten validar que el checkpoint desplegado coincide con el archivo distribuido antes de conectarlo a un controlador.
- Base para comparativas de eficiencia: al conservar los pesos originales, sirve como referencia para aislar el impacto de la poda frente al checkpoint `pi05-robot32-30k` sin poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara validación mediante replay offline de demostraciones reales y comprobaciones de consistencia del paquete, sin métricas de éxito en tareas físicas en bucle cerrado.

## Requisitos de hardware

- VRAM estimada: no disponible; el ZIP pesa 12,5 GB, lo que sugiere que el checkpoint en precisión original podría requerir del orden de 12-24 GB de VRAM, pero no se confirma.
- GPU recomendadas: no disponible; la model card solo muestra `CUDA_VISIBLE_DEVICES=0`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: script propio `scripts/infer_npz.py` sobre Python 3.11 con `requirements.lock.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de policy).
- Latencia y throughput: no disponibles; se conoce batch size 1, 50 pasos de acción y 10 pasos de denoising por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda en inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CypressLI/pi05-ours-quality-first | no disponible | no disponible | Sí (480 → 432 → 384) | no disponible | Hugging Face, ZIP 12,5 GB |
| maple0617/pi05-robot32-30k | no disponible | no disponible | No | no disponible | Hugging Face (upstream) |
| Otras policies pi05 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint entrenado ni un fine-tuning: la poda se aplica solo en inferencia y los tensores de pesos son los del modelo upstream.
- La validación se limita a replay offline y consistencia del paquete; no hay evidencia de éxito en tareas físicas en bucle cerrado.
- No es una release oficial del método de poda upstream; es una adaptación de despliegue de un tercero.
- Licencia no declarada en el repositorio; las condiciones aplicables dependen de los archivos de licencia del checkpoint upstream incluidos en el ZIP.
- Riesgo de alucinación y sesgos: no documentados, pero al ser una policy de imitación hereda los sesgos y la distribución de las demostraciones de entrenamiento del modelo base.
- El ejemplo incluido no envía comandos a un robot físico; conectarlo a un controlador real requiere leer `README_先读我.txt` dentro del paquete y asumir el riesgo de seguridad.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la señal de validación por parte de la comunidad.
- La búsqueda web no devolvió información relevante sobre este modelo; los resultados obtenidos no guardan relación con el mismo.

## Enlaces

- Hugging Face: https://huggingface.co/CypressLI/pi05-ours-quality-first
- Modelo base: https://huggingface.co/maple0617/pi05-robot32-30k
- Revisión del checkpoint base: `5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d`
- Paquete de descarga: `pi05_ours_quality_first.zip` (SHA-256 `1e8544f45f535f76d49c6df8c491576788316c265fff10bfcd2f6553c05ce311`)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la búsqueda web.
