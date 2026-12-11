# APLUX-Pandora/CAMPPlus-SV-ZH-EN-16K

## Resumen

CAMPPlus-SV-ZH-EN-16K es una adaptación del modelo CAM++ (CAMPPlus) de verificación de hablantes (speaker verification) en chino e inglés, publicado por APLUX-Pandora. El modelo original procede de ModelScope (iic/speech_campplus_sv_zh_en_16k-common_advanced) y esta adaptación lo empaqueta en formato AIDEM para su ejecución en dispositivos embebidos (SoCs Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275) mediante ONNX Runtime sobre CPU, sin necesidad de acelerador neuronal dedicado.

La tarea del modelo es la extracción de embeddings de hablante de 192 dimensiones y la verificación 1:1 e identificación 1:N de hablantes. No es un modelo generativo de texto ni un LLM: es un extractor de características acústicas orientado a biometría de voz. Su relevancia radica en que permite ejecutar verificación de hablante en local, en hardware de bajo consumo, sin enviar audio a la nube.

El repositorio tiene un tamaño de 0.0 GB según Hugging Face (probablemente por la exclusión de los binarios en el conteo o por la estructura de carpetas de targets), 4 descargas y 0 likes en el momento de la consulta. La licencia es "other" con un acuerdo propio de APLUX-Pandora, aunque los pesos originales conservan Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAMPPlus (CAM++), red neuronal para embeddings de hablante; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (se distribuye en formato AIDEM para ONNX Runtime; no se detallan cuantizaciones) |
| Idiomas soportados | chino e ingles (según el nombre y la model card) |
| Licencia | other (aplux-pandora-model-adaptations); pesos originales Apache-2.0 |
| Formato de pesos | AIDEM (cargado por SDK propio); ejecución via ONNX Runtime |

## Arquitectura y entrenamiento

La arquitectura base es CAMPPlus (CAM++), una red neuronal diseñada específicamente para extracción de embeddings de hablante, no un transformer generativo. El modelo produce vectores de 192 dimensiones que representan la identidad vocal de un hablante. La model card no detalla el número de capas, parámetros ni la composición del dataset de entrenamiento original; solo indica que el modelo base es iic/speech_campplus_sv_zh_en_16k-common_advanced de ModelScope, entrenado para chino e inglés a 16 kHz.

La adaptación de APLUX-Pandora consiste en el empaquetado de los pesos en formato AIDEM y la integración con su SDK (pandora_campplus_sv) para su despliegue en SoCs Qualcomm mediante ONNX Runtime sobre CPU. No se documenta reentrenamiento, fine-tuning ni cambios en los datos de entrenamiento; se trata de una adaptación de despliegue, no de un nuevo entrenamiento. No hay información sobre RLHF, DPO ni técnicas de alineación, ya que no es un modelo de lenguaje.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante 1:1 (comprobar si dos fragmentos de audio pertenecen al mismo hablante), con score, umbral y decisión binaria.
- Identificación de hablante 1:N (buscar el hablante más probable dentro de una galería de embeddings).
- Funcionamiento en chino e inglés.
- Ejecución en dispositivo (on-device) sobre CPU via ONNX Runtime, sin dependencia de la nube.
- Integración con Aidlux LMS en SoCs Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275).
- API Python (`SpeakerVerificationModel.from_pretrained`, `model.verify`).
- No soporta generación de texto, tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Control de acceso por voz en dispositivos embebidos: el modelo permite verificar la identidad del usuario localmente en un SoC Qualcomm, sin enviar audio a un servidor, lo que reduce latencia y preserva la privacidad.
- Autenticación biométrica en kioscos o terminales industriales: con verificación 1:1 y umbral configurable, se puede integrar en flujos de desbloqueo o autorización de operaciones sensibles.
- Identificación de hablantes en reuniones o transcripciones: usando la galería 1:N, se puede etiquetar quién habla en una grabación multihablante para diarización básica.
- Personalización de asistentes de voz: el embedding de 192 dimensiones permite adaptar respuestas o perfiles de usuario según el hablante detectado en el dispositivo.
- Verificación antifraude en call centers: comparar la voz del cliente con un embedding de referencia almacenado para detectar suplantaciones, ejecutando la inferencia en local si el hardware lo permite.
- Investigación en biometría de voz: el modelo sirve como extractor de características ligero para experimentos de verificación e identificación en entornos con recursos limitados.
- Despliegue en dispositivos IoT o wearables con Qualcomm: al ejecutarse sobre CPU con ONNX Runtime y Aidlux LMS, encaja en productos con restricciones de consumo y sin NPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU, no en GPU.
- GPU recomendadas: no aplica; el despliegue objetivo son SoCs Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275) con CPU y ONNX Runtime.
- ¿Cabe en consumer GPU? No es el objetivo; el modelo está pensado para ejecución on-device en CPU.
- Opciones de despliegue: ONNX Runtime con el SDK pandora_campplus_sv y Aidlux LMS (`sudo lms check`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la demo muestra una ejecución de 22 segundos en QCS8550 que incluye previsualización de clips y verificación 1:1 más identificación 1:N, pero no se desglosa el tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| CAMPPlus-SV-ZH-EN-16K (esta ficha) | CAMPPlus adaptado | 192 dim | zh, en | other (APLUX) / Apache-2.0 pesos base | ONNX Runtime en SoC Qualcomm |
| iic/speech_campplus_sv_zh_en_16k-common_advanced | CAMPPlus original | 192 dim | zh, en | Apache-2.0 | ModelScope / PyTorch |
| ECAPA-TDNN (modelos tipo SpeechBrain) | ECAPA-TDNN | 192 dim | multi | Apache-2.0 (según variante) | PyTorch / ONNX |
| WavLM-based speaker models | WavLM + cabecera | 256-512 dim | multi | varía | PyTorch / ONNX |

No se dispone de datos de rendimiento comparativo (EER, minDCF) en la información proporcionada para esta adaptación concreta; el modelo base CAMPPlus es conocido por su buen equilibrio entre precisión y coste computacional, pero no se aportan métricas en la model card.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no se garantiza rendimiento en otros idiomas.
- Es un modelo biométrico: su uso implica tratamiento de datos personales sensibles (voz) y puede estar sujeto a normativa como el RGPD; la ejecución on-device ayuda a la minimización de datos, pero no elimina las obligaciones legales.
- Riesgo de falsos positivos y falsos negativos en verificación; el umbral debe calibrarse por caso de uso y conditions acústicas.
- Sensible a ruido ambiental, canal de grabación, duración del audio y variaciones intra-hablante (enfermedad, edad, emoción).
- La licencia "other" (aplux-pandora-model-adaptations) puede imponer restricciones adicionales para uso comercial; es necesario revisar el acuerdo Pandora y el NOTICE antes de producción. Los pesos originales conservan Apache-2.0, pero la adaptación y el SDK tienen su propio acuerdo.
- Repositorio con muy pocas descargas y sin likes: madurez y soporte comunitario limitados.
- Dependencia de Aidlux LMS y del SDK propietario para el despliegue en dispositivo; no hay garantía de funcionamiento fuera de los SoCs listados.
- No es un modelo generativo: no debe usarse para tareas de texto, razonamiento o generación.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/CAMPPlus-SV-ZH-EN-16K
- Repositorio demo en GitHub: https://github.com/APLUX-Pandora/campplus-sv-demo
- API Python del SDK: https://github.com/APLUX-Pandora/campplus-sv-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/campplus-sv-demo/blob/main/examples/README.md
- Modelo base en ModelScope: https://modelscope.cn/models/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/CAMPPlus-SV-ZH-EN-16K/blob/main/LICENSES/Pandora-Model-SDK.en.txt
