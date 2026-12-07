# EYEDOL/Yoruba-ASRNEW-ggml-quantized

## Resumen

Yoruba-ASRNEW-ggml-quantized es una coleccion de pesos del modelo de reconocimiento automatico del habla (ASR) Yoruba-ASRNEW, un fine-tuning de openai/whisper-small sobre yoruba, convertidos al formato GGML para su uso con whisper.cpp. Lo publica el usuario EYEDOL en Hugging Face bajo licencia Apache 2.0. El repositorio no contiene un modelo nuevo, sino seis variantes de cuantizacion (F16, q8_0, q5_1, q5_0, q4_1 y q4_0) del checkpoint base, pensadas para ejecucion en CPU sin GPU.

La relevancia practica esta en el empaquetado: el modelo base solo esta disponible en formato original (Transformers/PyTorch), mientras que esta version permite desplegarlo en entornos con recursos limitados mediante whisper.cpp, con tamanos que van de los 145,5 MB (q4_0) a los 487,6 MB (F16). El autor incluye una evaluacion comparativa de las seis variantes sobre el split de test de google/fleurs en yoruba (yo_ng), con metricas WER, CER, WER sin diacriticos, tamano y RTF medidas en CPU con 4 hilos.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper small (aproximadamente 244 M de parametros en su version original), por lo que la longitud de contexto, el vocabulario y las capacidades son las del checkpoint base. La ficha se centra en lo que aporta este repositorio: la cuantizacion GGML y sus resultados medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small, fine-tuning para yoruba) |
| Parametros totales | no disponible (heredados de openai/whisper-small, ~244 M en el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la de Whisper small: ventana de audio de 30 s) |
| Tipos de cuantizacion | F16, q8_0, q5_1, q5_0, q4_1, q4_0 (GGML) |
| Idiomas soportados | yoruba (requiere el flag `-l yo`; el idioma no esta forzado en el checkpoint) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (.bin para whisper.cpp) |
| Tamano del repositorio | 1,4 GB (suma de las seis variantes) |
| Modelo base | EYEDOL/Yoruba-ASRNEW (fine-tuning de openai/whisper-small) |
| Libreria | ggml / whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: un transformer encoder-decoder con atencion multitarea orientado a transcripcion de audio de 30 segundos por ventana, entrenado originalmente por OpenAI sobre datos debilmente supervisados y posteriormente ajustado por EYEDOL para yoruba en el checkpoint Yoruba-ASRNEW. Este repositorio no aporta entrenamiento nuevo: solo realiza la conversion a GGML y la cuantizacion de los pesos del modelo base.

No se dispone en la informacion proporcionada de detalles sobre el conjunto de datos de fine-tuning, el numero de horas de audio, el uso de RLHF/DPO ni innovaciones de decodificacion. La unica informacion tecnica adicional es la evaluacion del autor, realizada con whisper.cpp en CPU con 4 hilos y el flag `-l yo`, sobre los primeros 100 clips (25,5 minutos) del split de test de google/fleurs en yoruba (yo_ng), con el texto normalizado a minusculas y sin puntuacion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) de audio en yoruba.
- Salida de texto con diacriticos y marcas de tono del yoruba (el autor evalua explicitamente su conservacion).
- Ejecucion en CPU mediante whisper.cpp, sin necesidad de GPU.
- Seis niveles de cuantizacion que permiten ajustar el equilibrio entre precision y tamano/velocidad.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue: no disponible; el modelo esta especializado en yoruba y requiere indicar el idioma con `-l yo`.

## Casos de uso

- Transcripcion de audio en yoruba en entornos sin GPU: al estar en GGML, se puede ejecutar con whisper.cpp en servidores CPU modestos o en portatiles, usando la variante q8_0 (264,5 MB) o q4_1 (160,3 MB) segun el equilibrio precision/velocidad deseado.
- Archivado y busqueda de contenido audiovisual en yoruba: transcripcion por lotes de grabaciones (radio, entrevistas, clases) para generar indices de texto consultables, aprovechando que el modelo conserva diacriticos utiles para la busqueda lexica.
- Prototipado rapido de aplicaciones de voz en yoruba: la variante q4_0 (145,5 MB) permite integrar ASR en demos y entornos de desarrollo con requisitos minimos de almacenamiento.
- Subtitulado asistido de videos en yoruba: generacion de transcripciones base que un revisor humano corrige, dado que el WER medido (60-65 %) exige post-edicion.
- Investigacion en ASR de bajos recursos: el repositorio sirve como referencia reproducible de como la cuantizacion GGML afecta al WER en un idioma con diacriticos, con la tabla comparativa del autor como punto de partida.
- Despliegue en dispositivos embebidos o de borde: el tamano reducido de las variantes q4 y q5 permite ejecutar transcripcion local en hardware con poca memoria, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluacion del autor sobre google/fleurs (yo_ng, test), primeros 100 clips (25,5 min), whisper.cpp en CPU con 4 hilos y `-l yo`. WER y CER conservan diacriticos; "WER no diacriticos" los elimina.

| Variante | WER % | CER % | WER sin diacriticos % | Tamano MB | RTF (menor = mas rapido) | dWER vs f16 | Tamano ahorrado % |
|---|---|---|---|---|---|---|---|
| f16 | 62,07 | 25,07 | 31,97 | 487,6 | 0,729 | 0 | 0 |
| q8_0 | 60,69 | 24,23 | 31,66 | 264,5 | 0,784 | -1,38 | 46 |
| q5_1 | 62,52 | 25,66 | 32,73 | 190,1 | 1,009 | 0,45 | 61 |
| q5_0 | 62,69 | 25,36 | 31,88 | 175,2 | 0,964 | 0,62 | 64 |
| q4_1 | 62,29 | 25,34 | 32,59 | 160,3 | 0,935 | 0,22 | 67 |
| q4_0 | 65,67 | 26,59 | 35,35 | 145,5 | 0,555 | 3,6 | 70 |

Los RTF provienen de una sesion CPU compartida, por lo que el autor los considera solo indicativos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; las variantes estan pensadas para inferencia en CPU con whisper.cpp. El consumo de memoria es del orden del tamano del fichero (145,5-487,6 MB) mas el overhead del runtime.
- GPU recomendadas: no se documentan; el autor evalua exclusivamente en CPU (4 hilos). Cualquier GPU compatible con whisper.cpp podria usarse, pero no hay datos medidos.
- Consumer GPU: el modelo es lo bastante pequeno (menos de 500 MB en F16) para caber en cualquier GPU consumer, aunque no se aportan cifras de rendimiento en GPU.
- Opciones de despliegue: whisper.cpp (formato nativo GGML). No se indica compatibilidad con vLLM, TGI, Ollama o llama.cpp, que no estan orientados a este formato.
- Latencia y throughput: RTF medido entre 0,555 (q4_0) y 1,009 (q5_1) en CPU con 4 hilos, con la advertencia del autor de que son valores indicativos de una sesion compartida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER yoruba (fleurs, 100 clips) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Yoruba-ASRNEW-ggml-quantized | ~244 M (whisper-small) | ventana de 30 s | 60,69-65,67 % segun cuantizacion | Apache 2.0 | GGML, whisper.cpp |
| EYEDOL/Yoruba-ASRNEW (base) | ~244 M (whisper-small) | ventana de 30 s | no disponible | Apache 2.0 | Transformers/PyTorch |
| openai/whisper-small | ~244 M | ventana de 30 s | no disponible en la informacion proporcionada | Apache 2.0 | Transformers, GGML oficial |

La comparativa se limita a los modelos citados en la informacion disponible; no se aportan datos de WER de los modelos alternativos, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Calidad limitada: el WER medido supera el 60 % con diacriticos y ronda el 32 % sin ellos, lo que hace inviable el uso sin revision humana en produccion.
- Evaluacion reducida: solo 100 clips (25,5 minutos) de un unico dataset (fleurs yo_ng), insuficiente para generalizar a otros dominios, acentos o condiciones acusticas.
- Dependencia del idioma: es obligatorio pasar `-l yo`; el checkpoint no fuerza el idioma y podria comportarse de forma impredecible sin el flag.
- Sensibilidad a diacriticos y tonos: una marca de tono incorrecta cuenta como error, lo que penaliza el WER; el texto sin diacriticos mejora la metrica pero pierde informacion linguistica.
- Sin datos de sesgos: no se documentan sesgos conocidos ni composicion del dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en subgrupos.
- Riesgo de alusion: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con habla solapada.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base; conviene verificar la model card de EYEDOL/Yoruba-ASRNEW.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EYEDOL/Yoruba-ASRNEW-ggml-quantized
- Modelo base: https://huggingface.co/EYEDOL/Yoruba-ASRNEW
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
