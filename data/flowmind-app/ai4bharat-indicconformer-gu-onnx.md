# flowmind-app/ai4bharat-indicconformer-gu-onnx

## Resumen

ai4bharat-indicconformer-gu-onnx es un modelo de reconocimiento automático del habla (ASR) para gujarati, exportado al formato ONNX. Se trata de una conversión del modelo original ai4bharat/indicconformer_stt_gu_hybrid_ctc_rnnt_large, desarrollado por AI4Bharat, un laboratorio de investigación del IIT Madras centrado en tecnologías del lenguaje para lenguas indias. La versión aquí descrita es una copia alojada por flowmind-app del repositorio de OpenVoiceOS, pensada para que la aplicación FlowMind no dependa de repositorios de terceros.

El modelo emplea una arquitectura Conformer con cabecera híbrida CTC/RNNT (NeMo Conformer CTC), lo que permite dos modos de decodificación sobre la misma red. Está especializado en una única lengua, el gujarati, y su propósito es la transcripción de audio a texto en ese idioma.

Su relevancia es acotada: no es un modelo de propósito general sino un artefacto de despliegue empaquetado en ONNX con pesos tanto en fp32 como en int8, orientado a integrarse en la librería onnx-asr y en el plugin de STT de OpenVoiceOS. El repositorio ocupa 0,6 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera hibrida CTC/RNNT (NeMo Conformer CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, opera sobre ventanas de audio) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | gujarati (gu) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un Conformer, es decir, un transformer que combina bloques de autoatención con convoluciones, diseñado específicamente para secuencias de audio. La variante original de AI4Bharat incorpora una cabecera híbrida que permite decodificación CTC y RNNT sobre las mismas representaciones, lo que ofrece flexibilidad entre velocidad y precisión en inferencia. El modelo se distribuye ya exportado a ONNX, con dos juegos de pesos (fp32 e int8), lo que facilita su ejecución en entornos sin soporte de PyTorch.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino o regularización específicas. Tampoco se documentan innovaciones técnicas adicionales más allá de la exportación a ONNX y la cuantización int8 incluida por el autor de la conversión.

## Capacidades

- Reconocimiento automático del habla en gujarati, convirtiendo audio a texto.
- Decodificación híbrida CTC/RNNT heredada del modelo original.
- Ejecución mediante la librería onnx-asr con una única llamada (`load_model` y `recognize`).
- Integración con el plugin ovos-stt-plugin-onnx-asr de OpenVoiceOS.
- Pesos int8 para despliegue con menor huella de memoria.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de audio en gujarati en aplicaciones de dictado o notas de voz: el modelo convierte directamente un archivo WAV en texto mediante `model.recognize("audio.wav")`, sin necesidad de infraestructura adicional.
- Asistentes de voz locales en OpenVoiceOS: al estar empaquetado para el plugin ovos-stt-plugin-onnx-asr, se integra como motor STT en asistentes domésticos sin depender de servicios en la nube.
- Subtitulado de contenido audiovisual en gujarati: la decodificación CTC permite procesar audio por segmentos y generar subtítulos en un pipeline por lotes.
- Sistemas de atención al cliente en gujarati: transcripción de llamadas para su análisis posterior o para alimentar motores de búsqueda sobre conversaciones.
- Digitalización de archivos orales: transcripción de entrevistas, grabaciones históricas o material educativo en gujarati para su indexación y consulta.
- Despliegue en dispositivos con recursos limitados: la variante int8 reduce el tamaño y permite ejecución en CPU mediante ONNX Runtime, útil en entornos sin GPU.
- Investigación en ASR para lenguas de bajos recursos: sirve como línea base reproducible para comparar con otros sistemas en gujarati.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB e incluye pesos fp32 e int8, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de tamaño moderado, puede ejecutarse en GPU consumer (por ejemplo, RTX 3060 o superiores) y en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre; la variante int8 reduce aún más el requisito.
- Opciones de despliegue: onnx-asr, ONNX Runtime, ovos-stt-plugin-onnx-asr. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-gu-onnx (este) | Gujarati | Conformer CTC/RNNT | ONNX (fp32, int8) | MIT | Hugging Face (copia de flowmind-app) |
| ai4bharat/indicconformer_stt_gu_hybrid_ctc_rnnt_large | Gujarati | Conformer CTC/RNNT | PyTorch (NeMo) | no disponible en la informacion | Hugging Face (AI4Bharat) |
| OpenVoiceOS/ai4bharat-indicconformer-gu-onnx | Gujarati | Conformer CTC/RNNT | ONNX (fp32, int8) | MIT | Hugging Face (OpenVoiceOS) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; las tres comparten arquitectura y pesos de origen, diferenciándose en el formato de distribución y el mantenedor.

## Limitaciones y advertencias

- Modelo monolingüe: solo reconoce gujarati; no soporta otros idiomas ni code-switching documentado.
- Es una copia de un repositorio de terceros: los archivos no se han modificado, pero la responsabilidad de mantenimiento y actualizaciones recae en el origen (OpenVoiceOS) y, en última instancia, en AI4Bharat.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de una región concreta puede presentar peor rendimiento en acentos, dialectos o ruido de fondo no representados.
- Riesgo de transcripciones erróneas en audio con ruido, solapamiento de hablantes o vocabulario técnico fuera del dominio de entrenamiento.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo original de AI4Bharat, cuya licencia no se detalla en la información disponible.
- No se especifican métricas de calidad (WER) ni condiciones de evaluación, por lo que no es posible garantizar un umbral de precisión en producción sin validación propia.
- El repositorio no registra descargas ni interacciones, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-gu-onnx
- Repositorio de origen (OpenVoiceOS): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-gu-onnx
- Modelo original de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_gu_hybrid_ctc_rnnt_large
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin STT de OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
