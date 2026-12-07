# kerrima/fsmn-vad-onnx

## Resumen

FSMN-VAD es un detector de actividad vocal (VAD) basado en la arquitectura Feedforward Sequential Memory Network (FSMN), desarrollado en el ecosistema FunASR del grupo Alibaba DAMO Academy. El modelo resuelve el problema de identificar los puntos de inicio y fin de segmentos de voz efectiva en un flujo de audio, una tarea fundamental como etapa previa en sistemas de reconocimiento automático del habla (ASR), diarización de hablantes o transcripción de reuniones.

Este repositorio concreto, publicado por el usuario kerrima, empaqueta el modelo FSMN-VAD original de FunASR en formato ONNX para su uso con el runtime funasr_onnx, lo que permite inferencia en CPU o GPU sin depender del framework completo de PyTorch. El modelo subyacente fue entrenado sobre un corpus de 5.000 horas de audio y utiliza monofonos como unidades de modelado para mejorar la discriminación entre voz y no voz.

La relevancia actual del modelo radica en su bajo coste computacional y su licencia Apache 2.0, que lo hacen adecuado para pipelines de producción donde se necesita un filtrado rápido de audio antes de invocar modelos ASR más pesados. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y su tamaño declarado es de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el repo está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FSMN (Feedforward Sequential Memory Network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas deslizantes) |
| Tipos de cuantizacion | ONNX cuantizado (model_quant.onnx) y ONNX sin cuantizar (model.onnx) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma en la practica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_quant.onnx) |

## Arquitectura y entrenamiento

El modelo emplea una red FSMN, una variante de red neuronal feedforward con memorias secuenciales que captura dependencias temporales en el audio sin recurrencia explícita. Según la model card, se usan monofonos como unidades de modelado, lo que aporta información fonética rica para discriminar voz de ruido. El entrenamiento se realizó sobre un dataset de 5.000 horas, aunque la model card no detalla la composición exacta del corpus ni si se aplicaron técnicas de aumento de datos.

En inferencia, el sistema VAD requiere post-procesamiento para mejorar la robustez, incluyendo ajuste de umbrales y ventanas deslizantes. El repositorio está orientado al runtime funasr_onnx, que carga el modelo ONNX y expone una API Python (`Fsmn_vad`) con parámetros como `batch_size`, `device_id`, `quantize` e `intra_op_num_threads`. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Detección de actividad vocal: identifica los puntos de inicio y fin de segmentos de voz en un archivo de audio.
- Entrada de audio en formato WAV: acepta rutas (`str`), arrays de NumPy (`np.ndarray`) o listas de rutas (`List[str]`).
- Salida de segmentos: devuelve una lista de resultados con los intervalos de voz detectados.
- Inferencia en CPU y GPU: soporta `device_id=-1` para CPU y un ID de GPU si se instala `onnxruntime-gpu`.
- Cuantización opcional: permite cargar el modelo cuantizado (`model_quant.onnx`) para reducir coste computacional.
- Multihilo en CPU: parámetro `intra_op_num_threads` configurable (por defecto 4).
- No soporta tool calling, agentes, visión, audio generativo ni modo thinking; es un componente especializado de preprocesamiento de audio.

## Casos de uso

- Preprocesamiento en pipelines ASR: el modelo filtra silencios y ruido antes de invocar un modelo de reconocimiento como Paraformer o Whisper, reduciendo el coste computacional y mejorando la precisión al evitar alucinaciones en tramos sin voz.
- Transcripción de reuniones: al segmentar el audio en intervalos de voz, facilita la división en turnos y la alineación con modelos de diarización de hablantes.
- Atención al cliente automatizada: en sistemas de telefonía o VoIP, detecta cuándo el usuario habla para activar la grabación o el reconocimiento solo en los tramos relevantes.
- Subtitulado automático de vídeo: integrado en herramientas como FunClip, permite cortar y transcribir únicamente los fragmentos con habla, agilizando la generación de subtítulos.
- Filtrado de audio en bruto para datasets: en la curación de corpus de voz, elimina segmentos sin habla antes de entrenar o evaluar modelos ASR.
- Sistemas de activación por voz en dispositivos embebidos: su bajo coste y su formato ONNX permiten ejecutarlo en CPU en dispositivos con recursos limitados para detectar si hay voz antes de despertar un modelo mayor.
- Análisis de llamadas y compliance: permite medir tiempos de habla y silencio en grabaciones para métricas operativas o auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU por defecto (`device_id=-1`).
- GPU recomendadas: no se especifican; cualquier GPU compatible con `onnxruntime-gpu` puede usarse si se configura `device_id`.
- Cabe en GPU de consumo: previsiblemente sí, dado que es un modelo FSMN ligero en formato ONNX, aunque no se dispone de cifras de parámetros ni de memoria.
- Opciones de despliegue: funasr_onnx (runtime principal), ONNX Runtime en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kerrima/fsmn-vad-onnx | FSMN (ONNX) | no disponible | Apache 2.0 | Hugging Face (repo de 0.0 GB, 0 descargas) |
| funasr/FSMN-VAD | FSMN (PyTorch/ONNX) | no disponible | Apache 2.0 | Hugging Face (repo oficial de FunASR) |
| Silero VAD | Red neuronal ligera | no disponible | MIT | Hugging Face / GitHub |
| WebRTC VAD | Algoritmo GMM | no aplica | BSD | Código abierto |

La comparativa se limita a alternativas de la misma categoría (detección de actividad vocal); no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio declara un tamaño de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar alojados correctamente o que el repo está vacío; conviene verificar antes de usarlo en producción.
- Es un modelo especializado en VAD: no genera texto, no razona y no soporta tool calling ni agentes.
- La model card no detalla sesgos conocidos, composición del dataset ni evaluación por idioma o acento; el rendimiento puede degradarse en condiciones de ruido, música o habla solapada.
- Requiere post-procesamiento (umbrales y ventanas deslizantes) para ser robusto; los parámetros óptimos no se documentan en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo original de FunASR conviene revisar también las condiciones del proyecto upstream.
- No se especifican requisitos de hardware ni latencias, lo que dificulta la planificación de capacidad en producción.
- El repositorio parece ser una réplica no oficial del modelo FSMN-VAD de FunASR; para producción se recomienda usar el repo oficial `funasr/FSMN-VAD`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kerrima/fsmn-vad-onnx
- Repo oficial del modelo: https://huggingface.co/funasr/FSMN-VAD
- Paper FSMN: https://arxiv.org/abs/1803.05030
- FunASR (GitHub): https://github.com/modelscope/FunASR
- SenseVoice (GitHub): https://github.com/FunAudioLLM/SenseVoice
- Fun-ASR (GitHub): https://github.com/FunAudioLLM/Fun-ASR
- FunClip (GitHub): https://github.com/modelscope/FunClip
- Documentación FunASR: https://alibaba-damo-academy.github.io/FunASR/en/index.html
