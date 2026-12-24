# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-s44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` y publicado bajo licencia CC BY-NC-SA 4.0. Se trata de una red neuronal recurrente convolucional (CRNN) con cabecera CTC, de estilo PyLaia, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas, entrenada desde cero para leer líneas de texto manuscrito. El modelo cuenta con 5.329.926 parámetros de pesos totales.

Su relevancia radica en que forma parte de un estudio de curva de aprendizaje: se ha entrenado únicamente con 1000 líneas de entrenamiento procedentes de 74 escritores (subconjuntos anidados de escritores con semilla 42), lo que lo convierte en una referencia útil para evaluar cuánto rendimiento se obtiene con datos muy limitados y aumentación de datos activada (script `exp42_pinkas/pinkas_augment.py`).

Sobre el conjunto de test de 955 líneas, con decodificación greedy y entrada con contraste estirado, obtiene un CER del 0,1036 y un WER del 0,4239. El mejor checkpoint corresponde a la época 67 evaluada sobre el 20 % fijo de escritores de desarrollo, sin fase 2 de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con cabecera CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN de PyLaia: una pila de 5 bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguida de una BiLSTM de 3 capas que modela la secuencia y una capa de salida con pérdida CTC para la decodificación sin segmentación previa a nivel de carácter. El entrenamiento se realizó desde cero (*from scratch*) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecución `lc_hhdonly_n1000_s44` con semilla 44.

El régimen de datos es reducido: 1000 líneas de entrenamiento de 74 escritores, seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). Se aplicó aumentación de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor punto de parada fue la época 67 sobre el 20 % fijo de escritores de desarrollo, y no se ejecutó segunda fase de entrenamiento. En inferencia se emplea decodificación greedy y preprocesado de entrada con estiramiento de contraste.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imágenes de líneas a cadenas de caracteres).
- Decodificación CTC sin segmentación explícita de caracteres.
- Funcionamiento con vocabulario abierto en la práctica, sujeto a los caracteres vistos en el conjunto de entrenamiento (no se detalla el alfabeto).
- Robustez parcial ante variabilidad de escritura gracias a la aumentación de datos durante el entrenamiento.
- No es un modelo generativo de lenguaje: no soporta instrucciones, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo puede transcribir líneas segmentadas de documentos escaneados; su interés específico es que funciona con un volumen de datos de entrenamiento muy bajo (1000 líneas), lo que lo hace adecuado para escenarios donde no hay corpus anotado masivo.
- Evaluación de curvas de aprendizaje en HTR: sirve como punto de referencia para investigar cuánto mejora un CRNN PyLaia al incrementar el número de líneas o escritores de entrenamiento.
- Prototipado de pipelines de transcripción con recursos limitados: con 5,3 millones de parámetros, puede integrarse en flujos de OCR/HTR ligeros en CPU o GPU de gama baja (aunque no se publican cifras de latencia).
- Filtrado o preetiquetado semiautomático de corpus manuscritos: sus predicciones (CER ~10 %) pueden emplearse como etiquetas preliminares para revisión humana en lugar de como transcripción final.
- Investigación en aumentación de datos para reconocimiento de escritura: el checkpoint permite reproducir y comparar el efecto de `pinkas_augment.py` frente a entrenamientos sin aumentación.
- Detección de escritores o documentos con alto error de reconocimiento: el WER del 42 % y el CER del 10 % permiten usar el modelo como señal para identificar líneas problemáticas que requieran revisión manual.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (test, 955 lineas) | 0.1036 |
| WER (test, 955 lineas) | 0.4239 |
| Mejor epoca (dev, 20 % fijo de escritores) | 67 |
| Lineas de entrenamiento | 1000 (74 escritores) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros el modelo es muy pequeño y su huella de memoria debería ser mínima en FP32 (~21 MB de pesos), pero no se confirma en la ficha del autor.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer podría ejecutarlo, si bien no hay datos de rendimiento publicados.
- Cabe en GPU consumer: previsiblemente sí por número de parámetros, aunque no se aportan mediciones.
- Opciones de despliegue: el repositorio distribuye `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento; no se indica compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Este modelo solo se describe como un CRNN CTC estilo PyLaia de 5,3 millones de parámetros; no se ofrecen datos de alternativas del mismo campo (por ejemplo, otros CRNN PyLaia o modelos transformer de HTR) para comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-s44 | 5.329.926 | no aplica (HTR por lineas) | CER 0,1036 / WER 0,4239 en test de 955 lineas | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual; cualquier aplicación en producción con ánimo de lucro queda fuera de sus términos.
- Entrenado con solo 1000 líneas de 74 escritores: la generalización a otros dominios, escritores, idiomas o estilos de escritura no está evaluada y es previsiblemente limitada.
- WER alto (0,4239) en el propio conjunto de test: la transcripción final puede requerir revisión humana para muchos usos.
- No se especifican idiomas, alfabeto ni composición del dataset de entrenamiento; el conjunto HHD no se describe en la información disponible.
- No se publican cifras de hardware, latencia ni formato de entrada esperado (dimensiones de la imagen de línea, normalización aparte del estiramiento de contraste).
- Riesgo de sobreajuste a los escritores de desarrollo/test y al preprocesado concreto (contraste estirado) empleado en la evaluación; sin ese preprocesado el rendimiento puede degradarse.
- No es un modelo de lenguaje: no admite prompts, tool calling, razonamiento ni contexto conversacional; no debe emplearse fuera de la tarea de reconocimiento de líneas manuscritas.
- Repositorio sin descargas ni likes y con tamaño de repo de 0,0 GB según el Hub; conviene verificar los artefactos reales disponibles antes de integrarlo.
- No se ha proporcionado información sobre sesgos; al ser un modelo de visión sobre escritura, los sesgos potenciales dependerían del corpus HHD, no descrito.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s44
- Repositorio/split de datos mencionado en la model card: https://huggingface.co/cyttic/hhd-optionb-split
- Script de aumentación mencionado en la model card: `exp42_pinkas/pinkas_augment.py` (ruta citada en la model card; no se proporciona URL directa)
