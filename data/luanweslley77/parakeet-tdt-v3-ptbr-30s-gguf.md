# luanweslley77/parakeet-tdt-v3-ptbr-30s-gguf

## Resumen

Parakeet TDT 0.6B v3 pt-BR (TAGARELA) es un modelo de reconocimiento automático del habla (ASR) especializado en portugués de Brasil, publicado en formato GGUF Q8_0 por el usuario luanweslley77. No se trata de un entrenamiento nuevo, sino de una conversión de formato del checkpoint `alexandreacff/parakeet-tdt-v3-ptBR-30s`, que a su vez es un ajuste fino del modelo base Parakeet TDT 0.6B v3 de NVIDIA sobre el conjunto de datos TAGARELA. El resultado es un fichero de 705 MiB que corre íntegramente en CPU a aproximadamente 27 veces tiempo real.

El modelo resuelve un problema concreto: el Parakeet v3 original no acepta un parámetro de idioma y, en enunciados cortos, puede producir inglés fluido por error. Este ajuste fino se entrenó únicamente con portugués, lo que reduce drásticamente ese modo de fallo y mejora la precisión en habla espontánea (un 14 % menos de errores que el modelo base y un 21 % menos que Whisper large-v3-turbo sobre el conjunto de prueba de TAGARELA).

La relevancia práctica reside en su formato: es un GGUF empaquetado específicamente para `transcribe.cpp` y Hex, con metadatos `stt.*` y tensores `enc.blocks.*` / `pred.lstm.*`. No es intercambiable con otros GGUF de Parakeet en portugués publicados en el Hub, que apuntan a `parakeet.cpp`. Con 627 millones de parámetros y licencia CC-BY-4.0, es una opción ligera para transcripción de portugués brasileño en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT 0.6B v3 (variante `tdt-0.6b-v3-ptbr`), tokenizer SPM de 8192 tokens |
| Parametros totales | 627.052.166 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio de 30 s segun el nombre del checkpoint) |
| Tipos de cuantizacion | Q8_0 (fichero publicado); el proceso de conversion parte de F32 |
| Idiomas soportados | Portugues de Brasil (`pt`) unicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (697 tensores: 424 F32, 48 F16, 225 Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer Parakeet TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros. La arquitectura TDT combina un encoder de atención completa con un decodificador transducer que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y acelera la decodificación frente a un transducer convencional. El tokenizer es un SentencePiece de 8192 tokens de vocabulario multilingüe.

El checkpoint subyacente (`alexandreacff/parakeet-tdt-v3-ptBR-30s`) se ajustó sobre el conjunto de datos TAGARELA, un corpus de portugués brasileño de habla espontánea. El autor de esta ficha no realizó reentrenamiento ni ajuste adicional: es una conversión de formato pura desde el fichero `.nemo` original, que es un tar POSIX con configuración, pesos y tokenizer. El conversor lee el `.nemo` directamente sin necesidad de instalar NeMo ni PyTorch con CUDA. La cuantización Q8_0 agrupa 32 pesos por escala en enteros de 8 bits, dejando los tensores pequeños en F32 y los medianos en F16, lo que reduce el tamaño de 2,4 GB a 705 MiB.

## Capacidades

- Transcripción de voz a texto en portugués de Brasil, tanto habla leída como espontánea.
- Manejo de audio de hasta 30 segundos por segmento (según el nombre del checkpoint).
- Inferencia íntegra en CPU a aproximadamente 27 veces tiempo real en un escritorio de 16 núcleos; más rápido aún con Vulkan.
- Formato de salida con números escritos como palabras ("mil e quatrocentos" en lugar de "1.400"), comportamiento nativo del ajuste fino.
- Sin soporte de streaming: el modelo TDT usa atención completa y no expone estado de decodificación incremental.
- Sin soporte de tool calling, agentes, visión ni audio más allá de la transcripción.
- Sin capacidad multilingüe: aunque el tokenizer conserva vocabulario multilingüe, el ajuste se entrenó solo con portugués.

## Casos de uso

- Transcripción de pódcasts y entrevistas en portugués brasileño: el modelo obtiene un 17,96 % de WER en habla espontánea (TAGARELA), el mejor resultado entre los tres modelos comparados, y procesa un clip de 14,2 s en 0,53 s de cómputo en CPU.
- Subtitulado por lotes de archivos de audio en entornos sin GPU: con 705 MiB y soporte de `transcribe.cpp` en CPU, se puede desplegar en servidores modestos o máquinas de desarrollo sin acelerador.
- Dictado y notas de voz en aplicaciones de escritorio: la integración con Hex permite importar el modelo y transcribir con `hex model transcribe audio.wav --language pt`, adecuado para herramientas de productividad personal.
- Preprocesamiento de datos de voz para pipelines de NLP: transcripción de corpus de audio en portugués para alimentar sistemas de búsqueda, análisis de sentimiento o resumen, con la ventaja de que el modelo no deriva a inglés en clips cortos.
- Atención al cliente basada en voz: transcripción de llamadas grabadas en portugués brasileño para su posterior análisis o archivado, con latencia baja y sin dependencia de servicios en la nube.
- Investigación en ASR de bajo resource: reproducción de los resultados publicados (FLEURS pt_br y TAGARELA) con el script `docs/evaluation.md`, útil para comparar variantes de cuantización o ajustes finos sobre la misma base.

## Benchmarks y rendimiento

Datos publicados en la model card, con el mismo audio para los tres modelos, todos en Q8_0 y con la misma compilación de `transcribe-cli`:

| Modelo | FLEURS raw | FLEURS sin lineas con digitos | TAGARELA (espontaneo) | Mediana por clip |
|---|---|---|---|---|
| pt-BR fine-tune (este fichero) | 7,22 % | **2,39 %** | **17,96 %** | 0,66–0,73 s |
| Parakeet v3 original | 6,34 % | 3,76 % | 20,82 % | 0,67–0,76 s |
| Whisper large-v3-turbo | **4,75 %** | 3,42 % | 22,86 % | 4,8–4,9 s |

El WER bruto en FLEURS penaliza a este modelo porque escribe los números como palabras; al eliminar las ocho frases con dígitos, pasa del último al primer puesto (2,39 % frente a 3,76 %). En habla espontánea, el escenario más cercano al dictado real, supera al modelo base y a Whisper. Whisper es el único que formatea dígitos de forma nativa, a costa de 6,5 veces más tiempo por clip. Las muestras son pequeñas: 50 clips de FLEURS y 10 clips de pódcast en TAGARELA.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal; el modelo está pensado para CPU. El fichero Q8_0 ocupa 705 MiB en disco y una cantidad similar en memoria.
- GPU recomendadas: no se especifican; el autor menciona soporte de Vulkan en Hex, que acelera la inferencia respecto a CPU.
- Cabe en cualquier GPU de consumo con más de 1 GB de memoria si se usa la ruta Vulkan; en CPU funciona sin GPU dedicada.
- Opciones de despliegue: `transcribe.cpp` v0.4.2 o superior (`transcribe-cli -q -m ... -l pt audio.wav`) y Hex 3.5.2 verificado (`hex model import`, `hex model check`, `hex model transcribe`). No es compatible con `parakeet.cpp`, `onnx-asr`, CoreML, sherpa-onnx ni whisper.cpp.
- Latencia y throughput: en un escritorio de 16 núcleos, un clip de 14,2 s tarda 0,53 s de cómputo (27× tiempo real según el CLI). La mediana por clip en la evaluación es de 0,66–0,73 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER espontaneo (TAGARELA) | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 pt-BR (este) | 627 M | 30 s | 17,96 % | CC-BY-4.0 | GGUF para transcribe.cpp/Hex |
| Parakeet v3 original | 627 M | 30 s | 20,82 % | no disponible | NeMo / otros |
| Whisper large-v3-turbo | no disponible | 30 s | 22,86 % | no disponible | varios |
| `luizhrocha/parakeet-tdt-0.6b-v3-ptBR-gguf` | 627 M | 30 s | no disponible | no disponible | GGUF para parakeet.cpp (no intercambiable) |

El GGUF de luizhrocha tiene los mismos pesos de base pero metadatos `parakeet.*` y tensores `encoder.layers.*` / `decoder.prediction.*`; `transcribe.cpp` y Hex no lo cargan. La elección del fichero depende del runtime, no del rendimiento.

## Limitaciones y advertencias

- Escribe los números como palabras, lo que infla el WER en corpus con muchos dígitos; requiere normalización inversa de texto como paso posterior si se necesitan cifras.
- Solo portugués de Brasil. Aunque el tokenizer conserva vocabulario multilingüe, la deriva a otros idiomas en clips muy cortos no se ha medido.
- Sin streaming: no hay decodificador incremental; el texto en vivo debe construirse re-transcribiendo una ventana deslizante desde la aplicación.
- Muestras de evaluación pequeñas (50 clips de FLEURS, 10 de TAGARELA), suficientes para indicar una dirección pero no para clasificar modelos con precisión.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de los modelos base y del dataset TAGARELA.
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados en el corpus de ajuste.
- No compatible con `parakeet.cpp` ni con otros runtimes; verificar el contenedor antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/luanweslley77/parakeet-tdt-v3-ptbr-30s-gguf
- Modelo base: https://huggingface.co/alexandreacff/parakeet-tdt-v3-ptBR-30s
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Repositorio Hex: https://github.com/anomalyco/hex
- GGUF alternativo para parakeet.cpp: https://huggingface.co/luizhrocha/parakeet-tdt-0.6b-v3-ptBR-gguf
- Dataset TAGARELA: https://huggingface.co/datasets/freds0/TAGARELA
- Documentacion de evaluacion: `docs/evaluation.md` dentro del repositorio del modelo
