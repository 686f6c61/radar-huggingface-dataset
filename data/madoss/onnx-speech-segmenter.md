# madoss/onnx-speech-segmenter

## Resumen

`madoss/onnx-speech-segmenter` es un paquete de exportaciones ONNX de los modelos CNN con licencia MIT de [inaSpeechSegmenter](https://github.com/ina-foss/inaSpeechSegmenter), desarrollado originalmente por INA (David Doukhan). Su propósito es permitir la segmentación de audio (detección de voz, música y ruido, y clasificación de género del hablante) sin depender de TensorFlow en tiempo de inferencia, usando únicamente el runtime de ONNX. Resulta relevante para desarrolladores que quieren integrar estas capacidades en pipelines ligeros y portables, con un tamaño de repositorio prácticamente nulo (0,0 GB) y una API de alto nivel mediante el paquete `onnx-speech-segmenter`.

El modelo no es un modelo generativo ni de lenguaje: se trata de tres redes convolucionales que operan sobre características acústicas de ventanas de audio de 68×21 (o 68×24 para género). No obstante, permite construir aplicaciones de diarización básica, indexación de contenido audiovisual o análisis de presencia de voz sin levantar un stack pesado de deep learning.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (redes convolucionales) exportadas a ONNX, opset 17, IR v9 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por ventanas; entrada de 68 frames) |
| Tipos de cuantización | no disponible (se distribuyen pesos ONNX en precisión de exportación) |
| Idiomas soportados | no disponible (modelo acústico, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ina_smn.onnx`, `ina_sm.onnx`, `ina_gender.onnx`) |

## Arquitectura y entrenamiento

Los tres modelos son CNN entrenadas previamente por INA y exportadas a ONNX con opset 17 e IR v9. Las entradas son matrices de características acústicas de forma `(batch, 68, 21)` para los modelos de segmentación y `(batch, 68, 24)` para el de género. Las salidas son clasificaciones multiclase: `speech`/`music`/`noise` en `ina_smn.onnx`, `speech`/`music` en `ina_sm.onnx`, y `female`/`male` en `ina_gender.onnx`. La fidelidad numérica respecto a los modelos Keras originales es muy alta: diferencia absoluta máxima de 1,2e-7 para `ina_smn.onnx`, menor que 1e-5 para `ina_sm.onnx` y 2,1e-6 para `ina_gender.onnx`.

No se ha publicado en la información disponible información sobre el número de tokens o horas de audio de entrenamiento, composición del dataset, ni si se aplicó RLHF/DPO, que en cualquier caso no aplicaría a un modelo clasificador de audio.

## Capacidades

- Detección de actividad de voz (VAD) sobre flujos de audio.
- Segmentación de audio en tramos etiquetados como `speech`, `music` y `noise`.
- Clasificación binaria `speech` frente a `music`.
- Clasificación de género del hablante (`female`/`male`) por segmento.
- Inferencia sin dependencia de TensorFlow, mediante runtime ONNX.
- API de alto nivel en Python: `Segmenter()` devuelve iterables `(label, start, end)`.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá del audio.

## Casos de uso

- Indexación y catalogación de archivos audiovisuales: aplicar los tres modelos para dividir un archivo largo en segmentos de voz, música y ruido, y anotar el género por tramo con fines de auditoría.
- Monitorización de igualdad de género en emisiones: el modelo `ina_gender.onnx` permite cuantificar proporción de habla femenina y masculina en un corpus, replicando el caso de uso original de INA.
- Preprocesado para ASR: usar `ina_sm.onnx` para eliminar música antes de enviar el audio a un motor de reconocimiento de voz, reduciendo falsas transcripciones.
- Detección de silencios y ruido en pipelines de grabación: `ina_smn.onnx` ayuda a filtrar segmentos no útiles antes de almacenar o procesar audio.
- Analítica de podcasts y radios: obtener duraciones exactas de voz frente a música para informes de programación o de publicidad insertada.
- Despliegue en entornos sin TensorFlow: gracias a la exportación ONNX, el modelo puede ejecutarse en contenedores ligeros, en el borde (edge) o en entornos donde instalar TensorFlow es inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica publicada es la fidelidad de la conversión respecto a los modelos Keras originales (diferencia absoluta máxima entre 1,2e-7 y menor que 1e-5 según el archivo).

## Requisitos de hardware

- VRAM estimada: muy baja, al tratarse de CNNs de tamaño reducido; los pesos ONNX no ocupan apenas espacio en disco (repositorio de 0,0 GB) y la inferencia es ejecutable en CPU.
- GPU recomendadas: no es necesario GPU; funciona en CPU. Si se desea, cualquier GPU con soporte de runtime ONNX (CUDA o ROCm) acelera el procesado por lotes.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos embebidos.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), el paquete `onnx-speech-segmenter` para Python, y despliegue embebido en contenedores o sistemas sin TensorFlow.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `madoss/onnx-speech-segmenter` | CNN ONNX (VAD + música + género) | no disponible | 68×21 / 68×24 | MIT | Hugging Face + paquete PyPI |
| inaSpeechSegmenter (original) | CNN TensorFlow/Keras | no disponible | 68×21 / 68×24 | MIT | GitHub (INA) |
| silero-vad | Red neuronal para VAD | no disponible | ventanas de audio | MIT (según versión) | Hugging Face + ONNX |
| WebRTC VAD | Algoritmo clásico de VAD | no aplica | tramas de audio | BSD | Librería C/C++ |

El modelo de `madoss` añade frente a silero-vad y WebRTC VAD la capacidad de distinguir música y ruido y de clasificar género, heredada de inaSpeechSegmenter, a costa de ser más específico (solo tres clasificadores fijos) y de no ofrecer las opciones de cuantización documentadas de silero-vad.

## Limitaciones y advertencias

- Los modelos son clasificadores acústicos fijos; no generan texto ni tienen ventana de contexto en el sentido de un LLM.
- No se especifican cuantizaciones alternativas ni variantes optimizadas; solo se distribuyen los tres archivos ONNX descritos.
- Los idiomas soportados no están indicados; el rendimiento puede variar según el idioma y la calidad del audio.
- La clasificación de género (`female`/`male`) es binaria y puede presentar sesgos o errores en voces no normativas o en condiciones acústicas pobres; conviene usarla con cautela en auditorías.
- El modelo detecta música y ruido, pero no identifica contenido semántico del audio.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright de INA y David Doukhan. En publicaciones se recomienda citar los artículos originales de inaSpeechSegmenter.
- El autor del repositorio no ha publicado información sobre el dataset de evaluación ni sobre el rendimiento actualizado respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/madoss/onnx-speech-segmenter
- Proyecto original inaSpeechSegmenter (INA): https://github.com/ina-foss/inaSpeechSegmenter
- Wrapper ONNX desarrollado por el autor: https://github.com/MNIKIEMA/OnnxSpeechSegmenter
- Paper: Doukhan et al. (2018), *An Open-Source Speaker Gender Detection Framework for Monitoring Gender Equality*, IEEE ICASSP 2018.
- Paper: Doukhan et al. (2018), *Describing Gender Equality in French Audiovisual Streams with a Deep Learning Approach*, VIEW Journal of European Television History and Culture.
