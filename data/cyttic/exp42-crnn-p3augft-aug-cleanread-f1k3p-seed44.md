# cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-cleanread-f1k3p-seed44` es un modelo de reconocimiento óptico de caracteres escritos a mano (HCR/OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de la serie experimental "Pinkas pilot (exp42)" y corresponde a la ejecución de ajuste fino `read_f1_ft_s44`, entrenada a partir del punto de control `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed44` con semilla 44 y 83 líneas reales del conjunto Pinkas repartidas en 3 páginas de adaptación.

El problema que aborda es la transcripción de texto manuscrito histórico del dataset Pinkas (documentos manuscritos en hebreo de la colección Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El modelo se evalúa con métricas específicas de OCR (CER y WER) sobre un conjunto de desarrollo de 3 páginas y 108 líneas con contraste estirado y decodificación voraz (greedy), donde obtiene un CER de 0,1464 y un WER de 0,4793.

Es relevante ahora como ejemplo de ajuste fino de bajo coste (83 líneas anotadas) sobre un lector CRNN preentrenado con datos aumentados, lo que muestra la viabilidad de adaptar reconocedores manuscritos a dominios concretos con muy pocos datos. El modelo tiene 5.329.926 parámetros, pesos en formato safetensors y licencia MIT, aunque el dataset de origen impone atribución bajo CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, entrada por imagen de linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dataset Pinkas contiene manuscrito en hebreo |
| Licencia | MIT (codigo y pesos); datos Pinkas bajo CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC, una arquitectura clásica para reconocimiento de texto en imágenes que combina capas convolucionales para extraer características visuales, capas recurrentes para modelar la secuencia y una capa de salida CTC que permite alinear transcripciones de longitud variable sin segmentación a nivel de carácter. El punto de control se obtiene por ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed44` sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación, con semilla 44.

El entrenamiento emplea aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con "A1 rotation fold 1". Las páginas retenidas (held-out) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documenta en la información disponible el número total de tokens, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un modelo OCR de este tipo).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas procedentes del corpus Pinkas.
- Decodificación CTC con búsqueda voraz (greedy), tal como se indica en la evaluación de desarrollo.
- Procesamiento de manuscritos con contraste estirado (preprocesado aplicado en el conjunto de desarrollo).
- Aumento de datos de rotación durante el entrenamiento, que mejora la robustez frente a inclinaciones de la línea.
- Ajuste fino sobre pocos datos: el modelo es reentrenable con tan solo 83 líneas nuevas.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Transcripción de manuscritos históricos del corpus Pinkas: el modelo convierte imágenes de líneas manuscritas en cadenas de texto con un CER de 0,1464 en el conjunto de desarrollo, adecuado para digitalización asistida con revisión humana posterior.
- Ajuste fino rápido a un nuevo escriba o página: con solo 83 líneas anotadas se puede adaptar el punto de control base, lo que reduce el coste de anotación frente a entrenar un OCR desde cero.
- Investigación en HCR (handwritten character recognition): sirve como referencia reproducible (semilla 44, páginas held-out explícitas) para comparar estrategias de aumento de datos como la rotación.
- Preprocesado de pipelines documentales: al ser un CRNN ligero (5,3 millones de parámetros) puede ejecutarse como etapa de reconocimiento en servidores modestos o incluso en CPU.
- Evaluación comparativa de modelos de OCR: los archivos `results.json` y `dev_predictions.tsv` permiten reproducir CER/WER y comparar con otros experimentos de la serie exp42.
- Detección de líneas mal transcritas mediante umbral de confianza: las predicciones greedy por línea pueden cruzarse con el WER para señalar líneas candidatas a revisión manual.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0,1464 | 3 paginas de desarrollo, 108 lineas, contraste estirado | Greedy |
| WER | 0,4793 | 3 paginas de desarrollo, 108 lineas, contraste estirado | Greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 millones de parametros en safetensors (pesos en float32 ≈ 21 MB, en float16 ≈ 10,6 MB), el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU moderna (desde una GTX 1060 o RTX 3060 en adelante) es suficiente, y una RTX 4090 o A100 resulta sobredimensionada para este tamano de modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM disponibles.
- Opciones de despliegue: no se documentan en la informacion disponible (vLLM, llama.cpp, Ollama, TGI u otros); al ser un CRNN/OCR, el despliegue tipico seria mediante PyTorch o ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p-seed44` (este) | 5.329.926 | no disponible | 0,1464 (dev, 108 lineas) | MIT | Hugging Face, 0 descargas |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed44` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de otros modelos comparables documentados en la informacion proporcionada (por ejemplo, lectores CRNN de referencia para el dataset Pinkas). Los datos de rendimiento de la base preentrenada no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en escritura manuscrita del corpus Pinkas; no es un OCR generalista y no debe esperarse buen rendimiento fuera de ese dominio.
- El WER de 0,4793 en desarrollo es alto para uso productivo sin revisión humana; el CER de 0,1464 implica aproximadamente 1 error cada 7 caracteres, lo que exige postprocesado o corrección manual.
- El ajuste fino se realizoT sobre solo 83 lineas y 3 paginas de adaptacion; existe riesgo de sobreajuste a un unico escriba o estilo.
- Las paginas held-out estan explicitamente listadas (por ejemplo `pinkas:Page 130_2`), pero el conjunto de evaluacion es pequeño (108 lineas), por lo que las metricas tienen alta varianza.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos generativos; el modelo produce transcripciones, no texto libre.
- La licencia MIT sobre los pesos no exime del cumplimiento de CC-BY-4.0 del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), que requiere atribucion de los datos originales.
- No se proporcionan datos sobre idiomas adicionales, cuantizacion, tipos de entrada de imagen (resolucion, canal) ni soporte de procesado por lotes.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere un artefacto experimental de investigacion, no un modelo listo para produccion.
- No se han publicado latencias ni requisitos de memoria verificados; las estimaciones de hardware se basan solo en el recuento de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p-seed44
- Modelo base: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k-seed44` (referenciado en la model card, sin URL completa en la informacion disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), sin URL directa en la informacion proporcionada
- Archivos del repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (sin URLs individuales disponibles)
