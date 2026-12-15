# istupakov/marblenet-vad-onnx

## Resumen

MarbleNet VAD v2.0 ONNX es la exportación a formato ONNX del modelo Frame-VAD Multilingual MarbleNet v2.0 de NVIDIA, preparada por el desarrollador istupakov para su uso con la librería onnx-asr. Se trata de un detector de actividad de voz (VAD) que recibe audio a 16 kHz y devuelve probabilidades de habla cada 20 ms, permitiendo segmentar grabaciones en intervalos de voz y silencio. No es un modelo generativo ni un modelo de reconocimiento de voz: es un componente auxiliar que se combina con modelos ASR para procesar audios largos de forma eficiente.

El modelo base es nativo de NVIDIA y está optimizado para entornos de producción con ONNX Runtime, lo que facilita su despliegue en CPU y en aceleradores como CUDA, TensorRT, WebGPU o MLX según la variante de exportación. Su relevancia actual radica en que el VAD es una pieza crítica en pipelines de transcripción, diarización y asistentes de voz, donde reduce el coste computacional al evitar procesar silencio con el modelo ASR.

La ficha se centra en la exportación ONNX distribuida en Hugging Face, que hereda las capacidades multilingües del modelo original (inglés, español, francés, alemán, ruso y chino) y la licencia NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarbleNet (red neuronal convolucional para detección de voz, Frame-VAD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio en ventanas solapadas con recorte de contexto; salida cada 20 ms) |
| Tipos de cuantizacion | no disponible (existe una variante cuantizada del modelo base según los tags de Hugging Face) |
| Idiomas soportados | en, es, fr, de, ru, zh |
| Licencia | nvidia-open-model-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura corresponde a MarbleNet, una red convolucional diseñada por NVIDIA para detección de actividad de voz en el marco de Frame-VAD. El modelo procesa audio de 16 kHz y emite una probabilidad de habla cada 20 ms, lo que equivale a una tasa de 50 decisiones por segundo. Para grabaciones largas, la exportación ONNX divide la señal en ventanas solapadas y aplica recorte de contexto para mantener coherencia en los bordes.

No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o horas de audio utilizadas, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio esquema Frame-VAD y del procesamiento por ventanas solapadas implementado en la exportación.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio a 16 kHz con resolución temporal de 20 ms.
- Segmentación de grabaciones largas en intervalos de habla mediante ventanas solapadas con recorte de contexto.
- Integración directa con la librería onnx-asr para encadenar VAD y modelos ASR (por ejemplo, nemo-parakeet-tdt-0.6b-v3).
- Soporte multilingüe declarado para inglés, español, francés, alemán, ruso y chino.
- Ejecución en CPU por defecto, con opciones de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) según la variante de exportación.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.

## Casos de uso

- Transcripción de audios largos: el VAD segmenta primero la grabación en intervalos de voz y solo esos segmentos se envían al modelo ASR, reduciendo el coste computacional y evitando alucinaciones sobre silencio. Es el caso de uso documentado en la model card con `model.with_vad(vad).recognize("long.wav")`.
- Pipelines de reconocimiento de voz en producción: al ejecutarse en ONNX Runtime, puede desplegarse en servidores CPU sin GPU y escalar horizontalmente para procesar colas de audio.
- Asistentes de voz y agentes conversacionales: el VAD detecta cuándo el usuario habla y cuándo calla, lo que permite activar la captura y el reconocimiento solo en los turnos de habla real.
- Diarización y análisis de reuniones: la segmentación en intervalos de habla facilita el posterior etiquetado de hablantes y el cálculo de métricas como tiempo de habla por participante.
- Filtrado y limpieza de corpus de audio: antes de entrenar o evaluar modelos ASR, el VAD permite descartar segmentos sin voz y normalizar la duración de los clips.
- Sistemas de subtitulado y transcripción de medios: la detección de intervalos de voz ayuda a alinear subtítulos con los tramos hablados y a evitar marcas de tiempo sobre silencios.
- Procesamiento en el navegador o en dispositivos: la disponibilidad de variantes WebGPU y MLX permite ejecutar el VAD en cliente sin depender de un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU por defecto y su huella es reducida (el repositorio ocupa 0.0 GB según Hugging Face).
- GPU recomendadas: no se especifican modelos concretos; la documentación de onnx-asr menciona aceleración mediante CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte ONNX Runtime, aunque no hay cifras publicadas.
- Opciones de despliegue: ONNX Runtime a través de onnx-asr (`pip install "onnx-asr[cpu,hub]"`), con variantes para CUDA, TensorRT, WebGPU y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/marblenet-vad-onnx | VAD (MarbleNet, exportación ONNX) | en, es, fr, de, ru, zh | ONNX | nvidia-open-model-license | Hugging Face, onnx-asr |
| nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0 | VAD (modelo base original) | en, es, fr, de, ru, zh | no disponible | nvidia-open-model-license | Hugging Face |
| Silero VAD | VAD | multilingüe | ONNX / PyTorch | MIT (según versión) | GitHub, PyPI |
| WebRTC VAD | VAD | independiente del idioma | C / bindings | BSD | WebRTC |

La comparativa se limita a alternativas de la misma categoría (detección de actividad de voz). No se dispone de datos de parámetros ni de benchmarks para establecer una comparación cuantitativa con Silero VAD o WebRTC VAD.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un detector de voz, su comportamiento puede degradarse con audio ruidoso, música o voces superpuestas.
- Riesgo de alucinación: no aplica directamente al ser un modelo discriminativo, pero una detección errónea de voz puede provocar que el modelo ASR posterior transcriba ruido como texto.
- Limitaciones de contexto o idioma: la salida se genera cada 20 ms y las grabaciones largas se procesan por ventanas solapadas; los idiomas declarados son en, es, fr, de, ru y zh, sin garantía para otros.
- Restricciones de licencia: la licencia es la NVIDIA Open Model License, no una licencia permisiva estándar; conviene revisar sus términos antes de uso comercial.
- Caveats para producción: el modelo es una exportación de terceros (istupakov) del modelo original de NVIDIA; la disponibilidad de aceleración por hardware depende de la variante de exportación y del backend de ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/marblenet-vad-onnx
- Modelo base: https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
