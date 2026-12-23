# j-karthic/SraVaani-1.5-CoreML

## Resumen

SraVaani-1.5-CoreML es una conversión no oficial a Core ML de SraVaani 1.5, un modelo de reconocimiento automático del habla (ASR) FastConformer de aproximadamente 458 millones de parámetros desarrollado por ARTPARK-IISc. Esta conversión, publicada por el usuario j-karthic, empaqueta el encoder y el decodificador TDT (Token-and-Duration Transducer) en formatos `.mlpackage` para inferencia en dispositivo en plataformas Apple (macOS 14 o superior, con Apple Silicon recomendado).

El modelo original está orientado a lenguas índicas y cubre 24 idiomas, entre ellos hindi, kannada, malayalam, telugu, tamil, bengala, guyaratí, panyabí, urdu y sánscrito, además de inglés. La conversión ofrece variantes en FP16 e INT8 de encoder y decodificador, scripts de cuantización post-entrenamiento, utilidades de medición de RAM y un script de inferencia de extremo a extremo, lo que permite ejecutar transcripción de voz localmente sin depender de servicios en la nube.

Su relevancia actual radica en que facilita el despliegue de ASR multilingüe índico en hardware de consumo Apple, con reducciones de memoria significativas gracias a la cuantización INT8 (el encoder pasa de unos 806 MB en FP16 a unos 404 MB en INT8, y la memoria de pesos en Neural Engine cae de 824 MB a 427 MB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parámetros totales | ~458 millones (modelo original) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 1 x 128 x 1600 frames mel (aproximadamente 16 segundos por ventana; audio más largo se procesa en ventanas sucesivas) |
| Tipos de cuantización | FP16 e INT8 (cuantización post-entrenamiento de pesos; activaciones en coma flotante) |
| Idiomas soportados | 24: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr, mai, kok, brx, doi, mni, sat, sd, ur, ks |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlpackage` (encoder y decodificador, en FP16 e INT8); también incluye `preproc.pt`, `tokenizer.model` y `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un FastConformer de aproximadamente 458 millones de parámetros con decodificador TDT, una variante de los transducers que predice conjuntamente tokens y duraciones. La conversión a Core ML separa el modelo en dos paquetes: un encoder que acepta una ventana fija de 1 x 128 x 1600 frames mel más una longitud entera de 32 bits, y un decodificador TDT que se ejecuta paso a paso de forma greedy. El encoder usa por defecto las unidades de cómputo de Core ML, mientras que el decodificador se ejecuta en CPU debido a la naturaleza secuencial de la decodificación greedy.

El entrenamiento del modelo original, los datos utilizados (los conjuntos Vaani, Vaani-transcription-part y Vaani-Benchmark-V1.0 de ARTPARK-IISc), las técnicas de ajuste y la evaluación pertenecen a los autores originales y se documentan en la model card de ARTPARK-IISc/SraVaani-1.5. Esta conversión no aporta información sobre el proceso de entrenamiento. Como innovación técnica de la conversión destaca la cuantización INT8 de pesos con activaciones en coma flotante, que reduce el tamaño del encoder a la mitad y disminuye el uso de memoria en Neural Engine, además de la segmentación automática de audio largo en ventanas de 1600 frames.

## Capacidades

- Reconocimiento automático del habla (ASR) en 24 idiomas índicos e inglés.
- Transcripción de audio con remuestreo a 16 kHz incluido en el script de ejemplo.
- Procesamiento de audio de más de 16 segundos mediante ventanas sucesivas de 1600 frames decodificadas como una única secuencia.
- Decodificación TDT greedy con predicción conjunta de tokens y duraciones.
- Inferencia local en dispositivo en Apple Silicon mediante Core ML (Neural Engine, GPU o CPU).
- Ejecución por lotes de varios archivos de audio en una sola invocación del script.
- Soporte de lectura de WAV PCM de 16 bits con la biblioteca estándar y de FLAC, OGG y otros formatos mediante `soundfile`.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción local de reuniones y notas de voz en macOS: el script `example_coreml_inference.py` permite transcribir archivos de audio sin conexión, procesando grabaciones largas por ventanas de 16 segundos y manteniendo la privacidad al no enviar audio a servidores externos.
- Subtitulado de contenido en lenguas índicas: el soporte de 24 idiomas (hindi, tamil, telugu, bengala, urdu, etc.) permite generar transcripciones para vídeos y pódcasts regionales en un Mac, con la variante INT8 para reducir el consumo de memoria.
- Aplicaciones de accesibilidad en Apple: integración en apps de macOS que conviertan voz en texto para usuarios con discapacidad auditiva, aprovechando la ejecución en Neural Engine y el bajo consumo del encoder INT8 (427 MB de pesos en Neural Engine).
- Archivado y búsqueda de audio histórico: transcripción por lotes de colecciones de grabaciones (el script acepta varios archivos en una ejecución) para indexar y buscar contenido hablado en hindi, kannada, malayalam u otros idiomas cubiertos.
- Prototipado de pipelines ASR sin GPU dedicada: investigadores que necesiten evaluar ASR índico en un portátil Apple pueden usar los paquetes Core ML y los scripts de comparación de WER (`benchmark_wer.py`, `compare_encoder_int8.py`) para medir calidad frente a la versión TorchScript original.
- Evaluación de cuantización en producción: los scripts `measure_encoder_ram.py`, `measure_decoder_ram.py` y `compare_decoder_int8.py` permiten medir el impacto en memoria y calidad de FP16 frente a INT8 antes de elegir la variante de despliegue.
- Transcripción en entornos con restricciones de memoria: la variante INT8 del encoder reduce el footprint del proceso de 1143 MB a 739 MB y el pico de carga de 1100 MB a 574 MB, lo que facilita su uso en Macs con menos RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `wer_results.json` y `wer_results_int8.json` con cifras de WER de las ejecuciones FP16 e INT8, pero los valores concretos no aparecen en la model card proporcionada. Tampoco se detallan métricas de latencia o throughput.

## Requisitos de hardware

- macOS 14 o superior; Apple Silicon recomendado.
- Python 3.11 con `coremltools`, `torch`, `numpy`, `sentencepiece` y `soundfile`.
- Encoder FP16: aproximadamente 806 MB; encoder INT8: aproximadamente 404 MB.
- Decodificador FP16: aproximadamente 48 MB; decodificador INT8: aproximadamente 24 MB.
- Memoria de pesos en Neural Engine con encoder FP16: 824 MB; con encoder INT8: 427 MB.
- Footprint de proceso más memoria de Neural Engine: 1143 MB (FP16) frente a 739 MB (INT8); pico de carga: 1100 MB frente a 574 MB.
- En inferencia solo CPU, ambos encoders mapean un programa BNNS compilado de 805 MB porque la ruta CPU desquantiza los pesos INT8 a FP16.
- El decodificador INT8 en CPU aumenta el footprint nativo de Core ML de 38,8 MB (FP16) a 109,4 MB (INT8) por copias extra de los pesos expandidos.
- Despliegue mediante Core ML (`.mlpackage`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo ASR y no de un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SraVaani-1.5-CoreML (esta conversión) | ~458 M | Ventana fija de 1600 frames mel (~16 s) | 24 (índicos + inglés) | MIT | Core ML `.mlpackage` (FP16/INT8) |
| SraVaani 1.5 (original, ARTPARK-IISc) | ~458 M | Ventana fija de 1600 frames mel | 24 (índicos + inglés) | no disponible en la información proporcionada | TorchScript / PyTorch |
| Otras alternativas ASR índicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo original ARTPARK-IISc/SraVaani-1.5, del que esta conversión hereda arquitectura, parámetros e idiomas. No se dispone de datos de benchmarks comparativos con otros sistemas ASR en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el mantenimiento y la corrección de errores dependen de j-karthic, no de los autores originales.
- La información sobre entrenamiento, sesgos y limitaciones del modelo original debe consultarse en la model card de ARTPARK-IISc/SraVaani-1.5; no se reproduce aquí.
- Ventana de contexto fija de 1600 frames mel: el audio largo requiere segmentación en ventanas sucesivas, lo que puede introducir errores en las fronteras.
- El decodificador se ejecuta en CPU por la naturaleza secuencial de la decodificación TDT greedy, lo que limita el aprovechamiento de Neural Engine en esa fase.
- La cuantización INT8 del decodificador aumenta el footprint en CPU (de 38,8 MB a 109,4 MB) por copias extra de pesos expandidos, aunque reduzca el tamaño del paquete.
- En inferencia solo CPU, la ventaja de memoria del encoder INT8 desaparece porque se mapea un programa BNNS de 805 MB en ambos casos.
- El benchmark de WER incluye un script de restricción de idioma para urdu (`language_restriction.py`), lo que sugiere posibles confusiones entre idiomas relacionados.
- Riesgo de alucinación y calidad en audio ruidoso: no se documentan métricas específicas en la información disponible.
- La licencia MIT del repositorio de conversión no necesariamente cubre los términos del modelo original; conviene verificar la licencia de ARTPARK-IISc/SraVaani-1.5 antes de uso comercial.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/j-karthic/SraVaani-1.5-CoreML
- Modelo original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- README original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5/blob/main/README.md
- Paper referenciado: arxiv:2608.08235
- Datasets: ARTPARK-IISc/Vaani, ARTPARK-IISc/Vaani-transcription-part, ARTPARK-IISc/Vaani-Benchmark-V1.0
