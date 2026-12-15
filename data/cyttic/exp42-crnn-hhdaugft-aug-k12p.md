# cyttic/exp42-crnn-hhdaugft-aug-k12p

## Resumen

`exp42-crnn-hhdaugft-aug-k12p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie experimental "Pinkas pilot (exp42)". El modelo está especializado en la lectura de líneas de texto manuscrito del corpus histórico Pinkas (libros de actas de comunidades judías), y se ha obtenido mediante fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42 sobre 326 líneas reales procedentes de 12 páginas de adaptación.

Con 5.329.926 parámetros, se trata de un modelo compacto orientado a una tarea muy específica: el reconocimiento de texto manuscrito histórico en hebreo (el dataset Pinkas de Rabaev et al., Zenodo 2019). No es un modelo de lenguaje generativo ni un VLM: es un lector CTC puro, por lo que su relevancia se limita a proyectos de digitalización de patrimonio documental, humanidades digitales y pipelines de transcripción de manuscritos.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors y un tamaño de repositorio prácticamente nulo (0,0 GB reportados en el Hub). En las 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) alcanza un CER de 0,1210 y un WER de 0,3932.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible en metadatos; el dataset Pinkas contiene texto manuscrito historico en hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC: un extractor convolucional procesa la imagen de la línea de texto y una capa recurrente modela la secuencia antes de la salida CTC. El entrenamiento parte de un fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42), sobre 326 líneas reales extraídas de 12 páginas de adaptación del corpus Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento. No se proporcionan detalles sobre el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito (OCR) a nivel de línea mediante decodificación CTC.
- Especialización en líneas manuscritas históricas del corpus Pinkas.
- Aumento de datos integrado en el pipeline de entrenamiento (script de augmentación incluido en el proyecto).
- Salida de predicciones por línea en formato TSV (`dev_predictions.tsv`).
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades multimodales más allá de la lectura de imagen de línea de texto.
- Capacidades multilingües: no disponibles; el dominio está restringido al corpus Pinkas.

## Casos de uso

- Digitalización de libros de actas históricos (Pinkas): el modelo transcribe líneas manuscritas del corpus Pinkas, adecuado porque está fine-tuneado específicamente sobre 326 líneas reales de 12 páginas de adaptación.
- Proyectos de humanidades digitales: integración en pipelines de transcripción automática de manuscritos hebreos históricos, aprovechando su licencia MIT y su tamaño reducido (5,3 M de parámetros) para ejecución en CPU.
- Evaluación comparativa de modelos OCR históricos: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que facilita reproducir y comparar CER/WER frente a otros checkpoints de la serie exp42.
- Investigación en aumento de datos para OCR: el script `pinkas_augment.py` permite estudiar el impacto del data augmentation en un dominio de bajo recurso (326 líneas de entrenamiento).
- Prototipado de lectores CTC: como punto de partida para fine-tuning sobre otros corpus manuscritos, dado su bajo coste computacional y su licencia permisiva.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 5,3 M de parámetros, puede ejecutarse en dispositivos sin GPU para tareas de transcripción por lotes.

## Benchmarks y rendimiento

Resultados reportados por el autor en las 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.1210 |
| WER | 0.3932 |
| Lineas de evaluacion | 108 (3 paginas) |
| Decodificacion | greedy |
| Preprocesado | contrast-stretched |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5.329.926 parámetros en safetensors, el modelo ocupa del orden de decenas de MB en memoria (no se especifica la precisión exacta en la información disponible).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada, e incluso CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN CTC con pesos safetensors, requeriría un script de inferencia propio o el código del proyecto exp42.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k12p | 5.329.926 | no aplica (OCR) | CER 0.1210 / WER 0.3932 en dev (108 lineas) | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no aplica (OCR) | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos OCR historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 326 líneas reales de 12 páginas: riesgo alto de sobreajuste y baja generalización a otros corpus o estilos manuscritos.
- WER de 0,3932 en dev: casi el 40 % de palabras erróneas, lo que limita su uso en producción sin revisión humana.
- Evaluación sobre solo 3 páginas de desarrollo (108 líneas): la varianza de las métricas es alta y los resultados pueden no ser representativos.
- Sesgos conocidos: no disponibles; el dominio está restringido al corpus Pinkas y a su distribución de escritura.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la decodificación CTC puede producir caracteres espurios en líneas mal segmentadas o con bajo contraste.
- Limitaciones de idioma: no se documentan idiomas soportados en los metadatos; el entrenamiento se realizó sobre texto manuscrito histórico del corpus Pinkas.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset fuente (Pinkas, Zenodo 2019) está bajo CC-BY-4.0, por lo que conviene verificar atribución en derivados.
- Caveat para producción: el modelo es un componente de OCR, no un sistema completo; requiere segmentación de líneas, preprocesado (contraste estirado) y decodificación CTC para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k12p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible en la información proporcionada.
