# debdut/visai-openspeech-offline-flash-preview-coreml

## Resumen

VISAI OpenSpeech Offline Flash Preview (CoreML FP16) es una conversión a CoreML en precisión FP16 del modelo de reconocimiento automático del habla VISAI-AI/visai-openspeech-offline-flash-preview, publicada por el usuario debdut. Se trata de un modelo ASR offline basado en arquitectura FastConformer con decodificación CTC, pensado para ejecutarse íntegramente en dispositivo en hardware Apple (Neural Engine) sin conexión a red. El repositorio ocupa 0,5 GB y el artefacto principal (`encoder_ane_0.mlmodelc`) pesa 531,02 MB.

El modelo cubre tres idiomas (tailandés, inglés y chino) con un vocabulario SentencePiece de 21.885 tokens y devuelve marcas temporales a resolución de 80 ms, con ventaneo automático de 15 s (240.000 muestras) para audio más largo. Su relevancia radica en que ofrece una alternativa local, sin cuantización y compatible con Swift/iOS, para transcripción multilingüe en tiempo real en dispositivos Apple, con un RTFx declarado de 300,77x sobre muestras de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s (240.000 muestras a 16 kHz) con ventaneo automatico para audio mas largo |
| Tipos de cuantizacion | FP16 (sin cuantizacion adicional; conversion CoreML) |
| Idiomas soportados | Tailandes (th), ingles (en), chino (zh) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CoreML (`encoder_ane_0.mlmodelc`, 531,02 MB); repo de 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia FastConformer, un encoder Conformer con subsampling de factor 8 que produce una resolución temporal de 80 ms por token. La decodificación es CTC greedy, con `blank=0` y `text0=888` sobre un vocabulario SentencePiece de 21.885 tokens. El frontend de características (pre-énfasis con `preemph=0.97` y mel Slaney de 80 bandas, `16 kHz`, `n_fft=512`, `win_length=400`, `hop_length=160`) está embebido directamente en el artefacto `encoder_ane_0.mlmodelc`, de modo que la entrada al modelo es la forma de onda cruda.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR CTC). La conversión a CoreML en FP16 está orientada al Apple Neural Engine y mantiene intactas las capacidades del modelo original: reconocimiento multilingüe, marcas temporales por token y ventaneo automático.

## Capacidades

- Reconocimiento automático del habla offline en tailandés, inglés y chino.
- Salida con marcas temporales por token a resolución de 80 ms en formato `{"text": ..., "tokens": [{"start", "end", "text"}]}` (tiempos en segundos).
- Ventaneo automático de 15 s (240.000 muestras) para audio de mayor duración.
- Frontend de audio integrado (pre-énfasis + mel Slaney) que acepta forma de onda a 16 kHz.
- Ejecución en Apple Neural Engine mediante CoreML, sin conexión a red.
- Compatibilidad con Swift/iOS a través de `VisaiCTCMetalSpeech.swift`, `ios_ane_config.json`, `vocab.txt` y `encoder_ane_0.mlmodelc`.
- No se declaran capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de voz en aplicaciones iOS offline: el modelo se integra como `.mlmodelc` en una app Swift y transcribe audio del micrófono sin enviar datos a servidores, gracias a la ejecución en Neural Engine y al ventaneo automático de 15 s.
- Subtitulado con marcas temporales: la salida por token a 80 ms permite generar subtítulos sincronizados en inglés, tailandés o chino para vídeo grabado en dispositivo.
- Dictado multilingüe en macOS/iOS: sustitución de teclados o asistentes de voz que alternan entre los tres idiomas soportados sin cambiar de modelo.
- Procesado por lotes de grabaciones en local: transcripción de archivos WAV de 16 kHz en un Mac con Neural Engine, con un RTFx declarado de 300,77x sobre FLEURS.
- Indexación y búsqueda de audio archivado: generar transcripciones con timestamps para alimentar índices de búsqueda textual sobre grabaciones de reuniones o llamadas.
- Investigación en ASR multilingüe de bajo recurso: el modelo sirve como referencia reproducible en CoreML para comparar FastConformer CTC frente a otras implementaciones en dispositivos Apple.
- Transcripción en entornos sin conectividad: escenarios de campo, aviación o zonas sin cobertura donde no es posible usar servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 8 muestras de FLEURS por idioma (8 `en` + 8 `th` + 8 `zh`):

| Metrica | Global | en | th | zh |
|---|---|---|---|---|
| RTFx | 300,77x | 284,27x | 302,91x | 311,25x |
| WER | 34,70% | 9,62% | no disponible | no disponible |
| CER | 9,50% | 4,91% | 7,59% | 27,11% |
| Tiempo de carga | 17,778 s | — | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Ejecución en Apple Neural Engine mediante CoreML; el artefacto `encoder_ane_0.mlmodelc` pesa 531,02 MB en FP16.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el tamaño del artefacto sugiere un consumo de memoria del orden de 0,5-1 GB en dispositivo.
- GPU recomendadas: hardware Apple con Neural Engine (Apple Silicon y chips A-series compatibles con CoreML); no se especifican modelos concretos de iPhone, iPad o Mac.
- No está pensado para GPUs NVIDIA (A100, H100, RTX 4090); el formato CoreML no es ejecutable en esas plataformas.
- Opciones de despliegue: CoreML en iOS/macOS con `VisaiCTCMetalSpeech.swift`; el repositorio incluye `infer_coreml.py` para inferencia en Python.
- Latencia y throughput: RTFx global de 300,77x y tiempo de carga de 17,778 s según el benchmark del autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo original VISAI-AI/visai-openspeech-offline-flash-preview sería el punto de comparación natural (misma arquitectura FastConformer CTC y mismos idiomas), pero no se han facilitado sus especificaciones ni métricas en esta ficha.

## Limitaciones y advertencias

- El CER en chino es elevado (27,11% sobre las 8 muestras de FLEURS evaluadas), lo que indica un rendimiento sensiblemente inferior en `zh` frente a `en` y `th`.
- El benchmark se basa en solo 24 muestras (8 por idioma); los resultados tienen alta varianza y no deben extrapolarse a dominios reales.
- El modelo está limitado a tres idiomas (th, en, zh); no cubre castellano ni otras lenguas.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar implicaciones para uso comercial en productos propietarios.
- El formato CoreML restringe el despliegue a hardware Apple; no es portable a servidores Linux con GPU NVIDIA sin reconversión.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento; no se documentan métricas en esas condiciones.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios específicos.
- El tiempo de carga declarado (17,778 s) puede afectar a aplicaciones con requisitos de arranque rápido.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/visai-openspeech-offline-flash-preview-coreml
- Modelo original: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
