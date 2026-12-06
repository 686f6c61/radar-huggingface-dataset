# dkXKwPKhQc50W/faster-whisper-small

## Resumen

faster-whisper-small es la conversión del modelo openai/whisper-small al formato de CTranslate2, empaquetada por el usuario dkXKwPKhQc50W. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de Whisper small se han convertido con `ct2-transformers-converter` y cuantizado a FP16 para su uso con CTranslate2 y con la librería faster-whisper. El objetivo es ofrecer la misma capacidad de reconocimiento automático del habla (ASR) que Whisper small, pero con inferencia más rápida y menor consumo de memoria en CPU y GPU.

Whisper small es un transformer encoder-decoder de tipo seq2seq entrenado por OpenAI para transcripción y traducción de voz. Dispone de unos 244 millones de parámetros y una ventana de audio de 30 segundos por segmento, con detección de idioma y soporte para cerca de un centenar de lenguas. Esta versión concreta es relevante porque permite ejecutar ese modelo en producción con CTranslate2, lo que reduce la latencia y el uso de VRAM frente a la implementación original de PyTorch.

La ficha se centra en el artefacto tal como está publicado: un repo de 0,5 GB, licencia MIT, sin descargas ni likes registrados en el momento de la consulta. La información disponible procede de la model card del autor y del repositorio de Hugging Face; los detalles de entrenamiento y benchmarks corresponden al modelo original de OpenAI y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) para ASR, conversión a CTranslate2 |
| Parametros totales | ~244 M (modelo Whisper small original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (modelo original) |
| Tipos de cuantizacion | FP16 en los pesos; el tipo de cómputo se puede cambiar al cargar con `compute_type` (int8, int8_float16, float32, etc.) |
| Idiomas soportados | ~99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin, config.json, tokenizer.json, vocabulary) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small, un transformer encoder-decoder con atención estándar. El encoder procesa espectrogramas Mel de 80 canales extraídos de ventanas de audio de 30 segundos; el decoder genera tokens de texto de forma autorregresiva. El modelo original fue entrenado por OpenAI con 680 000 horas de audio supervisado multilingüe, procedente de una mezcla de datos etiquetados y pseudoetiquetados, con tareas conjuntas de transcripción, traducción al inglés y detección de idioma. No se dispone de información sobre RLHF ni DPO en la model card.

La contribución de este repositorio no es el entrenamiento, sino la conversión: los pesos se transforman con `ct2-transformers-converter --model openai/whisper-small --output_dir faster-whisper-small --copy_files tokenizer.json --quantization float16`. El resultado se guarda en FP16 y se puede recuantizar en tiempo de carga mediante la opción `compute_type` de CTranslate2, que permite int8 o int8_float16 para reducir memoria y acelerar la inferencia en CPU. faster-whisper añade además segmentación por VAD y decodificación por lotes, que mejoran el throughput respecto a la implementación de referencia.

## Capacidades

- Reconocimiento automático del habla (transcripción) en unos 99 idiomas, con detección automática del idioma.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados (tarea `translate` del modelo original).
- Segmentación temporal con marcas de inicio y fin por segmento (`segment.start`, `segment.end`).
- Funcionamiento en CPU y GPU mediante CTranslate2, con control del tipo de cómputo (`compute_type`).
- Integración con faster-whisper, que aporta VAD, procesamiento por lotes y streaming de segmentos.
- No es un modelo de texto generativo general: no soporta tool calling, agentes, visión ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think; su salida es texto transcrito.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa audio de hasta 30 s por segmento con marcas temporales, lo que permite generar actas con timestamps en aplicaciones de productividad.
- Subtitulado automático de vídeo: la salida por segmentos con inicio y fin facilita la generación de ficheros SRT en varios idiomas, incluido el español.
- Atención al cliente con voz: se puede usar como front-end ASR en un pipeline telefónico, transcribiendo la llamada y pasando el texto a un LLM posterior para la respuesta.
- Búsqueda y análisis de archivos de audio: transcripción masiva de podcasts o grabaciones para indexación y búsqueda semántica, ejecutable en CPU con cuantización int8.
- Traducción de contenido audiovisual: la tarea de traducción al inglés permite generar subtítulos en inglés a partir de audio en otros idiomas sin pipeline separado.
- Prototipado en local: al caber en equipos de consumo y ejecutarse con faster-whisper, sirve para pruebas de ASR en portátiles sin GPU dedicada.
- Accesibilidad: transcripción en tiempo real de conversaciones o clases para personas con discapacidad auditiva, con latencia moderada gracias a la conversión a CTranslate2.
- Preprocesado de datasets de voz: generación de transcripciones para corpus de entrenamiento o evaluación de otros modelos ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio concreto. Los datos de referencia del modelo original Whisper small (WER por idioma, comparativas con medium y large) están en la model card de openai/whisper-small, pero no se reproducen aquí al no haberse proporcionado cifras verificables en la información consultada.

## Requisitos de hardware

- VRAM estimada: en FP16, en torno a 0,5 GB de pesos más overhead de activaciones; en la práctica, menos de 1 GB para inferencia por segmento.
- En CPU con int8, el modelo ocupa del orden de 250-300 MB de RAM y es ejecutable en portátiles modestos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo es pequeño y no aprovecha las GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 20/30/40, Apple Silicon vía CPU).
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente, y servidores compatibles con CTranslate2. No es compatible con vLLM, llama.cpp ni Ollama, que no soportan este formato.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; faster-whisper suele ser varias veces más rápido que la implementación original de PyTorch, pero no se aportan números verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-small (este repo) | ~244 M | 30 s por segmento | ~99 | MIT | CTranslate2 |
| openai/whisper-small | ~244 M | 30 s por segmento | ~99 | MIT | PyTorch/safetensors |
| openai/whisper-base | ~74 M | 30 s por segmento | ~99 | MIT | PyTorch/safetensors |
| openai/whisper-medium | ~769 M | 30 s por segmento | ~99 | MIT | PyTorch/safetensors |

La comparativa se limita a la familia Whisper porque no se han proporcionado datos de otros modelos ASR (por ejemplo, Wav2Vec2 o Conformer) en la información disponible. Frente a whisper-small original, este repo ofrece el mismo modelo con inferencia más rápida vía CTranslate2; frente a whisper-base es más preciso pero más pesado; frente a whisper-medium es más ligero y rápido, a costa de menor precisión.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo nuevo: hereda todos los sesgos y errores de Whisper small, incluidos los sesgos de género y acento presentes en los datos de entrenamiento de OpenAI.
- Riesgo de alucinación: Whisper puede generar texto plausible en silencios, música o audio ruidoso; conviene usar VAD y revisar las transcripciones en producción.
- Ventana fija de 30 s por segmento: audios más largos requieren segmentación externa, que faster-whisper gestiona, pero puede perder contexto entre segmentos.
- Precisión desigual entre idiomas: los idiomas con pocos datos (por ejemplo, hawaiano, yiddish o gaélico) tienen tasas de error mucho mayores que inglés, español o francés.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones del modelo original de OpenAI y de los datos de entrenamiento subyacentes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no procede de un canal oficial de OpenAI ni de Systran; para producción se recomienda usar el repo oficial de Systran/faster-whisper o convertir el modelo uno mismo.
- No soporta tool calling, agentes ni generación de texto libre; no debe emplearse como LLM.
- El formato CTranslate2 no es compatible con ecosistemas como transformers, vLLM o llama.cpp, lo que limita la portabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dkXKwPKhQc50W/faster-whisper-small
- Modelo original: https://huggingface.co/openai/whisper-small
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
