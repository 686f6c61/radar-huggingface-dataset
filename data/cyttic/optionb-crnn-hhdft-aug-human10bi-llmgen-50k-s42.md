# cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42

## Resumen

El modelo `cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *Handwritten Text Recognition*) publicado por el usuario cyttic en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un lector de líneas de texto basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, al estilo de PyLaia. Su función es transcribir imágenes de líneas manuscritas a texto, un problema clásico en digitalización de archivos históricos y documentos.

El modelo se entrena sobre el *split* `cyttic/hhd-optionb-split` (probablemente un conjunto de datos de escritura manuscrita histórica) y parte de un modelo preentrenado del mismo autor. Consta de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con un total de 5.329.926 parámetros. El entrenamiento se realizó en dos fases: primero con el 80 % de los escritores del conjunto de entrenamiento, y después sobre las 4821 líneas completas durante 78 épocas.

Su relevancia es acotada: es un modelo de nicho para HTR, con licencia MIT, que puede resultar útil como referencia o punto de partida para tareas de transcripción manuscrita, pero no compite en la categoría de modelos de lenguaje generales. Los resultados reportados en el conjunto de test (955 líneas) son un CER de 0,0657 y un WER de 0,2879 con decodificación *greedy* y entrada con contraste estirado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión para líneas de texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de tipo PyLaia: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una cabeza de salida con pérdida CTC para alinear caracteres sin segmentación previa. El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors.

El entrenamiento se realizó en dos fases sobre el *split* `cyttic/hhd-optionb-split`, con semilla 42 y el *run* `crnn_wgs_hhdft_aug_s42`. La fase 1 usó el 80 % de los escritores del conjunto de entrenamiento, con mejor época en la 78 sobre el 20 % restante; la fase 2 entrenó durante 78 épocas sobre las 4821 líneas de entrenamiento completas. Se partió del modelo preentrenado `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF/DPO (no aplicable en este tipo de modelo).

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de línea (HTR): transcribe imágenes de líneas manuscritas a texto.
- Decodificación CTC con estrategia *greedy* (según los resultados reportados).
- Funciona con entrada de imagen con contraste estirado (*contrast-stretched input*).
- Entrenado con aumento de datos, lo que puede aportar robustez frente a variaciones de estilo.
- No soporta *tool calling* ni *function calling*.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá del HTR.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos escaneados, adecuado por su arquitectura CRNN-CTC entrenada específicamente en escritura manuscrita.
- Transcripción de manuscritos con escritores no vistos: la fase 1 del entrenamiento reservó un 20 % de escritores para validación, lo que sugiere cierta capacidad de generalización a escritores nuevos.
- Preprocesado en pipelines de OCR/HTR: puede integrarse como etapa de reconocimiento de líneas tras un detector de líneas, dado su formato safetensors y licencia MIT.
- Investigación en HTR: sirve como referencia reproducible (semilla 42, *run* documentado) para comparar arquitecturas CRNN frente a alternativas transformer.
- Prototipado académico: su tamaño reducido (5,3 M de parámetros) permite experimentar en entornos con recursos limitados.
- Punto de partida para *fine-tuning*: al ser un modelo preentrenado con licencia MIT, puede ajustarse sobre colecciones manuscritas propias.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (955 líneas, decodificación *greedy*, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,0657 |
| WER | 0,2879 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 5,3 M de parámetros el modelo es muy ligero y cabría en cualquier GPU consumer, e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna (RTX 3060 o superior) sería suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no disponible en la model card; al ser un CRNN PyLaia, requeriría el *framework* correspondiente (PyLaia u otro compatible con safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras arquitecturas HTR ni con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje general; solo realiza transcripción de líneas manuscritas.
- Sin información sobre sesgos: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento.
- Riesgo de alucinación: en HTR, el modelo puede producir transcripciones incorrectas en escritura ambigua o degradada; el CER de 0,0657 implica un error residual no despreciable.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene revisar los términos exactos del archivo de licencia.
- Caveat para producción: el modelo fue evaluado con una estrategia de decodificación concreta (*greedy*) y un preprocesado específico (contraste estirado); los resultados pueden variar con otras condiciones de entrada.
- Sin métricas de latencia ni guías de despliegue documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
