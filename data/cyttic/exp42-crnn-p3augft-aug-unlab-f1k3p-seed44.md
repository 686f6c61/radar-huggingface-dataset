# cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed44

## Resumen

`cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR/OCR) basado en una red convolucional recurrente (CRNN) con función de pérdida CTC, publicado por el autor `cyttic` en Hugging Face. Se trata de un finetune de la ejecución `letters_f1_ft_s44` (experimento exp42) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44`, entrenado sobre 83 líneas reales de tres páginas de adaptación del dataset Pinkas.

El modelo está entrenado específicamente para leer líneas de texto manuscrito procedente del corpus Pinkas (documentos históricos de registro comunitario), un dominio de manuscrito hebreo con caligrafía compleja. Su relevancia reside en que demuestra el proceso de adaptación (finetune) con pocas muestras reales sobre un modelo base preentrenado con datos aumentados y no etiquetados, un patrón habitual en proyectos de transcripción de colecciones documentales.

Con 5.329.926 parámetros, el modelo es lo suficientemente pequeño como para ejecutarse en GPU de consumo, y se distribuye en un único archivo `model.safetensors` bajo licencia MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sobre líneas de imagen; no hay ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabecera CTC, orientada a la transcripción de secuencias de texto a partir de imágenes de líneas manuscritas. La red combina capas convolucionales para extraer características visuales, una capa recurrente para modelar dependencias secuenciales y, finalmente, una decodificación CTC (en inferencia, greedy) para obtener la secuencia de caracteres sin necesidad de segmentación previa a nivel de carácter.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44` y se realiza un finetune con 83 líneas reales procedentes de tres páginas de adaptación del dataset Pinkas. La ejecución se identifica como `letters_f1_ft_s44` con semilla 44. La aumentación de datos está activada durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`), con rotación A1 plegada 1. Las páginas reservadas para test son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El dataset de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento y transcripción de líneas de texto manuscrito proyectadas al dominio Pinkas.
- Decodificación greedy con CTC para producción de texto a partir de imágenes.
- Entrenamiento con aumentación de datos (rotación) para robustez frente a variaciones geométricas.
- Finetune con conjunto reducido de muestras reales (83 líneas), útil como patrón de adaptación.

## Casos de uso

- Transcripción de líneas del corpus Pinkas: el modelo genera directamente la secuencia de caracteres a partir de la imagen de una línea mediante decodificación CTC greedy, aplicable a digitalización de páginas del dataset con las que fue adaptado.
- Validación de pipelines de OCR histórico: sirve como baseline pequeño y reproducible (5,3 M de parámetros, licencia MIT) para medir CER/WER en líneas de manuscrito en un entorno controlado.
- Experimento de adaptación con pocos datos: permite replicar el esquema finetune-desde-pretrain con un conjunto de 83 líneas reales, útil como referencia metodológica en proyectos de lectura de documentos.
- Investigación académica sobre CRNN+CTC en manuscrito: el modelo y los resultados asociados (`results.json`, `dev_predictions.tsv`) permiten reproducir métricas de error de carácter y palabra para comparar con otras arquitecturas.
- Integración como módulo de lectura en aplicaciones de extracción documental: el formato safetensors permite cargarlo en Python con `safetensors`/PyTorch y encadenarlo a un segmentador de líneas en pipelines OCR locales.
- Pruebas de robustez ante aumentación geométrica: al haberse entrenado con rotación A1, puede utilizarse para evaluar el efecto de la aumentación en la lectura de líneas con orientación ligeramente variable.

## Benchmarks y rendimiento

El autor reporta métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | CER | WER |
|---|---|---|
| Dev (3 páginas, 108 líneas) | 0,1437 | 0,4736 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Con 5,3 M de parámetros, la VRAM necesaria para inferencia es muy reducida: por debajo de 1 GB en FP32, y aún menor en FP16, aunque no se especifican cuantizaciones disponibles.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso podría ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: no disponibles de forma específica para OCR; el formato safetensors permite carga en PyTorch, y sería posible exportarlo a ONNX para servidores de inferencia, sin datos publicados al respecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información de benchmarks ni de modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed44 | 5,3 M | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está adaptado a un dominio muy concreto (líneas del Pinkas Dataset) y no se garantiza su generalización a otros estilos, alfabetos o documentos históricos.
- No hay información sobre sesgos ni cobertura lingüística más allá del corpus de entrenamiento.
- Riesgo de alucinación o transcripciones incorrectas inherente a los sistemas CTC: WER de 0,4736 en dev indica un error elevado a nivel de palabra, por lo que la salida debe revisarse en producción.
- La licencia MIT permite uso comercial, pero el dataset Pinkas está bajo CC-BY-4.0, por lo que podría requerirse atribución al usar o redistribuir derivados del entrenamiento; consúltese la licencia del dataset.
- Los nombres de las páginas reservadas como held-out indican que las métricas de dev no están libres de solapamiento con datos de entrenamiento; no se informe de rendimiento en test independiente.
- El repositorio aparece sin descargas ni likes, creado y actualizado el mismo día (2026-12-28), lo que indica que no existe validación externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL explícita disponible.
