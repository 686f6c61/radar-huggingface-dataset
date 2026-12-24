# BuboAI/whisper-small-czsk-v3-coreml

## Resumen

BuboAI/whisper-small-czsk-v3-coreml es la version compilada para CoreML de BuboAI/whisper-small-czsk-v3, un ajuste fino del modelo Whisper small de OpenAI orientado a reconocimiento de voz en eslovaco, checo e ingles. El autor es BuboAI y el artefacto se distribuye como un paquete `bubo_whisper_v1` sin estado (`0 MLState ops`) pensado para ejecutarse en el Apple Neural Engine (`CPU_AND_NE`).

El modelo resuelve el problema de la transcripcion en streaming de baja latencia en dispositivos Apple con poca memoria (iPhones con menos de 5,5 GB de RAM), dentro de la aplicacion Pocket Bubo. Para ello emplea ventanas multi-bucket de 6, 12 y 30 segundos, un encoder dividido en dos chunks compilables rapidamente en ANE y cuantizacion agresiva (INT6 en encoder, INT8 en decoder, FP16 en la LM head), lo que reduce el tamano fisico del bundle a 307,5 MB.

Es relevante ahora porque demuestra un pipeline completo de destilacion y cuantizacion para ANE con resultados medidos en dispositivo: 19,2 ms de latencia mediana en `enc_6s`, deteccion de idioma del 100% en 45 pruebas y una tasa de palabras erroneas del 8,02% en eslovaco y 10,28% en checo sobre comandos de voz no vistos, frente al 31,53% y 25,71% del Whisper small original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer, 12+12 capas, 80 mel bins) adaptado a CoreML sin estado con funciones multi-bucket (6/12/30 s) |
| Parametros totales | no disponible de forma explicita; corresponde a Whisper small (~244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 6, 12 y 30 s (`min_silence_tail_seconds = 2.7`) |
| Tipos de cuantizacion | Encoder INT6 (LUT de 64 centroides, ultimo chunk en `kmeans` exacto), decoder INT8 (LUT de 256 centroides, group size 32), LM head FP16 |
| Idiomas soportados | Eslovaco (sk), checo (cs), ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` (CoreML, formato `bubo_whisper_v1`) |

## Arquitectura y entrenamiento

El modelo parte de BuboAI/whisper-small-czsk-v3, un fine-tune de `openai/whisper-small` sobre datos de eslovaco, checo e ingles. Sobre esa base se ha construido un bundle CoreML especifico para Apple Neural Engine: el encoder se divide en dos chunks (`enc_chunk_0..1.mlmodelc`) para acelerar la compilacion en ANE; el decoder contiene 12 capas cuantizadas en INT8; y la LM head de 51.865 tokens se mantiene en FP16. Todo el grafo es sin estado, sin operaciones `MLState`, lo que simplifica el despliegue en streaming.

El diseño multi-bucket permite elegir en tiempo de inferencia entre ventanas de 6, 12 y 30 segundos segun la duracion del audio y la latencia objetivo, con un recorte de silencio final de 2,7 s. El bundle fisico ocupa 307.514.337 bytes (307,5 MB). No se detallan en la informacion disponible el volumen de tokens de audio de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Reconocimiento automatico de voz (ASR) en eslovaco, checo e ingles.
- Deteccion de idioma en un solo paso desde `<|sot|>` (SK/CS/EN) con precision medida del 100% (45/45).
- Deteccion de ausencia de voz (`<|nospeech|>`) robusta con hasta 72 tokens de hotwords añadidos: 0,998 de mediana en `noSpeechProb` y 0/30 alucinaciones en SK, CS y EN.
- Transcripcion en streaming de baja latencia con ventanas configurables de 6, 12 y 30 segundos.
- Soporte de hotwords para sesgar el reconocimiento hacia comandos o nombres propios.
- Normalizacion inversa de texto (ITN) evaluada en los benchmarks de comandos de voz.
- Ejecucion en Apple Neural Engine (`CPU_AND_NE`) en dispositivos con menos de 5,5 GB de RAM.
- No se documentan capacidades de vision, audio general, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Comandos de voz en movil (Pocket Bubo): el modelo esta optimizado para clips cortos de 6 s con 19,2 ms de latencia mediana en ANE, lo que permite reconocimiento casi instantaneo de ordenes de voz en iPhones de gama baja sin salir del dispositivo.
- Transcripcion de reuniones y notas en checo o eslovaco: las ventanas multi-bucket de 12 y 30 s permiten procesar audio continuo con chunks largos cuando la latencia no es critica, aprovechando el bajo WER (8,02% en SK, 10,28% en CS) frente al Whisper small original.
- Dictado en aplicaciones de productividad en iOS: el bundle CoreML sin estado se integra en apps nativas y aprovecha la ANE para no competir con la GPU, reduciendo el consumo de bateria respecto a ejecutar Whisper en CPU.
- Subtitulado local de audio en ingles, checo y eslovaco: con 4,42% de WER en ingles y un tamano de 307,5 MB, puede incrustarse en apps de accesibilidad o edicion de video sin depender de la nube.
- Asistentes de voz con hotwords: la capacidad de insertar 72 tokens de hotwords con 0,998 de prob. de no-voz permite sesgar el reconocimiento hacia contactos, marcas o comandos especificos sin falsos positivos.
- Procesamiento de audio privado en entorno sanitario, legal o empresarial: al ejecutarse integramente en dispositivo, evita enviar grabaciones con datos sensibles a servidores externos, lo que facilita el cumplimiento de RGPD.
- Filtrado de silencio y deteccion de habla previa al ASR: la deteccion `<|nospeech|>` a 0,998 permite descartar clips sin voz antes de transcribir, ahorrando bateria y evitando transcripciones alucinadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia mediana `enc_6s` en ANE | 19,2 ms (carga en frio E5RT: 0,68 s) |
| Deteccion de idioma en 1 paso (`<|sot|>`) | 100,0% (45/45) |
| Mediana `noSpeechProb` con +72 hotwords | 0,998 |
| Alucinaciones en `noSpeech` (SK/CS/EN) | 0/30 |
| WER comandos de voz SK (180 clips) | 8,02% frente a 31,53% de `openai/whisper-small` |
| WER comandos de voz CS (180 clips) | 10,28% frente a 25,71% de `openai/whisper-small` |
| WER comandos de voz EN (180 clips) | 4,42% |
| Tamano fisico del bundle | 307,5 MB (307.514.337 bytes) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de texto generico, al no ser tareas relevantes para un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entorno a 600-700 MB en dispositivo, ya que el bundle pesa 307,5 MB y el modelo esta disenado para iPhones con menos de 5,5 GB de RAM totales.
- GPU/SoC recomendados: Apple Neural Engine de chips A14 o posteriores (iPhone 12 en adelante) y Apple Silicon M1 o superior.
- Compatibilidad con consumer GPU: no aplica, es exclusivo de CoreML/ANE; no hay pesos en formato GGUF, safetensors ni similar.
- Opciones de despliegue: CoreML nativo (`MLModel`/`bubo_whisper_v1`) en iOS y macOS; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 19,2 ms por chunk de 6 s `enc_6s` en ANE; carga en frio 0,68 s. No se documenta throughput del decoder ni latencia completa de transcripcion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| BuboAI/whisper-small-czsk-v3-coreml | Whisper small (~244 M, cifra no explicita) | 6/12/30 s | sk, cs, en | MIT | `.mlmodelc` (CoreML, ANE) |
| BuboAI/whisper-small-czsk-v3 | Whisper small (~244 M) | 30 s | sk, cs, en | no disponible | no disponible |
| openai/whisper-small | 244 M | 30 s | multilingue | MIT | safetensors / GGUF / CoreML en otras builds |
| BuboAI/whisper-small-czsk-v3 frente a whisper-small original | Mismo tamano base | 30 s | sk, cs, en | MIT | WER 8,02% SK / 10,28% CS / 4,42% EN frente a 31,53% / 25,71% / no disponible |

La diferencia clave frente al Whisper small original es la reduccion de WER en eslovaco y checo sobre comandos de voz no vistos (multiplicada por casi cuatro y casi tres respectivamente) y la adaptacion para Apple Silicon con animacion de encoder en ANE, a cambio de restringir el uso a plataformas Apple y a cuantizaciones INT6/INT8 que podrian degradar ligeramente transcripciones fuera del dominio de comandos de voz.

## Limitaciones y advertencias

- Exclusivo de Apple CoreML/ANE: no puedes usarlo en GPU NVIDIA ni en servidores Linux sin emulacion o conversion previa.
- Solo tres idiomas (eslovaco, checo, ingles); no hay soporte para otros idiomas pese a heredar la base multilingue de Whisper small.
- Los benchmarks de WER son sobre comandos de voz de Pocket Bubo; el rendimiento en audio generico (reuniones, podcasts, ruido de fondo) no esta medido en la informacion disponible.
- La cuantizacion INT6 del encoder con 64 centroides y el INT8 del decoder pueden introducir perdida adicional en dominios fuera de los comandos evaluados.
- Riesgo de alucinacion en audio sin voz mitigado en las pruebas (0/30) pero no garantizado fuera de las condiciones de prueba (72 hotwords, clips de 180 clips).
- No hay documentacion sobre sesgos por acento, edad o sexo.
- Sin garantia de soporte a largo plazo: el proyecto se publica con 0 descargas y 0 likes en el momento de la ficha, lo que sugiere un modelo muy reciente y sin validacion de la comunidad.
- La licencia MIT permite uso comercial, pero el modelo base es de OpenAI y se recomienda revisar los terminos subyacentes de Whisper.
- No hay versiones alternativas en FP16 o INT4; el bundle es unico y especifico para la libreria CoreML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/whisper-small-czsk-v3-coreml
- Modelo base: https://huggingface.co/BuboAI/whisper-small-czsk-v3
- Modelo original: https://huggingface.co/openai/whisper-small
