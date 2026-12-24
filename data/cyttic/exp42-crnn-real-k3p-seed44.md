# cyttic/exp42-crnn-real-k3p-seed44

## Resumen
`cyttic/exp42-crnn-real-k3p-seed44` es un modelo experimental de reconocimiento óptico de caracteres manuscritos (lector CTC) desarrollado por el autor `cyttic` dentro de una serie de pruebas ("Pinkas pilot", experimento `exp42`). Se trata de una red neuronal recurrente convolucional (CRNN) con cabeza CTC entrenada para transcribir líneas de texto manuscrito del dataset histórico Pinkas (registros comunitarios judíos de los siglos XVIII y XIX).

El modelo se ha ajustado ("finetune") desde cero con la semilla 44 sobre 83 líneas reales procedentes de 3 páginas de adaptación del citado dataset, por lo que su rendimiento es muy limitado: en las 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) obtiene un CER de 0,4609 y un WER de 1,0050. No está pensado para producción, sino como punto de control reproducible de un experimento de investigación sobre lectores CTC con datos reales escasos.

A pesar de su nombre "exp42" y de su reducido tamaño (unos 5,33 millones de parámetros), el modelo incluido en el repositorio es únicamente un artefacto de experimentación: no se documentan idiomas soportados, pipeline ni casos de uso productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas manuscritas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos CTC; entrada basada en imagenes de lineas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue el esquema clásico de lector CRNN con decodificación CTC: una parte convolucional que extrae características de la imagen de la línea y una parte recurrente que modela la secuencia, seguida de una cabeza lineal y decodificación CTC greedy en la evaluación. El checkpoint corresponde a un ajuste desde cero ("finetune from scratch") sobre 83 líneas reales de 3 páginas de adaptación del dataset Pinkas, con semilla 44; el log de entrenamiento se incluye en el repositorio como archivo `train log`.

El entrenamiento se ha realizado con datos reales del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documentan en la información disponible detalles sobre número de tokens/epochs de entrenamiento, composición exacta del dataset, data augmentation, uso de RLHF o DPO (no aplicables a una tarea de reconocimiento), ni innovaciones técnicas como atención linear o decodificación especulativa.

## Capacidades
- Reconocimiento de texto manuscrito en líneas de imágenes (transcripción línea a línea).
- Decodificación CTC greedy sobre la salida de la red.
- Modelo de muy pequeño tamaño (5,33 M de parámetros) apto para experimentación rápida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles; el único dato de evaluación es CER/WER sobre páginas de desarrollo.

## Casos de uso
- Reproducción de experimentos de reconocimiento de escritura histórica: el checkpoint permite replicar el CER/WER reportado (CER 0,4609, WER 1,0050) sobre las 3 páginas de desarrollo del dataset Pinkas.
- Línea base ("baseline") para comparar variantes de lector CRNN+CTC en un flujo de investigación sobre datos reales escasos (83 líneas de adaptación).
- Estudio de sobreajuste y generalización con pocos datos reales: útil para analizar cómo se comporta un CRNN entrenado desde cero con pocos ejemplos.
- Docencia y prototipado de OCR manuscrito: modelo pequeño y checkpoint reproducible con semilla fijada (seed 44) para prácticas de fine-tuning de lectores CTC.
- Comparación de estrategias de ajuste (desde cero vs. transfer learning) en tareas de transcripción de manuscritos históricos.
- Experimentación con preprocesamiento de imagen (p. ej., contraste estirado) y su efecto en CER/WER sobre páginas de un archivo concreto (Pinkas).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,4609 | 3 paginas dev (108 lineas, contraste estirado, decodificacion greedy) |
| WER | 1,0050 | 3 paginas dev (108 lineas, contraste estirado, decodificacion greedy) |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que se trata de un modelo de OCR y no de lenguaje. Solo se dispone del CER/WER citado.

## Requisitos de hardware
- VRAM estimada: muy baja (modelo de ~5,33 M de parámetros; el tamaño del repositorio indicado por el Hub es 0,0 GB, por redondeo). No se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (p. ej., RTX 30/40 series) es suficiente; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no hay información oficial sobre soporte en vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a lectores CRNN). El artefacto es un `model.safetensors` que requiere código de inferencia propio (no incluido en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-k3p-seed44 | 5.329.926 | no aplica | CER 0,4609 / WER 1,0050 (3 pag. dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas CRNN+CTC para OCR manuscrito | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada. La comparativa con otros lectores CRNN del mismo autor (p. ej., otras semillas o configuraciones del experimento `exp42`) no está documentada en los datos disponibles.

## Limitaciones y advertencias
- Rendimiento muy bajo: CER 0,4609 y WER 1,0050 implican que la transcripción es en gran medida incorrecta; no es apto para uso en producción.
- Entrenado con solo 83 líneas reales de 3 páginas de adaptación: alta probabilidad de sobreajuste y pobre generalización a otras páginas, autores o estilos caligráficos.
- Evaluación muy reducida (3 páginas, 108 líneas) y con preprocesamiento específico (contraste estirado); las cifras no son extrapolables a otros conjuntos.
- Licencia cc-by-nc-sa-4.0: no permite uso comercial y exige compartir bajo la misma licencia (ShareAlike) y atribución.
- No se documentan idiomas soportados; el dataset Pinkas contiene manuscritos históricos, pero no se especifica el alfabeto ni el idioma cubierto por el modelo.
- El modelo es un artefacto de investigación sin pipeline declarado ni código de inferencia en la información disponible; su uso requiere implementar el pipeline CRNN/CTC.
- Riesgo de alucinación en sentido OCR: el decodificador CTC puede generar caracteres espurios o saltarse caracteres en líneas con bajo contraste o caligrafía atípica.
- No se han documentado sesgos; sin embargo, el sesgo de dominio derivado de entrenar solo con un subconjunto del dataset Pinkas es esperable.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k3p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/ (referencia citada en la model card; no se incluye URL directa en la información disponible)
