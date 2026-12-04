# BitMap4/whose-hindi-asr-m3-finetuned

## Resumen

Los modelos `whose-hindi-asr-m3-finetuned` son dos ajustes finos del modelo M3, un sistema de reconocimiento automático del habla (ASR) de arquitectura Conformer con cabezas híbridas CTC y RNN-T, desarrollado originalmente por AI4Bharat en el marco del paper LAHAJA (Javed et al., Interspeech 2024). Los ajustes los publica BitMap4 como parte del proyecto "Whose Hindi Does ASR Hear?" de Abhyudit Singh y Archit Choudhary (IIIT Hyderabad), cuyo objetivo es medir si exponer al modelo a las lenguas maternas de hablantes no nativos mejora su transcripción del hindi con acento.

El repositorio contiene dos variantes con el mismo presupuesto de datos (140 horas adicionales en un epoch): un modelo de exposición entrenado con 20 horas de hindi de IndicVoices más 20 horas de cada una de seis lenguas indias (asamés, bengalí, odia, nepalí, bodo y tamil) transcritas en devanagari, y un modelo de control entrenado con 20 horas de hindi más 120 horas adicionales de hindi. La comparación entre ambos aísla el efecto de la exposición multilingüe frente a la mera cantidad de datos en hindi.

Es relevante porque aborda un problema poco estudiado en ASR de bajos recursos: el hindi hablado por no nativos, donde el acento degrada la precisión de los sistemas entrenados con habla nativa. El modelo no se distribuye como checkpoint autónomo, sino como un state dict fp16 de PyTorch que debe cargarse sobre el checkpoint M3 original de NeMo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer híbrido CTC/RNN-T (`EncDecHybridRNNTCTCBPEModel` de NeMo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR, ventana de audio no especificada) |
| Tipos de cuantización | fp16 (formato de publicación); cuantizaciones adicionales no disponibles |
| Idiomas soportados | hindi (hi); el modelo de exposición se entrena con datos de asamés, bengalí, odia, nepalí, bodo y tamil |
| Licencia | other (sujeta a los términos de los releases de LAHAJA/M3 e IndicVoices, CC BY 4.0) |
| Formato de pesos | state dict de PyTorch en fp16 (`.pt`), compatible con NeMo 1.23 |

## Arquitectura y entrenamiento

La base es M3, un Conformer con decodificación híbrida CTC y RNN-T sobre tokenizador BPE, implementado en NeMo 1.23. Los pesos publicados no son un modelo completo: son state dicts fp16 que sustituyen los pesos del checkpoint `m3.nemo` de la release de LAHAJA, por lo que heredan la arquitectura, el tokenizador y el vocabulario del original.

El entrenamiento consiste en un epoch adicional sobre M3 con dos recetas distintas. La variante de exposición añade 20 horas de hindi de IndicVoices y 20 horas de cada una de seis lenguas indias (asamés, bengalí, odia, nepalí, bodo y tamil), con las transcripciones convertidas a devanagari para compartir el espacio de escritura con el hindi. La variante de control recibe las mismas 20 horas de hindi más 120 horas adicionales de hindi, de modo que la diferencia entre ambas mide el efecto de la diversidad lingüística frente al volumen de datos en la lengua objetivo. No se documentan en la información disponible detalles sobre RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento automático del habla en hindi, incluido habla con acento no nativo.
- Decodificación híbrida CTC y RNN-T, lo que permite elegir la cabeza de decodificación en inferencia.
- Transcripción de audio con salida en escritura devanagari.
- Robustez potencial frente a acentos de hablantes cuya lengua materna es asamés, bengalí, odia, nepalí, bodo o tamil (objetivo del modelo de exposición; el efecto se evalúa en el informe del repositorio).
- No se documentan soporte de tool calling, capacidades de agente, visión, audio multimodal ni modo de razonamiento.

## Casos de uso

- Evaluación de sesgo acentual en ASR: el par exposición/control permite medir de forma controlada si la exposición multilingüe reduce la tasa de error en habla no nativa, útil para investigadores que estudien equidad en sistemas de voz.
- Transcripción de entrevistas y corpus de habla india: el modelo decodifica audio en hindi con salida en devanagari, adecuado para digitalizar grabaciones de campo en proyectos lingüísticos.
- Subtitulado de contenido en hindi con hablantes diversos: la variante de exposición está pensada para hablantes cuya lengua materna no es el hindi, frecuente en medios panindios.
- Investigación en transferencia entre lenguas: sirve como punto de partida para experimentos sobre cuánto ayuda el multilingüismo a una lengua objetivo concreta.
- Reproducción de resultados académicos: el repositorio incluye el comando de decodificación (`python -m salproj.tta.finetune decode`) para replicar la evaluación sobre LAHAJA.
- Base para ajustes finos posteriores en ASR de lenguas indias: al ser un state dict sobre NeMo, se integra en pipelines existentes de entrenamiento con NeMo 1.23.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe del repositorio de GitHub para los resultados de evaluación sobre LAHAJA.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un Conformer de ASR y publicarse en fp16, el consumo es muy inferior al de un LLM de tamaño comparable, pero no se especifica la cifra.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí para inferencia en fp16 dado el tamaño típico de los modelos Conformer de ASR, aunque no se confirma en la documentación.
- Opciones de despliegue: NeMo 1.23 (carga mediante `salproj.tta.models` y `EncDecHybridRNNTCTCBPEModel`); no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| whose-hindi-asr-m3-finetuned (exposure/control) | Conformer híbrido CTC/RNN-T | hindi (+6 lenguas en entrenamiento) | other | state dict fp16 | Ajuste fino sobre M3; foco en acento no nativo |
| M3 (LAHAJA, AI4Bharat) | Conformer híbrido CTC/RNN-T | hindi | según release LAHAJA | `.nemo` | Modelo base del que derivan estos pesos |
| Otros ASR de hindi en NeMo | no disponible | hindi | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de cifras de rendimiento comparadas en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar el checkpoint M3 de LAHAJA y sustituir sus pesos; sin ese paso no funciona.
- Dependencia estricta de NeMo 1.23 y del código del repositorio (`salproj`), lo que limita la portabilidad.
- Solo cubre hindi; no se documenta comportamiento en otras lenguas pese a los datos de entrenamiento multilingües.
- Licencia "other" sujeta a los términos de LAHAJA/M3 e IndicVoices (CC BY 4.0); es necesario revisar ambas licencias antes de un uso comercial.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente con audio ruidoso o acentos no representados en los datos.
- Sin métricas publicadas en la model card: el rendimiento real debe verificarse contra el informe del repositorio.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El efecto de la exposición multilingüe es una hipótesis en evaluación, no un resultado confirmado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BitMap4/whose-hindi-asr-m3-finetuned
- Repositorio del proyecto: https://github.com/bitmap4/whose-hindi-asr
- Paper LAHAJA (Javed et al., Interspeech 2024): referencia citada en la model card, sin URL directa en la información disponible.
