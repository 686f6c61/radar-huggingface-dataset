# cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-pinkasadapt-seed44` es un modelo de reconocimiento de texto manuscrito histórico (HWR/OCR) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC especializada en leer líneas de escritura manuscrita del corpus Pinkas. El modelo es un fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` realizado sobre 564 líneas reales pertenecientes a 18 páginas de adaptación del dataset Pinkas, con semilla 44 y aumento de datos activado en tiempo de entrenamiento.

La relevancia de esta variante radica en que incorpora adaptación específica al estilo caligráfico del corpus Pinkas, lo que reduce el error de reconocimiento sobre páginas de desarrollo del mismo dominio: CER 0,0981 y WER 0,3304 sobre 3 páginas (108 líneas) con estirado de contraste y decodificación greedy. El modelo ocupa apenas 5.329.926 parámetros en formato safetensors, lo que lo hace muy ligero y apto para despliegues en hardware modesto.

Se distribuye bajo licencia CC-BY-NC-SA-4.0 (no comercial, atribución y compartir igual), por lo que su uso queda restringido a investigación y proyectos no comerciales. No se declara pipeline, idiomas ni cuantizaciones en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia por línea de texto, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: escritura manuscrita histórica del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, habitual en reconocimiento de líneas de texto manuscrito: un extractor convolucional procesa la imagen de la línea y una secuencia de capas recurrentes modela la dependencia temporal a lo largo del eje horizontal, con una cabeza de pérdida CTC para alinear las predicciones con las transcripciones sin segmentación previa de caracteres. El checkpoint parte del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` (misma familia, entrenado previamente con aumento de datos sobre HHD) y se ajusta con 564 líneas reales de 18 páginas de adaptación del corpus Pinkas.

Durante el ajuste se aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La evaluación se realiza sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste previo y decodificación greedy, obteniendo CER 0,0981 y WER 0,3304. No se detallan en la información disponible el número de tokens/épocas, la composición completa del dataset de preentrenamiento ni el uso de RLHF/DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico (transcripción imagen-a-texto) mediante decodificación CTC.
- Salida de transcripción a nivel de línea, apta para pipelines de digitalización de manuscritos.
- Robustez frente a variaciones de caligrafía presentes en el corpus Pinkas gracias al ajuste específico de dominio y al aumento de datos.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo OCR puro).
- No dispone de capacidades de generación de lenguaje, visión general, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles en los metadatos; el modelo está orientado al dominio escrito del dataset Pinkas.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo transcribe líneas del corpus Pinkas con CER cercano al 10 %, adecuado para proyectos de preservación documental no comerciales que procesen manuscritos de estilo similar.
- Extracción de texto para búsqueda en fondos documentales: integrar el CRC en un pipeline de segmentación de líneas + CRNN para poblar índices de búsqueda sobre manuscritos digitalizados.
- Investigación en reconocimiento de escritura histórica: sirve como baseline reproducible (semilla 44, aumento activado) para comparar metodologías de aumento de datos o adaptación de dominio.
- Etiquetado asistido en proyectos de crowdsourcing: usar las transcripciones del modelo como pre-anotaciones que revisores humanos corrigen, reduciendo el esfuerzo manual.
- Evaluación de técnicas de aumento de datos (augmentation): el run `crnn_pinkasadapt_hhdaugft_aug_s44` está pensado para medir el impacto del aumento sobre el rendimiento respecto a variantes sin aumento.
- Procesamiento en entornos con recursos limitados: con 5,3 millones de parámetros, puede ejecutarse en CPU o GPUs de gama baja para tareas de digitalización por lotes.
- Fine-tuning sobre otros fondos documentales: el checkpoint puede servir como punto de partida para ajustar sobre nuevos manuscritos del mismo tipo caligráfico.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación en 3 páginas de desarrollo, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,0981 |
| WER | 0,3304 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplicables al dominio) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 5.329.926 parámetros en FP32 (~21 MB de pesos), el modelo cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tarjetas como GTX 1060, RTX 3050, RTX 4090 o superiores ejecutan el modelo sin problemas.
- Cabe en consumer GPU: sí, en cualquier GPU actual (incluso integradas) y en CPU.
- Opciones de despliegue: no se especifican en la información disponible. Al estar en formato safetensors, requiere un runtime compatible (por ejemplo, PyTorch) para inferencia; no se indica conversión a GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de la misma familia, el checkpoint base declarado es `cyttic/optionb-crnn-hhdonly-aug-s42`, del que deriva este fine-tuning; no obstante, no se han facilitado métricas comparativas entre ambos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-pinkasadapt-seed44 | 5.329.926 | no disponible | CER 0,0981 / WER 0,3304 (dev Pinkas) | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| cyttic/optionb-crnn-hhdonly-aug-s42 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución y obliga a compartir igual las obras derivadas.
- Riesgo de alucinación en transcripción: como todo modelo CTC, puede producir sustituciones y omisiones de caracteres, con un WER del 33 % sobre el conjunto de desarrollo evaluado.
- Dominio muy restringido: ajustado específicamente sobre el corpus Pinkas; su rendimiento fuera de ese estilo caligráfico o de ese idioma no está garantizado ni documentado.
- Idiomas soportados no declarados en el Hub, lo que dificulta evaluar su aplicabilidad multilingüe.
- Ausencia de pipeline declarado y de documentación sobre cuantización o formatos de despliegue alternativos.
- Repositorio sin tamaño de disco relevante (0,0 GB según el Hub) y con 0 descargas/0 likes, lo que limita la validación comunitaria del checkpoint.
- El checkpoint se apoya en el dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0); es necesario cumplir también con la licencia y condiciones de cita del dataset al redistribuir o publicar resultados.
- Semilla fija 44: los resultados reportados corresponden a una ejecución concreta y no se documenta varianza entre semillas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (referencia): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — enlace directo no disponible en la información proporcionada.
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` — enlace directo no disponible en la información proporcionada.
