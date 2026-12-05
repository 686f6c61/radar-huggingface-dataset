# Close180/whisper-large-v3-turbo-gguf

## Resumen

Close180/whisper-large-v3-turbo-gguf es una conversión al formato GGUF y cuantización Q8_0 del modelo Whisper large-v3-turbo de OpenAI, publicada por el usuario Close180 para su uso en la aplicación Close180 Desktop. No se trata de un modelo nuevo ni reentrenado, sino de una redistribución de los pesos originales convertidos a GGUF y cuantizados a 8 bits, manteniendo intacta la licencia Apache 2.0 del original.

El modelo subyacente, Whisper large-v3-turbo, es un sistema de reconocimiento automático del habla (ASR) de tipo encoder-decoder basado en transformer, diseñado para transcribir audio a texto en más de 90 idiomas. La variante turbo reduce el número de capas del decoder respecto a large-v3, lo que disminuye la latencia de inferencia manteniendo una calidad cercana al modelo completo. El dato de parámetros totales reportado en safetensors es de 808.904.208, coherente con la arquitectura turbo.

La relevancia de esta ficha radica en que el formato GGUF permite ejecutar el modelo en entornos con llama.cpp y herramientas derivadas, lo que facilita el despliegue en CPU y en GPU de consumo sin depender de frameworks de inferencia pesados. El repositorio ocupa 0,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | Q8_0 (unica incluida en el repo) |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero whisper-large-v3-turbo-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3-turbo de OpenAI, un sistema ASR con arquitectura transformer encoder-decoder. El encoder procesa espectrogramas de audio Mel y el decoder genera tokens de texto de forma autorregresiva. La variante turbo reduce el número de capas del decoder respecto a large-v3 (de 32 a 4 capas), lo que rebaja el coste computacional de la decodificación y acelera la inferencia, a costa de una ligera pérdida de precisión en algunos idiomas y acentos. El dato de parámetros totales (808,9 M) corresponde a esta configuración turbo.

Esta publicación concreta no incluye reentrenamiento ni ajuste fino: el autor declara explícitamente que los pesos originales se convirtieron a GGUF y se cuantizaron a Q8_0. No se dispone de información sobre el dataset de entrenamiento original en la información proporcionada; el modelo base de OpenAI se entrenó con datos de audio supervisados multilingües y datos de traducción, pero esos detalles no se detallan en esta ficha. La cuantización Q8_0 mantiene los pesos en 8 bits, con una pérdida de calidad mínima respecto a los pesos originales en fp16/fp32.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, incluido castellano, catalán, euskera y gallego.
- Traducción de audio a texto en inglés (capacidad heredada de Whisper).
- Detección automática de idioma en el audio de entrada.
- Segmentación y marcas de tiempo por segmento (timestamps) para alinear la transcripción con el audio.
- Funcionamiento con audio de hasta 30 segundos por ventana, con procesamiento por segmentos para audios más largos.
- Robustez ante ruido de fondo moderado y distintos acentos, según el comportamiento del modelo base.
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte audio de hasta 30 segundos por segmento en texto con marcas de tiempo, lo que permite generar actas y resúmenes a partir de grabaciones de varias horas procesadas por tramos.
- Subtitulado automático de vídeo: la salida con timestamps facilita la generación de ficheros de subtítulos alineados con la pista de audio, útil en pipelines de publicación de contenido.
- Dictado y accesibilidad: integración en aplicaciones de escritorio para convertir voz en texto en tiempo real, aprovechando el formato GGUF para ejecución local sin conexión.
- Atención al cliente con transcripción de llamadas: procesamiento por lotes de grabaciones telefónicas para extraer texto y alimentar sistemas de análisis de calidad o búsqueda.
- Investigación lingüística multilingüe: transcripción de corpus de audio en 99 idiomas, incluidos idiomas de bajos recursos, para estudios comparativos o anotación de datasets.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio o vídeo para indexar y permitir búsqueda por texto en bibliotecas de medios.
- Asistentes de voz locales: despliegue en dispositivos sin conexión a internet gracias a la cuantización Q8_0 y al formato GGUF, con requisitos de memoria moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q8_0 ocupa aproximadamente 0,9 GB, por lo que la inferencia requiere del orden de 1 a 2 GB de memoria, dependiendo del backend y del tamaño del lote de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1650, RTX 3050 o superiores; para procesamiento por lotes de audio largo se recomienda RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp y sus derivados (whisper.cpp, Ollama cuando soporte el fichero), así como backends que acepten GGUF. No se garantiza compatibilidad con vLLM o TGI para este formato concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Close180/whisper-large-v3-turbo-gguf | 808,9 M | 30 s por segmento | 99 | Apache 2.0 | GGUF Q8_0 |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | 30 s por segmento | 99 | Apache 2.0 | safetensors / PyTorch |
| openai/whisper-large-v3 | 1.550 M (aprox.) | 30 s por segmento | 99 | Apache 2.0 | safetensors / PyTorch |
| openai/whisper-small | 244 M (aprox.) | 30 s por segmento | 99 | Apache 2.0 | safetensors / PyTorch |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de esta cuantización concreta frente a alternativas de otros fabricantes. La diferencia principal frente al modelo original es el formato GGUF y la cuantización Q8_0, que reduce el tamaño del fichero y facilita el despliegue local, a cambio de una posible pérdida mínima de precisión.

## Limitaciones y advertencias

- Es una cuantización Q8_0: puede presentar una ligera degradación en la precisión de transcripción respecto a los pesos originales en fp16, especialmente en audio con ruido o idiomas de bajos recursos.
- El modelo base Whisper tiene sesgos conocidos hacia determinados acentos, dialectos y variedades lingüísticas, derivados de la distribución de sus datos de entrenamiento.
- Riesgo de alucinación: Whisper puede generar texto que no corresponde al audio en segmentos silenciosos o con ruido extremo, un comportamiento documentado en el modelo original.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación externa y pueden perder coherencia entre tramos.
- No soporta tool calling, agentes ni razonamiento; su uso está restringido a ASR y traducción de audio.
- La licencia Apache 2.0 permite uso comercial, pero el autor de esta conversión no ofrece garantías sobre el fichero GGUF; se recomienda verificar el sha256 publicado antes de usarlo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria de esta conversión concreta.
- No se dispone de información sobre el proceso exacto de conversión a GGUF ni sobre pruebas de calidad realizadas por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Close180/whisper-large-v3-turbo-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (referencia del modelo base): no disponible en la información proporcionada
- Repositorio whisper.cpp: no disponible en la información proporcionada
- Repositorio llama.cpp: no disponible en la información proporcionada
