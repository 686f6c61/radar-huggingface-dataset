# Hansda/gujarati-voice-compact

## Resumen

Gujarati Voice Compact es un modelo de síntesis de voz (text-to-speech) de una sola voz para gujarati, adaptado del proyecto Tiny Voca y publicado por el autor Hansda. El modelo genera audio a 24 kHz y está diseñado específicamente para inferencia en navegador: el artefacto cuantizado en INT6 ocupa 826.255 bytes, incluyendo el grafo comprimido, los pesos empaquetados y el desempaquetador. Se distribuye bajo licencia Apache 2.0.

El modelo se entrena sobre un corpus sintético de 20 horas generado por Maya 2 Native con la voz Jahnavi, publicado como dataset Gujarati Maya2 Jahnavi 20h. La arquitectura sigue el diseño compacto aceptado previamente para bengalí, incorporando un residuo de forma de onda aprendido. El tokenizador se entrenó sobre las transcripciones de entrenamiento y el fonemizador recurrente se entrenó con etiquetas de pronunciación de eSpeak NG.

Su relevancia radica en su tamaño extremadamente reducido, que permite ejecutar TTS de gujarati directamente en el navegador sin infraestructura de servidor. No obstante, la calidad reportada es limitada: el MOS predicho de validación es 2,287 y el de test 2,323, con un CER de test del 5,23%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptación de Tiny Voca con arquitectura compacta (residuo de forma de onda aprendido); fonemizador recurrente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT6 calibrado (tensores sensibles seleccionados a 8 bits); fuente FP32 incluida |
| Idiomas soportados | gujarati (gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (artefacto de navegador empaquetado; fuente FP32 incluida) |

## Arquitectura y entrenamiento

El modelo parte de Tiny Voca y reutiliza la arquitectura compacta aceptada para bengalí, a la que se añade un residuo de forma de onda aprendido. La inferencia en navegador emplea el fonemizador aprendido y el léxico incluidos en el paquete. El tokenizador se entrenó sobre las transcripciones del split de entrenamiento del dataset, y el fonemizador recurrente se entrenó con etiquetas de pronunciación de eSpeak NG.

Los datos de entrenamiento proceden del corpus sintético Gujarati Maya2 Jahnavi 20h, de 20 horas, generado por Maya 2 Native con la voz Jahnavi. El modelo se distribuye en una variante INT6 con cuantización calibrada de 6 bits y tensores sensibles seleccionados mantenidos a 8 bits; el artefacto de navegador incluye el grafo comprimido, los pesos empaquetados y el desempaquetador. Se incluye también la fuente FP32 de la variante con mejor puntuación para permitir entrenamiento adicional. No se detalla en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz de una sola voz en gujarati a 24 kHz.
- Inferencia en navegador mediante runtime compartido y frontend de idioma descargados por separado.
- Fonemización integrada mediante fonemizador aprendido y léxico incluidos.
- Cuantización INT6 con desempaquetado en el propio artefacto.
- Fuente FP32 disponible para reentrenamiento o ajuste fino.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de contenido web en gujarati: el modelo puede integrarse en el navegador para leer artículos o interfaces en voz alta, aprovechando su tamaño de 826.255 bytes en INT6 y su runtime de cliente.
- Accesibilidad para usuarios con discapacidad visual: permite añadir narración en gujarati a aplicaciones web sin depender de servicios TTS en la nube.
- Aplicaciones educativas de idiomas: útil para reproducir pronunciación de texto gujarati en ejercicios interactivos, con la ventaja de ejecutarse localmente.
- Asistentes de voz embebidos en páginas web: al descargarse el frontend de idioma por separado, puede servir respuestas habladas en gujarati en chatbots o formularios.
- Prototipado de interfaces de voz: la fuente FP32 incluida permite ajustar el modelo a dominios concretos antes de volver a cuantizar.
- Generación de avisos o notificaciones habladas: para paneles de información o sistemas de alerta que requieran salida de voz en gujarati con latencia de cliente.
- Investigación en TTS de bajos recursos: el modelo y el dataset sintético asociado sirven como base reproducible para experimentos de compresión y cuantización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Cuantizacion | INT6 |
| Bytes del modelo en navegador | 826.255 |
| MOS predicho (validacion) | 2,287 |
| MOS predicho (test) | 2,323 |
| CER de test | 5,23% |

El MOS se calcula con UTMOSv2 sobre 24 clips reservados y semillas 17, 29 y 43 por split. El CER se basa en ASR independiente sobre 72 clips reservados cuando están disponibles; el reconocedor utilizado se identifica en el fichero `test/cer.json` de cada variante. Las puntuaciones incluyen el error del reconocedor y usan el split de test específico del idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto INT6 de 826.255 bytes está pensado para ejecución en navegador, no para GPU dedicada.
- GPU recomendadas: no aplica para el flujo de navegador; la fuente FP32 puede requerir hardware para entrenamiento o ajuste fino, pero no se especifican requisitos.
- Cabe en GPU de consumo: sí, el artefacto de inferencia es de menos de 1 MB, por lo que no requiere GPU dedicada.
- Opciones de despliegue: runtime de navegador incluido en el paquete; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos TTS compactos de gujarati en la información proporcionada para establecer una comparación rigurosa de parámetros, contexto, rendimiento, licencia y disponibilidad. No disponible.

## Limitaciones y advertencias

- Calidad de voz limitada: MOS predicho de 2,287 en validación y 2,323 en test, valores bajos en una escala típica de 1 a 5.
- CER de test del 5,23%, que incluye el error del reconocedor ASR empleado.
- Entrenado exclusivamente sobre un corpus sintético de 20 horas generado por Maya 2 Native; puede heredar artefactos de la fuente sintética.
- Una sola voz (Jahnavi) y un solo idioma (gujarati); no hay soporte multilingüe.
- El paquete de navegador no incluye el runtime compartido ni el frontend de idioma, que se descargan por separado.
- No se documentan sesgos específicos, pero al ser un modelo de voz sintética conviene evaluar su comportamiento en dominios no representados en el corpus.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la atribución y licencia del dataset de entrenamiento en su model card.
- No se dispone de información sobre latencia, throughput ni robustez ante texto fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/gujarati-voice-compact
- Demo en navegador: https://tts.hansda.in/?lang=gu
- Dataset de entrenamiento: https://huggingface.co/datasets/Hansda/gujarati-maya2-jahnavi-20h
- Commit del dataset: https://huggingface.co/datasets/Hansda/gujarati-maya2-jahnavi-20h/commit/433f3159a88016e287f67ce1ffb2efa8f084af16
- Maya 2 Native: https://huggingface.co/maya-research/maya2-native
- Tiny Voca: https://github.com/n4ze3m/tiny-voca
