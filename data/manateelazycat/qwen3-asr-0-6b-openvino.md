# manateelazycat/qwen3-asr-0.6b-openvino

## Resumen

qwen3-asr-0.6b-openvino es una conversión optimizada del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B de Alibaba Qwen, publicada por el desarrollador manateelazycat. El artefacto no es un modelo nuevo, sino una distribución en formato OpenVINO IR que combina cuantización simétrica INT8 mediante NNCF con capas en FP16, pensada para ejecutar la inferencia sobre CPU Intel sin GPU dedicada. El repositorio ocupa 1,1 GB, lo que supone una reducción sustancial frente a los 3.289 MB del IR en FP32 de referencia.

El interés práctico del artefacto es el rendimiento en hardware de consumo: sobre un Intel Core i5-13500H, la conversión reduce la latencia de una locución china de 4 segundos de 1.382 ms a unos 469-480 ms, y la de una locución inglesa de 10 segundos de 5.783 ms a 2.144 ms. El autor declara una paridad de transcripción del 100% respecto a la referencia PyTorch FP32, lo que convierte esta distribución en una opción atractiva para integrar ASR en aplicaciones de escritorio o métodos de entrada en tiempo casi real.

La información publicada es escasa: no se detallan parámetros totales, longitud de contexto, licencia ni idiomas soportados más allá de las referencias a locuciones en chino e inglés en el benchmark. La model card está orientada a un caso de uso concreto, el método de entrada `lzc-input-method` del autor, y no a un uso general documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-ASR-0.6B; la distribución es OpenVINO IR) |
| Parametros totales | No disponible (el nombre del modelo sugiere 0,6B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NNCF INT8_SYM combinado con FP16 |
| Idiomas soportados | No disponible (el benchmark cita locuciones en chino e inglés) |
| Licencia | No disponible |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3-ASR-0.6B en la documentación proporcionada: no se especifica si emplea un encoder de audio con decoder transformer, ni la composición del dataset de entrenamiento, el número de tokens o si hubo etapas de ajuste fino con RLHF o DPO. El nombre del repositorio indica que se trata de un modelo de la familia Qwen3 orientado a ASR con aproximadamente 0,6 mil millones de parámetros.

La innovación técnica documentada se limita al proceso de conversión: el autor aplica cuantización simétrica INT8 mediante NNCF sobre el grafo OpenVINO y mantiene determinadas capas en FP16, logrando un artefacto de 1.061 MB con paridad de transcripción completa frente a la referencia PyTorch FP32. No se detallan técnicas de decodificación especulativa, atención lineal ni otras optimizaciones algorítmicas.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en chino e inglés, según los casos citados en el benchmark.
- Ejecución sobre CPU Intel sin GPU, gracias al runtime OpenVINO 2026.5.
- Transcripción con paridad exacta respecto a la referencia FP32, según declara el autor.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento explícito.
- No se detalla el soporte multilingüe más allá de chino e inglés.

## Casos de uso

- Métodos de entrada por voz en escritorio: el artefacto está optimizado para `lzc-input-method`, de modo que puede transcribir dictados cortos en chino con latencias de 469-480 ms para locuciones de 4 segundos, adecuadas para inserción de texto casi en tiempo real.
- Subtitulado de reuniones en local: con 2.144 ms para 10 segundos de audio en inglés, el modelo puede procesar segmentos de conversación en un portátil con CPU Intel sin depender de servicios en la nube.
- Transcripción de notas de voz en aplicaciones de productividad: la ventana de latencia de 5,5-5,8 segundos para 25 segundos de audio permite procesar mensajes largos en segundo plano dentro de una app de escritorio.
- Asistentes de voz offline con requisitos de privacidad: al ejecutarse íntegramente en CPU con OpenVINO, el audio no sale del dispositivo, lo que encaja en entornos con restricciones de confidencialidad.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la reducción de 3.289 MB a 1.061 MB disminuye el uso de memoria y permite desplegar varias instancias en un mismo nodo CPU.
- Integración en pipelines de accesibilidad: transcripción de audio en aplicaciones de ayuda a personas con discapacidad auditiva en equipos de sobremesa estándar, sin requisitos de acelerador gráfico.

## Benchmarks y rendimiento

| Escenario | INT8_SYM + FP16 (OpenVINO) | FP32 IR (OpenVINO) | PyTorch CPU FP32 |
|---|---|---|---|
| Tamano total | 1.061 MB | 3.289 MB | No disponible |
| Locucion china de 4 s | 469-480 ms | 1.382 ms | No disponible |
| Locucion inglesa de 10 s | 2.144 ms | 5.783 ms | 5.885 ms |
| Locucion china de 25 s | 5.526-5.758 ms | 14.959 ms | 11.686 ms |
| Paridad de transcripcion | 100% vs referencia FP32 | Referencia | Referencia |

Mediciones sobre Intel Core i5-13500H con OpenVINO 2026.5, según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, el artefacto está orientado a inferencia en CPU; el consumo de memoria RAM estimado ronda 1 GB para los pesos, más el overhead del runtime OpenVINO.
- GPU recomendadas: no se documentan; el artefacto es específico para CPU Intel con OpenVINO.
- CPU de referencia: Intel Core i5-13500H (12 núcleos, arquitectura híbrida), sobre la que se obtuvieron las latencias de la tabla.
- Cabe en cualquier equipo de consumo con CPU Intel moderna y al menos 2 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: runtime OpenVINO (Python, C++ o C API); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors.
- Latencia: 469-480 ms para 4 s de audio en chino, 2.144 ms para 10 s en inglés y 5.526-5.758 ms para 25 s en chino, según el benchmark del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| qwen3-asr-0.6b-openvino | ~0,6B (no confirmado) | No disponible | OpenVINO IR INT8/FP16 | No disponible | CPU Intel |
| Qwen/Qwen3-ASR-0.6B | ~0,6B | No disponible | PyTorch (safetensors presumiblemente) | No disponible | GPU/CPU |
| whisper-large-v3 (referencia ASR) | 1,55B | 30 s de audio | Safetensors, GGUF, etc. | MIT (según la version) | GPU/CPU |
| whisper-small | 244M | 30 s de audio | Safetensors, GGUF, etc. | MIT | GPU/CPU |

La comparación con Whisper es solo orientativa: no se dispone de métricas WER comparables para este artefacto, por lo que no puede establecerse una comparación de calidad. La ventaja diferencial de esta distribución es el formato OpenVINO con cuantización INT8 y su latencia medida en CPU, no la calidad de transcripción.

## Limitaciones y advertencias

- No se especifica la licencia del artefacto ni la del modelo base; no puede confirmarse el uso comercial sin consultar el repositorio original de Qwen.
- Solo se documentan evaluaciones en chino e inglés; el comportamiento en otros idiomas es desconocido.
- La paridad del 100% se declara frente a la referencia FP32 del propio autor, no frente a un conjunto de evaluación independiente con métricas WER.
- El artefacto está atado al runtime OpenVINO y a CPU Intel; no es portable a llama.cpp, vLLM u otros motores sin reconversión.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto; al ser un modelo ASR, los errores se manifestarían como transcripciones incorrectas, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del rendimiento declarado.
- La fecha de creación (2026-12-11) y la referencia a OpenVINO 2026.5 deben tomarse como datos de la model card; conviene verificar la disponibilidad real de esa versión del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manateelazycat/qwen3-asr-0.6b-openvino
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- OpenVINO (runtime): https://github.com/openvinotoolkit/openvino
- NNCF (cuantizacion): https://github.com/openvinotoolkit/nncf
