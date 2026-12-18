# Chingkheinganba/meiteilon-stt

## Resumen

MeiteiLon STT es un modelo de reconocimiento automático del habla (ASR) especializado en manipuri (meiteilon), la lengua oficial de Manipur (India), con salida en escritura Meitei Mayek. Lo desarrolla el autor independiente Chingkheinganba y parte de `hf-audio/omniasr-ctc-1b-v2` (Omnilingual ASR CTC 1B de Meta, licencia Apache 2.0), al que sustituye la capa de salida de 10.288 clases por 57 símbolos Meitei Mayek y afina sobre 406,5 horas de IndicVoices Manipuri.

El modelo emplea una arquitectura CTC de aproximadamente 962,6 millones de parámetros y se distribuye en formato safetensors (float16) junto a una versión ONNX int8 para navegador, un modelo de lenguaje de caracteres 8-gram y los ajustes de decodificación por búsqueda en haz. Su relevancia radica en que cubre un idioma de bajos recursos con pocos sistemas públicos comparables, y lo hace con licencia permisiva y con una comparación explícita frente a IndicConformer 600M de AI4Bharat.

El autor declara un WER del 20,1 % y un CER del 6,1 % en el split `valid` de IndicVoices Manipuri usando el modelo de lenguaje de caracteres, y un 29,3 % de WER en habla conversacional, el mejor resultado de su comparativa en esa categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (Omnilingual ASR CTC 1B, fine-tuned) |
| Parametros totales | 962.569.017 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no declarada) |
| Tipos de cuantizacion | float16 (pesos safetensors), int8 (ONNX para navegador) |
| Idiomas soportados | manipuri / meiteilon (`mni`), escritura Meitei Mayek |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC basado en el checkpoint `hf-audio/omniasr-ctc-1b-v2` de Omnilingual ASR (Meta, Apache 2.0). El ajuste reemplaza la capa de salida original de 10.288 clases por una de 57 símbolos Meitei Mayek, inicializando las filas de la nueva capa a partir de las letras que el modelo base ya asociaba a los mismos sonidos. Los pesos se distribuyen en float16 y se usan como float32 en inferencia.

El entrenamiento se realizó sobre el split `train` de AI4Bharat IndicVoices Manipuri (CC BY 4.0), con 406,5 horas tras filtrado, excluyendo los clips de entrenamiento de 60 hablantes del split `valid` para permitir una evaluación justa. Se ejecutaron dos épocas (10.790 pasos), con lotes de 320 segundos de audio, en una A100 de 80 GB durante aproximadamente 3 horas; el mejor WER de desarrollo (decodificación greedy) fue 23,6 % en el último paso. La decodificación por defecto combina el modelo con un modelo de lenguaje de caracteres 8-gram interpolado con Kneser-Ney modificado, construido solo con las transcripciones de entrenamiento, con peso 0,35 y haz de 32 (ajustados en desarrollo).

## Capacidades

- Reconocimiento automático del habla en manipuri (meiteilon) con salida en Meitei Mayek, sin puntuación.
- Decodificación CTC greedy o con búsqueda en haz asistida por modelo de lenguaje de caracteres 8-gram.
- Procesamiento por lotes de audio mediante la API `Recognizer.transcribe_batch`.
- Inferencia en navegador con la variante ONNX int8 (un único archivo de menos de 2 GB).
- No dispone de funcionalidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo: es un modelo exclusivamente de transcripción.

## Casos de uso

- Transcripción de entrevistas y encuestas de campo: el modelo está entrenado con habla espontánea de IndicVoices, por lo que es adecuado para grabaciones conversacionales en manipuri con varios hablantes, con un WER declarado del 29,3 % en esa categoría.
- Subtitulado y archivado de contenido en Meitei Mayek: permite convertir audio en texto para preservar y digitalizar material oral en la escritura estándar del idioma.
- Aplicaciones web sin servidor: la variante `onnx/model.int8.onnx` y el decodificador compacto (`onnx/lm.bin.gz`) permiten ejecutar la transcripción íntegramente en el navegador, sin subir el audio a ningún servidor, como demuestra el Space del autor.
- Integración en pipelines de datos para entrenamiento de modelos de lenguaje en `mni`: la API por lotes y la licencia Apache 2.0 facilitan generar transcripciones a escala para construir corpus.
- Sistemas de accesibilidad y dictado en manipuri: la salida directa en Meitei Mayek evita pasos intermedios de transliteración desde alfabeto latino.
- Evaluación comparativa de ASR de bajos recursos: el repositorio de GitHub del autor incluye cuaderno de entrenamiento, código y métricas reproducibles que sirven como referencia metodológica para otros idiomas de IndicVoices.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `valid` de IndicVoices Manipuri (2.725 clips, 293 hablantes), con la misma métrica de puntuación para todas las filas. WER en porcentaje:

| Sistema | Todos | Conversación | Extempore | Lectura | 60 hablantes no vistos |
|---|---|---|---|---|---|
| MeiteiLon STT, con LM de caracteres | 20,1 | 29,3 | 16,2 | 15,2 | 19,0 |
| MeiteiLon STT, greedy (sin LM) | 23,4 | 34,4 | 18,7 | 18,4 | 22,2 |
| IndicConformer 600M oficial, RNN-T | 19,7 | 31,0 | 14,8 | 14,7 | 18,2 |
| IndicConformer 600M oficial, CTC | 20,0 | 30,3 | 15,5 | 15,0 | 19,1 |

Métricas adicionales declaradas: CER del 6,1 % con LM en el split `valid`; 17,9 % de WER y 3,7 % de CER en grabaciones de estudio de Rasa (dos voces profesionales no vistas en entrenamiento), con mejor resultado en nombres propios (57,7 frente a 65,3). En la variante ONNX int8, sobre 100 clips de validación (10 minutos), el WER con LM fue 20,36 % frente a 20,44 % del modelo float16 (greedy: 23,82 % frente a 23,73 %). El autor advierte que los núcleos enteros no son bit-exactos entre dispositivos y los resultados en navegador pueden variar ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB en float16 (962,6 millones de parámetros más activaciones de audio); alrededor de 1-1,5 GB con la variante ONNX int8.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para float16; la variante int8 puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores; el entrenamiento se realizó en una A100 80 GB, pero la inferencia es mucho menos exigente.
- Opciones de despliegue: Transformers (con el paquete `meiteilon_stt` del autor), ONNX Runtime para navegador o servidor, y Hugging Face Spaces mediante el paquete de reconocimiento del proyecto.
- Latencia y throughput: no disponible; el autor no publica cifras de latencia ni de velocidad de transcripción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER IndicVoices (valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeiteiLon STT | 962,6 M | no disponible | 20,1 % (con LM); 29,3 % en conversación | Apache 2.0 | Hugging Face, ONNX, demo en navegador |
| IndicConformer 600M (AI4Bharat), RNN-T | 600 M | no disponible | 19,7 %; 31,0 % en conversación | no disponible en la informacion | oficial de AI4Bharat |
| IndicConformer 600M (AI4Bharat), CTC | 600 M | no disponible | 20,0 %; 30,3 % en conversación | no disponible en la informacion | oficial de AI4Bharat |
| Omnilingual ASR CTC 1B v2 (modelo base) | ~1 B | no disponible | no disponible para manipuri | Apache 2.0 | Hugging Face (`hf-audio/omniasr-ctc-1b-v2`) |

La comparativa directa del autor sitúa a MeiteiLon STT por delante en habla conversacional (29,3 % frente a 30,3 % en CTC y 31,0 % en RNN-T) y prácticamente a la par en el conjunto completo (20,1 % frente a 19,7 % y 20,0 %). El autor señala que IndicConformer probablemente se entrenó con las voces de los hablantes de test, lo que favorece sus resultados; la columna de 60 hablantes no vistos (19,0 % frente a 18,2 % y 19,1 %) es, según él, la comparación más justa.

## Limitaciones y advertencias

- El entrenamiento usa habla natural y mayoritariamente espontánea de IndicVoices; se esperan más errores con ruido, micrófonos lejanos, otros dialectos y palabras en alfabeto latino.
- Los nombres propios y las palabras poco frecuentes son los casos más difíciles; las variantes ortográficas cuentan como errores.
- El modelo de lenguaje de caracteres mejora la ortografía, pero puede arrastrar una palabra inusual hacia una más común.
- La salida es Meitei Mayek sin puntuación, lo que puede requerir postprocesado para aplicaciones que necesiten formato.
- La variante ONNX int8 puede presentar pequeñas diferencias numéricas entre dispositivos por la aritmética entera.
- El archivo `lm_char8.pkl.gz` es un pickle de Python escrito por el proyecto: el autor recomienda cargarlo solo desde este repositorio por razones de seguridad.
- Licencia Apache 2.0 para el modelo y MIT para el código; el dataset IndicVoices es CC BY 4.0 y exige atribución.
- Los benchmarks son declarados por el autor y están marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chingkheinganba/meiteilon-stt
- Demo en navegador (Space): https://huggingface.co/spaces/Chingkheinganba/meiteilon-stt
- Repositorio de código y cuaderno de entrenamiento: https://github.com/chingkheinganba231005/Meiteilon-STT/tree/622a0ec3c29cf7ef43ba229587cb06c7b5566eb9
- Omnilingual ASR (modelo base, Meta): https://github.com/facebookresearch/omnilingual-asr
- Dataset IndicVoices (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicVoices
