# alisharjeell/SilentWhisper3

## Resumen

Silent Whisper 3 es un sistema de lectura de labios (visual speech recognition) desarrollado por Ali Sharjeell bajo la marca Kespora, publicado en Hugging Face como `alisharjeell/SilentWhisper3`. Su objetivo es convertir el movimiento de los labios captado por una webcam en texto, permitiendo dictar sin emitir voz en cualquier aplicación de escritorio. El paquete se distribuye en formato ONNX cuantizado en INT8 y está disenado para ejecutarse íntegramente en CPU, sin GPU ni conexión a red.

El modelo combina un backbone visual de tipo Conformer (12 capas, entrenado originalmente sobre Auto-AVSR y ajustado con LoRA) con un módulo acústico opcional de "faint whisper boost" basado en Whisper (`whisper-base.en` de 74M en la variante Flash y `whisper-small.en` de 244M en la variante Pro). La generación actual (SW 3) introduce un Conformer visual unificado con decodificador de atención de 6 capas, CTC de fonemas ARPAbet de 41 clases y un mecanismo de stitching para secuencias largas del mismo hablante.

Su relevancia radica en que demuestra que la lectura de labios en tiempo real es viable en hardware de consumo: la variante Flash reporta 9,28 % de WER con una latencia p50 de 763 ms, y la Pro alcanza 4,22 % de WER en condiciones de susurro tenue. El repositorio ocupa 1,3 GB e incluye los pesos ONNX y artefactos del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer visual (12 capas) + decodificador de atencion (6 capas) + CTC de fonemas ARPAbet; modulo acustico Whisper KV-cached opcional |
| Parametros totales | No disponible de forma agregada; el modulo acustico es de 74M (Flash) y 244M (Pro); el backbone visual no declara conteo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por ventanas de streaming a 25 Hz) |
| Tipos de cuantizacion | INT8 (ONNX); se menciona paridad FP32 a INT8 con 0,00 % de deriva |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | ONNX (encoder, decoder_init, decoder_step) |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas. La etapa visual emplea un Conformer de 12 capas con atencion y convolucion, inicializado desde Auto-AVSR y ajustado mediante LoRA en la generacion SW 2; en SW 3 se entrena desde la base Auto-AVSR con DDP sobre 2x T4 y se anade un decodificador de atencion de 6 capas. La salida visual se modela con CTC sobre 41 clases de fonemas ARPAbet en dos fases con warm-up. La etapa acustica es opcional y consiste en un Whisper (`base.en` o `small.en`) con encoder y decoder KV-cached de prefijo fijo, entrenado con paridad exacta de desplazamiento de etiquetas `[50257, 50362]` y controles negativos de silencio y ruido de ventilador.

Entre las innovaciones tecnicas destacan: ejecucion paralela de la rama visual y la acustica en CPU, un guardia de transeuntes de 8 clases de visemas con menos de 0,2 ms que bloquea 18 de 20 voces no relacionadas, alineamiento de solapamiento hibrido entre ventanas, un muestreador uniforme monotono a 25 Hz y un resampler de sinc en ventana con antialiasing. El sistema tambien incorpora endpointing por labios y mandibula para segmentar el habla.

## Capacidades

- Reconocimiento de habla visual (lectura de labios) en ingles a partir de video de webcam.
- Dictado en tiempo real hacia cualquier campo de texto enfocado del sistema operativo.
- Modo "faint whisper boost": fusion de la senal visual con audio de susurro tenue captado por microfono.
- Ejecucion 100 % local en CPU, sin envio de video ni audio a servidores.
- Streaming con transcripcion incremental y alineamiento de solapamiento entre ventanas.
- Segmentacion automatica de inicio y fin de habla mediante endpointing facial.
- Guardia de seguridad contra hablantes transeuntes no dirigidos a la camara.
- Dos niveles de rendimiento intercambiables en la aplicacion: Pro (mayor precision) y Flash (menor latencia).
- No se declara soporte de tool calling, agentes, vision general ni otros idiomas distintos del ingles.

## Casos de uso

- Dictado silencioso en entornos compartidos: el usuario articula palabras sin emitir sonido frente a la webcam y el texto aparece en el campo activo, util en bibliotecas, oficinas abiertas o reuniones donde hablar en voz alta resulta inapropiado.
- Accesibilidad para personas con trastornos del habla o afonia: el modelo permite introducir texto mediante articulacion labial, con la variante Pro priorizando precision sobre latencia.
- Entrada de texto en aplicaciones de mensajeria y correo: al transmitir directamente al campo enfocado, funciona en chats, documentos y clientes de correo sin integracion especifica por aplicacion.
- Asistencia a agentes de programacion: el dictado silencioso permite introducir prompts o comentarios en editores y terminales sin interrumpir el flujo de trabajo del equipo.
- Comunicacion en videojuegos y chat de voz: el modo camara pura con microfono cerrado evita ruido de fondo y permite escribir en chat de juego en entornos ruidosos.
- Documentacion clinica o de campo en entornos con restricciones de ruido: la ejecucion local en CPU y la ausencia de envio de datos facilitan su uso donde la privacidad del video es critica.
- Prototipado de interfaces de accesibilidad: los pesos ONNX y la arquitectura documentada permiten integrar el reconocimiento visual en pipelines propios sin depender de la aplicacion de escritorio.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones locales en Windows 11 x64 con CPU INT8 ONNX sobre manifiestos de clips no vistos y normalizacion identica. Los resultados completos de la tabla original estan truncados en la informacion disponible; se recogen los valores explicitamente citados.

| Benchmark | SW 1 | SW 2 / SW 2.1 | SW 3 Flash | SW 3 Pro |
|---|---:|---:|---:|---:|
| Unseen Faint-Whisper Boost (WER) | no disponible | no disponible | no disponible | 4,22 % |
| Long 2-line coding (WER) | no disponible | no disponible | no disponible | 40,18 % |
| WER global | no disponible | no disponible | 9,28 % | no disponible |
| Latencia p50 | no disponible | no disponible | 763 ms | no disponible |
| Latencia p95 | no disponible | no disponible | 1,00 s | no disponible |
| Deriva FP32 a INT8 | no disponible | no disponible | 0,00 % | 0,00 % |
| Glitches de tokens de control | no disponible | no disponible | no disponible | 0/17 |
| Alucinaciones en silencio | no disponible | no disponible | no disponible | 0/11 |
| Bloqueo de voces no dirigidas | no disponible | no disponible | no disponible | 18/20 |

## Requisitos de hardware

- Ejecucion disenada para CPU x64; no requiere GPU.
- Tamano del repositorio: 1,3 GB, correspondiente a los pesos ONNX INT8 de ambas variantes y artefactos asociados.
- El modulo acustico ocupa 179 MB en Flash (`whisper-base.en`) y 469 MB en Pro (`whisper-small.en`).
- El backbone visual SW 1 ocupaba 203 MB en INT8; el de SW 3 no declara tamano individual.
- Despliegue mediante runtime ONNX en la aplicacion de escritorio Kespora (instalador Windows x64); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada en CPU: 763 ms p50 y 1,00 s p95 para SW 3 Flash.
- No se especifican requisitos minimos de RAM ni de CPU concretos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Silent Whisper 3 (este) | Lectura de labios + Whisper opcional | Backbone visual no declarado; acustico 74M/244M | No disponible | WER 4,22 % (Pro, susurro tenue); 9,28 % (Flash) | No disponible | Hugging Face + app Windows |
| Silent Whisper 2 | Lectura de labios + Whisper tiny | Acustico 39M | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Silent Whisper 1 | Lectura de labios + ranker SmolLM2-360M | Visual 203 MB INT8 | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Auto-AVSR | Reconocimiento de habla visual | No disponible | No disponible | No disponible | No disponible | Base de entrenamiento citada |

No se dispone de comparativas con modelos externos de lectura de labios en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- El rendimiento en frases largas de codigo es notablemente bajo (40,18 % de WER en la variante Pro), lo que limita su uso para dictado tecnico complejo.
- La licencia no esta disponible, por lo que no puede confirmarse el permiso de uso comercial; debe verificarse antes de integrarlo en produccion.
- El reconocimiento depende de la calidad de la iluminacion y del angulo frontal del rostro; no se documentan pruebas con oclusiones, barba densa o perfiles.
- El modo de susurro tenue requiere microfono activo; el modo camara pura puede degradar la precision.
- El guardia de transeuntes bloquea 18 de 20 voces no dirigidas, pero no es infalible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Los benchmarks son autoinformados en un unico entorno Windows 11 x64; no hay evaluacion independiente.
- No se documentan mecanismos de mitigacion de sesgos ni evaluacion de robustez frente a hablantes diversos.

## Enlaces

- Hugging Face: https://huggingface.co/alisharjeell/SilentWhisper3
- Repositorio GitHub: https://github.com/AliSharjeell/SilentWhisper
- Instalador Windows: https://github.com/AliSharjeell/SilentWhisper/releases/latest
- Sitio web: https://kespora.co
- Demo: https://kespora.co/#demo
- Explicacion del funcionamiento: https://kespora.co/#how-it-works
- Silent Whisper 1: https://huggingface.co/alisharjeell/SilentWhisper1
- Silent Whisper 2: https://huggingface.co/alisharjeell/SilentWhisper2
