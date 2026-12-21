# HY-2012/fastenhancer-students.AXERA

## Resumen

FastEnhancer-students.AXERA es un paquete de 12 modelos de mejora de voz en streaming a 48 kHz, portados y optimizados para la NPU AX650N de AXera (AX650N/AX8850). Deriva del proyecto upstream `hernan-lc/fastenhancer-students` y lo publica el usuario HY-2012 en formato `axmodel`, listo para ejecutarse en placas con NPU AXera mediante un binario C++ o un SDK de Python basado en `pyaxengine`.

El paquete cubre dos familias: tres variantes ligeras de reduccion de ruido (`tiny`, `base`, `small`) y nueve variantes de tamano medio orientadas a reduccion de ruido, desreverberacion y separacion de hablante (con nombres como `tono9` o `duo/i10`). La inferencia es streaming, con entrada y salida WAV mono a 48 kHz, y el binario C++ reporta un RTF de 0,045 a 0,107, lo que permite procesar audio en tiempo real en hardware embebido de bajo consumo.

Su relevancia practica es que traslada modelos de mejora de voz de Python/GPU a un acelerador NPU de bajo coste, con ficheros `axmodel` de entre 154 y 1029 KB y una fidelidad numerica frente a FP32 (coseno) de 0,9983 a 0,99995. Esto lo hace util para integrar limpieza de audio en dispositivos edge sin depender de un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de mejora de voz en streaming; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesamiento streaming, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos compilados a `axmodel` para NPU; precision de calibracion no detallada) |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `axmodel` (AXera NPU); modelos base en ONNX para conversion con Pulsar2 |
| Frecuencia de muestreo | 48 kHz, mono |
| Tamano de fichero `axmodel` | 154-1029 KB |
| Variantes incluidas | 12 (3 ligeras + 9 medias) |
| Plataformas soportadas | AX650N, AX8850 (NPU3 por defecto, NPU1 en `models/npu1/`) |
| Modelo base | hernan-lc/fastenhancer-students |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (tipo de bloques, capas, atencion o convoluciones) ni los datos de entrenamiento del modelo upstream. Lo que si se documenta es el flujo de despliegue: se parte de modelos ONNX del proyecto `fastenhancer-students`, se realiza un troceado de nucleos (split de operadores para NPU), una calibracion con voz real y la compilacion a `axmodel` mediante Pulsar2 de AXera. El paquete incluye los scripts de conversion en `model_convert/`.

Las innovaciones destacables son de despliegue mas que de modelado: ejecucion en streaming a 48 kHz sobre la NPU de tres nucleos del AX650N, fidelidad numerica alta frente a FP32 (coseno 0,9983-0,99995) y un binario C++ autonomo que no requiere Python ni conda. El SDK de Python es opcional y usa numpy junto con `pyaxengine`.

## Capacidades

- Mejora de voz en streaming a 48 kHz con salida WAV mono PCM16.
- Reduccion de ruido en tres niveles de capacidad (`tiny`, `base`, `small`).
- Variantes medias con reduccion de ruido, desreverberacion y separacion de hablante.
- Procesamiento de audio en tiempo real sobre NPU embebida (RTF 0,045-0,107 en C++).
- Ejecucion en C++ sin dependencias de Python o conda.
- SDK de Python opcional para integracion en pipelines de datos.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes, por tratarse de un modelo de audio.

## Casos de uso

- Limpieza de audio en dispositivos edge: el modelo se ejecuta en la NPU del AX650N con un RTF inferior a 0,11, por lo que puede procesar audio de microfono en tiempo real en placas como M4N-Dock o AI Pyramid sin servidor externo.
- Videollamadas y conferencias en hardware embebido: las variantes medias con desreverberacion y separacion de hablante permiten mejorar la voz captada por microfonos de sala en equipos de videoconferencia con recursos limitados.
- Preprocesado para reconocimiento de voz (ASR): la reduccion de ruido y desreverberacion previa mejora la relacion senal-ruido antes de alimentar un motor ASR, usando la variante `tono9` o `duo/i10` segun el escenario.
- Grabadoras y dispositivos de voz portatiles: con ficheros `axmodel` de 154 a 1029 KB, el modelo cabe en memoria de dispositivos con NPU AXera y puede integrarse en grabadoras o intercomunicadores que limpian la voz antes de almacenar.
- Sistemas de megafonia y atencion al publico: la variante ligera `tiny` o `base` reduce ruido de fondo en tiempo real en cabinas o mostradores con hardware de bajo coste.
- Pipelines de investigacion en Python: el SDK `fastenhancer_sdk` con numpy permite procesar lotes de WAV en scripts de evaluacion o generacion de datasets de audio limpio.
- Integracion en productos con requisitos de licencia permisiva: al ser MIT, puede embeberse en productos comerciales sin obligaciones copyleft, siempre que se respete la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (PESQ, STOI, SI-SDR, etc.) en la informacion disponible. Los datos de rendimiento documentados son:

| Metrica | Valor |
|---|---|
| RTF (C++, AX650N) | 0,045-0,107 |
| Coseno frente a FP32 | 0,9983-0,99995 |
| Tamano `axmodel` | 154-1029 KB |
| Frecuencia de muestreo | 48 kHz mono |
| Duracion de muestras generadas | 3 s por escenario |

La model card incluye muestras de audio generadas en placa para cuatro escenarios de ruido (ruido blanco a 10 dB, ruido rosa a 5 dB, ruido de fondo de voz a 5 dB y un cuarto escenario no visible en el fragmento), comparando entrada y salida de `tiny`, `base`, `small` y `tono9`.

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica; la inferencia se ejecuta en la NPU del SoC AX650N/AX8850, no en GPU.
- GPU recomendadas: no aplica. Plataformas objetivo: AX650N DEMO Board, M4N-Dock (爱芯派Pro), AI Pyramid y tarjeta aceleradora M.2 (LLM-8850 Card).
- Cabe en hardware embebido: si, es su proposito; los `axmodel` ocupan entre 154 y 1029 KB.
- Opciones de despliegue: binario C++ `bin/fastenhancer_ax650` (recomendado, sin Python) y SDK de Python con `pyaxengine`; conversion desde ONNX mediante Pulsar2.
- Latencia y throughput: RTF de 0,045 a 0,107 en C++ sobre AX650N, lo que equivale a procesar 1 segundo de audio en aproximadamente 45-107 ms.
- Nucleos NPU: modelos NPU3 por defecto y variantes NPU1 en `models/npu1/`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de mejora de voz en la informacion proporcionada. Como referencia de categoria, este paquete se posiciona frente a modelos de mejora de voz en streaming ejecutados en CPU/GPU (por ejemplo, variantes de DeepFilterNet o similares), pero no hay cifras de estos en la informacion disponible para una comparacion rigurosa.

| Criterio | FastEnhancer-students.AXERA | Alternativas de mejora de voz en CPU/GPU |
|---|---|---|
| Plataforma | NPU AX650N/AX8850 | CPU/GPU generica |
| Formato | `axmodel` | ONNX, PyTorch, GGUF (segun proyecto) |
| Tamano | 154-1029 KB por variante | no disponible |
| Licencia | MIT | no disponible |
| Contexto/streaming | Streaming 48 kHz | no disponible |

## Limitaciones y advertencias

- Dependencia de hardware: los `axmodel` solo se ejecutan en NPU AXera (AX650N/AX8850); no son portables a GPU o CPU sin reconversion desde ONNX.
- Arquitectura y datos de entrenamiento no documentados en la informacion disponible; la evaluacion objetiva de calidad (PESQ, STOI, SI-SDR) no se ha publicado aqui.
- El modelo upstream es `hernan-lc/fastenhancer-students`; los sesgos y limitaciones heredados de ese proyecto no se detallan en la informacion proporcionada.
- Riesgo de artefactos en audio: los modelos de reduccion de ruido pueden introducir distorsion o atenuacion de voz en condiciones de baja relacion senal-ruido; la model card solo muestra escenarios de 5-10 dB.
- El fragmento de la model card esta parcialmente en chino y truncado; parte de la documentacion de resultados y escenarios no esta completa en la informacion disponible.
- Licencia MIT: permite uso comercial con atribucion; no impone restricciones copyleft, pero conviene conservar los ficheros LICENSE y NOTICE del repositorio.
- Repositorio con 44 descargas y 0 likes: proyecto reciente y poco validado por la comunidad; se recomienda verificar en placa antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/fastenhancer-students.AXERA
- GitHub (codigo, scripts de conversion y C++): https://github.com/ZY-2012/fastenhancer-students.AXERA
- Modelo upstream: https://github.com/hernan-lc/fastenhancer-students
- Repositorio AXera Platform: https://github.com/AXERA-TECH
- Documentacion de Pulsar2 (conversion ONNX a `axmodel`): https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Scripts de conversion: https://github.com/ZY-2012/fastenhancer-students.AXERA/tree/main/model_convert
- `pyaxengine`: https://github.com/AXERA-TECH/pyaxengine/releases/latest
- Placa M4N-Dock (爱芯派Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- AI Pyramid: https://docs.m5stack.com/zh_CN/ai_hardware/AI_Pyramid-Pro
- Tarjeta M.2 Accelerator (LLM-8850 Card): https://docs.m5stack.com/en/ai_hardware/LLM-8850_Card
