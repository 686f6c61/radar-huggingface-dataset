# marcosremar2/supertonic-3-ucast-onnx

## Resumen

Supertonic 3 UCAST ONNX es una variante cuantizada a 8 bits del modelo de síntesis de voz Supertone/supertonic-3, desarrollado originalmente por Supertone Inc. y modificado por el usuario marcosremar2. La modificación consiste en sustituir el fichero `vector_estimator.onnx` original por una versión con pesos en int8, generada mediante el script `quantize_estimator.py`, mientras que el resto de componentes del pipeline (encoder de texto, predictor de duración, vocoder y voces) provienen sin cambios del repositorio original.

El modelo está diseñado para la tarea text-to-speech y se distribuye en formato ONNX, lo que permite su despliegue en entornos de inferencia ligeros sin necesidad de frameworks de deep learning pesados. La cuantización reduce el tamaño en disco de 401 MB a 211 MB y aproximadamente a la mitad el tiempo de inferencia en CPU, a costa de una pequeña pérdida de naturalidad medida por una métrica automática (no se realizó prueba de escucha subjetiva).

Su relevancia radica en que ofrece una alternativa de TTS compacta y ejecutable en CPU con requisitos de memoria reducidos, aunque se trata de un artefacto no oficial y con restricciones de uso heredadas de la licencia Open RAIL-M del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS por componentes ONNX (encoder de texto, predictor de duración, vector estimator y vocoder); arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (solo el vector estimator; el resto de componentes sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL (BigScience Open RAIL-M, 18 de agosto de 2022) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de síntesis de voz dividido en varios módulos ONNX independientes: un encoder de texto, un predictor de duración, un vector estimator (el componente cuantizado en esta variante) y un vocoder, además de los ficheros de voces. La información disponible no detalla la arquitectura interna de cada módulo ni el número de parámetros del modelo original.

No se dispone de datos sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La única innovación técnica documentada en esta variante es la cuantización a 8 bits del vector estimator mediante `quantize_estimator.py`, que reduce el tamaño en disco de 401 MB a 211 MB y aproximadamente a la mitad el tiempo de inferencia en CPU. No se realizó una prueba de escucha para validar la calidad perceptual tras la cuantización; la pérdida de naturalidad se evaluó únicamente con una métrica automática.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Generación de audio mediante pipeline ONNX con componentes separados (encoder de texto, predictor de duración, vector estimator y vocoder).
- Inferencia en CPU con requisitos de memoria reducidos gracias a la cuantización int8.
- Selección de voces a través de los ficheros de voces incluidos en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de locuciones para contenido web o podcasts: el pipeline ONNX permite sintetizar voz a partir de texto en entornos sin GPU, integrándose en scripts de publicación automatizados.
- Sistemas de accesibilidad: lectura en voz alta de contenido textual en aplicaciones de escritorio o navegador, aprovechando el tamaño reducido (211 MB) y la ejecución en CPU.
- Asistentes de voz en dispositivos con recursos limitados: el formato ONNX y la cuantización int8 facilitan el despliegue en equipos embebidos o servidores sin acelerador gráfico.
- Generación de audio para prototipos y demos: permite producir clips de voz en pipelines de desarrollo sin depender de servicios en la nube.
- Automatización de avisos y notificaciones: síntesis de mensajes de voz dinámicos en sistemas de alertas o telefonía, con latencia reducida al ejecutarse en CPU.
- Investigación en TTS: sirve como punto de partida para experimentar con cuantización y comparar calidad frente al modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la reducción de tamaño en disco (de 401 MB a 211 MB) y la reducción aproximada a la mitad del tiempo de inferencia en CPU, junto con una pequeña pérdida de naturalidad medida por una puntuación automática no especificada.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el modelo ocupa 211 MB en disco con la cuantización int8.
- GPU recomendadas: no se especifican; el modelo está orientado a inferencia en CPU mediante ONNX.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se documenta soporte ni rendimiento en GPU.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput: no disponibles; solo se indica que el tiempo de inferencia en CPU se reduce aproximadamente a la mitad respecto al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic 3 UCAST ONNX (este) | No disponible | No disponible | Inferencia en CPU ~2x más rápida que el base; 211 MB en disco | OpenRAIL-M | Hugging Face (no oficial) |
| Supertone/supertonic-3 (base) | No disponible | No disponible | Referencia sin cuantizar; 401 MB en disco | OpenRAIL-M | Hugging Face (oficial) |
| Otros modelos TTS ONNX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Se trata de un artefacto no oficial: no es un fichero publicado por Supertone Inc. y la modificación solo afecta al vector estimator.
- La cuantización int8 introduce una pequeña pérdida de naturalidad según una métrica automática; no se realizó prueba de escucha subjetiva.
- La licencia Open RAIL-M incluye restricciones de uso (párrafo 5 y Apéndice A) que se aplican a este fichero y a cualquier obra derivada, y deben transmitirse a quien lo reciba.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que limita la evaluación de su idoneidad multilingüe.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso o validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/supertonic-3-ucast-onnx
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Revisión del modelo base referenciada: https://huggingface.co/Supertone/supertonic-3/tree/3cadd1ee6394adea1bd021217a0e650ede09a323
