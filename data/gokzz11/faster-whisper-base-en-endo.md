# gokzz11/faster-whisper-base.en-endo

## Resumen

faster-whisper-base.en-endo es una adaptación del modelo de reconocimiento automático del habla Whisper base.en de OpenAI, especializada en dictado clínico durante colonoscopias. Lo desarrolla el usuario gokzz11 y se distribuye bajo licencia MIT. El modelo parte de los pesos originales de Whisper base.en, se ajusta mediante LoRA sobre las proyecciones de atención del codificador y el decodificador, y finalmente se fusiona y convierte a CTranslate2 en precisión INT8 (78 MB) para su uso con la librería faster-whisper en CPU.

El problema que aborda es la baja precisión de los modelos ASR genéricos con vocabulario clínico cerrado propio de la endoscopia digestiva: nombres de segmentos anatómicos, hallazgos, clasificaciones Paris/NICE/BBPS y métodos de resección. Según la model card, el ajuste reduce la tasa de error de palabra (WER) del 26,0 % al 7,5 % en un conjunto de evaluación sintético y eleva el recuerdo de términos clínicos del 66,7 % al 90,7 %, manteniendo un WER en LibriSpeech test-clean prácticamente idéntico al del modelo base (0,0558 frente a 0,0562).

Es relevante ahora porque demuestra un flujo de especialización ASR de bajo coste (entrenamiento solo en CPU, 107 minutos, 250 pasos) sobre una arquitectura ya optimizada para inferencia en CPU, lo que facilita el despliegue en entornos clínicos sin GPU. No obstante, la propia model card advierte de que la evaluación se ha realizado con audio sintético generado por la misma familia de TTS usada en el entrenamiento, por lo que la precisión con voces reales aún no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base.en) con adaptadores LoRA fusionados, convertido a CTranslate2 |
| Parametros totales | Aproximadamente 74 M (Whisper base); 1,6 % de parametros entrenables durante el ajuste LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | INT8 (CTranslate2); el modelo distribuido esta cuantizado a INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido para faster-whisper) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Transformer encoder-decoder de Whisper base.en, que procesa audio en ventanas de 30 segundos y genera transcripciones autoregresivas. Sobre esta base se aplicó un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q/k/v/out tanto del codificador como del decodificador, lo que supone un 1,6 % de parámetros entrenables. Se activó SpecAugment como aumento de datos. Tras el entrenamiento, los adaptadores se fusionaron en los pesos base y el modelo resultante se convirtió a CTranslate2 en INT8 para inferencia en CPU con faster-whisper.

Los datos de entrenamiento consistieron en 2.400 enunciados sintéticos generados a partir de plantillas de dictado ficticias, locutados con voces Piper TTS con jitter de velocidad y ruido entre 8 y 30 dB, más un 40 % de replay de LibriSpeech dev-clean (CC BY 4.0) para preservar el inglés general. El entrenamiento se realizó en 250 pasos con batch efectivo de 32, learning rate 2e-4 y 2 épocas, exclusivamente en CPU (107 minutos). No se menciona uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en inglés para dictado clínico de colonoscopia.
- Reconocimiento de vocabulario cerrado específico: segmentos anatómicos, hallazgos, clasificaciones Paris/NICE/BBPS y métodos de resección.
- Preservación de negaciones clínicas (12/12 en la evaluación reportada).
- Mantenimiento del rendimiento general en inglés gracias al replay de LibriSpeech.
- Inferencia en CPU mediante faster-whisper con cuantización INT8.
- Filtro VAD integrado (vad_filter) para segmentación de audio.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada al inglés (modelo base.en).

## Casos de uso

- Dictado de informes de colonoscopia: el modelo transcribe en tiempo real el dictado del endoscopista durante el procedimiento, reconociendo términos como localización del pólipo, tamaño y clasificación Paris, gracias a su vocabulario clínico ajustado.
- Documentación de hallazgos endoscópicos: integrado en un sistema de historia clínica electrónica, convierte el dictado en texto estructurado para el informe, reduciendo el tiempo de transcripción manual.
- Registro de métodos de resección: captura términos como "resección con asa" o "mucosectomía" con alta precisión, adecuado para auditoría de calidad del procedimiento.
- Despliegue en equipos sin GPU: al ser INT8 y ejecutarse en CPU, puede instalarse en estaciones de trabajo hospitalarias convencionales o en portátiles del personal clínico.
- Prototipado de asistentes de voz clínicos: sirve como componente ASR en pipelines de investigación sobre documentación automática en endoscopia, siempre con revisión facultativa.
- Evaluación comparativa de ASR especializado: útil como referencia en estudios que comparen modelos genéricos frente a ajustados en dominios médicos de vocabulario cerrado.
- Preprocesado de audio para análisis posterior: la transcripción con VAD activado puede alimentar sistemas de extracción de entidades clínicas o de control de calidad de informes.

## Benchmarks y rendimiento

Datos reportados en la model card (faster-whisper, beam 1, VAD activado, temperatura 0, sin prompt). Evaluación sobre 300 clips sintéticos retenidos con plantillas y voces no vistas, y 100 clips de LibriSpeech test-clean.

| Modelo | WER | Recuerdo de terminos clinicos | Sitio exacto | Negacion conservada | WER LibriSpeech |
|---|---|---|---|---|---|
| base.en INT8 | 0,260 | 0,667 | 63/175 | 12/12 | 0,0562 |
| Este modelo | 0,075 | 0,907 | 171/175 | 12/12 | 0,0558 |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en GPU; el modelo está pensado para CPU en INT8 (78 MB de pesos).
- GPU recomendadas: no necesarias; puede ejecutarse en CPU. Si se desea GPU, cualquier GPU compatible con CTranslate2 serviría, pero no es el objetivo del autor.
- Cabe en cualquier CPU moderna; el consumo de memoria es mínimo (del orden de cientos de MB incluyendo runtime).
- Opciones de despliegue: faster-whisper con CTranslate2 (device="cpu", compute_type="int8"); no se mencionan otras integraciones como vLLM, llama.cpp u Ollama (no aplicables a este formato).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo en CPU tardó 107 minutos, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-base.en-endo | ~74 M | Ventanas de 30 s | 0,075 (sintetico clinico) | MIT | Hugging Face |
| openai/whisper-base.en | ~74 M | Ventanas de 30 s | 0,260 (sintetico clinico) | MIT | Hugging Face |
| faster-whisper base.en INT8 | ~74 M | Ventanas de 30 s | 0,260 (sintetico clinico) | MIT | Hugging Face / CTranslate2 |

La comparativa se limita al modelo base y su versión cuantizada, que son las referencias incluidas en la model card. No se dispone de datos frente a otros ASR médicos especializados en la información proporcionada.

## Limitaciones y advertencias

- El audio de evaluación es sintético y generado por la misma familia de TTS que el entrenamiento; la precisión con voces reales será menor y no se ha medido.
- Vocabulario cerrado: cubre sitios de colonoscopia, hallazgos, clasificaciones Paris/NICE/BBPS y métodos de resección; fuera de ese dominio su precisión cae.
- No debe usarse sin revisión de un clínico; la model card lo indica explícitamente.
- No se usaron datos de pacientes; todo el texto es ficticio, lo que limita la validez clínica real.
- Solo inglés; no soporta otros idiomas.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente con audio ruidoso o fuera de distribución.
- No admite hotwords ni prompt inicial: el autor advierte que ambos reducen la precisión en sus pruebas.
- Licencia MIT permite uso comercial, pero la responsabilidad clínica recae en el implementador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/gokzz11/faster-whisper-base.en-endo
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Librería faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- LibriSpeech (CC BY 4.0): https://www.openslr.org/12
- Piper TTS: https://github.com/rhasspy/piper
