# cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p

## Resumen

`exp42-crnn-p3augft-aug-selftrain-f2k3p` es un modelo de reconocimiento óptico de caracteres (OCR) en línea de texto manuscrito, concretamente un lector CRNN con decodificación CTC especializado en líneas del corpus Pinkas. Lo publica el usuario `cyttic` dentro de la serie de experimentos `exp42` (run `lines_f2_s42`, semilla 42) y se obtiene por ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`.

El modelo resuelve la transcripción de líneas manuscritas de páginas históricas del dataset Pinkas mediante un esquema de autoentrenamiento: combina 83 líneas reales de 3 páginas de adaptación con 121 líneas de otras páginas cuyas etiquetas fueron generadas por un modelo de 3 páginas, sin usar transcripciones humanas reales. Sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación voraz) obtiene un CER de 0,1546 y un WER de 0,4950.

Su relevancia es acotada pero técnica: sirve como validación de la estrategia de *self-training* con aumento de datos (rotación A1, pliegue 2) aplicada a transcripción histórica, y documenta tanto las predicciones de desarrollo como el log de entrenamiento. El repositorio ocupa 0,0 GB y el checkpoint declara 5.329.926 parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC para lectura de líneas de texto manuscrito. Las 5,3 millones de parámetros lo sitúan en la gama ligera, adecuada para inferencia sobre recortes de líneas sin necesidad de hardware acelerado de gran porte. El checkpoint parte del modelo `exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y se ajusta con semilla 42.

El entrenamiento emplea 83 líneas reales procedentes de 3 páginas de adaptación más 121 líneas de otras páginas cuyas etiquetas fueron producidas por un modelo de 3 páginas, sin usar transcripciones reales en esa segunda parte. Durante el entrenamiento se aplica aumento de datos (script `exp42_pinkas/pinkas_augment.py`), en particular rotación A1 con pliegue 2. Las páginas retenidas para evaluación son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del corpus Pinkas.
- Decodificación CTC con política voraz (*greedy*), empleada en la evaluación de desarrollo.
- Manejo de variaciones de contraste en la imagen de entrada (la evaluación de desarrollo aplica estirado de contraste).
- Robustez parcial a rotaciones gracias al aumento de datos A1 con pliegue 2.
- Autoentrenamiento: capacidad de aprovechar etiquetas pseudo-reales generadas por otro modelo de la misma familia.
- No se documentan capacidades de razonamiento, generación libre, código, matemáticas, visión general, tool calling, agentes ni multimodalidad más allá del OCR.

## Casos de uso

- Digitalización de registros manuscritos históricos del corpus Pinkas: el modelo transcribe líneas con un CER de 0,1546 sobre el conjunto de desarrollo, lo que permite generar borradores corregibles por revisores humanos.
- Construcción de pipelines de autoetiquetado: al haberse entrenado con etiquetas generadas por un modelo de 3 páginas, sirve como etapa intermedia para expandir anotaciones en nuevas páginas del mismo fondo documental.
- Evaluación de estrategias de aumento de datos: el checkpoint y su log permiten reproducir el efecto de la rotación A1 (pliegue 2) frente a variantes sin aumento.
- Línea base ligera en proyectos de OCR histórico: con 5,3 millones de parámetros y pesos safetensors, puede desplegarse en entornos con recursos limitados para comparar contra modelos mayores.
- Investigación en *self-training* con presupuesto de anotación reducido: replica un escenario de 83 líneas reales más 121 pseudoetiquetadas, útil para estudiar la degradación del WER (0,4950) frente al CER.
- Componente de un sistema mayor de reconocimiento de página: al estar entrenado y evaluado junto a un modelo de 3 páginas, encaja como lector de líneas en una tubería de segmentación más reconocimiento.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1546 |
| Desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4950 |

No se han publicado resultados de benchmarks comparativos adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables) en la información disponible.

## Requisitos de hardware

- Con 5,3 millones de parámetros, la inferencia cabe holgadamente en cualquier GPU de consumo; la VRAM necesaria depende sobre todo del tamaño de las imágenes de línea, no del checkpoint.
- GPU recomendadas: cualquier GPU consumer (por ejemplo GTX 1660, RTX 3060, RTX 4090) es suficiente; también es viable en CPU para lotes pequeños.
- No se dispone de datos de despliegue específicos (vLLM, llama.cpp, Ollama, TGI u otros) en la información proporcionada; al ser un modelo CRNN con safetensors, requeriría un entorno de ejecución propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables del mismo autor o de la misma tarea (lectura CRNN-CTC de líneas Pinkas). Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está especializado en líneas del corpus Pinkas y no se documenta su comportamiento fuera de ese fondo documental.
- Idioma no declarado en los metadatos; no se especifica el conjunto de alfabetos o lenguas soportados.
- WER de 0,4950 en desarrollo, sustancialmente peor que el CER, lo que indica errores frecuentes a nivel de palabra incluso con caracteres parcialmente correctos.
- Riesgo de alucinación de caracteres inherente a la decodificación CTC voraz, no cuantificado en la información disponible.
- Entrenado parcialmente con pseudoetiquetas generadas por otro modelo: existe riesgo de propagación de sesgos y errores del modelo de 3 páginas.
- Licencia MIT: permite uso comercial, si bien el dataset Pinkas (Zenodo 2019) se distribuye bajo CC-BY-4.0 y exige atribución.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de las páginas retenidas indicadas.
- El modelo se ha evaluado con contraste estirado; el rendimiento con imágenes sin ese preprocesamiento no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3470674 (referencia citada en la model card)
- Ficheros incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
