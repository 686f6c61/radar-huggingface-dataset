# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s43

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s43` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal convolucional recurrente (CRNN) con capa CTC, publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje: se trata de un lector de líneas de texto manuscrito al estilo PyLaia, formado por 5 bloques convolucionales y una BiLSTM de 3 capas, con 5,3 millones de parámetros.

El modelo forma parte de una curva de aprendizaje experimental sobre el split `cyttic/hhd-optionb-split`: se ha afinado durante 70 épocas fijas partiendo del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, usando solo 500 líneas de entrenamiento procedentes de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`) y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). Sobre el conjunto de test de 955 líneas, con decodificación greedy y entrada con contraste estirado, obtiene un CER de 0,1026 y un WER de 0,4329.

Su relevancia es acotada y experimental: sirve para estudiar el comportamiento de una CRNN-CTC en régimen de pocos datos (few-shot a nivel de escritor), no como modelo de propósito general. La licencia MIT permite reutilización y modificación sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN-CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de líneas manuscritas: cinco bloques convolucionales que extraen características de la imagen de la línea y una BiLSTM de tres capas que modela la secuencia antes de una cabeza CTC para la decodificación sin segmentación previa. No hay mecanismos de atención ni arquitectura transformer; el modelo trabaja sobre imágenes de líneas, no sobre tokens de texto.

El entrenamiento se realizó sobre el split `cyttic/hhd-optionb-split` dentro de la ejecución `lc_wgsaug_n500_fixed70_s43` (semilla 43), partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La curva de aprendizaje usa 500 líneas de entrenamiento de 29 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`), un calendario fijo de 70 épocas y el modelo final; no se emplearon los escritores de desarrollo. El aumento de datos en tiempo de entrenamiento está activado (`exp42_pinkas/pinkas_augment.py`). El número total de tokens de texto procesados y la composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito por líneas (HTR) en imágenes, con salida de transcripción y decodificación CTC greedy.
- Decodificación de secuencias sin segmentación previa de caracteres gracias a la capa CTC.
- Robustez parcial al estilo de escritura derivada del aumento de datos y del preentrenamiento con datos sintéticos generados por LLM (`llmgen` en la nomenclatura del checkpoint base).
- Inferencia sobre entrada con contraste estirado (contrast-stretched input), según la configuración de evaluación reportada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas de la lectura de imagen de línea.
- Capacidades multilingües: no disponible.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas de imagen a texto con un CER de 0,1026 en el conjunto de test, adecuado para pipelines de preservación documental donde se tolera un 10 % de error de carácter.
- Evaluación de curvas de aprendizaje en HTR: sirve como punto de referencia controlado (500 líneas, 29 escritores, 70 épocas) para medir cuánto mejora una CRNN-CTC al aumentar datos o escritores.
- Extracción de texto de formularios y notas manuscritas en entornos con pocos datos etiquetados: el preentrenamiento con datos sintéticos (`llmgen`) y el aumento de datos permiten adaptarse a dominios con recursos limitados.
- Investigación en reconocimiento de escritura con datasets pequeños: la configuración reproducible (semillas, subconjuntos de escritores, scripts de aumento) facilita la comparación entre experimentos.
- Componente base para fine-tuning en colecciones específicas: al ser una CRNN ligera de 5,3 M de parámetros con licencia MIT, puede reentrenarse sobre nuevas colecciones de escritores con coste computacional bajo.
- Integración en sistemas de búsqueda en documentos escaneados: combinado con un detector de líneas previo, permite indexar texto manuscrito para búsqueda por palabras clave, aceptando el WER de 0,4329 como limitación.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Test (955 líneas, greedy, contraste estirado) | 0,1026 |
| WER | Test (955 líneas, greedy, contraste estirado) | 0,4329 |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación numérica con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros en safetensors, el peso en fp32 ocupa aproximadamente 21 MB, por lo que la carga del modelo es trivial frente al coste de procesar las imágenes de entrada.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM puede ejecutar el modelo; no se documentan requisitos específicos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 5,3 M de parámetros, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible. Los artefactos son `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento; no se indica soporte en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a CRNN de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s43 | CRNN-CTC (HTR) | 5,3 M | No aplica (líneas de imagen) | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | CRNN-CTC (checkpoint base) | No disponible | No aplica | No disponible | Hugging Face (referenciado en la model card) |
| Otros modelos HTR (PyLaia, Kraken) | CRNN-CTC | No disponible | No aplica | No disponible | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con solo 29 escritores y 500 líneas, se espera una generalización limitada a escritores no vistos, aunque el autor no documenta sesgos específicos.
- Riesgo de alucinación: propio de los sistemas CTC, puede insertar, omitir o sustituir caracteres; el WER de 0,4329 indica que casi la mitad de las palabras del test no coinciden exactamente.
- Limitaciones de contexto o idioma: no hay datos sobre idiomas soportados; el modelo procesa líneas de imagen, no secuencias de texto, por lo que la noción de contexto no aplica.
- Restricciones de licencia: MIT, permite uso comercial, modificación y redistribución con atribución y aviso de licencia; sin restricciones adicionales documentadas.
- Caveats para producción: el modelo es un artefacto de curva de aprendizaje de carácter experimental (0 descargas, 0 likes, creado y actualizado el 2026-12-27); el repo ocupa 0,0 GB y no se documenta pipeline ni formato de inferencia estándar. No se debe asumir su comportamiento fuera del split HHD Option-B ni con entradas que no estén contrast-stretched.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-fixed70-s43
- Checkpoint preentrenado referenciado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
