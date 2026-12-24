# cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed44

## Resumen

`exp42-ctc-b3-p0ft-pinkasadapt-seed44` es un modelo de reconocimiento de texto manuscrito histórico (lector CTC, es decir, Connectionist Temporal Classification) publicado por el usuario `cyttic`. Se trata de un ajuste fino (fine-tune) del modelo base `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado con la semilla 44 sobre 564 líneas reales procedentes de 18 páginas del corpus Pinkas. El objetivo es transcribir líneas manuscritas de registros históricos, una tarea clásica de HTR (Handwritten Text Recognition) aplicada a documentos patrimoniales.

El modelo cuenta con 87.279.756 parámetros y ocupa un repositorio de 0,3 GB con pesos en formato `safetensors`. Se distribuye bajo licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial. En las páginas de validación (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) el autor reporta un CER de 0,3206 y un WER de 0,8122, unos resultados que reflejan la dificultad del dominio más que un fallo de entrenamiento.

Es relevante ahora porque muestra la metodología habitual de adaptación de modelos HTR a un manuscrito concreto mediante fine-tuning con pocos datos (564 líneas) y porque publica predicciones de validación y log de entrenamiento junto con los pesos, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (lector CTC; el detalle de la red troncal no se indica) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto por lineas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC: dada una imagen de línea manuscrita, predice una secuencia de caracteres sin necesidad de alineación previa, mediante la función de pérdida CTC. El autor no detalla en la model card la arquitectura concreta de la red ni su bloque codificador de imagen, por lo que ese dato queda como no disponible. El número de parámetros (aproximadamente 87 millones) es coherente con un codificador visual de tamaño medio acoplado a una cabeza de clasificación por paso de tiempo, pero es una inferencia, no un dato publicado.

El entrenamiento parte del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y aplica un ajuste fino sobre 564 líneas reales de 18 páginas del corpus Pinkas, ejecutado con la semilla 44. La composición exacta del lote de datos, el número de pasos, el optimizador y cualquier esquema de aumento de datos no se especifican. Se declara explícitamente que la decodificación empleada es greedy y que las imágenes de validación se procesaron con estiramiento de contraste.

## Capacidades

- Reconocimiento de texto manuscrito histórico a nivel de línea: convierte una imagen de línea en una secuencia de caracteres.
- Decodificación CTC inductiva, sin tokenizador de lenguaje ni alineación explícita.
- Salida de transcripción por línea, adecuada para pipelines de reconocimiento de documentos.
- Se acompaña de artefactos de evaluación: predicciones de validación (`dev_predictions.tsv`), log de entrenamiento y `results.json`.
- Soporte de tool calling: no disponible (no es un modelo de lenguaje generativo).
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidad multilingüe: no disponible; el modelo se ajustó sobre datos del corpus Pinkas sin declarar cobertura idiomática.
- Capacidades de visión general (descripción de imágenes): no disponibles; la entrada se limita a imágenes de línea manuscrita.

## Casos de uso

- Digitalización de registros históricos en archivos: el modelo transcribe líneas manuscritas del corpus Pinkas, de interés para historiadores y paleógrafos. Su ajuste sobre 564 líneas reales de ese mismo corpus lo hace especialmente pertinente para ese manuscrito concreto.
- Transcripción de actas y libros comunitarios: aplicable a la digitalización masiva de volúmenes de registro con estructura similar a la del corpus de entrenamiento, donde un modelo específico supera la adaptación genérica.
- Revisión asistida de paleografía: los 108 líneas de predicción publicadas en `dev_predictions.tsv` permiten comprobar el tipo de errores antes de desplegar el modelo en un flujo de trabajo humano en bucle.
- Investigación en HTR: sirve como línea base reproducible dado que publica log, `results.json` y semilla, y permite comparar el efecto del fine-tuning con pocos datos frente a modelos genéricos.
- Enriquecimiento de colecciones digitales para búsqueda: las transcripciones CTC pueden indexarse para hacer accesibles catálogos de archivo en texto plano.
- Evaluación de pipelines de transcripción de documentos históricos: se puede usar como etapa de referencia en experimentos comparativos con otros lectores HTR bajo la misma métrica (CER/WER).

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de validación del propio autor (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.3206 | Dev, 3 paginas, 108 lineas |
| WER | 0.8122 | Dev, 3 paginas, 108 lineas |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares en la información disponible. Tampoco se dispone de métricas con datos externos, lo que impide reproducir la evaluación más allá del conjunto de validación declarado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 87,3 millones de parámetros en `safetensors` en precisión completa (fp32, unos 349 MB de pesos) o en fp16 (unos 175 MB), el modelo cabe con holgura en cualquier GPU con 1-2 GB libres en el caso de procesar una línea por vez.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) debería ser suficiente para inferencia línea a línea en fp16.
- Cabe en GPU consumer: sí, previsiblemente, aunque el autor no publica requisitos de memoria ni latencia medidos.
- Opciones de despliegue: no disponible. El formato `safetensors` indica que el artefacto no es un paquete listo para `llama.cpp` u Ollama, y no se publica guía de carga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación de esta ficha, por lo que la comparativa se limita a lo factual del propio modelo:

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-pinkasadapt-seed44 | 87,3 M | no disponible | CER 0,3206 / WER 0,8122 en dev (108 lineas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restricción de licencia: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige compartir igual la obra derivada; además obliga a atribuir. No apta para productos comerciales sin permiso explícito.
- El CER de 0,3206 y el WER de 0,8122 sobre 108 líneas indican un rendimiento modesto: una parte importante de las palabras no se transcribe correctamente, por lo que el modelo no debe utilizarse sin revisión humana en producción.
- El conjunto de validación es muy pequeño (3 páginas, 108 líneas) y procede, al parecer, del mismo corpus que el entrenamiento, con lo que las métricas no garantizan generalización a otros manuscritos ni a otras condiciones de digitalización.
- No se publica la arquitectura ni los hiperparámetros de entrenamiento, lo que dificulta la reproducibilidad y la comparación técnica.
- El pipeline del modelo no está declarado en los metadatos de Hugging Face, por lo que la integración automática en librerías de transformers no está garantizada.
- No hay información sobre sesgos demográficos ni sobre cobertura de idiomas: el corpus Pinkas es un dominio muy específico y los resultados fuera de él son desconocidos.
- Riesgo de alucinación en el sentido de producir secuencias superficialmente plausibles para líneas ilegibles; al ser un lector CTC, los errores se manifiestan como sustituciones y omisiones de caracteres.
- No disponible el rendimiento con cuantización ni los requisitos de memoria medidos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed44
- Modelo base: `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` (referenciado en la model card; no se ha verificado su URL en la información disponible)
- Corpus de datos: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se ha incluido el enlace concreto en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible
