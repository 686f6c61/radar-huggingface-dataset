# mhmdkb/whisper-large-v3-turbo-lebanese

## Resumen

Whisper Lebanese v1 es un ajuste fino completo (full fine-tune) del modelo `openai/whisper-large-v3-turbo` de OpenAI, especializado en reconocimiento automático del habla (ASR) para arabe libanes, incluyendo cambios de codigo (code-switching) a frances e ingles tal y como se produce en el habla real del Libano. Lo desarrolla el autor independiente mhmdkb y resuelve el problema de que los modelos Whisper genericos obtienen tasas de error muy elevadas con dialectos arabes levantinos: el modelo base registra un WER normalizado del 90,98 % en el conjunto de test del autor, mientras que este ajuste lo reduce al 22,57 %.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper large-v3-turbo, con 808.878.080 parametros totales (frente a los 1.550 millones de la variante large-v3 completa), lo que lo hace sustancialmente mas ligero y adecuado para inferencia en CPU mediante la version CTranslate2 int8 publicada en paralelo. La ventana de contexto de audio de Whisper es de 30 segundos por segmento, procesables por trozos con solapamiento.

Es relevante ahora porque cubre un nicho poco atendido (arabe dialectal libanes con code-switching frances/ingles) con una licencia MIT permisiva y un formato directamente compatible con `transformers` y `faster-whisper`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper; procesable por chunks) |
| Tipos de cuantizacion | bf16 (entrenamiento); la version CT2 publicada soporta int8; el modelo base admite cuantizaciones estandar de Whisper (fp16, int8) |
| Idiomas soportados | ar (arabe), apc (arabe levantino), fr (frances), en (ingles) |
| Licencia | MIT (los pesos; el audio y las transcripciones de entrenamiento no se redistribuyen) |
| Formato de pesos | safetensors (transformers); CTranslate2 en el repo `-ct2` |

## Arquitectura y entrenamiento

Se trata de un full fine-tune del checkpoint `openai/whisper-large-v3-turbo`, que emplea la arquitectura encoder-decoder transformer caracteristica de Whisper, con atencion estandar (no lineal ni SSM) y una ventana de 30 segundos de audio por inferencia. El ajuste se realizo sobre aproximadamente 28 horas de audio libanes procedente de podcasts y programas de entrevistas publicos, con transcripciones generadas en parte mediante etiquetado asistido por LLM (el autor advierte que el modelo puede heredar errores de esas etiquetas).

El entrenamiento uso AdamW con learning rate 1e-5, 8 % de warmup y decaimiento coseno, batch efectivo de 32, precision bf16, aumento de datos SpecAugment y hasta 5 epocas, seleccionando el mejor checkpoint (paso 800) por WER de validacion. Se ejecuto en una unica NVIDIA A100 de 80 GB con `transformers` 4.57.6. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre transcripciones. Las convenciones de transcripcion del modelo son: escritura arabe sin diacriticos, palabras francesas e inglesas en alfabeto latino y numeros mayoritariamente en palabras.

## Capacidades

- Reconocimiento automatico del habla en arabe libanes, con manejo de code-switching a frances e ingles dentro de la misma frase.
- Transcripcion por defecto en arabe sin necesidad de argumentos adicionales en `transformers`.
- Procesamiento por chunks de audio de 30 segundos con `chunk_length_s` y `batch_size` para audios largos.
- Inferencia en CPU eficiente mediante la version CTranslate2 int8 (`faster-whisper`), con filtro VAD opcional.
- Deteccion de actividad de voz (VAD) disponible a traves de `faster-whisper`.
- Soporte de marcas de tiempo, aunque el autor advierte que son gruesas (entrenado sin timestamps).
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de podcasts y programas de entrevistas libaneses: el modelo esta entrenado precisamente sobre ese dominio (podcasts y talk shows) y maneja el code-switching frances/ingles habitual en ese registro, por lo que es adecuado para generar transcripciones de archivo o para subtitulado aproximado.
- Atencion al cliente en call centers libaneses: permite transcribir conversaciones telefonicas multi-turno (procesadas por chunks de 30 s) con mezcla de arabe y frances, lenguaje frecuente en el sector servicios en el Libano.
- Analisis de contenido en redes sociales y medios: transcripcion de videos cortos y clips para moderacion, busqueda o indexacion, aprovechando la licencia MIT para uso comercial.
- Generacion de actas y resumenes de reuniones: la transcripcion puede alimentar un LLM posterior para resumir reuniones donde los participantes alternan arabe libanes, frances e ingles.
- Investigacion en dialectologia arabe: corpus transcritos de habla levantina para estudios linguisticos o para entrenar o evaluar otros sistemas ASR dialectales.
- Subtitulado asistido con revision humana: util para generar subtitulos preliminares, aunque el autor advierte que las marcas de tiempo son gruesas y no sirven para subtitulado fino sin postproceso.
- Despliegue en dispositivos sin GPU: la version CT2 int8 permite transcripcion en CPU en entornos con recursos limitados, util para prototipos o aplicaciones de escritorio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), sobre un conjunto de test privado de habla libanesa con hablantes y fuentes no vistos en entrenamiento, decodificacion greedy, `language="ar"`, `task="transcribe"` y el mismo normalizador para ambos modelos:

| Modelo | WER (norm) | CER (norm) | WER (raw) | CER (raw) |
|---|---|---|---|---|
| whisper-large-v3-turbo (base) | 90,98 | 66,59 | 102,21 | 70,73 |
| Lebanese Whisper v1 | 22,57 | 10,96 | 32,83 | 13,79 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea del modelo es ASR y no generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos (808,9 M de parametros), mas overhead de activaciones y audio; en la practica, alrededor de 2-3 GB en GPU.
- En CPU: la version CTranslate2 int8 reduce el peso a aproximadamente 0,8-1 GB de RAM, adecuada para portatiles y servidores sin GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4, L4); para lotes grandes o alto throughput, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline de ASR), `faster-whisper` con CTranslate2 (recomendado para CPU), y potencialmente `whisper.cpp` u otras implementaciones compatibles con pesos Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-lebanese (este modelo) | 808,9 M | 30 s por segmento | ar, apc, fr, en | MIT | Hugging Face (0 descargas) |
| openai/whisper-large-v3-turbo (base) | 809 M | 30 s por segmento | multilingue (99 idiomas) | MIT | Hugging Face (ampliamente usado) |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | multilingue (99 idiomas) | MIT | Hugging Face |
| whisper-large-v3-turbo-lebanese-ct2 (variante del autor) | 808,9 M | 30 s por segmento | ar, apc, fr, en | MIT | Hugging Face |

El modelo base y large-v3 son alternativas genericas con mejor cobertura multilingue pero WER muy superior en libanes (90,98 % normalizado en el test del autor). No se dispone de datos de otros ajustes fines especificos para arabe libanes en la informacion proporcionada.

## Limitaciones y advertencias

- Confusion ocasional entre ق y أ en palabras raras, ya que en el habla libanes ambas suelen ser una oclusion glotal.
- Marcas de tiempo gruesas: el modelo se entreno sin timestamps, por lo que no es adecuado para subtitulado fino sin postproceso.
- Puede heredar errores de las etiquetas generadas por LLM durante el entrenamiento.
- Como todos los modelos Whisper, puede alucinar en silencios o musica.
- No destinado a usos de alto riesgo (legal, medico) sin revision humana.
- El conjunto de evaluacion es privado y los resultados no estan verificados; las cifras de WER y CER proceden unicamente del autor.
- La licencia MIT cubre solo los pesos: el audio y las transcripciones de entrenamiento no se redistribuyen.
- Con `faster-whisper` es obligatorio pasar `language="ar"` para obtener el comportamiento esperado.
- Cobertura limitada a cuatro idiomas (ar, apc, fr, en); no es un modelo multilingue general.
- Sin descargas ni validacion de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhmdkb/whisper-large-v3-turbo-lebanese
- Version CTranslate2 int8: https://huggingface.co/mhmdkb/whisper-large-v3-turbo-lebanese-ct2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Contacto del autor: mhmdkobeissi@outlook.com
