# flowmind-app/ai4bharat-indicconformer-te-onnx

## Resumen

ai4bharat-indicconformer-te-onnx es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) IndicConformer de AI4Bharat, especializado en telugu. Lo desarrolla OpenVoiceOS (y esta copia concreta la aloja flowmind-app para evitar dependencias de repositorios de terceros) y resuelve el problema de transcribir audio en telugu dentro de aplicaciones de voz, empaquetando los pesos en formato ONNX para su uso con la librería onnx-asr y el plugin ovos-stt-plugin-onnx-asr.

El modelo original es un Conformer híbrido CTC+RNNT de la familia IndicConformer large de AI4Bharat, convertido desde ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large. Se distribuye con pesos tanto en fp32 como en int8, lo que permite elegir entre precisión y eficiencia en CPU o GPU. El repositorio ocupa aproximadamente 0,6 GB.

Es relevante para desarrolladores que necesitan ASR en telugu sin depender de APIs en la nube y con despliegue local, aunque la información publicada en esta copia es mínima y no incluye detalles de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (NeMo Conformer CTC; el modelo original es híbrido CTC+RNNT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es un Conformer de AI4Bharat en su variante large, originalmente con cabeceras híbridas CTC y RNNT, entrenado para reconocimiento de voz en telugu. La exportación a ONNX conserva la arquitectura y los pesos, pero está orientada al decodificador CTC que consume la librería onnx-asr. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF u otras técnicas de alineación.

La innovación práctica de esta versión es el empaquetado en ONNX con dos precisiones (fp32 e int8), lo que facilita la inferencia en CPU mediante onnxruntime y la integración directa en el ecosistema OpenVoiceOS. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Reconocimiento automático del habla en telugu a partir de audio.
- Decodificación CTC mediante la librería onnx-asr.
- Ejecución local con onnxruntime en CPU o GPU.
- Dos variantes de precisión: fp32 (mayor exactitud) e int8 (menor huella y mayor velocidad).
- Integración con el plugin ovos-stt-plugin-onnx-asr de OpenVoiceOS.
- No se documentan capacidades de traducción, diarización, puntuación ni marcas de tiempo.

## Casos de uso

- Transcripción de audio en telugu en asistentes de voz locales: el modelo se carga con onnx_asr.load_model y se invoca con model.recognize("audio.wav"), integrándose en pipelines de OpenVoiceOS sin salir del dispositivo.
- Subtitulado de vídeos o reuniones en telugu: se procesa el audio por segmentos y se obtiene texto para generar subtítulos, usando la variante int8 para reducir latencia en CPU.
- Archivado y búsqueda de contenido hablado: transcribir grabaciones en telugu para indexarlas y permitir búsqueda textual sobre el audio.
- Atención al cliente en telugu: transcripción de llamadas para su análisis posterior o para alimentar sistemas de tickets, con despliegue local que evita enviar audio a terceros.
- Investigación lingüística y de ASR: servir como línea base de reconocimiento en telugu para comparar con otros sistemas o para construir corpus anotados.
- Aplicaciones de accesibilidad: convertir voz en telugu a texto para personas con discapacidad auditiva, ejecutando el modelo en hardware de consumo gracias a la variante int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB e incluye pesos fp32 e int8, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible; al ser un modelo ONNX de tamaño moderado, cabe en GPUs de consumo como RTX 3060 o superiores, aunque no se documentan cifras.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de memoria; también en CPU.
- Opciones de despliegue: onnxruntime a través de onnx-asr y el plugin ovos-stt-plugin-onnx-asr.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-te-onnx (este) | telugu | Conformer CTC (ONNX) | ONNX fp32/int8 | MIT | Hugging Face |
| ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large | telugu | Conformer híbrido CTC+RNNT | no disponible en esta ficha | no disponible | Hugging Face |
| OpenVoiceOS/ai4bharat-indicconformer-te-onnx | telugu | Conformer CTC (ONNX) | ONNX fp32/int8 | MIT | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo cubre telugu; no es multilingüe.
- No se documentan sesgos ni evaluación de robustez ante acentos, ruido o habla espontánea.
- Riesgo de alucinación o errores de transcripción inherente a todo sistema ASR, sin métricas publicadas que lo cuantifiquen.
- Esta copia es un espejo de OpenVoiceOS sin cambios en los ficheros; la licencia es la del origen (MIT).
- La información publicada es mínima: no hay detalles de arquitectura exacta, entrenamiento ni benchmarks, lo que dificulta evaluar su calidad en producción.
- No se documentan marcas de tiempo, puntuación ni normalización de texto.

## Enlaces

- https://huggingface.co/flowmind-app/ai4bharat-indicconformer-te-onnx
- https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-te-onnx
- https://huggingface.co/ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large
- https://github.com/istupakov/onnx-asr
- https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
