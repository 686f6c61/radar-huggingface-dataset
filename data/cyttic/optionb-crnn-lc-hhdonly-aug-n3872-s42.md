# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s42

## Resumen

optionb-crnn-lc-hhdonly-aug-n3872-s42 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con CTC como función de pérdida, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas, siguiendo el estilo de la herramienta PyLaia. No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones, sino que transcribe líneas de imagen manuscrita a texto.

El modelo se ha entrenado desde cero sobre el *split* Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), en la ejecución `lc_hhdonly_n3872_s42` con semilla 42. Forma parte de un estudio de curva de aprendizaje: se entrenó con 3872 líneas de 343 escritores (subconjuntos anidados de escritores, `SUBSET_SEED` 42), con un 20 % de escritores reservados para desarrollo y sin fase 2. El mejor *checkpoint* corresponde a la época 120.

Su relevancia es acotada y de tipo experimental: es un artefacto de investigación sobre escalado de datos en HTR, con 5.329.926 parámetros y licencia MIT. Sobre el conjunto de test (955 líneas, decodificación *greedy* con entrada de contraste estirado) obtiene CER 0,0691 y WER 0,2993, con aumento de datos activado en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con model.safetensors, results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR de líneas: cinco bloques convolucionales que extraen características visuales de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida con CTC para alinear secuencias sin segmentación previa a nivel de carácter. El diseño sigue el estilo de PyLaia, una de las librerías de referencia en reconocimiento de escritura manuscrita.

El entrenamiento se realizó desde cero sobre el *split* Option-B de HHD, con 3872 líneas de entrenamiento procedentes de 343 escritores, seleccionados mediante subconjuntos anidados de escritores con semilla 42. El conjunto de desarrollo se fijó en el 20 % de escritores y no hubo fase 2 de ajuste. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. El mejor modelo se alcanzó en la época 120. No se dispone de información sobre número total de tokens, composición del corpus ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción imagen a texto).
- Decodificación CTC con estrategia *greedy*.
- Funcionamiento con entrada de imagen preprocesada mediante contraste estirado (*contrast-stretched*).
- Aumento de datos integrado en el pipeline de entrenamiento (Pinkas).
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No dispone de modo *thinking*, visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de archivos manuscritos: transcripción automática de líneas de documentos históricos o administrativos escaneados, aprovechando el entrenamiento específico sobre el corpus HHD.
- Investigación en curvas de aprendizaje de HTR: el modelo sirve como punto de referencia para estudiar cómo escala el CER/WER con el número de líneas y escritores de entrenamiento.
- Reproducción de experimentos: al incluir `results.json`, `test_predictions.tsv` y logs, permite auditar y replicar el resultado (CER 0,0691, WER 0,2993) sobre el *split* Option-B.
- Prototipado de pipelines de OCR manuscrito: integrable como componente de transcripción de líneas dentro de un sistema mayor que segmente páginas en líneas antes de la inferencia.
- Evaluación comparativa de arquitecturas CRNN: útil como *baseline* de 5,3 M de parámetros frente a modelos transformer de OCR.
- Docencia y experimentación: modelo pequeño y con licencia MIT que puede ejecutarse en hardware modesto para demostrar el funcionamiento de CTC y BiLSTM en reconocimiento de secuencias.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0691 | Test de 955 lineas, decodificacion greedy, entrada contrast-stretched |
| WER | 0,2993 | Test de 955 lineas, decodificacion greedy, entrada contrast-stretched |
| Epoca optima | 120 | Sobre dev fijo (20 % de escritores) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros los pesos ocupan del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutar la inferencia.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN de OCR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n3872-s42 | 5.329.926 | no aplica | 0,0691 | MIT | Hugging Face |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo transcribe líneas manuscritas del corpus HHD; no es un modelo de lenguaje general.
- El resultado de test (CER 0,0691) corresponde a un conjunto pequeño de 955 líneas y a un *split* concreto; puede no generalizar a otros corpus o estilos de escritura.
- Entrenado con solo 3872 líneas de 343 escritores, lo que limita la cobertura de variabilidad de escritura.
- No se ha documentado el comportamiento con idiomas distintos al del corpus de entrenamiento.
- Riesgo de errores de transcripción en caracteres ambiguos o en imágenes de baja calidad; el WER de 0,2993 indica que aproximadamente una de cada tres palabras presenta algún error.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del corpus HHD subyacente antes de un despliegue en producción.
- No se han publicado análisis de sesgos; al ser un modelo de OCR, el riesgo principal es de exactitud, no de generación de contenido.
- No hay información sobre cuantización ni sobre formatos de despliegue optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s42
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
