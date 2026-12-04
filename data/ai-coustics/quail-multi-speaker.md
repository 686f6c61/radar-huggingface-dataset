# ai-coustics/quail-multi-speaker

## Resumen

Quail Multi Speaker es un modelo de mejora de voz (speech enhancement) de tipo audio-a-audio desarrollado por ai-coustics, orientado a eliminar ruido y reverberación de audio de micrófono en tiempo real preservando todas las voces presentes en la señal. Su función principal es actuar como preprocesador de entrada para sistemas de reconocimiento automático de voz (ASR/STT) y agentes de voz, de modo que el motor de transcripción reciba una señal limpia. El modelo se distribuye a través del paquete `aic-sdk` (disponible en Python, Rust, C/C++, Node.js y WebAssembly) y no requiere GPU ni dependencia de ONNX.

La propuesta diferencial es la latencia: 30 ms, lo que lo hace apto para pipelines conversacionales en tiempo real. Está disponible en dos frecuencias de muestreo, 8 kHz y 16 kHz, y el autor declara reducciones de hasta un 30 % en la tasa de error de palabra (WER) sobre condiciones ruidosas, de campo lejano y con múltiples hablantes. La mejora es ajustable en tiempo de ejecución mediante un parámetro de nivel de enhancement entre 0.0 y 1.0, lo que permite optimizar la salida para un motor STT concreto.

A diferencia de Quail Voice Focus, que aísla a un hablante principal, Quail Multi Speaker conserva a todos los interlocutores, lo que lo hace adecuado para reuniones, telepresencia y transcripción de conversaciones grupales. El modelo es agnóstico al idioma y se publica bajo la licencia propietaria ai-coustics-model-license, con acceso mediante clave de SDK.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mejora de voz audio-a-audio; detalles internos no publicados) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por bloques en tiempo real) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | agnóstico al idioma (language-agnostic) |
| Licencia | ai-coustics-model-license (propietaria, con clave de SDK) |
| Formato de pesos | no disponible (ficheros descargados vía `aic.Model.download` dentro del SDK) |
| Frecuencias de muestreo | 8 kHz y 16 kHz |
| Latencia | 30 ms |
| Requisito de GPU | ninguno (CPU) |
| Entrada | audio mono float32 por bloques |
| Librería | aic-sdk |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo (tipo de red, número de parámetros, capas o mecanismo de procesamiento). La model card únicamente describe su comportamiento externo: procesamiento por bloques de audio mono en float32, seguro para tiempo real, con una latencia de 30 ms y una configuración óptima generada por `aic.ProcessorConfig.optimal(model)`. El modelo se ejecuta en CPU sin necesidad de GPU ni de ONNX Runtime, lo que sugiere una implementación optimizada y ligera, pero no se confirma la familia arquitectónica.

Tampoco se especifican los datos de entrenamiento (número de horas de audio, composición del dataset, presencia de ruido sintético o real, condiciones de campo lejano). El autor declara que el modelo está optimizado para precisión de STT y que reduce el WER hasta un 30 %, pero no se documenta si hubo entrenamiento con objetivos perceptuales, discriminativos o una combinación. El ajuste del nivel de enhancement en tiempo de ejecución es la única capacidad de control documentada.

## Capacidades

- Mejora de voz en tiempo real: eliminación de ruido y reverberación de audio de micrófono con 30 ms de latencia.
- Preservación de múltiples hablantes: no suprime voces competidoras, a diferencia de los modelos de aislamiento de hablante principal.
- Preprocesador para ASR/STT: optimizado para mejorar la precisión de transcripción en condiciones ruidosas y de campo lejano.
- Soporte de 8 kHz y 16 kHz: compatible con pipelines de telefonía y de voz de banda ancha.
- Agnóstico al idioma: no está restringido a un conjunto de lenguas concreto.
- Ajuste dinámico del nivel de enhancement (0.0 a 1.0) para adaptar la salida a un motor STT específico.
- Procesamiento por bloques seguro para tiempo real, sin GPU ni ONNX.
- Integración vía SDK en Python, Rust, C/C++, Node.js y WebAssembly.
- Conectividad con agentes de codificación mediante servidor MCP (`https://mcp.ai-coustics.com/mcp`).
- No incluye generación de texto, razonamiento, código, matemáticas ni visión; no es un modelo de lenguaje.

## Casos de uso

- Transcripción de reuniones multihablante: el modelo limpia el audio de micrófonos de sala antes de enviarlo al motor ASR, preservando todas las voces y reduciendo el WER en entornos con ruido de fondo y reverberación.
- Agentes de voz en atención al cliente: al operar con 30 ms de latencia y sin GPU, puede insertarse en el pipeline de captura de audio de un agente conversacional para que el STT reciba señal limpia en tiempo real.
- Telefonía y centros de llamadas: la variante de 8 kHz encaja en flujos telefónicos de banda estrecha, donde el ruido de línea y la reverberación degradan la transcripción.
- Subtitulado y actas en directo: la baja latencia permite generar transcripciones en vivo de conversaciones grupales con varios participantes.
- Dispositivos de borde y embebidos: al no requerir GPU ni ONNX, puede desplegarse en CPU en hardware limitado, incluidos entornos WebAssembly en navegador.
- Preprocesado en pipelines de voice AI existentes: se integra como etapa previa al STT en frameworks como LiveKit o Pipecat, con quickstarts documentados por el autor.
- Prototipado asistido por agentes: mediante el servidor MCP, un agente de codificación puede obtener un token temporal y los ficheros del modelo para construir una prueba de concepto sin registro manual.

## Benchmarks y rendimiento

La model card no presenta tablas de benchmarks con métricas por conjunto de datos. El único dato de rendimiento declarado es cualitativo y agregado:

| Métrica | Valor declarado |
|---|---|
| Reducción de WER (hasta) | 30 % |
| Latencia | 30 ms |
| Frecuencias de muestreo | 8 kHz y 16 kHz |
| Requisito de GPU | ninguno |

No se especifican los conjuntos de evaluación, los motores STT utilizados ni las condiciones exactas de medida. No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no necesaria. No se documentan GPU recomendadas porque el modelo no las requiere.
- Cabe en cualquier CPU de consumo; el autor no publica requisitos mínimos de CPU ni de memoria RAM.
- Despliegue: mediante el paquete `aic-sdk` en Python, Rust, C/C++, Node.js y WebAssembly. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 30 ms declarados por el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Función | Frecuencias | Latencia | Licencia | Notas |
|---|---|---|---|---|---|
| Quail Multi Speaker | Denoising para STT en condiciones multihablante | 8 y 16 kHz | 30 ms | ai-coustics-model-license | Hasta 30 % de reducción de WER; sin GPU |
| Quail Voice Focus | Aislamiento de hablante principal para STT y agentes de voz | 16 kHz (usable en 8 kHz) | no disponible | ai-coustics-model-license | Hasta 43 % menos errores de palabra; no apto para multihablante |
| Rook Multi Speaker | Mejora perceptual para escucha humana (conferencia, telefonía) | hasta 48 kHz | no disponible | ai-coustics-model-license | No recomendado para voice AI |
| VAD Multi Speaker | Detección de actividad de voz robusta al ruido | no disponible | no disponible | ai-coustics-model-license | Complementario, no sustituye al denoising |

Los tres primeros son productos de la misma familia y comparten licencia y SDK. No se dispone de datos de benchmarks comparativos entre ellos más allá de las cifras de reducción de WER declaradas por el autor.

## Limitaciones y advertencias

- Licencia propietaria: el uso está sujeto a la ai-coustics-model-license y requiere una clave de SDK; es necesario revisar los términos para uso comercial.
- Acceso condicionado: la descarga y el uso requieren registro en el portal de desarrolladores (prueba de 30 días sin tarjeta) o un token temporal vía MCP.
- Entrada mono: el ejemplo oficial exige audio mono; no se documenta soporte multicanal.
- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni ejecuta tool calling. Cualquier expectativa en ese sentido es incorrecta.
- Ámbito limitado a speech enhancement: no realiza diarización, reconocimiento de hablante ni transcripción; debe combinarse con un motor STT.
- Idiomas: se declara agnóstico, pero no se publican evaluaciones por idioma ni por acento.
- Alucinación y sesgos: no aplican en el sentido de los LLM, pero no se documentan sesgos acústicos (por ejemplo, degradación diferencial según tipo de voz o ruido).
- Datos técnicos incompletos: no se publican arquitectura, parámetros, dataset de entrenamiento ni benchmarks detallados, lo que dificulta una evaluación independiente.
- Ajuste de enhancement: un nivel demasiado alto podría eliminar información útil para el STT; el autor recomienda ajustarlo por motor, pero no ofrece guías cuantitativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-coustics/quail-multi-speaker
- Web de ai-coustics: https://ai-coustics.com/
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Documentación de Quail Multi Speaker: https://docs.ai-coustics.com/models/speech-enhancement/quail-multi-speaker
- Quickstart del SDK: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- Documentación general: https://docs.ai-coustics.com
- Portal de desarrolladores y claves SDK: https://developers.ai-coustics.com
- Paquete `aic-sdk` en PyPI: https://pypi.org/project/aic-sdk/
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- Quickstart LiveKit: https://docs.ai-coustics.com/models/get-started/livekit-quickstart
- Repositorio Pipecat: https://github.com/pipecat-ai/pipecat
- Quail Voice Focus: https://huggingface.co/ai-coustics/quail-voice-focus
- Rook Multi Speaker: https://huggingface.co/ai-coustics/rook-multi-speaker
- VAD Multi Speaker: https://huggingface.co/ai-coustics/vad-multi-speaker
- VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
- Tyto: https://huggingface.co/ai-coustics/tyto
