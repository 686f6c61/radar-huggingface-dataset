# BricksDisplay/whisper-small-qnn

## Resumen

Whisper Small QNN es una redistribución de los binarios ONNX precompilados por Qualcomm AI Hub del modelo Whisper-Small-Quantized (w8a16, release v0.67.0), reempaquetados por el autor BricksDisplay para que puedan ejecutarse con ONNX Runtime y el execution provider QNN sobre la NPU Hexagon de Qualcomm. El modelo subyacente es openai/whisper-small, un transformer encoder-decoder de reconocimiento automático de voz con unos 244 millones de parámetros, cuantizado a 8 bits en pesos y 16 bits en activaciones.

La relevancia de este artefacto no está en el modelo lingüístico sino en el formato: cada build está compilado para una familia de chips concreta (HTP v68, v69, v73, v75, v79, v81, v85), de modo que el contexto binario QNN solo carga en hardware compatible. Esto permite ejecutar transcripción de voz en dispositivos móviles, kits de desarrollo y portátiles ARM con Snapdragon sin depender de la GPU ni de la nube, usando el stack de transformers.js mediante la librería @fugood/bricks-transformers.

El repositorio ocupa 4,7 GB porque contiene los binarios de 14 familias de chips distintas; el usuario solo necesita descargar la carpeta correspondiente a su SoC. La licencia es Apache-2.0, heredada del modelo original de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), grafos estáticos ONNX con nodo EPContext QNN |
| Parámetros totales | 244 millones (whisper-small) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por ejecución del encoder; hasta 200 posiciones de decoder por ventana |
| Tipos de cuantización | w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible en la información proporcionada (whisper-small original soporta multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con binarios de contexto QNN (`.onnx_data`); configuración, tokenizer y preprocesador en JSON en la raíz |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small de OpenAI, un transformer encoder-decoder entrenado para reconocimiento automático de voz sobre audio de 16 kHz con ventanas de 30 segundos. El encoder procesa el espectrograma Mel y el decoder genera tokens de texto de forma autorregresiva con una caché KV fija de 200 posiciones. Qualcomm AI Hub compiló este modelo a grafos estáticos ONNX con un nodo EPContext que encapsula el contexto binario QNN, optimizado para el Hexagon Tensor Processor (HTP) de cada familia de chips.

La cuantización w8a16 reduce el peso de los pesos a 8 bits manteniendo las activaciones en 16 bits, un compromiso habitual en NPUs móviles para preservar precisión en la decodificación. El autor no ha reentrenado ni modificado los pesos: solo ha renombrado ficheros y ajustado las rutas internas de los binarios de contexto dentro de los wrappers ONNX. No se dispone de información sobre el dataset de entrenamiento original en esta ficha, más allá de lo publicado por OpenAI para whisper-small.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en ventanas de 30 segundos, con chunking automático para audio más largo.
- Traducción de voz a texto (task translate) y transcripción (task transcribe) mediante el parámetro de tarea.
- Selección de idioma mediante el parámetro `language`, heredado de whisper-small.
- Ejecución en NPU Hexagon mediante el execution provider QNN de ONNX Runtime.
- Integración con transformers.js a través de la librería @fugood/bricks-transformers.
- Soporte de un único ítem por lote (batch size 1) y sin timestamps a nivel de palabra.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción local en dispositivos móviles Android con Snapdragon: usando la carpeta `qualcomm-snapdragon-8gen3` o `qualcomm-snapdragon-8-elite-for-galaxy`, la app puede transcribir notas de voz sin enviar audio a la nube, con la NPU encargada de la inferencia.
- Subtitulado en tiempo real en kits integrados: sobre el Dragonwing RB3 Gen 2 Vision Kit (`qualcomm-qcs6490`), el modelo permite generar subtítulos por ventanas de 30 s en aplicaciones de accesibilidad o señalización digital.
- Asistentes de voz en wearables y IoT: en el Arduino VENTUNO Q (`qualcomm-qcs8275`) o el Dragonwing IQ-9075 EVK, se puede integrar un pipeline de comandos de voz con bajo consumo al ejecutarse en HTP.
- Procesamiento por lotes de audio en portátiles ARM: con Snapdragon X Elite (`qualcomm-snapdragon-x-elite`) o X2 Elite, un script Node.js con transformers.js puede transcribir ficheros de audio locales en un flujo de trabajo de escritorio.
- Prototipado de ASR en navegador o Electron: al estar empaquetado para transformers.js, se puede cargar desde JavaScript y ejecutar en entornos con acceso a ONNX Runtime y QNN, útil para demos y pruebas de concepto.
- Evaluación de hardware Qualcomm: el repositorio sirve como referencia para medir latencia y viabilidad de ASR en distintas generaciones de HTP (v68 a v85) antes de comprometerse con un SoC para un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon con HTP compatible: el contexto binario solo carga en el HTP para el que fue compilado (v68, v69, v73, v75, v79, v81 o v85 según la carpeta).
- SoCs cubiertos: QCM6690, QCS6490, QCS8275, QCS8550 (proxy), QCS9075, Snapdragon 7 Gen 4, Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite (varias variantes), 8 Elite Gen 6, X Elite y X2 Elite.
- No se ejecuta en GPU convencional ni CPU con este paquete: requiere el execution provider QNN.
- Software: ONNX Runtime 1.24.1 o superior con plugin QNN, QAIRT 2.51 o superior (la build de Snapdragon 8 Gen 3 usa QAIRT 2.50.0.260828221209).
- Librería cliente: @fugood/bricks-transformers con soporte de `whisper_static`.
- El repositorio completo ocupa 4,7 GB, pero solo es necesario descargar la carpeta del chip correspondiente.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BricksDisplay/whisper-small-qnn | 244 M | 30 s por ventana, 200 posiciones decoder | ONNX + QNN | Apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s por ventana | PyTorch safetensors | Apache-2.0 | Hugging Face |
| qualcomm/Whisper-Small-Quantized | 244 M | 30 s por ventana | ONNX/QNN (AI Hub) | Apache-2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s por ventana | PyTorch safetensors | Apache-2.0 | Hugging Face |

La diferencia principal frente a openai/whisper-small es el formato: este paquete está precompilado para NPU Qualcomm y no es portable a otros backends. Frente a qualcomm/Whisper-Small-Quantized, añade el reempaquetado para transformers.js y la estructura por carpetas de chip. Whisper-base es una alternativa más ligera si el objetivo es menor consumo, a costa de precisión.

## Limitaciones y advertencias

- El binario de contexto QNN solo carga en el HTP exacto para el que fue compilado; no hay portabilidad entre chips.
- Solo se ha verificado la build `qualcomm-qcs6490` en un SM7325 (HTP v68) con el sample JFK; el resto de builds no se han ejecutado según el autor.
- Batch size 1 y sin timestamps a nivel de palabra, lo que limita su uso en pipelines que requieran alineación temporal fina.
- Ventana máxima de 30 s por ejecución del encoder y 200 posiciones de decoder; el audio largo se trocea, con posible pérdida de contexto entre fragmentos.
- No se especifican los idiomas soportados en esta distribución; conviene verificar el comportamiento multilingüe del whisper-small original antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos Whisper en audio ruidoso o silencioso.
- Sesgos heredados del dataset de entrenamiento original de OpenAI, no documentados en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones de Qualcomm AI Hub y de ONNX Runtime/QNN.
- Requiere ONNX Runtime 1.24.1+ y QAIRT 2.51+; versiones anteriores no cargarán el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BricksDisplay/whisper-small-qnn
- Modelo base original: https://huggingface.co/openai/whisper-small
- Modelo cuantizado de Qualcomm: https://huggingface.co/qualcomm/Whisper-Small-Quantized
- Qualcomm AI Hub: https://aihub.qualcomm.com/
- Librería @fugood/bricks-transformers: https://github.com/mybigday
