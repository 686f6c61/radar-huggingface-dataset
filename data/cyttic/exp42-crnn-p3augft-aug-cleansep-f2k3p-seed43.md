# cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p-seed43` es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de una serie de experimentos denominada exp42. Se trata de un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43`, entrenado con semilla 43 sobre 83 líneas reales del corpus Pinkas, un conjunto de manuscritos históricos en hebreo.

El problema que resuelve es el reconocimiento de texto manuscrito (HTR) en líneas de documentos históricos del dataset Pinkas, con un enfoque específico en robustez frente a variabilidad de escritura mediante aumento de datos en tiempo de entrenamiento. En el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) alcanza un CER de 0,1454 y un WER de 0,4673, lo que lo sitúa como un modelo experimental de nicho para investigación en transcripción de manuscritos, no como un modelo de propósito general.

El modelo es relevante por su carácter reproducible y abierto (licencia MIT), publicado junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la auditoría y comparación de experimentos en el ámbito de la transcripción histórica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por linea de imagen, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (corpus en hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente) con cabeza de decodificación CTC, diseño habitual en reconocimiento de texto en imagen: una pila de capas convolucionales extrae características visuales de la línea de texto, seguida de capas recurrentes que modelan la secuencia y de una capa de salida CTC que permite alinear la secuencia de caracteres sin segmentación previa. El modelo parte de un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43` con semilla 43.

El ajuste se realizó sobre 83 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación. El entrenamiento activa aumento de datos en tiempo de ejecución mediante `exp42_pinkas/pinkas_augment.py`, con configuración "A1 rotation fold 2". Las páginas retenidas (held-out) son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto en imagen (OCR/HTR) a nivel de línea sobre manuscritos históricos.
- Transcripción de grafía hebrea perteneciente al corpus Pinkas.
- Decodificación CTC con predicción greedy en la evaluación reportada.
- Robustez parcial frente a variaciones de escritura gracias al aumento de datos con rotación.
- No dispone de generación de texto libre, razonamiento, tool calling ni capacidades de agentes.
- No se ha documentado soporte multilingüe ni de visión general más allá de la lectura de líneas.

## Casos de uso

- Digitalización de manuscritos históricos Pinkas: el modelo recibe recortes de líneas y devuelve la transcripción mediante CTC, adecuado para proyectos archivísticos que trabajen con este corpus concreto.
- Investigación reproducible en HTR: al publicarse con `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir y comparar experimentos de fine-tuning con aumento de datos.
- Evaluación de técnicas de aumento (rotación, fold 2): sirve como punto de partida para medir el impacto del pipeline `pinkas_augment.py` en CER/WER.
- Baseline para modelos más grandes: al tener 5,3 millones de parámetros, puede ejecutarse en CPU y usarse como referencia rápida frente a modelos de transcripción de mayor tamaño.
- Experimentos de adaptación a pocas líneas: el ajuste sobre 83 líneas permite estudiar regímenes de low-resource domain adaptation en OCR histórico.
- Integración en pipelines de preprocesado documental: el modelo puede encadenarse tras un detector de líneas para generar transcripciones preliminares que luego revise un humano.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1454 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |
| WER | 0,4673 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: no disponible información sobre soporte en vLLM, llama.cpp, Ollama o TGI; al ser una CRNN con safetensors, requeriría un entorno de inferencia propio (por ejemplo, PyTorch).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p-seed43 | 5,3 M | No disponible | CER 0,1454 / WER 0,4673 en dev | MIT | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43 | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint base) |
| Otros modelos CRNN/CTC para HTR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del checkpoint base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado sobre un corpus muy reducido (83 líneas reales de Pinkas) y puede degradarse fuera de ese dominio.
- Riesgo de alucinación: en OCR/CTC no hay alucinación en sentido generativo, pero sí errores de sustitución e inserción; el WER de 0,4673 indica una tasa alta de errores a nivel de palabra.
- Limitaciones de contexto o idioma: no se ha documentado soporte multilingüe; el modelo está orientado a hebreo histórico del corpus Pinkas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 y requiere atribución.
- Caveats para producción: solo 0 descargas y 0 likes, creado y actualizado en 2027-01-01, con repositorio de 0,0 GB; no hay pipeline declarado ni documentación de inferencia. Es un experimento de investigación, no un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f2k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), citado en la model card.
