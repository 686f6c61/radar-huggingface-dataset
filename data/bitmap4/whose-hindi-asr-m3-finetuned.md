# BitMap4/whose-hindi-asr-m3-finetuned

## Resumen

`BitMap4/whose-hindi-asr-m3-finetuned` es un conjunto de dos checkpoints de reconocimiento automático del habla (ASR) en hindi, obtenidos mediante ajuste fino de M3, el modelo híbrido Conformer CTC/RNN-T publicado en el artículo LAHAJA (Javed et al., Interspeech 2024) por AI4Bharat. El autor del repositorio es BitMap4, y los pesos provienen del proyecto "Whose Hindi Does ASR Hear?" de Abhyudit Singh y Archit Choudhary (IIIT Hyderabad). El objetivo experimental es medir si la exposición a las lenguas maternas de hablantes no nativos mejora el reconocimiento de hindi con acento.

El repositorio no contiene un modelo nuevo entrenado desde cero, sino dos variantes de un mismo ajuste fino de una época sobre M3: la variante `exposure` entrena con 20 horas de IndicVoices Hindi más 20 horas de cada una de seis lenguas índicas adicionales (assamés, bengalí, oriya, nepalí, bodo y tamil) con transcripciones transliteradas a devanagari; la variante `control` recibe las mismas 20 horas de hindi más 120 horas adicionales de hindi. Ambas se comparan sobre el benchmark LAHAJA de habla con acento.

La relevancia es metodológica: el modelo sirve para estudiar el efecto de la exposición multilingüe en ASR de una lengua con acentos no nativos, no como un modelo de producción general. El tamaño del repositorio es de 0,5 GB y la licencia es "other", heredada de los pesos originales de M3 e IndicVoices.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido CTC/RNN-T (`EncDecHybridRNNTCTCBPEModel` de NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp16) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | other (sujeta a los términos de M3 de AI4Bharat e IndicVoices CC BY 4.0) |
| Formato de pesos | state dict de PyTorch en fp16 (`model_fp16.pt`) |
| Version de framework | NeMo 1.23 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es M3, un modelo Conformer con cabezas híbridas CTC y RNN-T sobre unidades BPE, implementado en NeMo como `EncDecHybridRNNTCTCBPEModel`. No se trata de un transformer decoder-only ni de un modelo de lenguaje: es un encoder de audio con decodificación conjunta, diseñado específicamente para ASR. El repositorio no documenta el número de parámetros ni la composición completa del corpus original de M3.

El ajuste fino realizado por los autores consiste en una única época sobre M3. La variante `exposure` emplea 20 horas de IndicVoices Hindi y 20 horas de cada una de seis lenguas índicas (assamés, bengalí, oriya, nepalí, bodo y tamil), con las transcripciones convertidas a devanagari. La variante `control` emplea las mismas 20 horas de hindi más 120 horas adicionales de IndicVoices Hindi. El diseño experimental aísla así el efecto de la diversidad lingüística frente al volumen de datos en hindi. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en hindi, incluyendo habla con acento no nativo (el caso de evaluación principal es LAHAJA).
- Decodificación híbrida: dispone de cabezas CTC y RNN-T, lo que permite elegir el modo de decodificación según latencia y precisión.
- Manejo de audio con acentos de hablantes cuya lengua materna es otra lengua índica (assamés, bengalí, oriya, nepalí, bodo, tamil), objetivo declarado de la variante `exposure`.
- No soporta tool calling ni function calling: es un modelo ASR, no un modelo generativo de propósito general.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hindi como lengua de salida; las demás lenguas solo aparecen como datos de entrenamiento en la variante `exposure`.
- No dispone de modo thinking, visión ni audio más allá del propio reconocimiento de voz.

## Casos de uso

- Evaluación de robustez ante acentos: usar ambas variantes sobre LAHAJA o sobre grabaciones propias de hablantes no nativos para medir la diferencia entre exposición multilingüe y más datos de hindi. Es el uso para el que se publicaron los pesos.
- Investigación en transferencia entre lenguas índicas: comparar `exposure` y `control` en un mismo conjunto de test permite aislar el efecto de la diversidad lingüística en el ajuste fino de un modelo ASR.
- Transcripción de hindi hablado por no nativos en entornos controlados: la variante `exposure` está pensada para hablantes cuya lengua materna es otra lengua índica, un escenario frecuente en India.
- Reproducción de experimentos académicos: el repositorio incluye el código de entrenamiento y decodificación (`salproj.tta`), lo que facilita replicar el pipeline completo con NeMo 1.23.
- Punto de partida para ajustes finos posteriores: al ser un state dict sobre M3, se puede cargar y continuar el entrenamiento con datos propios de un dominio concreto (por ejemplo, un dialecto regional).
- Análisis de sesgos acentuales en ASR: comparar la tasa de error por grupo de hablantes entre las dos variantes para documentar disparidades de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe del repositorio de GitHub para los resultados de evaluación sobre LAHAJA, pero no incluye cifras en el texto proporcionado. Los conjuntos de test empleados (LAHAJA, IndicVoices Hindi valid y FLEURS Hindi test) están enlazados externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,5 GB en fp16, pero no se especifica el tamaño del modelo cargado.
- GPU recomendadas: no disponible. El código de ejemplo usa `cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo Conformer de tamaño moderado es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: NeMo 1.23 con el paquete `salproj` del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a este tipo de ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (M3 ajustado) | Conformer CTC/RNN-T | hindi | no disponible | other | Hugging Face, 0,5 GB |
| M3 original (LAHAJA, AI4Bharat) | Conformer CTC/RNN-T | hindi | no disponible | según release de AI4Bharat | checkpoint base `m3.nemo` |
| Modelos ASR multilingües de Indic (p. ej. IndicWav2Vec, IndicConformer) | varios | varias lenguas índicas | no disponible | según release | AI4Bharat |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a arquitectura, idioma y licencia.

## Limitaciones y advertencias

- Modelo de investigación: su finalidad es comparar dos estrategias de ajuste fino, no desplegarse en producción sin una evaluación adicional.
- Licencia "other": los pesos derivan de M3 (AI4Bharat) e IndicVoices (CC BY 4.0); el uso comercial queda sujeto a los términos de esos releases, que no se detallan en la model card.
- Solo reconoce hindi; no es un modelo multilingüe de ASR aunque se haya entrenado con datos de otras lenguas índicas.
- Riesgo de alucinación y errores de transcripción: como todo modelo ASR, puede producir texto plausible pero incorrecto, especialmente con ruido, acentos no vistos o vocabulario técnico.
- Sesgo acentual: el propio proyecto investiga disparidades entre hablantes nativos y no nativos; los resultados pueden variar de forma significativa según el grupo de hablantes.
- Requiere NeMo 1.23 y cargar manualmente el state dict sobre el checkpoint base `m3.nemo`; no es un modelo autónomo listo para usar con `pipeline`.
- Sin datos publicados de VRAM, latencia ni throughput, lo que dificulta planificar un despliegue.
- Fecha de creación del repositorio en 2026 y solo 35 descargas: ecosistema de validación muy reducido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BitMap4/whose-hindi-asr-m3-finetuned
- Código, entrenamiento y evaluación: https://github.com/bitmap4/whose-hindi-asr
- Conjuntos de test (LAHAJA, IndicVoices Hindi valid, FLEURS Hindi test): https://drive.google.com/drive/folders/1lEBkW4ljO75a65VI9aVgpwn36nwOuINs?usp=sharing
- Artículo LAHAJA (Javed et al., Interspeech 2024): no disponible en la información proporcionada
- Release de M3 por AI4Bharat: no disponible en la información proporcionada
