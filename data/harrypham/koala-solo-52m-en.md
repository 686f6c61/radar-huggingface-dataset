# harrypham/koala-solo-52m-en

## Resumen

Koala-Solo-52M es un modelo de síntesis de voz (text-to-speech) en inglés de 52 millones de parámetros desarrollado por Harry Pham en Melipy AI Labs. Convierte texto en audio a 24 kHz con una única voz fija llamada Daisy y es capaz de generar expresiones no verbales como risas, carcajadas, suspiros, jadeos y toses mediante etiquetas explícitas en el texto. No es un lanzamiento de Resemble AI: la red se entrenó por destilación sobre voz sintetizada con Chatterbox Turbo, pero no contiene pesos de ese modelo.

Su relevancia radica en el equilibrio entre calidad y eficiencia: se distribuye como tres archivos ONNX cuantizados a INT8 que suman 67,7 MB y se ejecuta en CPU de móvil con un factor de tiempo real de aproximadamente 0,24-0,25 en un Galaxy S22, es decir, unas cuatro veces más rápido que el tiempo real sin GPU ni NPU. La naturalidad automática (UTMOS) se mantiene en 4,10 frente a 4,22 del modelo profesor sobre las mismas 100 líneas de validación, con una tasa de error de palabra del 0,4 %.

El precio de esa ligereza es la ausencia de clonación de voz, un único hablante y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de tres etapas: codificador de texto con predictor de duración, modelo de flow matching (4 pasos) y vocoder de 4M parámetros basado en osciladores (NSF) |
| Parametros totales | 52M (vocoder: 4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantizacion | INT8 (tres archivos ONNX, 67,7 MB en total) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8); ejecución con librería `onnx`, sin PyTorch |
| Frecuencia de muestreo | 24 kHz |
| Voz | Una sola voz fija ("Daisy") |
| Etiquetas de expresion | `[laugh]`, `[chuckle]`, `[sigh]`, `[gasp]`, `[cough]` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El pipeline consta de tres redes secuenciales. La primera es un codificador de texto con predictor de duración que produce fonemas con duraciones explícitas; el texto se convierte a fonemas mediante `misaki`, que descarga el modelo de spaCy `en_core_web_sm` en el primer uso y recurre a eSpeak NG para palabras fuera de diccionario (opcional, con licencia GPL-3.0-or-later). La segunda es un modelo de flow matching que genera las características acústicas en solo cuatro pasos. La tercera es un vocoder de 4 millones de parámetros que sintetiza la onda de audio.

El entrenamiento se realizó por destilación sobre voz generada con Chatterbox Turbo, que actúa como profesor, tras filtrar las muestras con un reconocedor de voz y una puntuación de calidad. El vocoder fue la parte más trabajada: el primer diseño fuente-filtro con entrenamiento adversarial alcanzaba UTMOS 3,68 en 40 clips, mientras que el diseño final basado en osciladores (NSF), con discriminadores por banda y palabras raras añadidas, llega a 4,21 sobre 100 clips (el audio original del profesor puntúa 4,33). El análisis atribuye el fallo del primer diseño a la fase: con la fase original y la magnitud nueva el UTMOS era 4,22, frente a 3,81 combinando la fase del primer diseño con la magnitud original.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con una voz femenina fija ("Daisy").
- Generación de expresiones no verbales controladas por etiquetas en el texto: risa, carcajada, suspiro, jadeo y tos.
- Reproducción variable de una misma frase mediante el parámetro `--seed`.
- Manejo de números, cantidades monetarias y horas (ejemplo de la model card: "The total comes to $42.50, and the train leaves at 6:15").
- Ejecución en CPU sin GPU ni NPU, con 2 hilos configurables (`threads=2`).
- No incluye clonación de voz, ni soporte multilingüe, ni tool calling, ni capacidades de agente o razonamiento.

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo se ejecuta en CPU con un factor de tiempo real de 0,24-0,25 en un Galaxy S22, lo que permite respuestas habladas en tiempo real sin depender de la nube ni de aceleradores dedicados.
- Lectura de notificaciones y mensajes en aplicaciones Android: los 67,7 MB de ONNX y los 243 MB de pico de memoria del programa de benchmark lo hacen viable en aplicaciones con presupuesto de memoria ajustado.
- Audiolibros o narración de contenido con matices emocionales: las etiquetas `[laugh]`, `[sigh]` o `[chuckle]` permiten insertar expresiones no verbales en el guion sin un modelo aparte.
- Sistemas de atención al cliente con respuestas pregrabadas dinámicas: la tasa de error de palabra del 0,4 % en 100 líneas de validación garantiza inteligibilidad en frases cortas y números.
- Juguetes conectados, electrodomésticos y kioscos sin GPU: el modelo corre en CPU con licencia MIT, sin restricciones de uso comercial.
- Generación de audio para prototipos y pruebas de accesibilidad: la integración es directa con `soundfile` y `infer.py`, y no requiere PyTorch.
- Dooblaje de contenido en inglés con una voz consistente: al ser una voz fija, es adecuado cuando se busca uniformidad de timbre más que variedad de hablantes.

## Benchmarks y rendimiento

Evaluación sobre 100 líneas de validación; la naturalidad se mide con UTMOS (escala 1-5, puntuación automática, no prueba de escucha) y las palabras se transcriben con Cohere Transcribe 2.

| Metrica (100 lineas de validacion) | Koala-Solo | Chatterbox Turbo (profesor) |
|---|---|---|
| UTMOS, todas las lineas | 4,10 | 4,22 |
| UTMOS, 82 lineas sin etiquetas | 4,16 | 4,29 |
| Longitud media de risa / carcajada | 0,68 s / 0,52 s | 0,69 s / 0,53 s |
| Desviacion estandar de longitud de risa / carcajada | 0,05 s / 0,05 s | 0,27 s / 0,26 s |

| Metrica de palabras (Koala-Solo) | Resultado |
|---|---|
| Tasa de error de palabra por frase (100 lineas) | 0,4 % |
| Palabras sueltas correctas (82 palabras x 3 semillas) | 227 de 246 (92 %) |

| Rendimiento en Galaxy S22 | Valor |
|---|---|
| Factor de tiempo real (4 nucleos rapidos) | 0,24-0,25 |
| Factor de tiempo real (solo nucleos lentos, una ejecucion) | 1,18 |
| Memoria pico del programa de benchmark | 243 MB |
| Memoria de la aplicacion completa hablando | 475 MB |

No se ha realizado una prueba de escucha ciega. Las 100 líneas de validación se usaron también para elegir el checkpoint final, por lo que los resultados pueden ser algo optimistas.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con 67,7 MB de pesos ONNX en INT8.
- Memoria pico medida: 243 MB para el programa de benchmark y 475 MB para la aplicación completa durante la síntesis.
- GPU recomendadas: no disponibles ni necesarias. El modelo está diseñado para CPU de móvil (Galaxy S22 con cuatro núcleos rápidos).
- Cabe en cualquier dispositivo con CPU moderno y unos 500 MB de memoria disponible para la aplicación; no requiere GPU de consumo.
- Despliegue: runtime ONNX con `infer.py` y `soundfile`; sin PyTorch. Requiere `misaki` para la conversión a fonemas y descarga `en_core_web_sm` de spaCy; opcionalmente eSpeak NG para palabras fuera de diccionario.
- Latencia y throughput: factor de tiempo real de 0,24-0,25 en los cuatro núcleos rápidos del Galaxy S22 (aproximadamente 0,25 s de cómputo por segundo de audio); 1,18 usando solo los núcleos lentos, dato de una única ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Calidad (UTMOS) | Voz / clonacion | Licencia |
|---|---|---|---|---|---|
| Koala-Solo-52M | 52M | ONNX INT8, 67,7 MB | 4,10 | Una voz fija, sin clonación | MIT |
| Chatterbox Turbo | 746M (124M solo para voz de referencia) | no disponible | 4,22 | Clonación de voz | no disponible |
| Chatterbox Nano (no es el profesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

Chatterbox Nano se midió en el mismo móvil con 1,82 s por segundo de audio, demasiado lento para habla en tiempo real; según la model card, fue una única ejecución con otros modelos cargados, por lo que es una referencia aproximada y no una comparación equivalente. No se dispone de datos de otros sistemas de TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- No ofrece clonación de voz: solo existe una voz ("Daisy").
- Solo soporta inglés; no hay capacidades multilingües.
- La evaluación usa UTMOS, una métrica automática, y no se ha realizado prueba de escucha ciega.
- Las 100 líneas de validación se emplearon para seleccionar el checkpoint final, lo que puede inflar ligeramente las métricas.
- La comparación de WER con el profesor se omite porque sus clips ya habían sido filtrados por el mismo reconocedor; los resultados no son comparables con métricas obtenidas con otros reconocedores.
- Las palabras ausentes del diccionario de `misaki` se envían a eSpeak NG, que tiene licencia GPL-3.0-or-later y no se incluye en el repositorio; `--no-espeak` desactiva esa ruta.
- La primera ejecución descarga el modelo de spaCy `en_core_web_sm`, lo que requiere conexión a red.
- La variabilidad de las risas y carcajadas es menor que la del profesor (desviación estándar de 0,05 s frente a 0,27 s), por lo que las expresiones no verbales son más uniformes.
- No se han publicado datos sobre sesgos del modelo.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harrypham/koala-solo-52m-en
- Chatterbox Turbo (profesor, Resemble AI): https://huggingface.co/ResembleAI/chatterbox-turbo
- misaki (conversión de texto a fonemas): https://github.com/hexgrad/misaki
