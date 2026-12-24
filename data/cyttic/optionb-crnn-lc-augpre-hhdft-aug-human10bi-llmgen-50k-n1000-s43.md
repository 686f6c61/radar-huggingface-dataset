# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43

## Resumen

`cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa CTC, formada por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas al estilo de PyLaia, diseñada para leer líneas de escritura manuscrita completas a partir de imágenes.

El modelo forma parte de una curva de aprendizaje (*learning curve*) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), concretamente la ejecución `lc_wgsaug_n1000_s43` con semilla 43. Pese a su nombre, no es un modelo de lenguaje: el segmento `llmgen-50k-n1000` indica que se inicializó desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y que se entrenó con solo 1000 líneas de entrenamiento procedentes de 74 escritores. Con ese presupuesto mínimo de datos alcanza un CER de 0,0827 y un WER de 0,3556 sobre 955 líneas de test, lo que lo convierte en una referencia útil para estudiar el rendimiento de CRNN en escenarios de datos escasos.

Es relevante ahora porque los modelos HTR pequeños entrenados con pocas líneas permiten evaluar técnicas de aumento de datos (aumentación de imagen activada en entrenamiento) y comparar curvas de aprendizaje frente a modelos mucho más grandes, con un coste computacional muy bajo: apenas 5,3 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/reconocimiento por línea, no basado en contexto tokenizado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN con función de pérdida CTC: cinco bloques convolucionales extraen características de la imagen de la línea manuscrita y una red recurrente bidireccional (BiLSTM de tres capas) modela la secuencia resultante antes de la decodificación CTC. Esta configuración es la empleada habitualmente por PyLaia para reconocimiento de texto manuscrito y prioriza el modelado de secuencias largas por línea con un número reducido de parámetros (5,3 M en este caso).

El entrenamiento se realizó sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) con 1000 líneas de entrenamiento pertenecientes a 74 escritores, seleccionadas mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). Se partió del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se aplicó aumento de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). La mejor época fue la 76 sobre el 20 % fijo de escritores de desarrollo, sin fase 2. En test se usó decodificación greedy con la imagen de entrada contrastada (*contrast-stretched*). El autor no documenta el número total de tokens ni la composición detallada del dataset ni si hubo RLHF/DPO, algo no aplicable a un modelo CRNN de este tipo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea: convierte una imagen de línea de escritura manuscrita en una cadena de caracteres.
- Decodificación CTC en modo greedy como método de inferencia reportado.
- Entrada de imagen con contraste estirado (*contrast-stretched*) en fase de test, según la model card.
- Aumento de datos de imagen aplicado durante el entrenamiento (implementado en `pinkas_augment.py`).
- No dispone de capacidad de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, agentes ni razonamiento multietapa.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo convierte líneas escaneadas de documentos de archivo en texto editables, con un CER de 0,0827 sobre el conjunto de evaluación, lo que es adecuado para tareas de indexación y búsqueda donde se tolera cierto error y se puede revisar posteriormente.
- Evaluación comparativa de curvas de aprendizaje en HTR: sirve como punto de referencia con pocos datos (1000 líneas, 74 escritores) para medir cuánto gana o pierde un CRNN respecto a modelos más grandes o con más anotaciones.
- Prototipado de pipelines de transcripción línea a línea: un componente de 5,3 M de parámetros se integra fácilmente en scripts de extracción por línea con salida en formato TSV, como muestra `test_predictions.tsv` del repositorio.
- Estudio de técnicas de aumento de datos en reconocimiento manuscrito: al estar entrenado con aumentación activada (`pinkas_augment.py`), permite comparar contra modelos sin aumentación sobre el mismo split HHD Option-B.
- Investigación en segmentación y reconocimiento de línea con presupuesto reducido: útil para equipos con datos propios escasos que quieran estimar qué CER esperar antes de anotar miles de líneas adicionales.
- Validación de calidad de datasets de escritura: el modelo puede usarse para detectar líneas de transcripción mal anotadas comparando la salida del modelo con la etiqueta de referencia.
- Base para modelos de reconocimiento de formularios manuscritos: al recibir una línea de texto recortada, se puede encadenar con un detector de líneas propio en una arquitectura modular.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los de test sobre 955 líneas del split HHD Option-B, con decodificación greedy y entrada contrastada:

| Metrica | Valor |
|---|---|
| CER (test, 955 lineas) | 0.0827 |
| WER (test, 955 lineas) | 0.3556 |
| Mejor epoca en dev | 76 |
| Datos de entrenamiento | 1000 lineas, 74 escritores |

No se han publicado resultados de benchmarks adicionales (p. ej. IAM, Bentham, RIMES) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- Con 5,3 M de parámetros y pesos en safetensors, el modelo ocupa decenas de megabytes en disco y cabe en cualquier GPU de consumo (GTX 1060, RTX 3050, RTX 4090) e incluso puede ejecutarse en CPU para lotes pequeños.
- VRAM estimada para inferencia: unos pocos cientos de megabytes, dependiendo del tamaño de las líneas de entrada y del batch. No hay cifra oficial en la model card.
- GPU recomendadas: ninguna en concreto por parte del autor; por su tamaño, cualquier GPU moderna es suficiente.
- Opciones de despliegue: no hay conversiones GGUF ni paquetes listos documentados. El checkpoint está en safetensors y la referencia de arquitectura es PyLaia; sería necesario cargarlo con código propio o con PyLaia para la inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas con modelos de la misma categoría en la información proporcionada. Se pueden citar como referencias externas del dominio HTR, sin datos comparativos disponibles en la model card:

| Modelo | Parametros | Contexto / linea | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (cyttic, CRNN PyLaia) | 5,33 M | N/A (por linea) | CER 0,0827 / WER 0,3556 | cc-by-nc-sa-4.0 | Hugging Face |
| Modelos HTR de referencia (IAM, Bentham) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligación de compartir adaptaciones bajo la misma licencia, además de reconocimiento de autoría.
- El modelo se ha entrenado con un subconjunto muy pequeño (1000 líneas de 74 escritores), por lo que su generalización a otros estilos de escritura, idiomas o dominios puede degradarse notablemente.
- El WER de 0,3556 indica una tasa alta de errores por palabra en test; el uso en producción requeriría revisión humana o postprocesado adicional.
- No documenta relación entre las imágenes de entrada y tipos de letra, y el requisito de aplicar contraste en la imagen de test no está encapsulado en una librería: cualquier inferencia debe reproducir ese preprocesado.
- El idioma y los alfabetos no están especificados; no se puede asumir una cobertura multilingüe.
- Riesgo de alucinación: al ser un modelo CTC por línea no genera texto libre, pero sí puede producir transcripciones plausibles e incorrectas en zonas de baja calidad de imagen.
- No hay pipeline declarado en el Hub, por lo que la integración vía `pipeline` de transformers no está garantizada.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta: no existe comunidad de uso ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
