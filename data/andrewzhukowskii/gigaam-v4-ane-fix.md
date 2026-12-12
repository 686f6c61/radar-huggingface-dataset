# Andrewzhukowskii/gigaam-v4-ane-fix

## Resumen

GigaAM-v4-ane-fix es una conversión a CoreML del encoder del modelo de reconocimiento automático del habla GigaAM-v4 (desarrollado originalmente por el equipo Giga de Sber, publicado por ai-sage), parcheada específicamente para funcionar de forma correcta en el Neural Engine de Apple. El autor, Andrewzhukowskii, parte de una conversión previa independiente (ilsvls/gigaam-v4-adaptive-coreml) y aplica dos modificaciones en el grafo computacional para corregir la pérdida de palabras y puntos que el compilador del ANE introducía en el chip M1.

El modelo resuelve un problema muy concreto: la inferencia de ASR en ruso sobre el Neural Engine de los Mac con Apple Silicon, donde la conversión original degradaba notablemente la calidad de la transcripción. Tras el parche, el encoder completo (1609 de 1609 operaciones) se ejecuta en el ANE con latencias de 14 a 96 ms según la ventana de audio, y un consumo de memoria de proceso de hasta 174 MB.

Se trata de un artefacto de despliegue, no de un modelo nuevo: los pesos son idénticos byte a byte a los de la conversión de origen y heredan la licencia MIT del GigaAM-v4 original. Es relevante para desarrolladores que quieran integrar ASR en ruso en aplicaciones macOS nativas con aceleración por hardware y sin depender de la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder conformer con módulos convolucionales depthwise (kernel 5) y decodificador RNNT (transducer); conversión CoreML con cuatro funciones: short, main, medium, long |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 5, 10, 20 y 30 s (funciones short, main, medium, long) |
| Tipos de cuantizacion | Pesos en fp16 (CoreML); el parche elimina multiplicadores fp16 subnormales del grafo |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT (heredada de GigaAM-v4, Copyright (c) 2026 Giga) |
| Formato de pesos | CoreML (.mlpackage, fichero fixed.mlpackage); requiere compilación con coremltools.utils.compile_model o fix_graph.py --compile |

## Arquitectura y entrenamiento

El modelo subyacente es GigaAM-v4, un sistema de reconocimiento del habla en ruso con arquitectura conformer para el encoder y decodificador de tipo RNNT (transducer). Esta ficha describe la conversión a CoreML del encoder, que conserva los pesos originales sin modificación alguna: el trabajo del autor se limita a editar el grafo computacional para que el compilador del Neural Engine no introduzca errores numéricos.

Las dos ediciones aplicadas son: (1) la eliminación de tres sumas del tipo bypass + c * x con multiplicadores fp16 subnormales (c entre aproximadamente 1e-5 y 2.3e-5), y (2) la reescritura de la convolución depthwise de kernel 5 en ocho módulos convolucionales del conformer como una secuencia equivalente de pad + slices + multiply + add, sin transposiciones. El autor indica que la causa exacta dentro del compilador del ANE no está establecida, solo que el error desaparece tras la edición. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en ruso sobre audio de una sola persona, con ventanas de 5, 10, 20 y 30 segundos.
- Transcripción con puntuación (puntos finales), tras aplicar un sesgo de logit en el token blank del decodificador de 1.0.
- Ejecución completa del encoder en el Neural Engine de Apple (1609 de 1609 operaciones en el ANE en M1).
- Inferencia acelerada por hardware en macOS con computeUnits cpuAndNeuralEngine.
- No incluye modo streaming (en desarrollo según el autor).
- No soporta otros idiomas distintos del ruso.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente de ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el modelo procesa ventanas de 20 o 30 segundos en 54 o 96 ms respectivamente en el ANE del M1, lo que permite transcribir audio en ruso de forma casi interactiva dentro de una app nativa.
- Dictado por voz en aplicaciones de escritorio: con ventanas cortas de 5 s y 14 ms de latencia de encoder, encaja en flujos de dictado continuo donde la respuesta inmediata es crítica.
- Subtitulado y indexación de archivos de audio en ruso: el bajo consumo de memoria (hasta 174 MB de proceso) permite procesar lotes de grabaciones en segundo plano sin saturar el sistema.
- Herramientas de accesibilidad para hablantes de ruso en Apple Silicon: la ejecución íntegra en el Neural Engine libera la GPU y reduce el consumo energético en portátiles.
- Pipelines de análisis de llamadas o atención al cliente: transcripción de grabaciones de una sola persona para su posterior procesamiento de texto, con puntuación preservada gracias al sesgo del decodificador.
- Investigación y evaluación de ASR en ruso: el repositorio incluye el script fix_graph.py para reproducir el parche desde la conversión original, lo que facilita la comparación de variantes y la experimentación con sesgos del decodificador.
- Aplicaciones offline de transcripción: al ser un paquete CoreML local, no requiere conexión a servicios en la nube ni envío de audio a terceros.

## Benchmarks y rendimiento

Los datos publicados corresponden a una evaluación propia del autor sobre 141 grabaciones (85 minutos, un solo hablante) en un M1 con macOS 15. La métrica es la discrepancia de palabras frente al texto generado por GigaAM-v3 en las mismas grabaciones, no el WER contra una transcripción manual de referencia.

| Configuracion | Discrepancia de palabras vs v3 | Palabras eliminadas | Puntos finales (v3: 707) |
|---|---|---|---|
| Esta build antes del parche, ANE | 15,8 % | 807 | 355 |
| GPU (MLX) | 8,9 % | 248 | 634 |
| Después del parche, ANE | 8,6 % | 211 | 689 |
| Después del parche, GPU vía CoreML | 8,6 % | 211 | 700 |

El parche del grafo por sí solo da un 8,95 %; la ganancia restante proviene del sesgo de logit blank de 1,0 en el decodificador (ajustado sobre 15 grabaciones, con 8,8 % en las otras 126), a costa de más inserciones (62 frente a 45). Tiempos de encoder en el ANE: 14 / 23 / 54 / 96 ms para ventanas de 5 / 10 / 20 / 30 s; memoria de proceso de hasta 174 MB.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine; las mediciones publicadas son exclusivamente sobre M1 con macOS 15. Otros chips no fueron medidos.
- Memoria: hasta 174 MB de memoria de proceso durante la inferencia del encoder.
- No requiere GPU dedicada; el encoder se ejecuta íntegramente en el ANE (1609 de 1609 operaciones).
- Despliegue: CoreML con computeUnits cpuAndNeuralEngine; compilación del .mlpackage con coremltools.utils.compile_model o fix_graph.py --compile.
- Latencia del encoder: 14 ms (5 s), 23 ms (10 s), 54 ms (20 s) y 96 ms (30 s) en M1.
- No aplica el despliegue con vLLM, llama.cpp, Ollama o TGI: es un artefacto CoreML específico de Apple.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4-ane-fix (esta ficha) | CoreML, encoder conformer + RNNT | Ruso | Ventanas de 5 a 30 s | MIT | Hugging Face, repo de 0,5 GB |
| ilsvls/gigaam-v4-adaptive-coreml | CoreML, conversión de origen | Ruso | Ventanas adaptativas | no disponible | Hugging Face |
| ai-sage/GigaAM-v4 | Modelo original (PyTorch) | Ruso | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de ASR en ruso en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se realizó en una sola máquina (M1, macOS 15), con un solo hablante y 141 grabaciones; no hay mediciones en otros chips Apple Silicon.
- La métrica publicada es la discrepancia frente al texto de GigaAM-v3, no el WER contra una transcripción manual de referencia, por lo que no es directamente comparable con cifras de WER de terceros.
- La pérdida de la primera palabra y de respuestas cortas también ocurre en v4 sin el ANE (issue #108 en salute-developers/GigaAM) y no se aborda en este parche.
- El modo streaming no está incluido (trabajo en curso).
- El alargamiento vocálico "eh" no lo transcribe v4 en ningún chip.
- Solo soporta ruso; no es multilingüe.
- El sesgo de logit blank de 1,0 se ajustó sobre solo 15 grabaciones, lo que puede no generalizar a otros hablantes o condiciones acústicas.
- La causa del fallo del compilador del ANE no está establecida; el parche corrige el síntoma, no el origen.
- Licencia MIT heredada del modelo original: permite uso comercial, pero conviene conservar el aviso de copyright de Giga (2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andrewzhukowskii/gigaam-v4-ane-fix
- Repositorio del parche: https://github.com/Andrewzhukowskii/gigaam-v4-ane-fix
- Conversión CoreML de origen: https://huggingface.co/ilsvls/gigaam-v4-adaptive-coreml
- Modelo base original: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio upstream de GigaAM (issue #108): https://github.com/salute-developers/GigaAM
