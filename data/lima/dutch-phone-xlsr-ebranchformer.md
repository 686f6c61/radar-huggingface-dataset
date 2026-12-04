# lima/dutch-phone-xlsr-ebranchformer

## Resumen

El modelo `lima/dutch-phone-xlsr-ebranchformer` es un sistema de reconocimiento fonético del neerlandés (phone recognition) desarrollado por el autor "lima" en el marco del IDLab de la Universidad de Gante (imec), y presentado en el artículo "Representation Quality Dominates Label Quality in Phone Recognition with Self-Supervised Speech Features" (Hammami y Demuynck, IEEE SLT 2026). Se trata del sistema S3 del citado trabajo, que combina un frontend auto-supervisado XLS-R 300M de Facebook con un encoder E-Branchformer de 12 bloques y un decodificador Transformer bajo un esquema híbrido CTC/Attention en ESPnet2.

El modelo no transcribe ortografía, sino fonemas: emite secuencias de símbolos del inventario YAPA de 46 teléfonos, lo que lo hace útil para tareas de fonética computacional, análisis de pronunciación y evaluación de sistemas de síntesis o de reconocimiento de habla. Resuelve el problema de la anotación fonética en neerlandés a bajo coste, ya que se entrena con 225 horas de CGN auto-etiquetadas (sin transcripción manual) y aun así supera a sistemas entrenados con etiquetas manuales.

Su relevancia actual radica en la tesis del artículo: la calidad de la representación auto-supervisada domina sobre la calidad de las etiquetas, de modo que un fine-tuning completo sobre datos auto-etiquetados puede batir a sistemas con supervisión manual. El modelo está publicado con licencia CC BY 4.0 y un tamaño de repositorio de 1,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLS-R 300M (frontend SSL congelado) + encoder E-Branchformer (12 bloques, 256 dim, 8 cabezas, FFN macaron, posición relativa, inter-CTC en bloques 6 y 9) + decodificador Transformer (6 bloques, FFN 2048, 8 cabezas); objetivo híbrido CTC/Attention |
| Parámetros totales | Aproximadamente 329 M entrenables (24 capas XLS-R + downstream) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de voz por segmentos, no de contexto largo) |
| Tipos de cuantización | No disponible (checkpoint ESPnet2 en `.pth`; no se documentan cuantizaciones) |
| Idiomas soportados | Neerlandés (`nl`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoint ESPnet2 `.pth` (`valid.acc.ave_5best.pth`, ~1,36 GB); no es un modelo `transformers` |

## Arquitectura y entrenamiento

El sistema parte de XLS-R 300M (`xls_r_300m`) como frontend auto-supervisado de S3PRL, con extracción de características multicapa. Sobre él se aplica una proyección lineal de 1024 a 256 dimensiones y un encoder E-Branchformer de 12 bloques con atención de 8 cabezas, FFN tipo macaron y codificación posicional relativa, con salidas inter-CTC en los bloques 6 y 9. El decodificador es un Transformer de 6 bloques con FFN de 2048 y 8 cabezas. El objetivo de entrenamiento es híbrido CTC/Attention con peso CTC de 0,5, inter-CTC de 0,2 y label smoothing de 0,1.

El entrenamiento se realiza mediante fine-tuning completo (las 24 capas de XLS-R más el downstream, ~329 M parámetros entrenables) sobre 225 horas del corpus CGN con etiquetado automático (`train_auto`), con partición disjunta por hablante y warm start desde un XLS-R S1 congelado. El vocabulario de salida son 46 teléfonos YAPA más `<blank>`, `<unk>` y `<sos/eos>`. La decodificación usa búsqueda por haz conjunta (beam 20, peso CTC 0,4, peso LM 0,2, penalización de longitud 0,1) con un modelo de lenguaje LSTM fonético de 2 capas × 512 unidades entrenado una vez y mantenido fijo.

## Capacidades

- Reconocimiento fonético del neerlandés: emite secuencias de símbolos YAPA separados por espacios (46 teléfonos), sensibles a mayúsculas y minúsculas (por ejemplo `A/A~`, `O^`, `@`).
- Fonética computacional: permite analizar la pronunciación a nivel de teléfono, no de ortografía.
- Robustez ante hablantes atípicos: el artículo reporta mejoras de hasta −9,3 puntos porcentuales de PER en niños no nativos del conjunto JASMIN.
- Evaluación de sistemas: útil como referencia para medir calidad de síntesis de voz, reconocimiento o alineamiento fonético.
- Decodificación con LM fonético opcional (LSTM de 2 capas × 512) para mejorar la coherencia de las secuencias.
- Inferencia en CPU o GPU única mediante ESPnet2 (`--ngpu 0` para CPU; no soporta más de una GPU).
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del reconocimiento, ni generación de texto libre.

## Casos de uso

- Investigación en fonética computacional: el modelo permite obtener transcripciones telefónicas automáticas del neerlandés sobre corpus de habla para estudios de variación fonética, sin necesidad de anotación manual.
- Evaluación de sistemas de síntesis de voz (TTS): comparar la salida acústica de un TTS con la secuencia telefónica esperada para medir inteligibilidad y errores de pronunciación.
- Análisis de pronunciación de aprendices: al ser robusto ante hablantes no nativos (mejora de hasta −9,3 pp en niños no nativos de JASMIN), sirve para detectar desviaciones fonéticas en aprendices de neerlandés.
- Alineamiento y anotación de corpus: generar etiquetas telefónicas automáticas para corpus de habla neerlandesa que luego se usen en entrenamiento de otros sistemas (el propio modelo se entrenó con CGN auto-etiquetado).
- Reconocimiento de habla con salida fonética: integrar el modelo como frontend fonético en pipelines de ASR o de reconocimiento de palabras clave cuando se necesita una representación intermedia interpretable.
- Evaluación de calidad de grabaciones: medir la tasa de error telefónico (PER) de distintas condiciones acústicas o micrófonos sobre un mismo conjunto de referencia.
- Docencia y herramientas lingüísticas: transcripción telefónica de material de neerlandés para análisis lingüístico o para la creación de recursos didácticos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (PER %, menor es mejor; no verificados):

| Conjunto de test | PER (%) |
|---|---|
| CGN-Manual (34 h, emparejado) | 12,24 |
| CGN-Auto (34 h, emparejado) | 5,55 |
| CoGeN (Flandes, fuera de dominio) | 8,51 |
| JASMIN (hablantes diversos) | 13,41 |
| Media de las cuatro condiciones | 9,93 |

El autor indica que la media de 9,93 % es la mejor de todos los sistemas del artículo y que las ganancias son mayores en hablantes atípicos (hasta −9,3 pp en niños no nativos de JASMIN). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ASR ocupa ~1,36 GB y el LM fonético es adicional, por lo que el modelo completo cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con suficiente memoria para cargar el checkpoint; el autor solo documenta ejecución con una GPU (`--ngpu 1`) o en CPU (`--ngpu 0`).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, dado el tamaño del checkpoint; no confirmado con medidas.
- Opciones de despliegue: ESPnet2 (`espnet2.bin.asr_inference`) con S3PRL; no es compatible con `transformers` (`AutoModel.from_pretrained` no aplica), ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Versiones probadas: Python 3.10.20, torch/torchaudio 2.8.0 (CUDA 12.8), espnet 202511, s3prl 0.4.18, transformers 5.0.0, huggingface_hub 1.3.5, kaldiio 2.18.1, soundfile 0.14.0, numpy 2.2.6.

## Comparativa con modelos similares

No se dispone de datos de otros sistemas de reconocimiento fonético del neerlandés en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio artículo compara este sistema S3 con otros sistemas del mismo trabajo (S1, S2 y variantes), y el autor afirma que la media de PER de 9,93 % es la mejor de todos ellos. No se han publicado comparaciones con modelos externos en la información disponible.

| Modelo | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| lima/dutch-phone-xlsr-ebranchformer | Reconocimiento fonético (YAPA, 46 teléfonos) | Neerlandés | CC BY 4.0 | Hugging Face (ESPnet2) |
| Otros sistemas del artículo (S1, S2) | Reconocimiento fonético | Neerlandés | No disponible | No disponible |
| Modelos ASR neerlandeses de propósito general | Transcripción ortográfica | Neerlandés | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo emite fonemas YAPA, no ortografía ni IPA; no debe usarse para transcripción de texto.
- Solo cubre neerlandés; no se documenta soporte multilingüe.
- No es un modelo `transformers`: requiere ESPnet2 y S3PRL, lo que limita su integración en pipelines habituales de Hugging Face.
- La decodificación solo admite una GPU; `--ngpu > 1` no está soportado.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- Riesgo de errores en hablantes muy alejados del dominio de entrenamiento (CGN), aunque el modelo se evaluó en CoGeN y JASMIN con resultados razonables.
- No se documentan sesgos demográficos específicos; el entrenamiento con CGN auto-etiquetado puede heredar los sesgos del etiquetador automático.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de origen (CGN) y del modelo base XLS-R.
- El repositorio tiene pocas descargas (25) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lima/dutch-phone-xlsr-ebranchformer
- Modelo base XLS-R 300M: https://huggingface.co/facebook/xlsr-300m
- Artículo de referencia: "Representation Quality Dominates Label Quality in Phone Recognition with Self-Supervised Speech Features" (Hammami y Demuynck, IDLab, Ghent University – imec; IEEE SLT 2026); no se proporciona URL directa en la información disponible.
- ESPnet: https://github.com/espnet/espnet
- S3PRL: https://github.com/s3prl/s3prl
- Corpus CGN: no se proporciona URL en la información disponible.
