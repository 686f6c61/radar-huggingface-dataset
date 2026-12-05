# cyttic/exp42-crnn-p0augft-aug-f1k12p-seed44

## Resumen

exp42-crnn-p0augft-aug-f1k12p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con función de coste CTC. Lo desarrolla el grupo cyttic y se publica bajo licencia MIT. No es un modelo de lenguaje: es un lector de líneas de texto manuscrito entrenado específicamente para el corpus histórico *Pinkas* (registros comunitarios judíos), no para generación de texto libre.

El modelo es un *finetune* del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, afinado con 374 líneas reales del Pinkas extraídas de 12 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento (rotación A1, *fold* 1) y semilla 44. Su tamaño es reducido: 5.329.926 parámetros en un único fichero `safetensors`. Resuelve el problema concreto de transcribir líneas manuscritas del corpus Pinkas con un CER de 0,1189 y un WER de 0,3964 sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación *greedy*).

Es relevante como pieza reproducible de un *pilot* de investigación (exp42) sobre HTR histórico: documenta la configuración exacta de entrenamiento, las páginas retenidas (*held-out*) y las predicciones de desarrollo, lo que permite auditar y comparar variantes dentro de la misma familia de experimentos. No está pensado para uso general ni para inferencia sobre otros dominios sin reentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (solo pesos `safetensors` en el repo) |
| Idiomas soportados | no disponible; el corpus de entrenamiento es manuscrito histórico del Pinkas |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para HTR de líneas: una pila convolucional extrae características de la imagen de la línea, una capa recurrente modela la secuencia temporal y la cabeza CTC produce la transcripción sin necesidad de alineación carácter a carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se afina con 374 líneas reales del Pinkas provenientes de 12 páginas adaptadas.

El entrenamiento incluye aumento de datos en tiempo de ejecución mediante `exp42_pinkas/pinkas_augment.py`, con rotación A1 y *fold* 1. Se reservan como *held-out* las páginas `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo son 3 páginas (108 líneas) con estiramiento de contraste y decodificación *greedy*. No se documentan en la información disponible el número de tokens, la composición completa del dataset ni si hubo RLHF/DPO (no aplica a un modelo HTR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes del corpus Pinkas.
- Transcripción de secuencias con decodificación CTC (entrenamiento y evaluación con decodificación *greedy*).
- Robustez parcial a variaciones geométricas gracias al aumento de datos con rotación A1.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingüe en el sentido de un modelo de lenguaje; su alcance es el dominio manuscrito del Pinkas.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades multimodales más allá de la lectura de imágenes de línea.

## Casos de uso

- Transcripción asistida de registros históricos del Pinkas: el modelo convierte imágenes de líneas manuscritas en texto para digitalización de archivos comunitarios, aprovechando su ajuste específico al estilo del corpus.
- Investigación en HTR histórico: sirve como *baseline* reproducible (semilla 44, configuración documentada) para comparar variantes de aumento de datos y arquitecturas dentro de la familia exp42.
- Generación de transcripciones preliminares para revisión humana: con CER 0,1189 en desarrollo, el texto resultante puede usarse como borrador que un paleógrafo corrige, reduciendo el coste de transcripción manual.
- Indexación y búsqueda sobre corpus manuscritos: las transcripciones permiten construir índices de texto para búsqueda sobre páginas que de otro modo solo serían imágenes.
- Evaluación de pipelines de preprocesado: al estar entrenado con estiramiento de contraste y aumento geométrico, permite medir el impacto de técnicas de normalización de imagen en la precisión final.
- Reproducción de experimentos: el repo incluye `results.json`, `dev_predictions.tsv` y el *train log*, lo que facilita replicar el *run* y auditar las métricas reportadas.
- Docencia y formación en HTR: por su tamaño reducido (5,3 M de parámetros) y licencia MIT, es adecuado para experimentar con arquitecturas CRNN-CTC en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, estiramiento de contraste, decodificación *greedy*):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,1189 |
| WER (dev) | 0,3964 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso < 1 GB en FP32, y menos aún en FP16).
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN-CTC con pesos `safetensors`, requeriría un *runtime* compatible con la arquitectura (no es desplegable directamente con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni métricas de alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado y evaluado sobre el corpus Pinkas; su rendimiento fuera de ese estilo manuscrito no está garantizado.
- El conjunto de desarrollo es pequeño (3 páginas, 108 líneas), por lo que las métricas tienen alta varianza y no deben extrapolarse sin validación adicional.
- Riesgo de errores de transcripción (CER ~12 % en dev), especialmente en caracteres ambiguos o líneas con degradación.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta instrucciones en lenguaje natural.
- No se documentan sesgos conocidos en la información disponible; al tratar manuscritos históricos, puede heredar sesgos del corpus y de las convenciones de transcripción del dataset.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que conviene revisar las condiciones de atribución de los datos.
- No se especifican limitaciones de idioma más allá de que el corpus es manuscrito histórico; no hay información sobre cobertura multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f1k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*.
