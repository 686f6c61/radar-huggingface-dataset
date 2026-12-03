# KingNish/Chotu-TTS-v0.5

## Resumen

Chotu TTS v0.5 es un modelo de síntesis de voz (text-to-speech) extremadamente compacto desarrollado por KingNish, publicado bajo licencia Apache 2.0. Su característica principal es el tamano: el checkpoint en cuantizacion INT8 completa ocupa 1,3 MB con 1.120.043 parametros, lo que lo situa en la categoria de modelos para edge AI, capaces de ejecutarse en CPU sin GPU dedicada. Incluye soporte de multiples hablantes y clonacion de voz zero-shot mediante ficheros de voz de 1 KB.

El modelo se distribuye exclusivamente en formato ONNX (opset 17, operaciones estandar `ai.onnx`, sin `ConvInteger`), lo que facilita su despliegue en entornos heterogeneos mediante ONNX Runtime. La version 0.5 introduce una perdida de similitud de hablante aplicada directamente sobre la forma de onda sintetizada usando un WeSpeaker ResNet34-LM congelado, asi como una arquitectura ampliada con dimension de decodificador de 192, adaptadores LoRA de rango 16 y un banco de ruido de 8192 entradas.

Es relevante por su perfil de rendimiento: con un factor de tiempo real (RTF) de 0,0088 en cuantizacion INT8 completa sobre 2 nucleos de CPU, permite sintesis mas rapida que tiempo real en hardware muy limitado. El modelo esta orientado al idioma ingles segun la model card, aunque no se detalla la cobertura linguistica formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS neuronal con decodificador y vocoder integrados; detalles de backbone no especificados) |
| Parametros totales | 1.120.043 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | FP32, INT8 (mixed-mode `int8_mm` e INT8 completo `int8_all`) |
| Idiomas soportados | Ingles (segun model card); cobertura adicional no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, `ai.onnx` estandar) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible, pero la model card describe componentes especificos: un decodificador con `dec_dim=192` y `dec_kv=[4, 2, 1, 4, 40, 48]`, capas FiLM con `film_hidden=64`, adaptadores LoRA de rango 16, un vocoder con `voc_mid_dim=240` y un banco de ruido de longitud 8192. El modelo opera a 24 kHz y combina prediccion de caracteristicas latentes con sintesis de forma de onda en un unico grafo ONNX.

El entrenamiento sigue un pipeline de tres etapas: (1) preentrenamiento de un vocoder multihablante con datos ground truth, (2) entrenamiento de un predictor con vocoder congelado, incluyendo dropout de latentes y regularizacion L2, y (3) entrenamiento conjunto end-to-end anclado con Multi-Res GAN, UTMOS22-Strong escalado y la perdida de similitud de hablante WeSpeaker aplicada sobre la forma de onda. Esta ultima, introducida en v0.5, se calcula con un WeSpeaker ResNet34-LM congelado y diferenciable directamente sobre el audio sintetizado a 24 kHz. No se especifica el volumen ni la composicion del dataset de entrenamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a 24 kHz.
- Multiples hablantes mediante ficheros de voz de 1 KB incluidos en el repositorio (top 50 diversos).
- Clonacion de voz zero-shot a partir de un audio de referencia, mediante el script `clone_voice.py`.
- Inferencia en streaming (tag `streaming`).
- Ejecucion en CPU con RTF inferior a 0,01 en las tres variantes.
- Despliegue en edge AI gracias al tamano reducido (1,3-4,5 MB segun cuantizacion).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz embebidos: el modelo cabe en 1,3 MB INT8 y se ejecuta en CPU, por lo que puede integrarse en dispositivos con recursos muy limitados (Raspberry Pi, moviles, microcontroladores de gama alta) para lectura de notificaciones o respuestas habladas.
- Lectura de textos en aplicaciones de accesibilidad: sintesis en tiempo real (RTF 0,0088) para lectores de pantalla o conversion de articulos a audio sin depender de servicios en la nube.
- Generacion de audio para prototipos y demos: el bajo coste computacional permite generar locuciones de prueba en pipelines de CI sin GPU.
- Personalizacion de voz en productos: clonacion zero-shot con `clone_voice.py` para crear una voz de marca a partir de una muestra de referencia y un fichero `.bin` de 1 KB.
- Sistemas de respuesta vocal en agentes conversacionales: al ser streaming y multihablante, puede encadenarse a un LLM para respuestas habladas con baja latencia en entornos sin GPU.
- Investigacion en TTS eficiente: punto de partida reproducible (Apache 2.0, ONNX) para estudiar tecnicas de destilacion, cuantizacion y perdidas de similitud de hablante en modelos de menos de 2 MB.

## Benchmarks y rendimiento

| Metrica | Hablantes vistos | Hablantes no vistos (zero-shot) |
|---|---|---|
| UTMOS | 4,155 | 4,230 |
| WeSpeaker Cosine | 0,698 | 0,649 |
| MCD (dB) | 12,02 | 12,27 |

| Fichero | Tamano | RTF (2 CPU) |
|---|---|---|
| `chotu_tts_v0_5_fp32.onnx` | 4,473 MB | 0,0115 |
| `chotu_tts_v0_5_int8_mm.onnx` | 1,601 MB | 0,0106 |
| `chotu_tts_v0_5_int8_all.onnx` | 1,300 MB | 0,0088 |

No se han publicado comparaciones con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU.
- Memoria RAM: inferior a 100 MB para el grafo ONNX y los buffers de audio, dado el tamano de 1,3-4,5 MB.
- GPU recomendadas: no aplica; cualquier CPU moderna con 2 nucleos es suficiente segun las mediciones de RTF.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo), con posibilidad de integracion en aplicaciones Python mediante `clone_voice.py`; otros runtimes compatibles con ONNX no documentados.
- Latencia y throughput: RTF de 0,0088 (INT8 completo) a 0,0115 (FP32) sobre 2 nucleos de CPU, es decir, entre 87 y 114 veces mas rapido que tiempo real.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos TTS ni datos de alternativas de tamano similar.

## Limitaciones y advertencias

- Idioma: la model card indica ingles; no se documenta soporte multilingue, por lo que el uso en castellano u otros idiomas no esta garantizado.
- Calidad: el MCD de 12 dB y la similitud WeSpeaker de 0,65-0,70 indican una fidelidad de voz limitada en comparacion con modelos TTS de mayor tamano; adecuado para aplicaciones de bajo coste, no necesariamente para produccion de alta fidelidad.
- Clonacion de voz: el uso de clonacion zero-shot plantea riesgos de suplantacion de identidad y requiere consentimiento explicito de la persona cuya voz se clona; la licencia Apache 2.0 no exime de las obligaciones legales aplicables.
- Sesgos: no se documenta analisis de sesgos por acento, genero o procedencia de los datos de entrenamiento.
- Alucinacion y artefactos: no se documentan tasas de errores de pronunciacion ni de artefactos en palabras fuera del vocabulario de entrenamiento.
- Documentacion: la model card es escasa en detalles de dataset, composicion linguistica y limitaciones; el repositorio tiene 0,0 GB reportados, lo que puede indicar que los ficheros no estan completamente subidos o que el tamano es despreciable.
- Fecha de creacion: la metadata indica 2026-11-29, fecha futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KingNish/Chotu-TTS-v0.5
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
