# Banafo/Kroko-ASR-XL-EN-Offline

## Resumen

Kroko-ASR-XL-EN-Offline es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por Banafo, disenado especificamente para inferencia offline. Se basa en una arquitectura zipformer con cabecera transducer, un diseno habitual en la familia de modelos optimizados para sherpa-onnx y despliegue en dispositivos con recursos limitados. El modelo se distribuye en formatos TensorRT y ONNX, lo que lo orienta a produccion embebida y a ejecucion sin conexion.

La relevancia de este modelo radica en su enfoque: no compite en tamano bruto con los grandes modelos ASR multimodales, sino que prioriza eficiencia, latencia baja y despliegue local. El repo ocupa 1,5 GB y esta pensado para integrarse en pipelines de transcripcion en tiempo real o por lotes sin dependencia de servicios en la nube. El acceso esta restringido (gated) y requiere aceptar la licencia comunitaria Kroko 2.1 en Hugging Face.

La informacion publica disponible es limitada: no se detallan el numero exacto de parametros, el volumen de datos de entrenamiento ni resultados de benchmarks mas alla de la etiqueta `eval-results` en los tags. Esta ficha recoge lo verificable y marca explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabecera transducer (speech-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantizacion | no disponible (se distribuyen artefactos TensorRT y ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | kroko-community-model-license-2.1 (acceso gated) |
| Formato de pesos | TensorRT y ONNX (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura zipformer, un transformer con codificador convolucional apilado y mecanismos de atencion multi-escala que reduce el coste computacional frente a transformers convencionales en tareas de audio. Sobre el codificador se situa una cabecera transducer (RNN-T o similar), que permite decodificacion en streaming y por lotes sin necesidad de un modelo de lenguaje externo acoplado. Esta combinacion es la habitual en la familia Kroko y en el ecosistema sherpa-onnx, orientada a inferencia de baja latencia en CPU y GPU.

No se dispone de informacion sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino con RLHF/DPO. Tampoco consta si el modelo incorpora decodificacion especulativa u otras optimizaciones mas alla de la exportacion a TensorRT y ONNX. Todo ello debe considerarse "no disponible".

## Capacidades

- Transcripcion de voz a texto en ingles, en modo offline y sin dependencia de red.
- Decodificacion en streaming y por lotes gracias a la cabecera transducer.
- Integracion con sherpa-onnx para despliegue en dispositivos embebidos, movil y escritorio.
- Exportacion a TensorRT y ONNX para aceleracion en GPU y CPU respectivamente.
- No consta soporte de tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No consta soporte multilingue: solo ingles.
- No consta soporte de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede procesar audio por segmentos y generar transcripciones sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado en tiempo real de video o streaming: la decodificacion transducer permite emitir texto parcial conforme llega el audio, con latencia baja en GPU mediante TensorRT.
- Asistentes de voz embebidos: integrado en sherpa-onnx, puede ejecutarse en dispositivos de borde (Raspberry Pi, moviles, sistemas empotrados) para comandos de voz y dictado.
- Pipelines de post-procesado de audio en lote: transcripcion masiva de archivos en servidores sin GPU dedicada usando los artefactos ONNX.
- Accesibilidad: generacion de subtitulos para personas con discapacidad auditiva en aplicaciones de escritorio o moviles que funcionan sin conexion.
- Analitica de llamadas y atencion al cliente: transcripcion de grabaciones para extraccion de informacion y control de calidad en entornos donde no se permite externalizar el audio.
- Investigacion en ASR: base para experimentos de ajuste fino o comparacion de arquitecturas zipformer/transducer en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, lo que sugiere que existen metricas internas, pero no se detallan en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo de 1,5 GB sugiere que el modelo cabe en GPUs de consumo con varios GB de VRAM, pero no se confirma.
- GPU recomendadas: no disponible. Por el formato TensorRT, se espera compatibilidad con GPUs NVIDIA (por ejemplo, RTX 4090, A100, H100), pero no consta oficialmente.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repo, aunque no se confirma.
- Opciones de despliegue: sherpa-onnx, TensorRT y ONNX Runtime. No consta soporte oficial de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroko-ASR-XL-EN-Offline | no disponible | no disponible | no disponible | Kroko Community 2.1 (gated) | Hugging Face, gated |
| Whisper (OpenAI) | variable (tiny a large) | 30 s por segmento | ampliamente reportado | MIT | abierto |
| Wav2Vec 2.0 (Meta) | variable | no disponible | ampliamente reportado | MIT/Apache | abierto |
| Zipformer (k2-fsa) | variable | no disponible | reportado en papers | Apache 2.0 | abierto |

La comparacion cuantitativa no es posible con la informacion disponible; las alternativas se citan por categoria (ASR en ingles, arquitecturas transformer/transducer). Whisper y Wav2Vec 2.0 son referencias abiertas con licencias permisivas, mientras que Kroko emplea una licencia comunitaria con acceso restringido.

## Limitaciones y advertencias

- Solo soporta ingles; no se debe usar para otros idiomas.
- Acceso gated: requiere aceptar la licencia Kroko Community 2.1 en Hugging Face antes de descargar.
- Licencia no permisiva: las condiciones de uso comercial deben revisarse en el texto de la licencia; no consta que permita uso comercial sin restricciones.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario tecnico no visto en entrenamiento.
- No dispone de informacion publica sobre sesgos, composicion del dataset ni evaluacion de robustez.
- Al ser un modelo ASR puro, no admite tool calling ni razonamiento multi-paso; su uso en agentes requeriria un LLM externo.
- No se detallan requisitos minimos de hardware ni latencias, lo que dificulta el dimensionado en produccion.
- El repo tiene pocas descargas y likes (190 y 7), lo que indica adopcion limitada y menor validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Banafo/Kroko-ASR-XL-EN-Offline
- Licencia Kroko Community 2.1: no disponible como enlace directo en la informacion proporcionada
- Repositorio sherpa-onnx: no disponible en la informacion proporcionada
- Paper de zipformer: no disponible en la informacion proporcionada
