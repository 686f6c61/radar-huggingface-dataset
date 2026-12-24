# cyttic/hmt-htrvt-stroke4-s42

## Resumen

`cyttic/hmt-htrvt-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el autor `cyttic` como parte de un estudio de aumento de datos denominado *htr-metrics-transfer*, en su primera hornada (*wave 1*). El modelo emplea una arquitectura orientada a HTR con cabecera CTC y aproximadamente 13,8 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en hardware modesto.

El objetivo del experimento es evaluar cómo distintas técnicas de aumentación de datos (en este caso, la estrategia `stroke4`) afectan a las métricas de reconocimiento sobre escritura manuscrita en lengua hebrea. Se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo, y se ha evaluado sobre el conjunto de test HHD Option-B con decodificación voraz y sin modelo de lenguaje, obteniendo un CER de 0,0599 y un WER de 0,2733.

Su interés radica en que documenta de forma reproducible un punto concreto (variante `stroke4`, semilla 42) de un estudio sistemático de aumentación para HTR, con métricas publicadas en `results.json` y pesos en formato safetensors bajo licencia CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con cabecera CTC (tipo concreto no disponible) |
| Parametros totales | 13.821.574 (~13,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red de reconocimiento de texto manuscrito con salida CTC (*Connectionist Temporal Classification*), según indican las etiquetas `htr` y `ctc` de la model card. No se detalla el diseño interno (tipo de capas, resolución de entrada, vocabulario de símbolos), por lo que la arquitectura exacta no está disponible. El cómputo de pesos totales asciende a 13.821.574 parámetros.

El entrenamiento corresponde a la variante `htrvt` con aumento de datos `stroke4` y semilla 42, dentro del estudio `htr-metrics-transfer` (wave 1). Se utilizó el particionado `cyttic/hhd-optionb-split`, concretamente la partición de entrenamiento menos los escritores del conjunto de desarrollo. La evaluación se realizó sobre el conjunto de test HHD Option-B con decodificación voraz (*greedy*) y sin modelo de lenguaje externo. No se especifican el número de tokens, el volumen de imágenes ni si hubo etapas de ajuste por refuerzo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de texto.
- Salida de transcripción alineada mediante CTC (sin necesidad de segmentación previa por carácter).
- Evaluación con métricas CER y WER; el autor publica resultados en `results.json`.
- Decodificación voraz validada en el estudio (sin LM).
- No dispone de capacidades de visión general, generación de texto libre, código, matemáticas, tool calling ni agentes: su función es exclusivamente de transcripción.

## Casos de uso

- Digitalización de manuscritos hebreos: transcribir imágenes escaneadas de documentos históricos o archivos a texto plano mediante la salida CTC del modelo.
- Estudio reproducible de aumentación de datos: utilizar esta variante (`stroke4`, semilla 42) como punto de comparación en experimentos sobre transferencia de métricas HTR.
- Procesado por lotes de formularios manuscritos en hebreo: alimentar el modelo con imágenes ya segmentadas y obtener transcripciones con decodificación voraz.
- Investigación académica en reconocimiento de escritura: emplear el modelo como línea base ligera (13,8 M parámetros) para comparar frente a variantes de mayor tamaño.
- Prototipado en hardware de consumo: al tratarse de un modelo compacto, permite pruebas de inferencia en GPU modestas o incluso en CPU, aunque los requisitos no están documentados.
- Validación de pipelines de OCR/HTR: integrar el modelo en pruebas de regresión que midan CER/WER frente al valor de referencia publicado (CER 0,0599; WER 0,2733).

## Benchmarks y rendimiento

El único dato publicado corresponde a la evaluación del propio autor sobre el conjunto de test HHD Option-B, con decodificación voraz y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER (HHD Option-B test, greedy, sin LM) | 0.0599 |
| WER (HHD Option-B test, greedy, sin LM) | 0.2733 |

No se han publicado más resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información del modelo; con 13,8 M parámetros y pesos en safetensors, el uso de memoria sería reducido, pero no se documenta el tamaño de entrada ni el pico real.
- GPU recomendadas: no disponibles.
- ¿Cabe en GPU de consumo?: previsiblemente sí por tamaño de parámetros, aunque no hay confirmación documentada.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aparecen; el formato safetensors apunta a carga con librerías de PyTorch/safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (ni variantes de este mismo estudio distintas de `stroke4-s42`). No disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual y atribución; no apto para producción comercial sin permiso del autor.
- Cobertura lingüística limitada exclusivamente al hebreo (`he`).
- Diseñado para HTR con salida CTC; no admite tareas de generación general ni instrucciones.
- La evaluación publicada se ha hecho con decodificación voraz y sin modelo de lenguaje, por lo que un LM externo podría alterar las métricas (mejorándolas o cambiando el comportamiento).
- El WER (0,2733) es notablemente superior al CER (0,0599), lo que indica errores de partición de palabras en el caso de evaluación, relevante si el uso requiere expresiones separadas por espacios.
- Riesgo de alucinación no evaluado en este tipo de modelo; se recomienda validar el resultado con métricas por conjunto antes de usar en producción.
- Información técnica incompleta: no se especifican arquitectura detallada, datos de entrenamiento en número de imágenes/tokens, preprocesado ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke4-s42
- Dataset de entrenamiento referido: `cyttic/hhd-optionb-split` (no se ha verificado enlace directo)
- `results.json`: referenciado en la model card, sin URL directa disponible
- No se han encontrado enlaces adicionales (paper, blog, repositorio o demo) en la información proporcionada.
