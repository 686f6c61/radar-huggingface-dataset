# ai-coustics/rook-multi-speaker

## Resumen

Rook Multi Speaker es un modelo de mejora de voz (speech enhancement) de tipo audio-a-audio desarrollado por ai-coustics, orientado a la escucha humana en llamadas y aplicaciones de audio en tiempo real. No es un modelo generativo de lenguaje ni un sistema de reconocimiento de voz: su funcion es limpiar senales de audio, eliminando ruido, reverberacion y distorsion de forma perceptual, manteniendo la inteligibilidad y la naturalidad de la voz para el oido humano. Esta disenado para escenarios de conferencia, telefonia y comunicaciones en tiempo real.

El modelo opera a frecuencias de muestreo de hasta 48 kHz y ofrece una latencia de 30 ms, lo que lo hace apto para procesamiento en streaming bloque a bloque. Segun el autor, no requiere GPU ni dependencia de ONNX para la inferencia, y se distribuye a traves del paquete `aic-sdk` (disponible en Python, Rust, C/C++, Node.js y WebAssembly). El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto.

Es relevante porque cubre el nicho de mejora perceptual de audio para comunicaciones humanas, diferenciandose explicitamente de los modelos de la misma familia orientados a Voice AI (Quail Voice Focus y Quail Multi Speaker), que estan optimizados para reducir la tasa de error de sistemas de reconocimiento de voz. La licencia es propietaria (ai-coustics-model-license) y el acceso a la inferencia requiere una clave SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mejora de voz audio-a-audio; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por bloques de audio en streaming; tamano de bloque configurable via `block_size`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | agnostico al idioma (language-agnostic) |
| Licencia | ai-coustics-model-license (propietaria, enlace: https://ai-coustics.com/legal/model-license) |
| Formato de pesos | formato propio cargado via `aic.Model.from_file` / `aic.Model.download`; no disponible como safetensors o GGUF |
| Frecuencias de muestreo | hasta 48 kHz (modelo `rook-ms-l-48khz`); soporta multiples frecuencias de entrada |
| Latencia | 30 ms |
| Canales | mono (float32) |
| Requisito de GPU | no (inferencia en CPU) |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo en la informacion disponible. La model card lo describe como un modelo de "speech-to-speech" (audio-a-audio) para mejora perceptual de voz, con procesamiento en bloques de tamano fijo (`block_size`) que permite inferencia en tiempo real segura. El pipeline declarado en Hugging Face es `audio-to-audio`.

Tampoco se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio utilizadas, la composicion de las condiciones de ruido/reverberacion, ni si se emplearon tecnicas de entrenamiento adversarial, discriminadores perceptuales o ajuste fino con metricas objetivas (PESQ, STOI, DNSMOS, etc.). El modelo se distribuye como artefacto cerrado a traves del SDK, no como pesos abiertos. La unica innovacion tecnica documentada es la latencia de 30 ms sin GPU y la capacidad de ajustar dinamicamente el nivel de mejora mediante el parametro `EnhancementLevel` (rango 0.0 a 1.0) en tiempo de ejecucion.

## Capacidades

- Mejora perceptual de voz para escucha humana: reduccion de ruido, eliminacion de reverberacion y correccion de distorsion.
- Procesamiento en tiempo real con latencia de 30 ms, apto para llamadas y streaming.
- Soporte de multiples frecuencias de muestreo de entrada, hasta 48 kHz.
- Independiente del idioma (language-agnostic): no requiere configuracion por idioma.
- Ajuste dinamico de la intensidad de mejora en runtime (`ProcessorParameter.EnhancementLevel`, 0.0 a 1.0).
- Inferencia en CPU sin dependencia de ONNX ni GPU.
- Procesamiento bloque a bloque seguro para tiempo real (`processor.process(audio_block)`).
- SDK multi-lenguaje: Python, Rust, C/C++, Node.js y WebAssembly.
- Integracion con agentes de codificacion via servidor MCP (https://mcp.ai-coustics.com/mcp).
- No orientado a Voice AI / STT: el autor recomienda Quail para esos casos.

## Casos de uso

- Conferencias web y videollamadas: el modelo limpia la senal de cada participante antes de la mezcla, reduciendo ruido de fondo (teclados, ventiladores, trafico) y reverberacion de salas domesticas, con 30 ms de latencia que evita desincronizacion perceptible.
- Telefonia IP y VoIP: integrado en el pipeline de captura del cliente o en el servidor de medios, mejora la inteligibilidad en llamadas con codecs de banda estrecha o ensanchada, ajustando la frecuencia de muestreo de entrada a la del flujo.
- Salas de reunion y audio far-field: al ser agnostico al idioma y tolerar multiples hablantes, mejora la escucha de conversaciones captadas por microfonos de sala o barras de conferencia.
- Herramientas de grabacion y postproduccion en tiempo real: permite monitorizar audio limpio durante la grabacion sin necesidad de renderizado posterior, gracias al procesamiento por bloques.
- Aplicaciones de accesibilidad auditiva: mejora la senal en tiempo real para usuarios con dificultades de escucha en entornos ruidosos, manteniendo la naturalidad de la voz.
- Integracion en navegador via WebAssembly: aplicaciones web de comunicacion pueden ejecutar la mejora en el cliente sin servidor de inferencia, reduciendo coste y latencia de red.
- Sistemas embebidos y dispositivos de borde: al no requerir GPU ni ONNX, puede desplegarse en hardware limitado (telefonos, dispositivos IoT de audio, equipos de videoconferencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (PESQ, STOI, DNSMOS, POLQA) ni comparativas cuantitativas con otros modelos de mejora de voz. Solo se documenta la latencia de 30 ms y la frecuencia maxima de 48 kHz.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU segun el autor ("no GPU needed").
- GPU recomendadas: no requeridas. No se documenta soporte de aceleracion por GPU.
- Cabe en GPU consumer: no aplica (no requiere GPU).
- Memoria RAM: no disponible; el repositorio de pesos ocupa ~0,1 GB, por lo que la huella en memoria es reducida.
- Opciones de despliegue: paquete `aic-sdk` (Python, Rust, C/C++, Node.js, WebAssembly). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia: 30 ms por bloque documentada.
- Throughput: no disponible.
- Requisito adicional: clave SDK de ai-coustics (prueba gratuita de 30 dias sin tarjeta) para inicializar `aic.Processor`.

## Comparativa con modelos similares

| Modelo | Familia | Uso previsto | Frecuencia | Latencia | Licencia |
|---|---|---|---|---|---|
| Rook Multi Speaker | Rook | Escucha humana (conferencia, telefonia) | hasta 48 kHz | 30 ms | ai-coustics-model-license |
| Quail Voice Focus | Quail | Voice agents con un hablante principal; aislamiento de voz para STT | 16 kHz (usable en 8 kHz) | no disponible | ai-coustics-model-license |
| Quail Multi Speaker | Quail | Preprocesado para STT en condiciones ruidosas multi-hablante | 8 y 16 kHz | no disponible | ai-coustics-model-license |
| VAD Multi Speaker | VAD | Deteccion de actividad de voz robusta al ruido | no disponible | no disponible | ai-coustics-model-license |

Los tres modelos Quail/VAD pertenecen al mismo fabricante y comparten licencia y SDK. La diferencia clave es el objetivo: Rook prioriza calidad perceptual para el oido humano a alta frecuencia de muestreo, mientras que Quail prioriza la reduccion de errores de palabra en sistemas STT. No se dispone de comparativas con modelos de terceros (p. ej., RNNoise, DeepFilterNet) en la informacion proporcionada.

## Limitaciones y advertencias

- No recomendado para Voice AI: el autor indica explicitamente que para pipelines de STT o agentes de voz se use Quail Voice Focus o Quail Multi Speaker.
- Entrada mono obligatoria: el ejemplo de la model card exige audio mono float32; no se documenta soporte estereo o multicanal.
- Licencia propietaria: el uso esta sujeto a la ai-coustics-model-license; es necesario revisar los terminos comerciales en https://ai-coustics.com/legal/model-license antes de desplegar en produccion.
- Requiere clave SDK: la inferencia no funciona sin una clave valida de ai-coustics, lo que introduce dependencia de un servicio externo para el aprovisionamiento.
- Pesos no abiertos: no se distribuyen en safetensors ni GGUF; el modelo se carga como artefacto opaco via SDK, lo que limita auditoria, fine-tuning y despliegue en infraestructuras sin el SDK.
- Sin datos de benchmarks: no hay metricas objetivas publicadas que permitan validar la calidad de mejora frente a alternativas.
- Riesgo de artefactos: los modelos de mejora de voz pueden introducir artefactos musicales o atenuacion excesiva en senales muy degradadas; no se documenta el comportamiento en condiciones extremas.
- Idiomas: al ser agnostico al idioma no hay sesgos linguisticos documentados, pero tampoco garantias especificas por idioma.
- Sin informacion sobre sesgos demograficos (edad, genero, acento) ni sobre robustez frente a distintos tipos de ruido.
- Fecha de creacion futura en los metadatos (2026-10-29): conviene verificar la vigencia y version del modelo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-coustics/rook-multi-speaker
- Documentacion de Rook Multi Speaker: https://docs.ai-coustics.com/models/perceptual-speech-enhancement/rook-multi-speaker
- Quickstart del SDK: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- Documentacion general: https://docs.ai-coustics.com
- Quickstart para LiveKit: https://docs.ai-coustics.com/models/get-started/livekit
- Paquete `aic-sdk` en PyPI: https://pypi.org/project/aic-sdk/
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Portal de desarrolladores (claves SDK): https://developers.ai-coustics.com
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- Web del fabricante: https://ai-coustics.com/
- Quail Voice Focus: https://huggingface.co/ai-coustics/quail-voice-focus
- Quail Multi Speaker: https://huggingface.co/ai-coustics/quail-multi-speaker
- VAD Multi Speaker: https://huggingface.co/ai-coustics/vad-multi-speaker
- VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
- Tyto: https://huggingface.co/ai-coustics/tyto
