# MichaaAI/parakeet-ultra-litert-g4

## Resumen

Parakeet Ultra LiteRT G4 es un paquete de inferencia compilado anticipadamente (AOT) para Android que empaqueta el modelo de reconocimiento automatico del habla Parakeet Ultra en formato LiteRT, optimizado especificamente para el compilador del SoC Google Tensor G4. Lo publica el usuario MichaaAI y deriva de dos trabajos previos: el modelo base Parakeet TDT 0.6B v3 entrenado por NVIDIA y su post-entrenamiento Parakeet Ultra realizado por Moondream. El paquete esta pensado para integrarse en la aplicacion yamusicrs, donde cubre tanto el reconocimiento de voz cantada como la alineacion a nivel de palabra de letras conocidas.

Tecnicamente no se trata de un modelo nuevo, sino de una distribucion compilada del mismo modelo: un frontend mel de 10 segundos, un encoder FastConformer en FP16, un predictor TDT y una red conjunta (joint network), junto con el tokenizador original. Los grafos neuronales se compilaron con LiteRT 2.4.1 y el compilador de Tensor G4, y las pruebas en Pixel 9 Pro reportan cero operaciones delegadas a CPU en el encoder y en las firmas `serving_default`, `predict` y `joint` del resto de grafos.

Su relevancia es practica: demuestra un flujo de despliegue de ASR de ~0,6 mil millones de parametros completamente acelerado en la NPU de un telefono Android, algo poco habitual en modelos de esta categoria y util para aplicaciones de musica, karaoke o transcripcion en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + predictor TDT + joint network |
| Parametros totales | ~0,6 mil millones (heredados de Parakeet TDT 0.6B v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 10 segundos (frontend mel) |
| Tipos de cuantizacion | FP16 en el encoder; el resto de grafos sin cuantizacion especificada |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | LiteRT AOT compilado para Tensor G4, empaquetado en ZIP (`parakeet-ultra-g4.zip`) |

## Arquitectura y entrenamiento

El modelo subyacente es Parakeet Ultra, un ASR derivado de Parakeet TDT 0.6B v3 de NVIDIA. La arquitectura combina un encoder FastConformer (variante de Conformer con atencion eficiente y subsampling agresivo), un predictor basado en Token-and-Duration Transducer (TDT) que predice simultaneamente tokens y duraciones, y una red conjunta que fusiona las representaciones del encoder y del predictor. Esta combinacion permite decodificacion no autorregresiva por bloques y alineacion temporal explicita, lo que explica su uso tanto para transcripcion como para alineacion de letras.

El paquete no incluye informacion sobre el dataset de entrenamiento, el numero de tokens de audio ni si hubo etapas de RLHF o ajuste fino supervisado adicional en el post-entrenamiento de Moondream. La innovacion tecnica destacable no esta en el entrenamiento sino en el despliegue: los grafos se compilaron AOT con LiteRT 2.4.1 para el compilador de Tensor G4, con verificacion de que el encoder y las firmas `serving_default`, `predict` y `joint` se ejecutan sin fallback a CPU en Pixel 9 Pro.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio de hasta 10 segundos por ventana.
- Reconocimiento de voz cantada (vocal recognition), segun el caso de uso declarado por el autor.
- Alineacion a nivel de palabra de letras conocidas sobre el audio.
- Decodificacion TDT con prediccion de duraciones, lo que facilita timestamps por token.
- Ejecucion integra en la NPU/GPU del Tensor G4 sin operaciones en CPU en los grafos verificados.
- Integracion como paquete importable en la aplicacion yamusicrs (ajustes de reconocimiento o alineacion).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades de vision o audio mas alla del ASR: no disponible.

## Casos de uso

- Reconocimiento de voz cantada en Android: el paquete se importa en yamusicrs y se selecciona desde la lista de modelos instalados, permitiendo transcribir fragmentos vocales de 10 segundos directamente en el dispositivo sin conexion.
- Alineacion de letras sincronizadas (karaoke): usando la firma de alineacion con letras conocidas, el modelo produce correspondencias a nivel de palabra que se pueden usar para generar archivos LRC o subtitulos sincronizados.
- Transcripcion en dispositivo con privacidad: al ejecutarse integramente en Tensor G4 sin fallback a CPU en los grafos principales, el audio no sale del telefono, lo que encaja en aplicaciones de notas de voz o dictado sensibles.
- Preprocesado de audio en pipelines musicales: la salida alineada por palabra permite segmentar canciones, detectar secciones vocales o alimentar sistemas de recomendacion basados en letras.
- Prototipado de ASR en movil para investigadores: sirve como referencia de como compilar un modelo FastConformer+TDT con LiteRT AOT y verificar la delegacion completa en hardware Tensor.
- Aplicaciones de aprendizaje de idiomas o canto: la alineacion palabra a palabra permite comparar la interpretacion del usuario con la letra de referencia y dar retroalimentacion temporal.
- Integracion en apps de musica de terceros: al ser un ZIP importable con tokenizador incluido, se puede empaquetar como recurso descargable y seleccionar en tiempo de ejecucion, reduciendo el tamano base de la APK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Google Tensor G4 (Pixel 9 y Pixel 9 Pro). El paquete esta compilado AOT para ese compilador y no es portable a otras NPUs sin recompilacion.
- VRAM/RAM estimada: el repositorio ocupa 1,2 GB; el encoder en FP16 y el resto de grafos requieren un presupuesto de memoria en el orden de cientos de MB a ~1 GB en el dispositivo, dependiendo de la carga simultanea de firmas.
- GPU de escritorio: no aplica; no se documenta ejecucion en A100, H100 ni RTX 4090 con este paquete LiteRT.
- Consumer GPU: no procede para este artefacto concreto; para el modelo original seria necesario consultar la model card de Parakeet Ultra.
- Opciones de despliegue: LiteRT 2.4.1 con el compilador de Tensor G4, integrado en la app yamusicrs. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR).
- Latencia y throughput: no disponibles; el autor solo reporta cero operaciones de fallback a CPU en Pixel 9 Pro, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Parakeet Ultra LiteRT G4 (este) | ~0,6 B | audio de 10 s | CC BY 4.0 | ZIP LiteRT para Tensor G4 | Compilado AOT, sin fallback a CPU en Pixel 9 Pro |
| Parakeet Ultra (moondream) | ~0,6 B | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin compilar; requiere runtime estandar |
| Parakeet TDT 0.6B v3 (NVIDIA) | 0,6 B | no disponible | no disponible en la informacion | Hugging Face | Modelo original de NVIDIA, base del anterior |
| Whisper large-v3 (OpenAI) | ~1,55 B | audio de 30 s | MIT | Multiples runtimes (whisper.cpp, faster-whisper) | Referencia ASR multilingue; no optimizado para NPU Android |

## Limitaciones y advertencias

- El artefacto esta compilado exclusivamente para Tensor G4; en otros SoC o GPUs no funcionara sin recompilacion con LiteRT.
- Ventana de audio de 10 segundos: audios mas largos requieren segmentacion y posiblemente fusion de resultados.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingue.
- No hay datos publicos de WER, latencia ni throughput; no se debe asumir calidad sin evaluacion propia.
- Sesgos: no documentados, pero al derivar de un ASR de NVIDIA y un post-entrenamiento de Moondream pueden heredarse sesgos acusticos y lexicos de sus datasets, no publicados.
- Riesgo de alucinacion en la transcripcion, especialmente en audio musical con instrumentacion intensa o voces superpuestas.
- Licencia CC BY 4.0: permite uso comercial con atribucion a NVIDIA, Moondream, LiteRT Community y al autor del empaquetado; conviene revisar tambien las licencias de los modelos base.
- El paquete incluye el tokenizador original; modificarlo o reentrenar el modelo invalida la compilacion AOT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/MichaaAI/parakeet-ultra-litert-g4
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo original NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion de LiteRT Community: https://huggingface.co/litert-community/parakeet-ultra/tree/36d0fe9b069a7f205b6f08d4d9639ba67481abea
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
