# Durga-Nagababu/codeswitch-hinglish-asr

## Resumen

Hinglish ASR es un modelo de reconocimiento automático del habla desarrollado por Durga-Nagababu para transcribir voz con alternancia de idiomas (code-switching) entre hindi e inglés, un fenómeno habitual en la conversación cotidiana india. Parte de IndicConformer (modelo hindi de AI4Bharat) al que se le amplía el vocabulario con tokens en inglés y se somete a un ajuste fino en dos etapas: primero con datos de inglés y replay de hindi, y después con datos reales de Hinglish procedentes de MUCS 2021.

El modelo se publica en formato NeMo (`.nemo`), con un repositorio de 5,4 GB que incluye pesos finales (`hinglish_stage1.nemo` y `hinglish_stage2.nemo`) y todo el código de preparación, entrenamiento y evaluación. Está pensado para escenarios donde un ASR monolingüe falla al cambiar de idioma dentro de una misma frase, como "Kal morning meeting में project discuss करेंगे".

El proyecto es experimental y de autor individual; no incluye licencia declarada ni resultados publicados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndicConformer (Conformer híbrido RNNT/CTC) extendido con vocabulario inglés |
| Parametros totales | no disponible (el modelo base IndicConformer large ronda los 600 M, según el nombre del repo de AI4Bharat) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR; el contexto depende del chunk de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), hindi (hi); entrenado para code-switching hindi-inglés |
| Licencia | no disponible |
| Formato de pesos | NeMo (`.nemo`); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye a partir de `indicconformer_stt_hi_hybrid_rnnt_large.nemo` de AI4Bharat (22 idiomas, salida híbrida RNNT y CTC). Al no poder usar `ai4bharat/indic-conformer-600m-multilingual` porque solo se publica en ONNX y no admite entrenamiento, se convierte el modelo hindi a un formato NeMo estándar, se fusiona un vocabulario hindi de 256 tokens con uno inglés de 1024 tokens y se redimensiona la cabeza de salida. Antes de entrenar se verificó que la precisión en hindi permanecía sin cambios.

El ajuste fino se realiza en dos etapas: la etapa 1 emplea inglés más replay de hindi (7 conjuntos de datos descargados mediante script), y la etapa 2 entrena con el subconjunto Hinglish de MUCS 2021 (12.000 muestras de entrenamiento y 300 de validación reservadas). El entrenamiento se ejecutó en una RTX 3050 Laptop de 6 GB dentro de WSL Ubuntu con NeMo 3.0.0 y PyTorch, en sesiones reanudables de unos 50 minutos. Se añadió además una ruta experimental de adaptación en streaming con entrenamiento cache-aware, aunque no se ha completado ninguna ejecución completa de este tipo ni se reclama calidad en streaming.

## Capacidades

- Reconocimiento automático del habla con decodificación RNNT o CTC sobre manifiestos NeMo.
- Transcripción de voz con alternancia hindi-inglés dentro de una misma frase (code-switching).
- Soporte de etiquetas de idioma en los manifiestos (`en`, `hi` o automático).
- Evaluación integrada de WER/CER mediante `evaluate.py`.
- Entrenamiento reanudable por sesiones en GPU de 6 GB.
- Ruta experimental de adaptación a streaming (sin garantía de calidad).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones bilingües hindi-inglés: el modelo está entrenado específicamente para frases mixtas como "Kal morning meeting में project discuss करेंगे", por lo que evita los errores típicos de un ASR monolingüe al cambiar de idioma.
- Subtitulado de contenido audiovisual indio: vídeos, pódcast y streamings donde los hablantes alternan hindi e inglés; el soporte de decoders RNNT y CTC permite elegir el equilibrio entre precisión y latencia.
- Atención al cliente en call centers indios: transcripción de llamadas con vocabulario técnico en inglés y estructura gramatical hindi, evaluable con WER/CER mediante `evaluate.py`.
- Investigación en code-switching: punto de partida reproducible para experimentar con tokenizadores y ajuste fino sobre NeMo, con toda la cadena de scripts incluida en el repositorio.
- Sistemas de búsqueda y análisis de audio: indexación de grabaciones bilingües para búsqueda por texto, usando los manifiestos NeMo como formato de entrada.
- Prototipado en hardware limitado: el flujo de entrenamiento por sesiones reanudables permite ajustar el modelo en una GPU consumer de 6 GB, útil para equipos con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que existe una evaluación de regresión en hindi (FLEURS dev) y la evaluación de la etapa 2, pero no incluye cifras de WER ni CER.

## Requisitos de hardware

- El repositorio ocupa 5,4 GB, por lo que se necesita al menos ese espacio en disco además de los datos de entrenamiento.
- Entrenamiento documentado en una RTX 3050 Laptop de 6 GB (WSL Ubuntu 24.04, NeMo 3.0.0, PyTorch 2.15 con CUDA 13.2); se recomienda ampliar la RAM de WSL a 12 GB con `%USERPROFILE%\.wslconfig` si la carga de datos agota la memoria.
- VRAM para inferencia: no disponible de forma explícita; por el tamaño del repo (modelo base large tipo Conformer) y el consumo conocido de ASR híbrido, es esperable que quepa en una GPU consumer de 6-8 GB, aunque no hay mediciones publicadas.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]`); no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias: `numba-cuda[cu13]` (proporciona `libnvvm` necesario para la pérdida RNNT) y `numpy` fijado en 2.4.6. NeMo no funciona en Windows nativo: requiere WSL.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish ASR (Durga-Nagababu) | no disponible (base IndicConformer large) | hindi + inglés (code-switching) | ASR Conformer híbrido | no disponible | repo HF |
| IndicConformer (AI4Bharat) | ~600 M (versión 600m multilingual) | 22 idiomas indios | ASR Conformer híbrido | no disponible en la información | repo HF / ONNX |
| Whisper large-v3 (OpenAI) | ~1.550 M | ~100 idiomas, sin ajuste específico a code-switching | ASR Transformer encoder-decoder | no disponible en la información | amplia disponibilidad |
| NeMo fastconformer hybrid large pc (NVIDIA) | no disponible | múltiples, incluye inglés | ASR Conformer híbrido | no disponible en la información | catálogo NeMo |

La principal diferencia frente a modelos genéricos es el ajuste específico a Hinglish; frente a IndicConformer, añade vocabulario inglés y datos de code-switching. Los datos de parámetros, licencia y rendimiento de las alternativas no están completos en la información disponible.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de integrarlo en producción.
- Proyecto individual, experimental y con 0 descargas y 0 likes: no hay garantía de mantenimiento ni de soporte.
- No hay cifras publicadas de WER/CER, por lo que el rendimiento real es desconocido.
- La adaptación a streaming está sin validar: existe el código, pero no se ha ejecutado un entrenamiento cache-aware completo ni se reclama calidad en streaming.
- Riesgo de sesgos en el reconocimiento de acentos y variedades dialectales del hindi y del inglés indio, dado el tamaño limitado de los datos de la etapa 2 (12.000 muestras de entrenamiento y 300 de validación).
- Los idiomas cubiertos son solo hindi e inglés; no hay soporte para otros idiomas indios presentes en el modelo base.
- Distribución atípica: el repo incluye scripts de entrenamiento y datos de instrucciones para WSL, no una herramienta lista para producción.
- Entorno sensible: NeMo 3.0.0 requiere `numba-cuda[cu13]` con `libnvvm` y `numpy` 2.4.6 fijado; versiones distintas rompen la pérdida RNNT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Durga-Nagababu/codeswitch-hinglish-asr
- Modelo base IndicConformer (AI4Bharat): https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual (mencionado en la model card; solo ONNX)
- Conjunto de datos MUCS 2021 (Hinglish), usado en la etapa 2 (descarga con token de Hugging Face)
