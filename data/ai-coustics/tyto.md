# ai-coustics/tyto

## Resumen

Tyto es un modelo de decisión sobre audio desarrollado por ai-coustics, una empresa especializada en procesamiento de voz para agentes conversacionales. A diferencia de un modelo generativo, Tyto no transcribe ni sintetiza voz: analiza la señal de audio que llega a un agente de voz y emite una puntuación de riesgo (`risk_score`) que predice la probabilidad de fallo de componentes posteriores de la cadena, como el reconocimiento automático de habla (STT), la detección de actividad de voz (VAD), la gestión de turnos de conversación o los modelos speech-to-speech.

El modelo se distribuye a través del SDK propietario `aic-sdk` (disponible para Python, Rust, C/C++, Node.js y WebAssembly) y se invoca mediante una clave de API. La variante publicada en Hugging Face es `tyto-1.2-l-16khz`, que opera sobre audio mono a 16 kHz y procesa la señal en ventanas de 5 segundos. Además del score principal, devuelve seis dimensiones diagnósticas normalizadas entre 0.0 y 1.0 que identifican la causa probable de la degradación.

Su relevancia actual radica en el despliegue masivo de agentes de voz en producción: Tyto permite instrumentar la calidad del audio en tiempo real o a posteriori, de modo que la aplicación pueda tomar decisiones (pedir repetición, cambiar de canal, escalar a un humano o registrar el incidente) antes de que el agente falle de forma opaca. No se han publicado detalles sobre arquitectura interna, número de parámetros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se ha indicado que sea MoE) |
| Longitud de contexto | no aplica; procesa ventanas de audio de 5 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el analisis es acustico, no linguistico) |
| Licencia | ai-coustics-model-license (propietaria, enlace en la model card) |
| Formato de pesos | no disponible; distribucion via `aic-sdk` y descarga desde artifacts.ai-coustics.io |
| Frecuencia de muestreo | 16 kHz, mono, float32 |
| Ventana de analisis | 5 segundos por resultado |
| Salidas | `risk_score` + 6 dimensiones diagnosticas (0.0-1.0) |
| Modo streaming | si, mediante par `Collector`/`Analyzer` |
| Plataformas SDK | Python, Rust, C/C++, Node.js, WebAssembly |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de red, numero de capas, parametros o estrategia de entrenamiento). La model card unicamente describe el contrato de uso: entrada de audio mono a 16 kHz en float32, procesamiento por ventanas de 5 segundos y salida compuesta por un score de riesgo global mas seis dimensiones diagnosticas (`noise`, `speaker_reverb`, `speaker_loudness`, `interfering_speech`, `packet_loss`, `codec_degradation`).

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de la tarea: el modelo esta entrenado para predecir el fallo de modelos downstream (STT, VAD, turn-taking, speech-to-speech) en lugar de medir calidad perceptual de forma generica. El SDK separa explicitamente el hilo de audio (real-time safe, solo bufferiza) del hilo de analisis (costoso computacionalmente), lo que permite integrar el modelo en pipelines de voz en vivo sin bloquear el procesamiento de audio.

## Capacidades

- Prediccion de riesgo de fallo downstream: emite un `risk_score` unico que estima la probabilidad de que STT, VAD, gestion de turnos o modelos speech-to-speech fallen con la señal analizada.
- Diagnostico desagregado en seis dimensiones: ruido ambiental, reverberacion y distancia del hablante, sonoridad del hablante, habla interferente de otros hablantes, perdida de paquetes y artefactos de codec.
- Analisis en tiempo real: par `Collector`/`Analyzer` para audio en vivo con bufferizacion segura en el hilo de audio.
- Analisis post-llamada: `FileAnalyzer` para procesar grabaciones completas y generar resultados por ventana de 5 segundos.
- Integracion con frameworks de agentes de voz: quickstarts oficiales para LiveKit y Pipecat.
- Soporte multi-lenguaje de integracion via SDK: Python, Rust, C/C++, Node.js y WebAssembly.
- Acceso programatico para agentes de codigo mediante servidor MCP (`https://mcp.ai-coustics.com/mcp`).
- No realiza transcripcion, sintesis, traduccion ni generacion de texto: su salida es exclusivamente numerica.

## Casos de uso

- Monitorizacion de agentes de voz en produccion: instrumentar cada llamada con Tyto y agregar los `risk_score` por ventana para detectar degradacion sistemica (por ejemplo, un codec mal configurado en una region) antes de que se traduzca en quejas de usuarios.
- Enrutamiento adaptativo en tiempo real: si el `risk_score` supera un umbral durante la llamada, la aplicacion puede pedir al usuario que repita, cambiar de canal de audio o derivar a un agente humano, en lugar de dejar que el STT falle silenciosamente.
- Diagnostico de causa raiz en incidencias: las seis dimensiones permiten distinguir si el problema es ruido ambiental, perdida de paquetes o artefactos de codec, lo que acelera la investigacion de incidentes en soporte tecnico.
- Control de calidad de pipelines de STT: ejecutar Tyto sobre lotes de grabaciones antes de evaluar un modelo de reconocimiento, para separar errores atribuibles al audio de errores atribuibles al modelo.
- Observabilidad en plataformas de contact center: integrar el analisis post-llamada en el pipeline de grabaciones para generar metricas de calidad de audio por agente, por dispositivo o por red.
- Prototipado rapido con agentes de codigo: usar el servidor MCP para que un agente obtenga token temporal, documentacion y ficheros del modelo, y genere un prototipo funcional sin registro previo.
- Validacion de infraestructura de voz antes de desplegar un agente: medir la calidad real del audio capturado en distintos entornos (movil, VoIP, WebRTC) y decidir si la configuracion es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta a traves de `aic-sdk`, que no documenta en la model card los requisitos de memoria ni de computo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el unico camino documentado es el SDK `aic-sdk` (Python, Rust, C/C++, Node.js, WebAssembly). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean aplicables al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card advierte que el analisis es computacionalmente costoso y debe ejecutarse en un hilo separado del de audio.
- Requisito operativo: clave de SDK (prueba gratuita de 30 dias sin tarjeta) obtenida en developers.ai-coustics.com.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Distribucion |
|---|---|---|---|---|
| Tyto (ai-coustics) | Decision sobre calidad de audio | Score de riesgo + 6 dimensiones | Propietaria (ai-coustics-model-license) | SDK `aic-sdk` con clave de API |
| Quail Voice Focus (ai-coustics) | Aislamiento de hablante principal | Audio mejorado | Propietaria | SDK `aic-sdk` |
| Rook Multi Speaker (ai-coustics) | Mejora de voz para escucha humana | Audio mejorado | Propietaria | SDK `aic-sdk` |
| VAD Multi Speaker (ai-coustics) | Deteccion de actividad de voz | Segmentos de voz | Propietaria | SDK `aic-sdk` |

No se dispone de informacion sobre modelos de terceros directamente comparables en la informacion proporcionada. Las alternativas de la misma familia resuelven tareas distintas (mejora o deteccion) y no sustituyen a Tyto como estimador de riesgo downstream.

## Limitaciones y advertencias

- Licencia propietaria: el uso esta sujeto a la ai-coustics-model-license; es necesario revisar los terminos en el enlace oficial antes de cualquier uso comercial o redistribucion.
- Dependencia de clave de API: la inferencia requiere una SDK key, lo que introduce un punto de fallo externo y una dependencia de proveedor en produccion.
- Requiere conexion con el ecosistema ai-coustics: el modelo no se distribuye como pesos autonomos en safetensors o GGUF, sino a traves de su SDK.
- Ambito limitado a audio a 16 kHz mono: no se documenta soporte para otras frecuencias, canales o modalidades.
- Salida puramente numerica: no genera explicaciones en lenguaje natural; la interpretacion de los umbrales corre a cargo de la aplicacion.
- Riesgo de calibracion: al ser un predictor de fallo downstream, su utilidad depende de que los modelos downstream del usuario se parezcan a los usados en el entrenamiento; no se han publicado datos de validacion cruzada.
- Sin informacion sobre sesgos: no se documentan sesgos por idioma, acento, genero o tipo de dispositivo, lo que impide evaluar equidad.
- Coste computacional no cuantificado: la model card advierte que el analisis es costoso, pero no ofrece cifras de latencia ni de CPU/GPU.
- Sin benchmarks publicos: no es posible comparar su precision frente a alternativas con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-coustics/tyto
- Documentacion de Tyto: https://docs.ai-coustics.com/models/audio-decision/tyto
- Quickstart del SDK: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- Documentacion general: https://docs.ai-coustics.com
- Quickstart LiveKit: https://docs.ai-coustics.com/models/get-started/livekit-quickstart
- Ejemplo Pipecat: https://github.com/pipecat-ai/pipecat/blob/main/examples/voice/voice-aicoustics.py
- Artefactos y checksums: https://artifacts.ai-coustics.io
- SDK Python en PyPI: https://pypi.org/project/aic-sdk/
- Clave SDK gratuita: https://developers.ai-coustics.com
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Licencia comercial enterprise: https://ai-coustics.com/
- Modelo relacionado Quail Voice Focus: https://huggingface.co/ai-coustics/quail-voice-focus
- Modelo relacionado Quail Multi Speaker: https://huggingface.co/ai-coustics/quail-multi-speaker
- Modelo relacionado Rook Multi Speaker: https://huggingface.co/ai-coustics/rook-multi-speaker
- Modelo relacionado VAD Multi Speaker: https://huggingface.co/ai-coustics/vad-multi-speaker
- Modelo relacionado VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
