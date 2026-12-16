# APLUX-Pandora/ReDimNet2-B6-SV

## Resumen

ReDimNet2-B6-SV es un modelo de clasificación de audio orientado a verificación de locutor (speaker verification) e identificación de locutor 1:N, empaquetado específicamente para ejecución en la NPU de Qualcomm. Lo desarrolla APLUX-Pandora como adaptación del modelo base ReDimNet2 de PalabraAI, y su propósito es ofrecer reconocimiento de locutor en dispositivo (on-device) sin depender de la nube.

El modelo se distribuye en formato AIDEM y se carga mediante el SDK del repositorio de demostración asociado, requiriendo Aidlux LMS en el dispositivo. Incluye objetivos compilados para varios SoC de Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275) con el runtime QNN 2.48. El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia radica en que traslada una tarea clásica de biometría de voz a hardware embebido con aceleración NPU, lo que habilita casos de uso de autenticación y diarización local con baja latencia y sin enviar audio a servidores externos. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificación de audio basada en ReDimNet2 (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato AIDEM para NPU Qualcomm) |
| Idiomas soportados | no disponible (independiente del idioma; tarea de voz) |
| Licencia | aplux-pandora-model-adaptations (con componentes MIT de ReDimNet2) |
| Formato de pesos | AIDEM (con targets QNN 2.48 para SoC Qualcomm) |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de ReDimNet2 (PalabraAI), una familia de redes para tareas de voz, y que se ha adaptado y empaquetado para la NPU de Qualcomm mediante el formato AIDEM y el runtime QNN 2.48. No se detalla en la información disponible el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o horas de audio utilizadas, ni si se aplicaron técnicas de ajuste fino específicas (RLHF, DPO u otras) durante la adaptación de APLUX-Pandora.

Los artefactos publicados incluyen carpetas de objetivos específicos por SoC (`qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`), lo que confirma que el modelo está compilado para ejecución en hardware Qualcomm con el runtime QNN. La carga se realiza a través del SDK `pandora_redimnet2_sv`, que expone una clase `SpeakerVerificationModel` con un método `verify` que devuelve puntuación, decisión booleana y umbral.

## Capacidades

- Verificación de locutor (1:1): compara dos grabaciones y devuelve una puntuación de similitud, un booleano `is_same` y el umbral aplicado.
- Identificación de locutor 1:N: según la descripción del modelo, soporta identificación entre múltiples locutores.
- Línea temporal multi-locutor: la model card menciona capacidad de "multi-speaker timeline", orientada a diarización o segmentación temporal de hablantes.
- Ejecución en dispositivo (on-device) sobre NPU Qualcomm mediante Aidlux LMS.
- Integración mediante API Python (`SpeakerVerificationModel.from_pretrained`, `model.verify`).
- No se documentan capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso, al tratarse de un modelo de clasificación de audio.

## Casos de uso

- Autenticación biométrica local en dispositivos: el modelo permite verificar la identidad del usuario comparando dos muestras de voz directamente en la NPU del dispositivo, sin transmitir audio a la nube, lo que reduce latencia y cumple requisitos de privacidad.
- Control de acceso en kioscos o terminales industriales: con identificación 1:N, el sistema puede reconocer a un operador autorizado entre un conjunto de locutores registrados antes de habilitar funciones críticas.
- Diarización en grabaciones de reuniones: la capacidad de línea temporal multi-locutor permite etiquetar qué segmentos de una grabación pertenecen a cada hablante en dispositivos con SoC Qualcomm.
- Verificación de locutor en call centers o atención telefónica: integrado en un pipeline de audio, el modelo puede confirmar que quien llama es el titular registrado mediante la comparación de muestras.
- Sistemas de seguridad y vigilancia con audio: detección de presencia de locutores conocidos en grabaciones o flujos de audio en tiempo real sobre hardware embebido.
- Aplicaciones de accesibilidad y personalización: identificación del hablante para adaptar la interfaz o el perfil de usuario en dispositivos con NPU Qualcomm.
- Investigación en biometría de voz en entornos edge: el paquete AIDEM y el SDK permiten evaluar modelos de verificación de locutor en hardware real sin infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en NPU Qualcomm, no en GPU convencional.
- GPU recomendadas: no aplica; los targets publicados son para SoC Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275 con QNN 2.48.
- Cabe en consumer GPU: no disponible; el formato AIDEM está orientado a NPU, no a CUDA.
- Opciones de despliegue: SDK `pandora_redimnet2_sv` del repositorio de demostración, con Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Los modelos de verificación de locutor de la misma categoría (por ejemplo, variantes de ECAPA-TDNN o x-vector) no aparecen referenciados en la model card con métricas que permitan comparación.

## Limitaciones y advertencias

- La información pública sobre arquitectura, parámetros, datos de entrenamiento y rendimiento es muy escasa; no se puede evaluar su calidad objetivamente sin benchmarks.
- El modelo está empaquetado exclusivamente para NPU Qualcomm con el runtime QNN 2.48; no es directamente ejecutable en GPU o CPU convencionales sin conversión.
- Requiere Aidlux LMS y el SDK del repositorio de demostración; el flujo de despliegue está acoplado a ese ecosistema.
- La licencia `aplux-pandora-model-adaptations` es una licencia personalizada ("other") con un acuerdo adicional (Pandora Model SDK) cuyos términos deben revisarse antes de uso comercial; los pesos originales de ReDimNet2 mantienen licencia MIT.
- No se documentan sesgos conocidos, tasas de error (EER), ni comportamiento en condiciones de ruido, acento o idioma.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos/negativos en la verificación de locutor, cuyo umbral (`threshold`) debe calibrarse por caso de uso.
- No hay demo publicada (la model card indica que la grabación de demostración está reservada para después del lanzamiento).

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/ReDimNet2-B6-SV
- Repositorio de demostración en GitHub: https://github.com/APLUX-Pandora/redimnet2-sv-demo
- Repositorio base ReDimNet2: https://github.com/PalabraAI/redimnet2
- Modelo base en Hugging Face: https://huggingface.co/PalabraAI/redimnet2
- API Python del SDK: https://github.com/APLUX-Pandora/redimnet2-sv-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/redimnet2-sv-demo/blob/main/examples/README.md
- Licencia Pandora Model SDK: https://huggingface.co/APLUX-Pandora/ReDimNet2-B6-SV/blob/main/LICENSES/Pandora-Model-SDK.en.txt
