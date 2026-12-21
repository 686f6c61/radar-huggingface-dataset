# jssaluja/sggs-asr-sravaani-v6-onnx

## Resumen

`sggs-asr-sravaani-v6-onnx` es una exportación a ONNX con cuantización dinámica int8 de un modelo de reconocimiento automático del habla (ASR) en panyabí escrito en gurmuji. Lo publica el usuario `jssaluja` y deriva de `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75`, un ajuste fino con cabecera CTC del modelo base `ARTPARK-IISc/SraVaani-1.0`. El vocabulario es un SentencePiece de 512 piezas orientado al corpus de Gurbani (escritura sagrada sij), y el modelo está especializado en transcribir recitación y canto religioso en panyabí.

La relevancia práctica del artefacto es su empaquetado: el frontend de audio, el encoder y la cabecera CTC están dentro de un único grafo ONNX de 641.525.574 bytes (unos 0,6 GB), cuantizado dinámicamente en los operadores MatMul y pensado para inferencia en CPU sin GPU. Acepta PCM mono float32 a 16 kHz y devuelve log-probabilidades CTC a 12,5 fotogramas por segundo para 513 clases (512 tokens más blank en el índice 512). El repositorio incluye además el tokenizador `bpe.model`, un `config.json` con digests SHA-256 y salidas opcionales auxiliares (`base_log_probs` y `first_log_probs`) que reproducen cabeceras de letras base y de primera letra usadas durante el entrenamiento.

Es un modelo de nicho, con 48 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados en la información disponible. Su interés está en el despliegue ligero en CPU de transcripción de Gurbani, no en cobertura multilingüe ni en tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con cabecera CTC (derivado de ARTPARK-IISc/SraVaani-1.0); frontend, encoder y CTC dentro de un único grafo ONNX |
| Parametros totales | no disponible (el fichero int8 pesa 641.525.574 bytes; el número de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico CTC; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | int8 dinámica sobre operadores MatMul (único fichero `sggs-asr-sravaani-v6.int8.onnx`) |
| Idiomas soportados | panyabí (`pa`, `pan`), escritura gurmuji |
| Licencia | no disponible |
| Formato de pesos | ONNX (`sggs-asr-sravaani-v6.int8.onnx`) + SentencePiece (`bpe.model`) + `config.json` |

Datos adicionales del artefacto: entrada `audio` de forma `[1, samples]` en float32 a 16.000 Hz mono y `audio_len` int64 de forma `[1]`; salidas `log_probs` (513 clases) y `out_len`; blank ID = 512; tasa de salida de 12,5 fotogramas por segundo; SHA-256 del ONNX `207457332a2cf5a24bb672a3fdb0165dcceb59e1ec29140369c3d50f43a2a2e1`; SHA-256 del tokenizador `c141fadc8d60f5888a3a418c75c05e11637c24113736397a8bc66db67b07551d`; tamaño del tokenizador 246.542 bytes; tamaño del repo 0,6 GB.

## Arquitectura y entrenamiento

El modelo es un sistema ASR híbrido clásico encoder-CTC: un frontend de extracción de características de audio alimenta un encoder tipo transformer (heredado de `ARTPARK-IISc/SraVaani-1.0`) y la salida pasa por una cabecera CTC de 513 clases sobre un vocabulario SentencePiece de 512 piezas construido para Gurbani. El checkpoint exportado corresponde al promedio final (`avg-a75`) del ajuste fino `sravaani-sggs-v5-augkirtan-avg-a75`, entrenado sobre audio de kirtan (canto religioso) aumentado. La exportación a ONNX integra frontend, encoder y cabecera en un solo grafo y aplica cuantización dinámica int8 a los MatMul, sin recuantizar el resto de operadores.

El grafo expone dos salidas auxiliares opcionales que reflejan cabeceras adicionales del entrenamiento: `base_log_probs`, con las log-probabilidades CTC de una cabecera de letras base (las letras de cada palabra sin signos vocálicos, palabras separadas por espacios, 46 símbolos más blank en el índice 46), y `first_log_probs`, con la cabecera de primera letra de cada palabra (misma cardinalidad de 46 símbolos más blank). Ambas son opcionales: basta con solicitar `log_probs` y `out_len` para ignorarlas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; al ser un modelo CTC puro, no hay decodificación con modelo de lenguaje ni alineamiento forzado.

## Capacidades

- Reconocimiento automático del habla en panyabí (gurmuji) mediante decodificación CTC greedy sobre log-probabilidades por fotograma.
- Transcripción de recitación y canto religioso (kirtan) de Gurbani, dominio para el que se ajustó el modelo.
- Inferencia en CPU con ONNX Runtime (`CPUExecutionProvider`), sin dependencia de GPU.
- Salida a 12,5 fotogramas por segundo con 513 clases (512 tokens SentencePiece más blank en el índice 512).
- Salidas auxiliares opcionales de letras base y primera letra (`base_log_probs`, `first_log_probs`), útiles para post-procesado o verificación ortográfica.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento: es un modelo acústico CTC puro.
- No calcula marcas de tiempo por palabra ni alineamiento forzado.
- No realiza decodificación con modelo de lenguaje; la salida es texto acústico crudo.

## Casos de uso

- Transcripción de grabaciones de kirtan y recitación de Gurbani en CPU: el modelo acepta PCM mono a 16 kHz y devuelve texto gurmuji directamente, lo que permite procesar archivos de audio en servidores sin GPU o en equipos de sobremesa.
- Archivado y búsqueda de audio religioso: transcribir horas de grabaciones para indexarlas y hacerlas consultables por texto, aprovechando que el grafo ONNX es autocontenido (0,6 GB) y no requiere pipeline externo de features.
- Herramientas de accesibilidad para comunidades panyabíes: subtitulado aproximado de discursos o lecturas en gurmuji, con revisión humana posterior obligatoria porque la salida es texto acústico sin modelo de lenguaje.
- Aplicaciones móviles o embebidas offline: el tamaño int8 y la ejecución en CPU con ONNX Runtime facilitan el despliegue en dispositivos sin acelerador, integrándose con `onnxruntime` y `sentencepiece` desde Python o desde bindings nativos.
- Pre-anotación para creación de corpus: generar transcripciones iniciales de audio no etiquetado que luego se corrigen manualmente, acelerando la construcción de datasets de Gurbani.
- Verificación ortográfica asistida: las salidas auxiliares `base_log_probs` y `first_log_probs` permiten comprobar la consonancia de letras base y primeras letras frente a un texto de referencia de Gurbani antes de mostrar la transcripción al usuario.
- Investigación en ASR de bajos recursos: punto de partida reproducible (con SHA-256 de pesos y tokenizador) para experimentos de cuantización o ajuste fino en panyabí escrito en gurmuji.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; el modelo está pensado para CPU. El fichero int8 ocupa 641.525.574 bytes (unos 0,6 GB), por lo que la huella en memoria es del orden de 1 GB o algo inferior en CPU, sin datos oficiales de pico de RAM.
- GPU recomendadas: no se documentan; el ejemplo de la model card usa `CPUExecutionProvider`. En GPU podría ejecutarse con `CUDAExecutionProvider` o `TensorrtExecutionProvider` de ONNX Runtime, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, por tamaño (0,6 GB de pesos), aunque no hay soporte ni cifras oficiales para tarjetas como RTX 4090 o similares.
- Opciones de despliegue: ONNX Runtime (Python, con `huggingface_hub`, `onnxruntime`, `sentencepiece`, `soundfile`, `scipy`, `numpy`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jssaluja/sggs-asr-sravaani-v6-onnx` | no disponible (ONNX int8 de 641.525.574 bytes) | no aplica (CTC acústico) | sin benchmarks publicados | no disponible | ONNX en Hugging Face |
| `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75` (modelo base) | no disponible | no aplica (CTC acústico) | sin benchmarks publicados | no disponible | pesos originales en Hugging Face |
| `ARTPARK-IISc/SraVaani-1.0` (modelo raíz) | no disponible | no aplica (CTC acústico) | sin benchmarks publicados | no disponible | Hugging Face |

La comparativa se limita a la cadena de derivación declarada en la model card; no hay datos de parámetros, licencia ni evaluación para ninguno de los tres, por lo que no es posible una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- La salida es texto acústico crudo y debe contrastarse con el texto real de Gurbani antes de mostrarse a usuarios; el propio autor lo advierte.
- No realiza decodificación con modelo de lenguaje ni alineamiento forzado, lo que incrementa el riesgo de errores ortográficos y de segmentación de palabras.
- No calcula marcas de tiempo por palabra, por lo que no sirve para tareas de subtitulado sincronizado fino.
- Cobertura limitada a panyabí en gurmuji y al dominio de Gurbani/kirtan; no hay datos de rendimiento fuera de ese dominio ni en otros idiomas o escrituras.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o revisar el modelo base antes de un despliegue productivo.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre un corpus religioso concreto, es esperable un sesgo hacia ese registro lingüístico.
- Riesgo de alucinación: en un modelo CTC puro el riesgo se manifiesta como inserciones, omisiones y sustituciones de tokens, no como texto inventado por un modelo generativo.
- Cuantización int8 dinámica solo en MatMul: puede degradar ligeramente la precisión frente a los pesos originales; no se publican métricas comparativas.
- Repositorio con muy baja adopción (48 descargas, 0 likes) y sin evaluación independiente; trátese como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v6-onnx
- Modelo base (ajuste fino): https://huggingface.co/jssaluja/sravaani-sggs-v5-augkirtan-avg-a75
- Modelo raíz: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/jssaluja/sravaani-sggs-v5-augkirtan-avg-a75/tree/38cc3559415c50dcde8a2a65895cd227efeccd04
