# anusoft/konjac-speech-mlx

## Resumen

Konjac speech packs es un paquete de pesos en formato MLX publicado por el usuario anusoft para ejecutar reconocimiento automático del habla (ASR) y síntesis de voz (TTS) de forma local en dispositivos Apple. No se trata de un modelo entrenado desde cero: agrupa conversiones MLX de los modelos Qwen3-ASR-0.6B y Qwen3-TTS-12Hz-0.6B-Base, desarrollados originalmente por el equipo Qwen y convertidos por mlx-community y aufklarer. El repositorio no ha realizado ningún entrenamiento adicional.

El paquete contiene tres directorios independientes: dos variantes de ASR (4 bits y 8 bits) y un pack de TTS en 4 bits. La propuesta de valor es práctica: permite integrar dictado y síntesis de voz en aplicaciones iOS o macOS sin depender de servicios remotos, con pesos de aproximadamente 3,2 GB en total y licencia Apache 2.0. Es relevante para desarrolladores que necesitan procesamiento de voz on-device con el stack MLX de Apple.

La arquitectura subyacente es la de los modelos Qwen3 de 0,6 mil millones de parámetros, adaptados a las modalidades de voz: un modelo ASR que transcribe audio a texto y un modelo TTS autorregresivo que genera tokens de habla a 12 Hz sobre un códec de voz. El pack de TTS incluido solo admite síntesis sin audio de referencia, ya que el encoder de referencia y su configuración han sido eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 de 0,6B adaptado a voz (ASR y TTS autorregresivo sobre codec de habla a 12 Hz) |
| Parametros totales | 0,6 mil millones (por componente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (ASR y TTS) y 8 bits (ASR) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye conversiones MLX de los modelos Qwen3-ASR-0.6B y Qwen3-TTS-12Hz-0.6B-Base. El componente ASR se ofrece en dos cuantizaciones (4 y 8 bits) y su tokenizador se reconstruye a partir del vocabulario, las fusiones y las definiciones de tokens especiales. El componente TTS combina el modelo base en 4 bits con el códec de voz; el encoder de referencia y su configuración han sido eliminados, mientras que los bytes de los tensores del decodificador se mantienen sin cambios.

La arquitectura de partida es la familia Qwen3 de 0,6B parámetros, adaptada a las modalidades de voz. El TTS opera con una tasa de tokens de habla de 12 Hz, lo que condiciona la latencia y el tamaño de las secuencias generadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos detalles corresponden a las model cards originales de Qwen, no a este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto con el pack de 4 o 8 bits.
- Síntesis de voz (TTS): generación de habla a partir de texto con el pack de 4 bits.
- Síntesis sin audio de referencia: el pack de TTS no admite clonación de voz ni audio de referencia.
- Inferencia local en dispositivos Apple mediante la librería MLX.
- Instalación modular: tres directorios independientes, con la posibilidad de usar solo uno de los packs de ASR a la vez.
- Verificación de integridad: el manifiesto raíz incluye recuentos exactos de bytes y digests SHA-256.
- Tool calling, agentes, visión, audio de entrada al TTS y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Dictado por voz en aplicaciones iOS: integración del pack ASR de 4 bits para transcribir notas de voz en el propio dispositivo, sin enviar audio a servidores externos y con un consumo de memoria reducido.
- Subtitulado local de reuniones: el pack ASR de 8 bits ofrece mayor fidelidad de transcripción para grabar y transcribir conversaciones en macOS, priorizando calidad sobre tamaño.
- Lectura de textos en voz alta: el pack TTS de 4 bits permite convertir artículos o notificaciones en audio dentro de una app, manteniendo toda la inferencia en el dispositivo.
- Asistentes de accesibilidad: combinación de ASR y TTS para interfaces habladas para personas con discapacidad visual o motriz, con funcionamiento offline.
- Prototipado de pipelines de voz: uso de los tres packs en un mismo proyecto para evaluar ASR y TTS antes de decidir qué variante desplegar, respetando la restricción de un solo pack ASR activo a la vez.
- Aplicaciones de privacidad estricta: escenarios donde el audio no puede salir del dispositivo, como entornos sanitarios o jurídicos, aprovechando que no hay servicio remoto de voz en el repositorio.
- Verificación de integridad en despliegues: uso del manifiesto con digests SHA-256 para validar los pesos descargados en pipelines de distribución de apps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio completo ocupa 3,2 GB; cada pack individual es sustancialmente menor al ser modelos de 0,6B en 4 u 8 bits.
- Hardware objetivo: dispositivos Apple con memoria unificada (iPhone, iPad y Mac con chip de la serie M), dado que el formato es MLX.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que los pesos están en formato MLX y no en formatos CUDA habituales.
- Cabe en hardware de consumo Apple: sí, por el tamaño reducido de los modelos de 0,6B y la cuantización a 4 y 8 bits.
- Opciones de despliegue: librería MLX en macOS e iOS; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anusoft/konjac-speech-mlx | 0,6B por componente | no disponible | MLX safetensors | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-ASR-0.6B-4bit | 0,6B | no disponible | MLX | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-TTS-12Hz-0.6B-Base-4bit | 0,6B | no disponible | MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (original) | 0,6B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los repositorios de origen citados en la model card; no se dispone de datos de rendimiento para contrastar calidades entre ellos.

## Limitaciones y advertencias

- No es un modelo nuevo: no se realizó entrenamiento adicional, por lo que hereda las limitaciones de los modelos Qwen3-ASR y Qwen3-TTS originales.
- El pack de TTS solo admite síntesis sin audio de referencia; no es posible clonar voces ni usar audio de referencia con esta distribución.
- Solo se puede usar un pack de ASR a la vez (4 u 8 bits), lo que condiciona el diseño de aplicaciones que quieran alternar entre ambos.
- Dependencia del ecosistema MLX: no está pensado para GPUs NVIDIA ni para stacks de inferencia convencionales como vLLM o llama.cpp.
- Idiomas soportados no documentados en este repositorio; conviene consultar las model cards originales de Qwen antes de desplegar en producción multilingüe.
- Riesgo de alucinación y sesgos: no documentado en este repositorio; se remite a las model cards de origen.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribución a los cuatro repositorios upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anusoft/konjac-speech-mlx
- Modelo ASR original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo TTS original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Conversión ASR 4 bits: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
- Conversión ASR 8 bits: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-8bit
- Conversión TTS 4 bits (aufklarer): https://huggingface.co/aufklarer/Qwen3-TTS-12Hz-0.6B-Base-MLX-4bit
- Códec de voz TTS: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-Base-4bit
