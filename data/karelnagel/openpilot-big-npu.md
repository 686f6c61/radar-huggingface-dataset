# karelnagel/openpilot-big-npu

## Resumen

`karelnagel/openpilot-big-npu` es una conversión cuantizada del modelo de conducción autónoma "Fairy Tale" de comma.ai (versión del 22 de noviembre de 2026) para ejecutarse sobre la NPU Hexagon v68 DSP de un Qualcomm QCS6490, por ejemplo en una placa Radxa Dragon Q6A. No es un modelo nuevo ni reentrenado: es el mismo modelo de openpilot con los pesos reformateados a activaciones de 16 bits y pesos de 8 bits, manteniendo 16 bits en las capas sensibles.

Su relevancia radica en que permite ejecutar el modelo de conducción de comma.ai sin GPU externa y sin el stack QNN de Qualcomm, usando un programa DSP específico del proyecto `asiusai/tinygrad` (rama `big-npu`). El artefacto principal es `big.bin`, un formato propietario ligado a ese programa DSP, y el repositorio ocupa 1,2 GB.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card; muchos datos técnicos habituales (parámetros, contexto, benchmarks estándar) no están publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conducción de openpilot, "Fairy Tale"; detalles de arquitectura no publicados en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Actividades de 16 bits y pesos de 8 bits; pesos de 16 bits en las capas donde importa |
| Idiomas soportados | no disponible (modelo de percepción/control de conducción, no de lenguaje) |
| Licencia | MIT (hereda la licencia de openpilot) |
| Formato de pesos | `big.bin` (formato propio del programa DSP de tinygrad, rama `big-npu`); origen `big_driving_tinygrad.pkl` |

## Arquitectura y entrenamiento

El modelo original es el "big driving model" de comma.ai, denominado "Fairy Tale" (22 de noviembre de 2026), parte del proyecto openpilot. La model card no describe la arquitectura interna (número de capas, tipo de red, mecanismo de atención, etc.), por lo que no es posible detallarla. Lo que sí se indica es que el modelo no se ha reentrenado: la conversión solo cambia el formato numérico de los pesos y activaciones para adaptarlo al DSP Hexagon v68.

La cuantización emplea activaciones de 16 bits y pesos de 8 bits, con pesos de 16 bits reservados para las capas donde la precisión es crítica. El resultado se empaqueta en `big.bin`, un formato no general que pertenece a un programa DSP concreto del repositorio `asiusai/tinygrad` (rama `big-npu`). El proyecto `asiusai/openpilot` (rama `big-npu`) descarga este archivo durante la compilación. El fichero fuente es `big_driving_tinygrad.pkl` de `commaai/openpilot`, con SHA-256 `8891809d3904cdce68359235bfeea8ac853fae4758e20d08a75ccb02c035ab8d`.

## Capacidades

- Conducción autónoma asistida: el modelo produce salidas de control de conducción (por ejemplo, aceleración lateral) a partir de imágenes de cámara.
- Inferencia sobre NPU Hexagon v68 DSP de Qualcomm QCS6490 sin GPU externa ni QNN.
- Procesamiento de fotogramas de cámara a razón de 29 ms por fotograma en el DSP.
- No es un modelo de lenguaje: no se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documenta soporte de visión general más allá de la percepción necesaria para la conducción.

## Casos de uso

- Conducción asistida en hardware embebido: ejecutar el modelo de openpilot sobre la NPU del QCS6490 (por ejemplo, Radxa Dragon Q6A) para obtener salidas de control sin depender de una GPU dedicada, aprovechando que el DSP procesa un fotograma cada 29 ms.
- Prototipado de sistemas ADAS de bajo consumo: usar la conversión cuantizada para validar pipelines de percepción y control en placas con Qualcomm QCS6490 antes de portar a hardware final.
- Investigación en cuantización para NPU: comparar el error de la conversión (0,074 % en todas las salidas frente a 0,051 % en punto flotante de 16 bits) con otras estrategias de cuantización sobre el mismo modelo base.
- Simulación y validación con cámaras simuladas: la model card indica que el modelo se probó con conducciones grabadas y cámaras simuladas, lo que permite usarlo en bancos de pruebas de percepción sin vehículo real.
- Integración en el stack openpilot (rama `big-npu`): el proyecto `asiusai/openpilot` descarga `big.bin` durante la compilación, por lo que este artefacto sirve como componente de despliegue en esa rama.
- Evaluación de precisión en condiciones de borde: la model card reporta que, incluyendo los primeros 0,2 s de cada conducción (donde el modelo compara la imagen de cámara con una vacía), el error de todas las salidas sube al 0,121 %, dato útil para diseñar pruebas de robustez en arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí ofrece métricas de error de la conversión frente a punto flotante completo:

| Métrica | Este modelo en la NPU | Punto flotante de 16 bits |
|---|---|---|
| Error de todas las salidas | 0,074 % | 0,051 % |
| Aceleración lateral, error máximo | 0,004 m/s² | 0,004 m/s² |
| Aceleración lateral, error rms | 0,0004 m/s² | 0,0003 m/s² |

Estas métricas se midieron sobre 4.400 fotogramas de 11 conducciones grabadas que la conversión no vio, excluyendo los primeros 0,2 s de cada conducción. Incluyendo esos primeros 0,2 s, el error de todas las salidas es del 0,121 %. El tiempo de inferencia es de 29 ms por fotograma en el DSP.

## Requisitos de hardware

- NPU objetivo: Hexagon v68 DSP de un Qualcomm QCS6490 (por ejemplo, Radxa Dragon Q6A).
- No requiere GPU externa ni el stack QNN.
- VRAM estimada: no aplica (ejecución en DSP); el repositorio ocupa 1,2 GB.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con aceleradores de servidor (A100, H100).
- Opciones de despliegue: programa DSP del repositorio `asiusai/tinygrad` (rama `big-npu`), integrado en `asiusai/openpilot` (rama `big-npu`), que descarga `big.bin` durante la compilación.
- Latencia: 29 ms por fotograma en el DSP Hexagon v68.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de conducción para NPU Hexagon) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo no ha conducido un coche real: la model card indica que se probó con conducciones grabadas y cámaras simuladas. No debe asumirse validez en carretera sin validación adicional.
- `big.bin` no es un formato general: solo funciona con el programa DSP específico de `asiusai/tinygrad` (rama `big-npu`); no es portable a otros runtimes.
- La cuantización introduce un error adicional frente a punto flotante de 16 bits (0,074 % frente a 0,051 % en todas las salidas), y el error sube al 0,121 % en los primeros 0,2 s de cada conducción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- Licencia MIT heredada de openpilot; el fichero `LICENSE` del repositorio es la licencia de openpilot. Verificar obligaciones de atribución antes de uso comercial.
- No se publican detalles de arquitectura, número de parámetros ni contexto, lo que dificulta evaluar el modelo fuera de su caso de uso previsto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karelnagel/openpilot-big-npu
- Programa DSP (tinygrad, rama `big-npu`): https://github.com/asiusai/tinygrad/tree/big-npu/examples/openpilot/hexagon/big
- Integración en openpilot (rama `big-npu`): https://github.com/asiusai/openpilot/tree/big-npu
- Origen del modelo (commaai/openpilot): https://github.com/commaai/openpilot
