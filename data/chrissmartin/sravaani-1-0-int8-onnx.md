# chrissmartin/sravaani-1.0-int8-onnx

## Resumen

SraVaani-1.0 int8 ONNX es una versión cuantizada a int8 del modelo de reconocimiento automático del habla SraVaani-1.0, desarrollado originalmente por SPIRE Lab y ARTPARK en el Indian Institute of Science (IISc) de Bangalore. Esta variante concreta la publica el usuario chrissmartin y su objetivo es permitir la inferencia en CPU mediante ONNX Runtime, reduciendo a la mitad el consumo de memoria respecto al export en fp32 sin degradar la precisión de forma medible.

El modelo subyacente es un FastConformer con decodificador TDT (Token-and-Duration Transducer), diseñado para 44 lenguas y dialectos de la India además del inglés. El encoder procesa características log-mel de 128 bandas y produce representaciones de 1024 dimensiones con un factor de submuestreo temporal de 8, mientras que el decoder_joint combina un predictor LSTM con la red conjunta para emitir logits sobre 5001 tokens (incluido el blank) y 5 duraciones posibles.

Su relevancia práctica radica en que ofrece reconocimiento de habla multilingüe índica en un paquete de 0,7 GB que corre en CPU con un consumo pico de aproximadamente 1,1 GB y una velocidad de 17 veces el tiempo real en un Apple M1. Esto lo hace viable para despliegues en entornos sin GPU, como servidores modestos o dispositivos de borde, siempre que se acepten las limitaciones de precisión observadas en habla espontánea y ruidosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de hasta 30 s en las pruebas) |
| Tipos de cuantizacion | int8 dinamica de ONNX Runtime sobre MatMul y Gemm (QInt8); existe export fp32 de referencia |
| Idiomas soportados | 44 lenguas y dialectos de la India mas ingles; en la model card se listan ml, en, hi, ta, te, kn, bn, mr, gu, pa, or, as |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder_joint.onnx), tokenizer.model y config.json |

## Arquitectura y entrenamiento

La arquitectura es un FastConformer, variante eficiente del Conformer con atención por bloques, acoplado a un decodificador TDT. El encoder recibe características `feats [B, 128, T]` y `feature_lengths [B]` y devuelve `enc_out [B, 1024, T/8]` junto con las longitudes de salida. El preprocesador log-mel sigue la implementación de NeMo: pre-énfasis de 0,97, n_fft de 512, hop de 160, ventana Hann de 400 muestras, 128 bandas Slaney, logaritmo con guarda de 2⁻²⁴ y normalización por banda. La decodificación es greedy TDT, con una llamada a `decoder_joint` por paso, que integra un predictor LSTM y la red conjunta para producir logits de 5001 tokens (blank en la posición 5000) y 5 duraciones.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta variante es la cuantización dinámica int8 aplicada únicamente a las operaciones MatMul y Gemm del encoder, que reduce el tamaño del encoder a 608 MB y el consumo de memoria a la mitad (de 2,2 GB a 1,1 GB) sin cambios medibles en la tasa de error. El decoder_joint se mantiene en 43 MB sin cuantizar.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en 44 lenguas y dialectos de la India más inglés, con especial cobertura del malabar y del código mezclado malabar-inglés en las pruebas publicadas.
- Manejo de habla espontánea, audio distante y grabaciones ruidosas, aunque con tasas de error elevadas en esos escenarios.
- Procesamiento de audio en fragmentos de hasta 30 segundos en la configuración de pruebas.
- Inferencia en CPU sin GPU mediante ONNX Runtime, con decodificación greedy TDT paso a paso.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento, al tratarse de un modelo puramente de ASR.
- Capacidades multilingües limitadas al conjunto de lenguas índicas e inglés indicado; no se documentan otras lenguas.

## Casos de uso

- Transcripción de audio en servidores sin GPU: el modelo corre en CPU con ONNX Runtime y un pico de 1,1 GB de memoria, lo que permite desplegarlo en máquinas modestas o contenedores con recursos limitados para transcribir reuniones o notas de voz en lenguas índicas.
- Subtitulado y archivado de contenido en lenguas de la India: al cubrir 44 lenguas y dialectos más inglés, resulta adecuado para generar transcripciones de archivos audiovisuales multilingües en procesos por lotes, aceptando la necesidad de revisión humana por las tasas de error en audio difícil.
- Procesamiento de habla espontánea y código mezclado: las pruebas publicadas se centran en malabar y malabar-inglés, por lo que encaja en flujos de atención al cliente o encuestas donde los hablantes alternan lenguas, siempre que se valide la calidad con datos propios.
- Investigación en ASR de bajos recursos: al ser un export ONNX ligero y de licencia MIT, sirve como base para experimentos de cuantización, comparación de decodificadores o evaluación de modelos índicos en entornos académicos.
- Despliegue en dispositivos de borde o entornos aislados: el formato ONNX y el reducido consumo de memoria facilitan la integración en aplicaciones locales que no pueden enviar audio a la nube por privacidad o conectividad.
- Evaluación comparativa de modelos ASR índicos: el repositorio incluye un conjunto de pruebas y métricas frente a IndicConformer, lo que permite reutilizar la metodología para comparar alternativas en condiciones de ruido y habla espontánea.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un Apple M1 de 16 GB, solo CPU, ONNX Runtime 1.24, 8 hilos intra-operación, audio troceado en piezas de como máximo 30 s. Conjunto de prueba: 41 grabaciones reales de habla espontánea en malabar y malabar-inglés (206 minutos), muchas distantes o ruidosas. La referencia es una transcripción en la nube (Fish Audio Transcribe 2 Pro), no verdad de referencia revisada a mano, por lo que las tasas miden discrepancia con ella e incluyen variantes ortográficas.

| Modelo | CER % | WER % | Palabras omitidas % | Veces tiempo real | Memoria pico |
|---|---|---|---|---|---|
| SraVaani-1.0 int8 (este repo) | 47,3 | 66,2 | 20,1 | 17,1 | 1,1 GB |
| SraVaani-1.0 fp32 (export de killbanhar) | 47,3 | 66,0 | 20,1 | 14,7 | 2,2 GB |
| AI4Bharat IndicConformer 600M multilingüe, int8, cabeza CTC malabar | 81,3 | 93,3 | 77,8 | 30,2 | 1,3 GB |
| AI4Bharat IndicConformer solo malabar, int8 | 80,4 | 93,6 | 72,7 | 21,3 | 0,9 GB |

La cuantización no produjo diferencias medibles de precisión y aproximadamente redujo a la mitad la memoria. La velocidad varía según la cantidad de habla de cada grabación (entre 16 y 22 veces el tiempo real según los grupos), porque el decodificador TDT se ejecuta paso a paso.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración publicada, que es de inferencia en CPU; el pico de memoria del proceso es de aproximadamente 1,1 GB con el encoder int8.
- GPU recomendadas: no se documentan; el export está pensado para CPU con ONNX Runtime. No hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: no hay datos publicados; el tamaño del encoder int8 (608 MB) y del decoder_joint (43 MB) sugiere que cabría en GPUs de consumo, pero no se ha validado en la información disponible.
- Opciones de despliegue: ONNX Runtime (probado con la librería Rust `ort` 1.24); el modelo base es de NeMo, por lo que también podría ejecutarse con el stack de NeMo en su versión original, aunque no se documenta en esta ficha.
- Latencia y throughput: 17,1 veces el tiempo real en Apple M1 con 8 hilos intra-operación, con variación de 16 a 22 veces según la densidad de habla; el export fp32 alcanza 14,7 veces el tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER % (prueba de la model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.0 int8 ONNX (este repo) | no disponible | no disponible | 47,3 | MIT | Hugging Face, ONNX |
| SraVaani-1.0 fp32 (killbanhar) | no disponible | no disponible | 47,3 | MIT (modelo base) | Hugging Face, ONNX |
| AI4Bharat IndicConformer 600M multilingüe int8 | 600M | no disponible | 81,3 | no disponible en la información | Hugging Face, int8 |
| AI4Bharat IndicConformer solo malabar int8 | no disponible | no disponible | 80,4 | no disponible en la información | Hugging Face, int8 |

La comparación se limita a los datos de la model card; no se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de ASR.

## Limitaciones y advertencias

- Las tasas de error publicadas son altas en habla espontánea, distante y ruidosa (CER del 47,3 % y WER del 66,2 %), y la referencia no es verdad revisada a mano, sino una transcripción en la nube; deben interpretarse como comparación relativa entre filas, no como valores absolutos.
- El 20,1 % de palabras omitidas en el conjunto de prueba indica riesgo de transcripciones incompletas en audio difícil.
- No se documentan sesgos específicos, pero al entrenarse para lenguas índicas e inglés puede tener un rendimiento desigual entre lenguas y dialectos; la cobertura de 44 lenguas no garantiza calidad homogénea en todas.
- Riesgo de alucinación o de sustituciones léxicas inherente a los modelos ASR, especialmente con ruido y código mezclado.
- La licencia MIT permite uso comercial, pero el crédito del modelo corresponde a los autores originales (SPIRE Lab y ARTPARK, IISc Bangalore); esta variante solo añade la cuantización.
- El decoder TDT se ejecuta paso a paso, por lo que la latencia depende de la cantidad de habla y no solo de la duración del audio.
- No hay datos sobre el volumen ni la composición del entrenamiento, lo que limita la evaluación de riesgos de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación comunitaria.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/chrissmartin/sravaani-1.0-int8-onnx
- Modelo original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Paper del modelo original: https://arxiv.org/abs/2608.08235
- Export fp32 ONNX de partida: https://huggingface.co/killbanhar/sravaani-onnx
