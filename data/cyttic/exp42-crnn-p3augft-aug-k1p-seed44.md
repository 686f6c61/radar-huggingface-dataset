# cyttic/exp42-crnn-p3augft-aug-k1p-seed44

## Resumen

exp42-crnn-p3augft-aug-k1p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de su línea experimental "exp42" sobre el corpus histórico Pinkas. El modelo no es un modelo de lenguaje: es un lector de líneas de texto manuscrito que transforma una imagen de línea en una secuencia de caracteres. Se trata de un ajuste fino (finetune) del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, con semilla 44 y 12 líneas reales del corpus Pinkas como datos de adaptación.

El modelo es relevante únicamente en el contexto de la investigación en reconocimiento de escritura histórica, concretamente sobre documentos hebreos del corpus Pinkas (registros comunitarios judíos). Su tamaño es muy reducido (5.329.926 parámetros, unos 5,3 millones), lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU. No dispone de contexto conversacional, capacidades multilingües generales ni tool calling: su única función es la transcripción de líneas de imagen.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face. No hay información sobre arquitectura detallada, composición del dataset de entrenamiento ni resultados de benchmarks estándar, por lo que muchos campos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (5,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision original) |
| Idiomas soportados | no disponible (orientado a escritura hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "crnn CTC reader", es decir, una red convolucional recurrente con capa de salida CTC (Connectionist Temporal Classification) para el alineamiento secuencia-a-secuencia sin segmentación previa. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k` y se ajusta con 12 líneas reales del corpus Pinkas provenientes de una página de adaptación, con semilla 44. El entrenamiento incluye aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

El corpus de referencia es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las 12 líneas de adaptación, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo OCR). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero sus contenidos no se detallan en la información proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (escritura hebrea histórica).
- Transcripción de línea completa mediante decodificación CTC greedy.
- Aumentación de datos integrada en el pipeline de entrenamiento (no en inferencia).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües generales declaradas.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite indexar y buscar contenido en archivos judíos históricos sin transcripción manual.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida (baseline) para experimentos de ajuste fino con pocas líneas reales, dado su bajo coste computacional y su licencia MIT.
- Evaluación de pipelines de aumentación de datos: al incluir el script `pinkas_augment.py`, permite reproducir y comparar estrategias de aumentación sobre un mismo checkpoint base.
- Prototipado rápido en CPU: con 5,3 M de parámetros, se puede ejecutar en entornos sin GPU para validar hipótesis de OCR antes de escalar a modelos mayores.
- Generación de datasets etiquetados: las predicciones del modelo (dev_predictions.tsv) pueden usarse como pseudoetiquetas para preentrenar modelos mayores en la misma colección documental.
- Docencia y experimentación académica: su tamaño reducido y su licencia permisiva lo hacen adecuado para prácticas de laboratorio sobre CRNN y CTC en cursos de visión por computador.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los de validación (dev) sobre 3 páginas, 108 líneas, con contraste estirado y decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4238 |
| WER (Word Error Rate) | 0,9460 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión original (5,3 M de parámetros); no requiere GPU dedicada.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de CPUs modernas.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un script de inferencia propio (no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje). El repositorio incluye `results.json` y `dev_predictions.tsv` como referencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una línea experimental interna (exp42) sin benchmarks públicos frente a alternativas como TrOCR, CRNN clásicos o modelos de OCR histórico como Kraken o Calamari. Se indica "no disponible".

## Limitaciones y advertencias

- El CER de 0,4238 y el WER de 0,9460 indican un rendimiento bajo: más del 40 % de caracteres erróneos y casi el 95 % de palabras erróneas en el conjunto de validación. No es apto para producción sin revisión humana.
- Entrenado con solo 12 líneas reales de adaptación: riesgo alto de sobreajuste y escasa generalización a otras páginas o estilos caligráficos.
- Orientado exclusivamente a escritura hebrea histórica del corpus Pinkas; no es un modelo multilingüe ni de propósito general.
- No dispone de contexto conversacional ni de generación de texto: cualquier uso fuera del OCR de líneas no es válido.
- Licencia MIT permisiva para uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, lo que puede imponer obligaciones de atribución sobre los datos derivados.
- No se han publicado análisis de sesgos, robustez frente a ruido o degradación de imagen, ni evaluación en dominios distintos al corpus de origen.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline ni demo: la reproducibilidad depende de los scripts internos del autor, no incluidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se dispone de URL directa en la información proporcionada.
