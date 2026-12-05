# loom-ai-org/whisper-small-loom

## Resumen

Whisper Small Loom es una exportación del modelo de reconocimiento automático del habla (ASR) `openai/whisper-small` al formato GGUF propietario del motor loom.cpp, realizada por el proyecto loom-ai-org. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son idénticos a los del modelo original de OpenAI y lo único que cambia es el empaquetado. El repositorio incluye un único fichero GGUF autodescriptivo que contiene las topologías de grafo, el tokenizador y el script de control (driver) necesarios para ejecutar el modelo dentro del ecosistema loom.

El modelo base es un transformer encoder-decoder de aproximadamente 242 millones de parámetros, diseñado para transcribir audio en 99 idiomas y para traducir voz a texto en inglés. Su relevancia actual radica en que permite ejecutar ASR multilingüe dentro de la pila loom sin depender de PyTorch ni de las dependencias habituales de Transformers, lo que simplifica el despliegue en entornos con recursos limitados.

La ficha se centra en lo que aporta esta exportación concreta (formato, runtime, API de streaming) y en las características heredadas del modelo original. Cualquier dato no documentado en la información disponible se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, OpenAI) |
| Parametros totales | 241.751.397 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper; el runtime aplica ventaneo automático) |
| Tipos de cuantizacion | no disponible (el repo distribuye un unico fichero GGUF; no se detallan variantes) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (single-file, autodescriptivo, generado con loom-exporter) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Small original: un encoder que procesa espectrogramas mel logarítmicos de 80 canales sobre ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto con marcas de tiempo opcionales. El modelo tiene 12 capas en encoder y 12 en decoder, con dimensión de modelo de 768 y 12 cabezas de atención, lo que suma los 241,75 millones de parámetros indicados. No hay innovaciones arquitectónicas propias de esta exportación: el cambio es de empaquetado, no de cómputo.

Sobre el entrenamiento, esta ficha no aporta información nueva: los pesos son los de `openai/whisper-small`, entrenado por OpenAI con 680.000 horas de audio etiquetado o pseudo-etiquetado, sin datos de RLHF ni DPO (Whisper es un modelo supervisado puro de ASR). La innovación técnica relevante de esta versión es el formato: un GGUF que embebe el grafo, el tokenizador y un driver con todos los argumentos documentados, ejecutable mediante `loom-py-rt` sin necesidad de cargar PyTorch. El runtime se encarga del ventaneo de audio largo, del seek a la última marca de tiempo cerrada y de la decodificación en streaming.

## Capacidades

- Transcripción de voz a texto multilingüe en 99 idiomas, con detección automática de idioma si se omite el parámetro `language`.
- Traducción de voz a inglés mediante `task="translate"`.
- Generación de marcas de tiempo por segmento (`timestamps=True`), con inicio y fin de cada fragmento.
- Decodificación en streaming: el objeto `stream()` acepta audio por trozos y devuelve actualizaciones incrementales, con indicador `revised` cuando el texto previo cambia.
- Ventaneo automático de ficheros largos por parte del runtime, con seek a la última marca de tiempo cerrada en lugar de corte a stride fijo.
- Entrada de audio mono en float a 16 kHz.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene visión, audio generation ni modo thinking.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio de 16 kHz y devuelve segmentos con marcas de tiempo, lo que permite generar actas alineadas con el audio y buscar por minuto.
- Subtitulado automático de vídeo: la salida por segmentos con `start` y `end` se mapea directamente a ficheros SRT o VTT, y el ventaneo automático evita cortes a mitad de frase en vídeos largos.
- Traducción de contenido hablado a inglés: con `task="translate"` se puede generar una transcripción en inglés de audio en cualquiera de los 99 idiomas, útil para indexar contenido multilingüe.
- Asistentes de voz en tiempo real: el modo streaming permite empujar audio segundo a segundo desde un micrófono y mostrar la transcripción conforme crece, con revisión de texto previo cuando el modelo redecodifica.
- Despliegue en dispositivos con recursos limitados: al ser un GGUF de 242 M de parámetros ejecutado con loom-py-rt, cabe en entornos sin PyTorch y con requisitos de memoria moderados, lo que facilita su integración en aplicaciones de escritorio o edge.
- Accesibilidad: transcripción en vivo de conversaciones para personas con discapacidad auditiva, aprovechando la detección automática de idioma y la salida incremental.
- Análisis de llamadas de atención al cliente: transcripción por segmentos con marcas de tiempo para alimentar sistemas de QA y búsqueda sobre el contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de WER, latencia ni throughput, y los resultados de búsqueda web no aportan datos técnicos sobre el modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 242 M de parámetros en FP16 ocupa aproximadamente 0,5 GB de pesos, pero el repo no detalla la cuantización del GGUF distribuido.
- GPU recomendadas: no disponible. No se documentan requisitos mínimos ni GPU validadas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño, es plausible que quepa en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: `loom-py-rt` (PyPI, extra `[hub]`) sobre el motor loom.cpp. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| whisper-small-loom | 241,75 M | ventana de 30 s por segmento (ventaneo en runtime) | 99 | apache-2.0 | GGUF (loom.cpp) | Exportación del original; runtime loom-py-rt |
| openai/whisper-small | 241,75 M | ventana de 30 s por segmento | 99 | apache-2.0 | safetensors / PyTorch | Modelo original; requiere Transformers |
| whisper-base | 74 M | ventana de 30 s por segmento | 99 | apache-2.0 | safetensors / PyTorch | Menor precisión, menor coste |
| whisper-medium | 769 M | ventana de 30 s por segmento | 99 | apache-2.0 | safetensors / PyTorch | Mayor precisión, mayor coste |

La comparativa se limita a la familia Whisper porque la información disponible no incluye otros modelos ASR comparables. Los datos de whisper-base y whisper-medium son de conocimiento general de la familia y no se han verificado en esta búsqueda.

## Limitaciones y advertencias

- Alucinación: Whisper puede generar texto plausible en tramos de silencio, ruido o audio musical, un comportamiento conocido de la familia y no corregido en esta exportación.
- Sesgos: los pesos son los originales de OpenAI; los sesgos de reconocimiento por acento, dialecto y género del modelo base se heredan sin cambios.
- Idiomas: aunque se listan 99 idiomas, el rendimiento es muy desigual; los idiomas con pocos datos de entrenamiento tienen tasas de error elevadas. No hay métricas por idioma en esta información.
- Contexto: la ventana nativa es de 30 segundos por segmento; el manejo de audio largo depende del ventaneo del runtime y puede producir cortes o solapamientos según el contenido.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime loom.cpp, que no se detallan en la información disponible.
- Madurez del ecosistema: loom-py-rt y loom.cpp son proyectos de nicho con pocas descargas (303 en este repo, 0 likes); la API puede cambiar y el soporte comunitario es limitado.
- Formato propietario: el GGUF de loom no es necesariamente compatible con llama.cpp u otras herramientas GGUF estándar; requiere el runtime específico.
- Sin benchmarks: no hay datos publicados de WER ni de latencia que permitan validar el rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/whisper-small-loom
- Modelo base: https://huggingface.co/openai/whisper-small
- Runtime loom-py: https://github.com/loom-ai-org/loom-py
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Paquete PyPI: https://pypi.org/project/loom-py-rt/
