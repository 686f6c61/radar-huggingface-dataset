# kevinhermawan/whisper-tiny-fp16-CoreAI

## Resumen

Whisper tiny FP16 Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper tiny de OpenAI al formato Core AI de Apple, pensada para inferencia en dispositivo (on-device). El autor de la conversion es Kevin Hermawan, mientras que el modelo original y sus pesos pertenecen a OpenAI. El repositorio no esta afiliado ni respaldado por Apple ni por OpenAI.

El modelo resuelve la tarea de transcripcion de voz a texto multilingue en entornos locales, sin depender de servicios en la nube. Al estar convertido a Core AI, se puede ejecutar sobre el stack de Apple (macOS, iOS, iPadOS) aprovechando aceleracion por hardware. El modelo base, Whisper tiny, es la variante mas pequena de la familia Whisper, con unos 39 millones de parametros y una arquitectura encoder-decoder transformer entrenada con supervision debil a gran escala.

La relevancia actual radica en la posibilidad de desplegar ASR de forma privada y de baja latencia en dispositivos Apple, con una huella de almacenamiento minima (el repositorio ocupa 0,1 GB). La conversion mantiene la coherencia con la implementacion de referencia: en la grabacion de prueba `jfk.flac` de OpenAI, los tokens generados con decodificacion greedy coinciden con los de `generate` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) convertido a Core AI |
| Parametros totales | no disponible (Whisper tiny tiene aproximadamente 39 millones, dato del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada (ventana fija de Whisper) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features |
| Idiomas soportados | 99 idiomas, entre ellos es, en, fr, de, it, pt, ru, zh, ja, ar, hi, etc. |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo base Whisper tiny es un transformer encoder-decoder con atencion multi-cabeza estandar. El encoder procesa caracteristicas log-mel de 30 segundos de audio mono a 16 kHz, y el decoder genera tokens de texto de forma autorregresiva. La conversion a Core AI divide el modelo en tres artefactos: `features.aimodel` (calcula log-mel en float32 a partir de las muestras), `encoder.aimodel` (produce las claves y valores de atencion cruzada de cada capa del decoder) y `decoder.aimodel` (genera logits y las puntuaciones de atencion cruzada de las cabezas de alineamiento). Encoder y decoder se almacenan en float16.

No se dispone de informacion sobre el proceso de entrenamiento en la documentacion proporcionada mas alla de la referencia al paper original de Whisper (Radford et al., 2022), que describe entrenamiento con supervision debil a gran escala sobre 680.000 horas de audio. No se indica en esta ficha si hubo RLHF, DPO ni tecnicas de alineamiento adicionales, por lo que se considera no disponible. La innovacion tecnica destacable de esta conversion es la separacion en modulos Core AI optimizados para inferencia en dispositivo, con verificacion de equivalencia funcional frente a Transformers.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) multilingue en 99 idiomas.
- Transcripcion de audio de hasta 30 segundos por ventana, con posibilidad de concatenacion externa para audios mas largos.
- Deteccion de idioma y traduccion de voz a texto en ingles (capacidades heredadas de Whisper tiny).
- Salida de tokens con puntuaciones de atencion de las cabezas de alineamiento, utiles para timestamps a nivel de palabra.
- Ejecucion on-device en el ecosistema Apple mediante Core AI, sin conexion a red.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- No soporta vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en local: grabar audio en macOS o iOS y transcribirlo sin enviar datos a la nube, aprovechando la ventana de 30 segundos y la concatenacion por segmentos.
- Dictado por voz en aplicaciones iOS: integrar el decoder Core AI para convertir voz en texto en tiempo real con baja latencia y sin coste de API.
- Subtitulado de videos cortos: procesar clips de hasta 30 segundos y generar subtitulos en varios idiomas usando las cabezas de alineamiento para sincronizar.
- Asistentes de voz offline: alimentar un pipeline de comandos por voz en dispositivos Apple sin dependencia de conectividad.
- Privacidad en entornos sanitarios o legales: transcribir conversaciones sensibles en el propio dispositivo, evitando el envio de audio a servidores externos.
- Prototipado rapido de ASR: usar el modelo como baseline ligero en experimentos de investigacion sobre reconocimiento de voz antes de escalar a variantes mayores de Whisper.
- Traduccion de voz a texto en ingles: transcribir audio en otro idioma y obtener la traduccion al ingles con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que, en la grabacion `jfk.flac`, los tokens greedy coinciden con los de `generate` de Transformers, lo que valida la equivalencia funcional de la conversion pero no aporta metricas de WER ni de velocidad.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,1 GB; en float16 el modelo completo ronda decenas de MB, por lo que cabe holgadamente en memoria unificada de cualquier dispositivo Apple moderno.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para el stack Core AI de Apple (Apple Silicon, Neural Engine, GPU integrada).
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; no esta orientado a GPUs NVIDIA.
- Opciones de despliegue: Core AI en macOS/iOS/iPadOS; para el modelo original de Whisper tiny se puede usar Transformers, llama.cpp (variantes GGUF), faster-whisper o Whisper.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper tiny FP16 Core AI (este) | ~39 M (base) | 30 s | 99 | MIT | Core AI (Apple) |
| openai/whisper-tiny | ~39 M | 30 s | 99 | MIT | Transformers, PyTorch |
| openai/whisper-base | ~74 M | 30 s | 99 | MIT | Transformers, PyTorch |
| Whisper.cpp tiny (GGUF) | ~39 M | 30 s | 99 | MIT | llama.cpp / whisper.cpp |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de rendimiento de este modelo frente a alternativas de otros autores. La diferencia principal de esta ficha es el formato Core AI y la orientacion a inferencia on-device en Apple.

## Limitaciones y advertencias

- Alucinacion: Whisper puede inventar texto en silencios, ruido o musica, especialmente en la variante tiny.
- Precision limitada: al ser la variante mas pequena, la tasa de error (WER) es mayor que en modelos base, small, medium o large.
- Ventana fija de 30 segundos: audios mas largos requieren segmentacion externa y pueden perder contexto entre segmentos.
- Idiomas de bajos recursos: el rendimiento cae notablemente en idiomas con pocos datos de entrenamiento.
- Sesgos: hereda los sesgos del corpus de entrenamiento de Whisper, que puede sobrerrepresentar ciertos acentos y variedades del ingles.
- Restricciones de licencia: MIT permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI.
- Dependencia de plataforma: el formato `.aimodel` solo es utilizable en el ecosistema Core AI de Apple; no es portable a otras plataformas sin reconversion.
- Sin soporte de tool calling ni agentes: no es adecuado para pipelines que requieran razonamiento multi-paso.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-tiny-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
