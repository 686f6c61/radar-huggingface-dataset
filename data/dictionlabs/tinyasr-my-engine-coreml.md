# DictionLabs/tinyasr-my-engine-coreml

## Resumen

DictionLabs/tinyasr-my-engine-coreml es una conversión a Core ML del paquete birmano (`my`) del modelo de reconocimiento automático del habla TinyASR, desarrollado originalmente por Telegram. El modelo está pensado para ejecutar transcripción de voz en birmano de forma local en iPhone, iPad y Mac, aprovechando la Neural Engine de Apple, sin necesidad de conexión a la nube.

Se trata de un modelo ligero (el repositorio ocupa 0,1 GB y la conversión ocupa 77 MB) derivado de la arquitectura de TinyASR, un sistema de ASR basado en un codificador que convierte características acústicas en representaciones de una fila cada 40 ms y un par predicción/joint que decodifica los tokens. La conversión forma parte de un pipeline grpc/CTC-like de lectura greedy con beam search propio no incluido.

El interés actual reside en dos puntos: la ejecución en dispositivo con pesos en 4 bits (codificador en 8 bits, resto en 32 bits) y la mejora sustancial en transcripción de grabaciones largas gracias a una estrategia de ventaneo de 15 s con solapamiento, que reduce la tasa de error en grabaciones de 90 s o más de un 75,1 % a un 7,0 % en pruebas realizadas en un Mac.

Nota: esta es una conversión no oficial de DictionLabs; Telegram no ha revisado ni respaldado la misma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (codificador + predictor + decodificador conjoint), convertido a Core ML |
| Parametros totales | no disponible (pesos en 4 bits; modelo en 77 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 s de audio por ventana (16 kHz, mono) |
| Tipos de cuantizacion | pesos en 4 bits (original), codificador en 8 bits con computo a 16 bits, otros tres submodelos en float32; salida de Core ML |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache-2.0 (pesos); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | `mlmodelc` (Core ML), `vocab.json`, `check.wav` (16 kHz mono, 16 bits) |

## Arquitectura y entrenamiento

El modelo base es `TelegramMessenger/TinyASR`, un sistema de reconocimiento automático del habla según el formato que describe la model card: un submodelo de características (`Features.mlmodelc`) que convierte hasta 15 s de audio de 16 kHz en características, un codificador (`Encoder.mlmodelc`) que produce una fila cada 40 ms y los submodelos `Prediction.mlmodelc` y `Joint.mlmodelc` que, dados los últimos seis tokens y una fila, predicen el siguiente token, su probabilidad y las tramas a saltar. El vocabulario contiene 1.055 tokens con el blank en el índice 1055.

La conversión expandió los pesos 4-bit del paquete original `models/my.tzf.gz`, los convirtió a Core ML y comprimió a 8 bits el codificador (cómputo a 16 bits), dejando el resto en float32. No hubo entrenamiento adicional. La decodificación implementada es greedy con las reglas de avance propias de un lector CTC-like (avance mínimo de una trama, hasta cinco tokens por trama, último token que excede el final cuenta). El texto birmano no separa palabras con espacios, por lo que el solapamiento de ventanas se resuelve emparejando tokens iguales aproximadamente simultáneos.

Según Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 (ESPnet), un corpus de audio de YouTube con licencias Creative Commons; la model card enlaza a la dataset card para atribución por fuente. No se indica el número de tokens ni si hubo etapas de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en birmano, modo offline en dispositivos Apple.
- Procesamiento de hasta 15 s de audio por ventana y de grabaciones largas mediante ventaneo con solapamiento (ventana de 15 s deslizada unos 9 s, con 2 s de contexto a cada lado y corte en zonas silenciosas).
- Detección aproximada de silencio/no voz: sobre 95 clips sin habla, 91 devolvieron texto vacío.
- Integración con la Neural Engine (codificador) y ejecución mixta Neutral Engine/CPU/GPU según el submodelo.
- Comprobación de integridad en dispositivo mediante `check.wav` (5,2 s) para verificar que el dispositivo calcula el modelo correctamente.
- No incluye la búsqueda por haz (beam search), la detección de voz ni el "text finishing" de Telegram: no son funcionalidades disponibles en esta conversión.
- No hay capacidades de visión, audio a texto multilingüe, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado offline en iOS/macOS: integrar el paquete Core ML en una app de notas de voz para transcribir en birmano sin enviar audio a servidores, gracias a los 77 MB y a la ejecución en Neural Engine.
- Accesibilidad en dispositivos Apple: subtítulos o transcripción en directo de reuniones en birmano en una ventana de 15 s por bloque, con solapamiento para continuidad en charlas largas.
- Aplicaciones de mensajería local: transcripción de notas de voz en birmano dentro de una app de chat sin conexión, con detección de silencio para no transcribir ruido (91/95 clips sin habla devuelven texto vacío).
- Indexación y búsqueda de archivos de audio birmanos: procesar grabaciones largas batcheadas mediante la estrategia de ventaneo (error del 7,0 % en 10 grabaciones de 90 s o más en pruebas on-device).
- Evaluación y control de calidad: usar `check.wav` para verificar que la instalación en un dispositivo concreto produce la salida esperada antes de pasar a producción.
- Investigación en ASR de bajos recursos para birmano: base reentrenable o comparable con variantes de TinyASR y modelos tipo Whisper en tareas birmanas.
- Prototipado de apps Mac: pruebas rápidas de ASR local en Mac con Core ML antes de portar a iPhone.

## Benchmarks y rendimiento

Medido en la Neural Engine de un Mac, error de letras en % con lectura greedy:

| Conjunto | Este build | Runtime de Telegram (mismo pack, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 7,5 | 6,8 |
| FLEURS, 10 grabaciones de 90 s o más con ventaneo | 7,0 | 75,1 |

El runtime de Telegram lee cada grabación en una sola pieza sin detección de voz; este build ventanea. Sobre 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro), 91 devolvieron texto vacío y 4 produjeron unas pocas palabras.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, WER completo en FLEURS por idioma) en la información disponible.

## Requisitos de hardware

- Ejecución en dispositivos Apple con iOS 17 o macOS 14 o superiores.
- Mac: probado en Mac con Neural Engine; no se ha probado en iPhone ni con dictado real.
- Tamaño en disco: 77 MB (repositorio, 0,1 GB).
- Despliegue: Core ML (`mlmodelc`) con Neural Engine para el codificador y CPU/GPU según submodelo; no hay indicios de soporte con vLLM, llama.cpp, Ollama o TGI (no aplican a ASR Core ML).
- Latencia y throughput: no disponibles en la model card.
- No cabe en GPU consumer NVIDIA por ser formato Core ML exclusivo de Apple.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto/ventana | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-my-engine-coreml | 77 MB | 15 s (ventaneo para largos) | birmano | Apache-2.0 | Core ML, en HF |
| TelegramMessenger/TinyASR (original) | pack 4-bit (`models/my.tzf.gz`) | 15 s | birmano y multilingüe en el modelo base | Apache-2.0 | Runtime propio de Telegram; no Core ML |
| Whisper (base/small) | decenas a cientos de MB | 30 s por ventana | multilingüe (incluye birmano) | MIT (OpenAI) | múltiples runtimes (whisper.cpp, Core ML community, etc.) |

No se dispone de datos comparativos de rendimiento (WER) entre TinyASR y Whisper en birmano en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial de DictionLabs; Telegram no ha revisado ni respaldado el paquete.
- Solo probado en Mac; no hay pruebas en iPhone ni con dictado real.
- Los números se refieren a habla leída; conversación libre dará más errores.
- En 95 grabaciones de más de 11 s se pierden 4 tramos de 8 o más letras consecutivas, principalmente en los puntos de unión de ventanas.
- No incluye búsqueda por haz, detección de voz ni post-procesado de texto; debe implementarse ventaneo, lectura y empalme de tokens en la app.
- Requiere iOS 17 o macOS 14.
- Solo soporta birmano (`my`) en esta variante.
- El `check.wav` está bajo CC BY 4.0, mientras que el resto del modelo es Apache-2.0.
- Riesgo de alucinación en segmentos sin habla: 4 de 95 clips sin voz generaron palabras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-my-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Clip de comprobación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0 (check.wav): https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY 3.0 (dataset YODAS): https://creativecommons.org/licenses/by/3.0/
