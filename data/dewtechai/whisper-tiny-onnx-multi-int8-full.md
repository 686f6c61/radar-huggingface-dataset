# DewTechAI/whisper-tiny-ONNX-multi-int8-full

## Resumen
`DewTechAI/whisper-tiny-ONNX-multi-int8-full` es una conversión a ONNX del modelo Whisper Tiny de OpenAI, publicada por el usuario DewTechAI con el objetivo de ejecutar reconocimiento automático del habla (ASR) en entornos JavaScript mediante `transformers.js`. El modelo base (`openai/whisper-tiny`) es un transformer encoder-decoder de 39 millones de parámetros aproximadamente, entrenado por OpenAI para transcripción y traducción de audio, con una ventana de audio de 30 segundos por segmento.

El interés de esta variante reside en su formato: pesos exportados a ONNX y cuantizados a int8, lo que reduce el tamaño del repositorio a 0,2 GB y permite inferencia en navegador o en dispositivos sin GPU dedicada a través de `transformers.js` u ONNX Runtime. El pipeline declarado es `automatic-speech-recognition`.

Se trata de una conversión automática generada mediante el espacio `onnx-community/convert-to-onnx`; la model card no aporta información sobre datos de entrenamiento, licencia, idiomas o evaluación. El repositorio no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny, modelo base `openai/whisper-tiny`) |
| Parametros totales | Aproximadamente 39 M (heredados del modelo base Whisper Tiny; no desglosados en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Whisper opera con ventanas de audio de 30 s y hasta 448 tokens de decodificación |
| Tipos de cuantizacion | int8 (según el nombre del repositorio, `multi-int8-full`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX (con cuantización int8) |

## Arquitectura y entrenamiento
La arquitectura corresponde a Whisper Tiny, un transformer encoder-decoder diseñado para tareas de reconocimiento y traducción del habla. El encoder procesa log-Mel spectrograms de audio de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales de idioma y de tarea. El modelo resultante ha sido exportado a ONNX y cuantizado a int8 para su uso con `transformers.js`.

No se dispone en la información proporcionada de detalles sobre el proceso de entrenamiento del modelo base (número de horas de audio, composición del dataset, uso de RLHF o DPO) ni sobre procedimientos de destilación, calibración de cuantización o evaluación tras la conversión. La model card únicamente indica que la conversión se realizó de forma automática mediante el espacio `onnx-community/convert-to-onnx`.

## Capacidades
- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Ejecución en navegador y en entornos JavaScript a través de `transformers.js`, y en otros runtimes compatibles con ONNX Runtime.
- Inferencia en CPU y dispositivos de baja capacidad gracias a la cuantización int8.
- Capacidad multilingüe y de traducción: no confirmada en la información proporcionada (la model card no lista idiomas).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio generativo: no aplica o no disponible para este tipo de modelo ASR.

## Casos de uso
- Transcripción en aplicaciones web sin backend: el modelo puede cargarse en el navegador con `transformers.js` y transcribir audio del usuario sin enviar datos a un servidor, aprovechando el tamaño reducido (0,2 GB) y la cuantización int8.
- Subtitulado de vídeo en el cliente: integrado en un reproductor web, permite generar subtítulos automáticos de clips cortos en dispositivos de gama media.
- Procesamiento de audio en dispositivos de borde: en Raspberry Pi o dispositivos similares con ONNX Runtime, puede transcribir grabaciones locales en escenarios de domótica o notas de voz.
- Prototipado rápido de pipelines ASR: sirve como punto de partida ligero para validar flujos de transcripción antes de migrar a modelos Whisper mayores (small, medium, large).
- Transcripción en aplicaciones Electron o extensiones de navegador: la integración con `transformers.js` facilita añadir dictado o captura de notas por voz sin dependencias nativas pesadas.
- Filtrado y búsqueda de audio archivado: transcripción por lotes de grabaciones cortas para indexar contenido en sistemas de gestión documental con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: inferior a 1 GB en int8, coherente con un repositorio de 0,2 GB y un modelo base de ~39 M de parámetros.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta moderna (RTX 3060 o superior, A100, H100) es sobrada, aunque no aporta ventajas significativas frente a CPU para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: `transformers.js` (entorno previsto por la librería declarada), ONNX Runtime (Web, Python, C++, etc.); no se indica compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DewTechAI/whisper-tiny-ONNX-multi-int8-full` | ~39 M (base) | Ventana de 30 s (base Whisper) | ONNX int8 | No disponible | Hugging Face (0 descargas) |
| `openai/whisper-tiny` | ~39 M | Ventana de 30 s | PyTorch/safetensors | MIT (según el modelo base original; no verificada aquí) | Hugging Face, muy usado |
| `onnx-community/whisper-tiny` | ~39 M | Ventana de 30 s | ONNX | No disponible en esta ficha | Hugging Face |
| Whisper Small | ~244 M | Ventana de 30 s | PyTorch/ONNX | MIT (original) | Hugging Face |

## Limitaciones y advertencias
- La model card no especifica licencia; antes de un uso comercial es necesario verificar los términos del modelo base `openai/whisper-tiny` y del repositorio.
- No se documentan idiomas soportados ni evaluación tras la cuantización int8; la precisión puede degradarse respecto al modelo original en audio ruidoso o con acentos marcados.
- Whisper Tiny tiene una capacidad limitada frente a versiones mayores: mayor tasa de errores en transcripción, puntuación y nombres propios.
- Riesgo de alucinación en segmentos de silencio o audio no verbal, comportamiento conocido en la familia Whisper.
- Conversión automática sin validación explícita documentada; conviene probar el modelo en el caso de uso concreto antes de llevarlo a producción.
- Ventana de audio de 30 segundos por segmento; audios más largos requieren troceado y gestión de solapamientos.
- Repositorio sin descargas ni "likes" en el momento de la consulta; no hay evidencia comunitaria de uso o mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DewTechAI/whisper-tiny-ONNX-multi-int8-full
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Espacio de conversión citado en la model card: https://huggingface.co/spaces/onnx-community/convert-to-onnx
