# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s44

## Resumen

optionb-crnn-lc-hhdonly-aug-n3872-s44 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada desde cero para leer líneas de texto manuscrito del conjunto de datos HHD (partición Option-B) y publicada en Hugging Face con licencia MIT.

El modelo combina cinco bloques convolucionales con una BiLSTM de tres capas, un diseño clásico de tipo PyLaia ampliamente utilizado en transcripción de documentos históricos y manuscritos. Con 5.329.926 parámetros, es un modelo compacto orientado a la transcripción línea a línea, no a la generación de texto libre ni a tareas conversacionales.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación sobre curvas de aprendizaje (run `lc_hhdonly_n3872_s44`, semilla 44) que documenta el rendimiento alcanzado con solo 3.872 líneas de entrenamiento procedentes de 343 escritores, con un CER de 0,0716 y un WER de 0,3097 en el conjunto de test. No es un modelo de propósito general ni un LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes publicadas) |
| Idiomas soportados | no disponible (depende del corpus HHD; no declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de clasificación con decodificación CTC codiciosa (*greedy*). El diseño sigue el esquema de PyLaia, habitual en HTR de documentos históricos.

El entrenamiento se realizó desde cero sobre la partición Option-B de HHD (`cyttic/hhd-optionb-split`), en el run `lc_hhdonly_n3872_s44` con semilla 44. Se usaron 3.872 líneas de entrenamiento de 343 escritores (subconjuntos anidados de escritores con SUBSET_SEED 42), un 20 % fijo de escritores para desarrollo y sin fase 2. La mejor época fue la 99. Se aplicó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y se empleó entrada con estiramiento de contraste (*contrast-stretched*) en la evaluación.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante decodificación CTC.
- Transcripción de imágenes de líneas manuscritas con normalización de contraste en la entrada.
- Salida de secuencias de caracteres sin modelo de lenguaje externo (decodificación greedy).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de visión general más allá de la lectura de líneas.
- Capacidades multilingües no declaradas; limitado al alfabeto y vocabulario del corpus HHD.

## Casos de uso

- Transcripción de manuscritos históricos: el modelo lee líneas segmentadas de documentos y produce texto con un CER del 7,16 %, adecuado para digitalización asistida con revisión humana posterior.
- Digitalización de archivos con múltiples escritores: al haberse entrenado con 343 escritores distintos, generaliza razonablemente entre manos diferentes dentro del dominio HHD.
- Prototipado de pipelines HTR: su tamaño reducido (5,3 M de parámetros) permite integrarlo en flujos de preprocesado (segmentación de líneas, estiramiento de contraste, decodificación CTC) sin grandes requisitos de cómputo.
- Evaluación de curvas de aprendizaje: sirve como referencia reproducible (semilla 44, run documentado) para estudiar el efecto del volumen de datos en HTR.
- Investigación en aumento de datos: el pipeline `pinkas_augment.py` y los resultados asociados permiten comparar estrategias de aumento en reconocimiento de escritura.
- Fine-tuning sobre dominios específicos: al ser un modelo pequeño con licencia MIT, puede reentrenarse o adaptarse a otros corpus de líneas manuscritas con recursos limitados.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0716 | Test de 955 líneas, greedy, entrada con contraste estirado |
| WER | 0,3097 | Test de 955 líneas, greedy, entrada con contraste estirado |
| Mejor época | 99 | Sobre el 20 % fijo de escritores de desarrollo |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros los pesos ocupan del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es más que suficiente; el cuello de botella será el preprocesado de imágenes, no el modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere el código de inferencia del autor (estilo PyLaia); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n3872-s44 | 5.329.926 | no aplica | 0,0716 | MIT | Hugging Face |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo altamente especializado: solo transcribe líneas manuscritas del dominio HHD; no genera texto libre ni responde a instrucciones.
- Entrenado con un volumen reducido (3.872 líneas de 343 escritores), lo que limita su generalización fuera de la distribución de HHD.
- El WER de 0,3097 indica una tasa de error por palabra elevada; requiere revisión humana en producción.
- Depende de un preprocesado concreto (estiramiento de contraste y segmentación de líneas); variaciones en la entrada pueden degradar el rendimiento.
- Idiomas y alfabetos soportados no declarados; no se garantiza cobertura multilingüe.
- Sin datos de sesgos, alucinación o robustez fuera del corpus de evaluación.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es compatible con los runtimes estándar de LLM; requiere el código de inferencia específico del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s44
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
