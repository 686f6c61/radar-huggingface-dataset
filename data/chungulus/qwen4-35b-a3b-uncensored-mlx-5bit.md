# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-5bit es una cuantizacion en 5 bits para MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE). Lo publica el usuario Chungulus y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y MLX-VLM, ya que conserva el codificador de vision y el drafter MTP nativo para decodificacion especulativa.

El modelo base es multimodal (pipeline image-text-to-text) y combina 35 000 millones de parametros activos sobre un total de aproximadamente 56 000 millones (55.964.637.075 segun los safetensors). La variante "Uncensored" elimina los filtros de rechazo del ajuste original, lo que la hace relevante para investigadores que necesitan evaluar comportamientos sin restricciones, pero tambien la convierte en una opcion de alto riesgo para produccion.

La cuantizacion a 5 bits reduce el repositorio a 40,8 GB, un tamano manejable en equipos Mac con memoria unificada de 64 GB o superior. La licencia es Apache 2.0, lo que permite uso comercial y redistribucion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, multimodal con codificador de vision |
| Parametros totales | 55.964.637.075 (aprox. 56 B) |
| Parametros activos | 35 B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (MLX); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json que registra los ajustes de cuantizacion |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4 con 35 B de parametros activos sobre 56 B totales, e incluye un codificador de vision que se mantiene intacto en esta cuantizacion. Incorpora un drafter MTP (multi-token prediction) nativo en el directorio `mtp-drafter/`, lo que habilita decodificacion especulativa para acelerar la generacion. La cuantizacion a 5 bits se aplica sobre los pesos del transformer, mientras que el tokenizer y el codificador de vision conservan su formato original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La variante "Uncensored" implica que se ha eliminado o reducido el ajuste de rechazo, pero la model card no documenta la metodologia empleada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y respuesta a preguntas.
- Comprension de imagenes y texto combinados (image-text-to-text) gracias al codificador de vision conservado.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Capacidades multilingues: no documentadas en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como se comporta una variante sin filtros de rechazo frente a la version original, util para analisis academicos de seguridad.
- Procesamiento multimodal en local: al conservar el codificador de vision, puede usarse para describir imagenes o responder preguntas sobre ellas en equipos Apple Silicon sin conexion a la nube.
- Prototipado rapido en Mac: la cuantizacion MLX 5 bits permite ejecutar un MoE de 56 B en memoria unificada, ideal para experimentar con modelos grandes en estaciones de trabajo locales.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion o guiones donde se necesita evitar rechazos automaticos, siempre con revision humana.
- Evaluacion comparativa de cuantizaciones: sirve para medir la perdida de calidad entre el modelo base en precision completa y esta version en 5 bits.
- Desarrollo de pipelines de vision-lenguaje: integrable en flujos que requieran extraer informacion de documentos escaneados o capturas, aprovechando el soporte image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 48-64 GB para cargar los 40,8 GB de pesos en 5 bits junto con el codificador de vision y el drafter MTP.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Max, M4 Max). No es compatible con CUDA de forma nativa por el formato MLX.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente; no en GPUs NVIDIA de 24 GB.
- Opciones de despliegue: MLX y MLX-VLM (con soporte Qwen4 en la rama indicada), usando `python -m mlx_vlm.generate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-5bit | 56 B totales / 35 B activos | no disponible | Apache 2.0 | MLX safetensors 5 bits | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 56 B totales / 35 B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen4-35B-A3B (original) | 56 B totales / 35 B activos | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La variante "Uncensored" elimina los filtros de rechazo, lo que puede generar contenido ofensivo, ilegal o danino; no es apta para produccion sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en tareas factuales y con contexto largo.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en produccion.
- La cuantizacion a 5 bits puede degradar la calidad respecto al modelo base en precision completa.
- Requiere hardware Apple Silicon y la libreria MLX; no es portable a CUDA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-5bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
