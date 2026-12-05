# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43` es un reconocedor de texto manuscrito (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. No es un modelo de lenguaje generativo pese a las siglas "llmgen" de su nombre: se trata de un lector de líneas de texto manuscrito de estilo PyLaia, con cinco bloques convolucionales y una BiLSTM de tres capas, entrenado sobre el *split* HHD Option-B del propio autor.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) en el que se entrena con solo 1000 líneas de 74 escritores distintos, tomadas de subconjuntos anidados de escritores, y se evalúa sobre un conjunto de desarrollo fijo del 20 %. Parte de un modelo preentrenado previo (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y aplica aumento de datos en tiempo de entrenamiento.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para estudiar cómo escala el rendimiento de un lector CRNN cuando se dispone de pocos datos de entrenamiento, y para documentar el efecto de la inicialización desde un modelo preentrenado y del aumento de datos en un corpus manuscrito concreto. No es un modelo de propósito general ni está pensado para uso directo en producción fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de contexto de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el corpus HHD; idioma no declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), con results.json, test_predictions.tsv y logs de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de líneas: cinco bloques convolucionales que extraen características visuales de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida con decodificación CTC (Connectionist Temporal Classification) para alinear caracteres sin segmentación previa. El diseño sigue el estilo PyLaia, una herramienta consolidada para HTR.

El entrenamiento se realizó sobre el *split* HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n1000_s43` con semilla 43. Se usaron 1000 líneas de entrenamiento procedentes de 74 escritores (subconjuntos anidados de escritores con `SUBSET_SEED` 42), y se seleccionó la mejor época (la 76) sobre un conjunto de desarrollo fijo del 20 % de escritores. No hubo fase 2. El modelo se inicializó desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. En la evaluación se aplicó un estiramiento de contraste (*contrast-stretched*) a la entrada.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR), transcribiendo imágenes de líneas a cadenas de caracteres.
- Decodificación CTC codiciosa (*greedy*), sin modelo de lenguaje externo en la evaluación reportada.
- Modelado secuencial de escritura manuscrita mediante BiLSTM de tres capas.
- Robustez parcial a variaciones de escritura gracias al aumento de datos en entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal general: solo procesa imágenes de líneas de texto manuscrito.
- Capacidades multilingües: no disponibles; el idioma del corpus HHD no se declara en la información proporcionada.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: el modelo sirve como punto de referencia reproducible (semilla 43, 1000 líneas, 74 escritores) para comparar cómo varía el CER/WER al aumentar el número de líneas o de escritores en el mismo *split*.
- Evaluación de inicialización desde preentrenado: permite medir el efecto de partir de `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` frente a entrenar desde cero en el mismo subconjunto reducido.
- Estudio del aumento de datos: al haberse entrenado con `pinkas_augment.py`, es útil para analizar la contribución del aumento a la robustez con pocos datos.
- Digitalización de archivos manuscritos históricos: un CRNN CTC de este tipo puede integrarse en pipelines de transcripción de líneas segmentadas de documentos, siempre que el dominio coincida con el corpus de entrenamiento.
- Extracción de texto en proyectos de humanidades digitales: transcripción asistida de colecciones manuscritas con revisión humana posterior, dado el CER de 0,0827 reportado.
- Base para *fine-tuning* en dominios específicos: al ser un modelo pequeño (5,3 M de parámetros) y con licencia MIT, puede ajustarse en un corpus propio de un escritor o estilo concreto con recursos de cómputo modestos.
- Componente en sistemas de lectura de formularios o notas manuscritas: como lector de líneas dentro de una arquitectura mayor que incluya detección y segmentación de líneas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test (955 líneas, decodificación codiciosa, entrada con estiramiento de contraste):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0827 |
| WER (Word Error Rate) | 0,3556 |
| Epoca seleccionada | 76 |
| Lineas de entrenamiento | 1000 (74 escritores) |
| Lineas de test | 955 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas adicionales de HTR frente a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32 para los pesos, más el coste de activaciones de las convoluciones y la BiLSTM).
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU para volúmenes pequeños. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el proceso.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en hardware integrado para inferencia por líneas.
- Opciones de despliegue: al ser un checkpoint PyLaia-style en safetensors, el despliegue natural es mediante PyLaia o un cargador PyTorch propio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43 | 5,3 M | no aplica | CER 0,0827 / WER 0,3556 en test de 955 lineas | MIT | Hugging Face (cyttic) |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (cyttic) |
| Otros lectores CRNN PyLaia | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, modelos TrOCR, Kraken o Calamari) en las mismas condiciones de test.

## Limitaciones y advertencias

- El modelo se entrenó con solo 1000 líneas de 74 escritores; su generalización a escritores, estilos o idiomas no representados en el corpus HHD es limitada.
- El WER de 0,3556 es alto en términos absolutos: aproximadamente una de cada tres palabras contiene algún error, lo que exige revisión humana en cualquier uso de transcripción.
- El CER y el WER reportados corresponden a un test concreto (955 líneas del *split* HHD Option-B) y con preprocesado de estiramiento de contraste; no deben extrapolarse a otros corpus sin revalidación.
- No hay información sobre sesgos del corpus ni sobre la composición demográfica de los escritores.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres plausibles pero incorrectos, inherente a la decodificación CTC sin modelo de lenguaje.
- El idioma y la escritura soportados no se declaran; no debe asumirse que funciona en castellano ni en otras lenguas sin comprobación.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el corpus de entrenamiento, lo que puede plantear dudas sobre la procedencia de los datos.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; usarlo fuera de HTR dará resultados sin sentido.
- El repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta, y un tamaño de 0,0 GB reportado, lo que sugiere que la publicación es reciente o que los artefactos pueden no estar completamente subidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s43
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- PyLaia (framework de referencia para la arquitectura): https://github.com/jpuigcerver/PyLaia
