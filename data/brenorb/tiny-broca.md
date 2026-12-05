# brenorb/tiny-broca

## Resumen

tiny-broca es un modelo de síntesis de voz (text-to-speech) para portugués de Brasil desarrollado por el autor independiente brenorb. Se trata de un modelo entrenado desde cero, sin pesos preentrenados, que genera audio mono a 24 kHz a partir de texto tokenizado a nivel de letra (58 símbolos) sin necesidad de diccionario fonético externo. El modelo completo, incluyendo el generador de forma de onda, suma 4.533.835 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros.

Su relevancia radica en dos factores: por un lado, demuestra que es posible construir un TTS inteligible con un presupuesto de parámetros mínimo (4,5 millones frente a los cientos de millones habituales en TTS neuronales), lo que lo hace apto para despliegue en entornos con recursos muy limitados. Por otro, incorpora un front-end de normalización de texto notablemente elaborado para un modelo de este tamaño, con tablas de 1.079 préstamos del inglés y 127 acrónimos, además de expansión de fechas, monedas, ordinales, números romanos y unidades.

La versión actual es la v1.1, que modifica únicamente el front-end (los pesos y el modelo ONNX son los de v1). El modelo se distribuye en formato PyTorch (float32) y ONNX (opset 17), con licencia Apache 2.0, y dispone de dos voces: F1 (femenina) y M1 (masculina).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal de TTS entrenado desde cero; no se detalla la topología en la información proporcionada) |
| Parámetros totales | 4.533.835 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada tokenizada como letras, 58 símbolos; sin límite de contexto documentado) |
| Tipos de cuantización | no disponible (pesos distribuidos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, float32) y ONNX (.onnx, float32, opset 17) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | F1 (femenina) y M1 (masculina) |
| Entrada | Texto tokenizado como letras (58 símbolos), sin diccionario |
| Pesos preentrenados | ninguno (entrenado desde cero) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna del modelo (no se especifica si es un transformer, un modelo convolucional, un modelo basado en difusión o una arquitectura híbrida). Lo que sí se documenta es que el modelo completo, incluyendo el generador de forma de onda, fue entrenado desde cero sobre habla sintética, sin partir de pesos preentrenados. La entrada se tokeniza a nivel de letra mediante un inventario de 58 símbolos, sin diccionario fonético, y el front-end se encarga de convertir el texto a identificadores de letra y valores de acentuación que consume el grafo ONNX.

El entrenamiento se realizó sobre el dataset brenorb/tiny-broca, compuesto por habla sintética. En la versión v1 se releyó el audio de entrenamiento a partir de las formas habladas normalizadas por el front-end y se generaron los sonidos sordos a partir de ruido. El front-end (versión 2 en la v1.1) incorpora normalización de préstamos del inglés, acrónimos, unidades, ordinales, números romanos, fechas y monedas, además de una regla de pronunciación de la letra y. No se documenta el uso de RLHF, DPO ni técnicas de alineación por preferencias, algo esperable en un modelo de TTS.

## Capacidades

- Síntesis de voz en portugués de Brasil con dos voces seleccionables: F1 (femenina) y M1 (masculina).
- Generación de audio mono a 24 kHz.
- Control de velocidad de habla mediante el parámetro `--speed` (por defecto 1.0).
- Control de tono mediante `--pitch-shift` (desplazamiento en log F0; 0,058 equivale aproximadamente a un semitono) y `--pitch-range` (escala del movimiento de tono alrededor de la media del enunciado).
- Normalización de texto integrada: expansión de fechas (`14/03` → "quatorze de março"), monedas (`R$3,00` → "três reais"), comparaciones (`4 > 3` → "quatro maior que três"), ordinales, números romanos, unidades y acrónimos.
- Tabla de reescritura de 1.079 préstamos del inglés y 127 acrónimos, con pronunciaciones adaptadas al portugués brasileño (`online` → "onlaine", `PyTorch` → "páitórtche", `Hugging Face` → "râguin fêice").
- Regla de pronunciación de la letra y: se lee como i en palabras portuguesas (`Paraty` → "parati"), como "ípsilon" cuando aparece aislada (`eixo y`) y se exceptúa la conjunción española entre nombres (`Ortega y Gasset`).
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones móviles: con 4,5 millones de parámetros y exportación ONNX, el modelo puede ejecutarse en el propio dispositivo sin conexión, generando avisos de voz en portugués brasileño con latencia baja y sin coste de servidor.
- Asistentes de voz embebidos en dispositivos de bajo consumo: su tamaño reducido permite integrarlo en sistemas con memoria limitada (por ejemplo, raspberry pi o microcontroladores con aceleración), donde un TTS de cientos de millones de parámetros no cabría.
- Accesibilidad para personas con discapacidad visual: lectura de textos en portugués de Brasil con normalización automática de fechas, monedas y abreviaturas, lo que evita que el usuario escuche literalmente "R cifrão três vírgula zero zero".
- Generación de audiolibros y contenido narrado de bajo coste: las dos voces (F1 y M1) y los controles de velocidad y tono permiten producir narraciones con variación expresiva sin infraestructura de GPU dedicada.
- Pruebas automatizadas de interfaces de voz: al ser un modelo pequeño y determinista en su pipeline, sirve para generar corpus de audio sintético en pruebas de reconocimiento de voz o para validar pipelines de normalización de texto en portugués.
- Prototipado rápido de productos de voz: el front-end con 1.079 préstamos y 127 acrónimos cubre el vocabulario técnico (cripto, IA, tecnología) que los brasileños no traducen, lo que reduce el trabajo de adaptación en demos y pruebas de concepto.
- Educación y aprendizaje de pronunciación: la regla explícita para la letra y y la tabla de reescrituras permiten generar ejemplos auditivos de cómo se pronuncian palabras inglesas en portugués brasileño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una suite de prueba propia en la que los fallos de palabras clave se redujeron de 242 a 18 sobre 574 en la versión v1, pero no se proporcionan métricas estándar como MOS, MCD ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 para los 4,5 millones de parámetros, más el coste del grafo ONNX y del generador de forma de onda; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo mediante el paquete `tiny-broca` del repositorio de GitHub, y ONNX Runtime (opset 17) para inferencia en CPU o en navegador (la demo web ejecuta el front-end `text.py` en el navegador).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia muy baja en CPU, pero no se documentan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos TTS en portugués de Brasil ni con alternativas de tamaño similar, y no se dispone de datos de benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo solo soporta portugués de Brasil; no se ha entrenado ni evaluado en otras variantes del portugués ni en otros idiomas.
- Entrenado sobre habla sintética, lo que puede introducir artefactos o una prosodia menos natural que los modelos entrenados con habla humana.
- No se documentan sesgos específicos, pero al ser un modelo de dos voces fijas (F1 y M1) no cubre la diversidad de acentos, edades ni registros del portugués brasileño.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación incorrecta en palabras fuera de la tabla de reescrituras y en nombres propios no cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del audio en producción ni sobre el rendimiento en dominios no cubiertos por la tabla de normalización.
- El front-end de la v1.1 no modifica los pesos: los cambios de pronunciación dependen exclusivamente de la tabla de reescrituras y de las reglas de normalización, no de una mejora acústica del modelo.
- No se documenta soporte para SSML, control de emociones ni marcas de tiempo a nivel de fonema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brenorb/tiny-broca
- Repositorio de código: https://github.com/brenorb/tiny-broca
- Dataset de entrenamiento: https://huggingface.co/datasets/brenorb/tiny-broca
- Documentación de la versión v1: https://github.com/brenorb/tiny-broca/blob/main/docs/v1.md
