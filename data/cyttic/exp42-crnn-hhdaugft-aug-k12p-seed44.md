# cyttic/exp42-crnn-hhdaugft-aug-k12p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-k12p-seed44` es un modelo de reconocimiento de texto manuscrito histórico (HTR) desarrollado por `cyttic` dentro de una serie de experimentos denominados "Pinkas pilot" (exp42). Se trata de una red convolucional recurrente (CRNN) con decodificación CTC, pensada para transcribir líneas manuscritas del dataset Pinkas (registros comunitarios judíos históricos). El modelo se obtiene por *fine-tuning* del checkpoint previo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, sobre 326 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas.

La relevancia del modelo es acotada y experimental: documenta un punto concreto de una ablación sobre aumentación de datos en tiempo de entrenamiento y ajuste por semilla, y reporta métricas de desarrollo sobre 3 páginas (108 líneas, con realce de contraste y decodificación voraz): CER 0,1172 y WER 0,3894. No es un modelo de propósito general, sino un artefacto reproducible de investigación en HTR con pesos en `safetensors` y algo más de 5,3 millones de parámetros.

El modelo no declara pipeline en el Hub, no especifica idiomas soportados y no presenta un repositorio de código asociado en la información disponible. La licencia CC-BY-NC-SA 4.0 restringe el uso comercial, lo cual condiciona su aplicabilidad más allá de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN para lectura de líneas manuscritas: capas convolucionales para extracción de características visuales seguidas de capas recurrentes y una cabeza CTC para alinear secuencias de caracteres sin segmentación previa. El modelo parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se reentrena (*fine-tune*) con semilla 44 sobre 326 líneas reales de 12 páginas adaptadas del corpus Pinkas. En entrenamiento se aplica aumentación de datos con el script `exp42_pinkas/pinkas_augment.py`.

Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019; licencia CC-BY-4.0). No se detalla el número de tokens (no aplica en sentido estricto a un modelo CTC), la composición completa del conjunto de entrenamiento ni si se empleó RLHF o DPO; son técnicas no propias de este tipo de modelos. Tampoco se especifica si hubo decodificación especulativa ni técnicas de atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito histórico sobre líneas de imagen (transcripción línea a línea).
- Decodificación CTC voraz en inferencia (según las métricas reportadas en desarrollo).
- Robustez parcial ante variaciones de contraste gracias al preprocesado con realce de contraste usado en evaluación.
- Aumentación de datos en tiempo de entrenamiento integrada en el pipeline del experimento.
- No dispone de generación de texto libre, razonamiento, matemáticas, código, visión general, *tool calling* ni capacidades de agente.

## Casos de uso

- Investigación en HTR histórico: evaluación reproducible de ablaciones de aumentación de datos y semillas sobre un corpus concreto (Pinkas), comparando CER y WER en páginas de desarrollo.
- Transcripción asistida de registros comunitarios históricos: transcribir líneas manuscritas digitalizadas para su posterior indexación y búsqueda, aceptando una tasa de error de aproximadamente 11,7 % en CER y 38,9 % en WER como punto de partida para revisión humana.
- Generación de *ground truth* preliminar en proyectos de digitalización de archivos: usar las transcripciones como borrador que un paleógrafo corrige, reduciendo el coste de transcripción manual.
- Análisis lingüístico y onomástico de corpus históricos: extraer nombres y términos recurrentes en los registros tras posprocesar las hipótesis del modelo.
- Línea base para comparativas de modelos HTR: servir como referencia experimental con métricas documentadas (results.json y dev_predictions.tsv incluidos en el repositorio).
- Experimentos de destilación o ajuste fino posterior: reutilizar el checkpoint como inicialización para modelos más pequeños o para transferencia a otros corpus manuscritos.
- Reproducibilidad de artefactos de investigación: el repositorio incluye el log de entrenamiento, predicciones de desarrollo y resultados, lo que permite auditar el experimento.

## Benchmarks y rendimiento

Métricas reportadas en la model card sobre desarrollo (3 páginas, 108 líneas, con realce de contraste y decodificación voraz):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1172 |
| WER (dev) | 0,3894 |
| Conjunto de evaluacion | 3 paginas, 108 lineas |
| Decodificacion | voraz (greedy) |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K, etc., no aplican a esta tarea ni constan en el repositorio).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,33 millones de parámetros en `safetensors` el modelo es de tamaño muy reducido y cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos cientos de MB de memoria libre es suficiente, incluidas RTX 3060, RTX 4090 o integradas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta actual y también en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan; el formato `safetensors` permite cargarlo con PyTorch, y podría exportarse a ONNX u otros formatos si el código del modelo estuviera disponible, dato no confirmado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. Como referencia dentro de la misma serie de experimentos del autor, el modelo se ajusta desde `cyttic/optionb-crnn-hhdonly-aug-s42`, con el que comparte arquitectura CRNN+CTC y licencia.

| Modelo | Parametros | Contexto | Rendimiento (CER dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k12p-seed44 | 5.329.926 | no disponible | 0,1172 | cc-by-nc-sa-4.0 | Hub (0 descargas, 0 likes) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible | Hub (checkpoint base) |
| Otros modelos HTR publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; esto limita su aplicación en productos o servicios.
- Corpus de entrenamiento muy reducido (326 líneas de 12 páginas), lo que implica alta varianza y riesgo de sobreajuste al dominio Pinkas.
- Métricas calculadas sobre solo 3 páginas de desarrollo (108 líneas); la generalización a otras páginas, escribas o manuscritos no está validada.
- WER de 0,3894: casi cuatro de cada diez palabras pueden contener errores, lo que exige revisión humana en cualquier uso de producción.
- No se especifican idiomas soportados ni sesgos conocidos; el modelo está orientado a manuscritos históricos del corpus Pinkas.
- Al ser un modelo CTC, puede producir alucinaciones o sustituciones a nivel de carácter en zonas de baja legibilidad; no hay una métrica de calibración publicada.
- No hay pipeline declarado en el Hub, ni idiomas, ni descargas: el modelo es de uso puramente experimental y no cuenta con soporte documentado.
- El repositorio no incluye código de inferencia en la información disponible; su reutilización requiere reproducir el entrenamiento o localizar el código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo, 2019; Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
- Script de aumentación `exp42_pinkas/pinkas_augment.py`: no se proporciona URL directa en la información disponible.
- Asociado documentado en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
