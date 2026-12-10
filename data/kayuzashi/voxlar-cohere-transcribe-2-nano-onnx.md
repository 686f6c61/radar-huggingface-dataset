# Kayuzashi/voxlar-cohere-transcribe-2-nano-onnx

## Resumen

Voxlar Cohere Transcribe 2 Nano ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs. El modelo base cuenta con 450 millones de parámetros y soporta 14 idiomas. Esta versión concreta, publicada por el usuario Kayuzashi, es un espejo sin modificaciones de los ficheros de texto de la conversión ONNX realizada por whisperian, con un codificador cuantizado a 4 bits y un decodificador a 8 bits, pensada para su integración en el cliente Voxlar.

La relevancia de esta ficha radica en que empaqueta un modelo ASR multilingüe en un tamaño muy reducido (284 MB de descarga, 490 MB descomprimido) y lo ejecuta sobre CPU de portátil mediante onnxruntime, sin necesidad de GPU. Los pesos externos se distribuyen como ficheros `.data.bsgz` (bytes mezclados y comprimidos con gzip), y el `config.json` incluye un bloque `onnx_bundle.files` con tamaños empaquetado/restaurado y SHA-256 de cada fichero para verificación de integridad.

El modelo resuelve el problema de la transcripción de voz multilingüe en entornos con recursos limitados, ofreciendo una alternativa ligera a modelos ASR de mayor tamaño como Parakeet TDT 0.6B v3. Su licencia Apache 2.0 facilita el uso comercial, aunque el autor original (Cohere Labs), el conversor (whisperian) y el autor del decodificador (Masterx) no respaldan esta distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo ASR (cohere_asr_v2) convertido a ONNX; codificador cuantizado a 4 bits y decodificador a 8 bits |
| Parámetros totales | 450M (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Codificador 4 bits, decodificador 8 bits |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos en ficheros `.data.bsgz` (bytes mezclados y gzip); tamaño de descarga 284 MB, 490 MB descomprimido |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano más allá de su identificador de arquitectura `cohere_asr_v2` y su naturaleza de modelo de reconocimiento automático del habla. Se sabe que el modelo original tiene 450M parámetros y cubre 14 idiomas. La conversión ONNX aplica cuantización mixta: 4 bits en el codificador y 8 bits en el decodificador, lo que reduce drásticamente el tamaño y permite inferencia en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El empaquetado de pesos externos mediante mezcla de bytes y gzip, con verificación SHA-256 declarada en `config.json`, es una decisión de ingeniería del conversor (whisperian) para el cliente Voxlar, no una característica del modelo original.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución sobre CPU mediante onnxruntime, sin requerir GPU.
- Manejo de acentos diversos: los tests del autor reportan 13,0 % de tasa de error en inglés con acentos frente a 20,8 % de Parakeet TDT 0.6B v3.
- Inferencia rápida en portátil: 0,51 s para transcribir 11 s de audio en un i7-11800H con 8 hilos.
- Verificación de integridad de ficheros mediante SHA-256 declarado en el bundle ONNX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en portátil: el modelo permite convertir audio de reuniones a texto directamente en CPU, sin GPU ni servicios en la nube, gracias a su tamaño de 490 MB descomprimido y su velocidad de 0,51 s por cada 11 s de audio.
- Subtitulado multilingüe de contenido audiovisual: con soporte para 14 idiomas, se puede integrar en pipelines de generación de subtítulos para vídeos en inglés, español, francés, alemán, japonés o chino, entre otros.
- Aplicaciones de dictado offline: al ejecutarse con onnxruntime en CPU, encaja en herramientas de escritorio de dictado por voz que deben funcionar sin conexión y con requisitos de privacidad estrictos.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: el bajo consumo de recursos permite transcribir grandes volúmenes de audio en infraestructura CPU convencional.
- Integración en el cliente Voxlar: el modelo está empaquetado específicamente para que Voxlar lo descargue fijado a un commit y verifique cada SHA-256, lo que facilita su uso como componente ASR dentro de esa aplicación.
- Transcripción de audio con acentos diversos: los resultados de error reportados en inglés acentuado (13,0 %) lo hacen adecuado para aplicaciones que deben manejar hablantes no nativos o variedades regionales.
- Prototipado rápido de funcionalidades ASR: su reducido tamaño y licencia Apache 2.0 permiten incorporarlo en prototipos y pruebas de concepto sin coste de licencia ni infraestructura especializada.

## Benchmarks y rendimiento

Los tests del autor se ejecutaron en un procesador de portátil (i7-11800H, 8 hilos) sobre clips de dominio público de VoxPopuli. Menor es mejor.

| Prueba | Word error rate (este modelo) | Parakeet TDT 0.6B v3 (Redux) |
|---|---|---|
| Inglés con acentos (100 clips, 14 acentos) | 13,0 % | 20,8 % |
| Inglés (100 clips) | 7,7 % | 6,7 % |
| Francés (100 clips) | 7,6 % | 7,3 % |
| Tiempo de transcripción de 11 s de habla | 0,51 s | 0,63 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU mediante onnxruntime. El tamaño descomprimido es de 490 MB.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU compatible con onnxruntime podría usarse, pero no se documenta.
- ¿Cabe en GPU de consumo? No aplica al tratarse de un modelo orientado a CPU; en cualquier caso, su tamaño permitiría cargarlo en cualquier GPU de consumo con suficiente memoria libre.
- Opciones de despliegue: onnxruntime (librería declarada); el autor menciona el cliente Voxlar como consumidor principal. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,51 s para transcribir 11 s de audio en un i7-11800H con 8 hilos (frente a 0,63 s de Parakeet TDT 0.6B v3 en la misma prueba).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Word error rate (inglés con acentos) | Licencia | Formato |
|---|---|---|---|---|---|
| Voxlar Cohere Transcribe 2 Nano ONNX | 450M | 14 | 13,0 % | Apache 2.0 | ONNX (4 bits encoder, 8 bits decoder) |
| Parakeet TDT 0.6B v3 (Redux) | 600M | No disponible | 20,8 % | No disponible | No disponible |
| Cohere Transcribe 2.0 Nano (original) | 450M | 14 | No disponible | Apache 2.0 | No disponible |

La comparativa se limita a los datos aportados por el autor. Parakeet TDT 0.6B v3 muestra mejor word error rate en inglés estándar (6,7 % frente a 7,7 %) y en francés (7,3 % frente a 7,6 %), pero peor rendimiento en inglés con acentos y mayor latencia en la prueba de transcripción. No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es un espejo sin modificaciones de una conversión de terceros; ni Cohere, ni whisperian, ni Masterx respaldan esta distribución concreta.
- La cuantización a 4 bits del codificador y 8 bits del decodificador puede degradar la precisión frente al modelo original en algunos idiomas o condiciones de audio; no se aportan métricas por idioma más allá de inglés y francés.
- Los benchmarks se limitan a 100 clips por prueba en inglés y francés; no hay datos publicados para el resto de los 12 idiomas restantes.
- No se documenta la longitud de contexto ni el manejo de audios largos; el tiempo de transcripción reportado corresponde a clips de 11 s.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o acentos no cubiertos por los tests.
- El formato de pesos externos `.data.bsgz` requiere el proceso de restauración descrito en `config.json`; no es un ONNX estándar cargable directamente por cualquier runtime sin ese paso.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero NOTICE para conocer las atribuciones y condiciones de las partes implicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kayuzashi/voxlar-cohere-transcribe-2-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión ONNX original de whisperian: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx/tree/0f160e8363f4febc59b4d8524a12239995f25b5f
- Licencia Apache 2.0: https://huggingface.co/Kayuzashi/voxlar-cohere-transcribe-2-nano-onnx/blob/main/LICENSE
- Fichero NOTICE: https://huggingface.co/Kayuzashi/voxlar-cohere-transcribe-2-nano-onnx/blob/main/NOTICE
