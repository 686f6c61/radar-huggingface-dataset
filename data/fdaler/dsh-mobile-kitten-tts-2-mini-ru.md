# fdaler/dsh-mobile-kitten-tts-2-mini-ru

## Resumen

DSH Mobile · Kitten TTS 2 Mini (Russian, 4 voices) es un repack del modelo de síntesis de voz KittenML/kitten-tts-2-mini (Apache-2.0, noviembre de 2026), publicado por el usuario fdaler. No es un modelo nuevo: es una reempaquetado del grafo ONNX int8 original (82,7 MB) al que se le han añadido metadatos de sherpa-onnx (frecuencia de muestreo de 24 kHz, 4 hablantes, dimensión de estilo 510×256 e identificadores de tokens de inicio, fin y relleno) para poder cargarlo en la ruta Kitten TTS de sherpa-onnx en iPhone.

El objetivo es habilitar TTS nativo en el dispositivo, sin hospedaje ni nube: el texto se fonemiza en el teléfono con eSpeak-ng (piper-phonemize) y después se aplican las reglas de plegado de Kitten v2. El repositorio pesa 0,1 GB e incluye el grafo ONNX, cuatro paquetes de estilo de voz en ruso (anastasia, natasha, dmitri, ivan) y el fichero de tokens.

Su relevancia es acotada: sirve como ejemplo de empaquetado de un TTS pequeño para despliegue móvil con sherpa-onnx, pero no aporta mejoras de calidad ni de arquitectura respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basado en grafo ONNX (arquitectura interna no detallada; estilo de dimensión 510×256) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | int8 (grafo ONNX de 82,7 MB) |
| Idiomas soportados | ruso (4 voces nativas en ruso) |
| Licencia | Apache-2.0 (heredada del modelo original KittenML/kitten-tts-2-mini) |
| Formato de pesos | ONNX (model.onnx), voices.bin, tokens.txt |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo indica que se trata de un grafo ONNX original cuantizado a int8 de 82,7 MB, al que se han añadido metadatos de sherpa-onnx (24 kHz, 4 hablantes, dimensión de estilo 510×256 e identificadores de tokens de inicio, fin y relleno). Los pesos no se han modificado.

El flujo de inferencia en dispositivo es: fonemización con eSpeak-ng mediante piper-phonemize, aplicación de las reglas de plegado de Kitten v2 y generación de audio con el grafo ONNX. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO u otras), ya que corresponden al modelo original y no se detallan en esta ficha.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso con cuatro voces: anastasia, natasha, dmitri e ivan (identificadores 0 a 3).
- Salida de audio a 24 kHz.
- Ejecución completamente en dispositivo mediante sherpa-onnx, sin hospedaje ni nube.
- Fonemización local con eSpeak-ng (piper-phonemize).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del ruso.

## Casos de uso

- Lectura de notificaciones en iPhone: el modelo puede convertir avisos y mensajes en voz en ruso directamente en el dispositivo, sin enviar texto a servidores externos, gracias al grafo ONNX de 82,7 MB y a la fonemización local con eSpeak-ng.
- Accesibilidad para personas con discapacidad visual: integración en aplicaciones de lectura de pantalla que necesiten una voz rusa offline con varias opciones de timbre (cuatro hablantes disponibles).
- Asistentes de voz embebidos en aplicaciones móviles: respuestas habladas en ruso generadas localmente, con latencia reducida al evitar llamadas de red y sin coste por petición.
- Navegación y avisos de conducción: instrucciones de voz en ruso generadas en el propio teléfono, útiles en escenarios sin conectividad.
- Aprendizaje de idiomas: reproducción de frases en ruso con distintas voces para practicar pronunciación y entonación.
- Prototipado de interfaces de voz en sherpa-onnx: el repositorio sirve como referencia de cómo empaquetar un TTS con metadatos de sherpa (frecuencia, hablantes, tokens) para despliegue móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El grafo ONNX ocupa 82,7 MB en int8, por lo que cabe holgadamente en memoria de un iPhone y en cualquier GPU consumer.
- Diseñado específicamente para ejecución en iPhone mediante la ruta Kitten TTS de sherpa-onnx.
- Opciones de despliegue: sherpa-onnx (ruta Kitten TTS) y, en principio, cualquier runtime compatible con ONNX que respete los metadatos añadidos.
- No se dispone de datos de latencia ni de throughput.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSH Mobile · Kitten TTS 2 Mini (RU) | TTS ONNX int8 | 82,7 MB | ruso | Apache-2.0 | Hugging Face (fdaler) |
| KittenML/kitten-tts-2-mini | TTS original | no disponible | no disponible | Apache-2.0 | Hugging Face (KittenML) |
| Piper (voces rusas) | TTS ONNX | no disponible | ruso y otros | MIT (proyecto Piper) | GitHub / Hugging Face |

La comparativa se limita a señalar que este repositorio es un repack del modelo original de KittenML; no se dispone de datos de rendimiento comparado con Piper ni con otras alternativas.

## Limitaciones y advertencias

- Es un repack, no un modelo nuevo: la calidad y el comportamiento dependen íntegramente del modelo original KittenML/kitten-tts-2-mini.
- Solo soporta ruso; no se documentan otros idiomas.
- No se han publicado benchmarks ni evaluaciones de calidad de voz (MOS u otras métricas).
- La licencia Apache-2.0 se hereda del modelo original; conviene verificar los términos en la model card de KittenML antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Los ficheros de muestra (samples/) se generaron con el runtime de referencia de Kitten 2 Mini, no con el grafo modificado, según indica la propia model card.
- No se dispone de información sobre sesgos, riesgo de alucinación (aplicable a TTS en forma de pronunciación incorrecta) ni límites de longitud de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fdaler/dsh-mobile-kitten-tts-2-mini-ru
- Modelo original: https://huggingface.co/KittenML/kitten-tts-2-mini
