# jssaluja/sggs-asr-sravaani-v8-coreml

## Resumen

sggs-asr-sravaani-v8-coreml es un export en formato Core ML de un modelo de reconocimiento automático del habla (ASR) basado en CTC, especializado en gurbani en panyabi (`pa`). Lo publica el usuario jssaluja y deriva de ARTPARK-IISc/SraVaani-1.0; en concreto, exporta el checkpoint promediado "v8" mediante el grafo ONNX v8 equivalente, restaurando los pesos float de MatMul del checkpoint final antes de la conversión. El objetivo es ejecutar el reconocimiento de forma local en dispositivos Apple con iOS 17.0 o superior, incluyendo posibles aceleraciones por Neural Engine.

El repositorio incluye dos variantes empaquetadas: FP16 y pesos int8 comprimidos por canal, ambas con entrada y salida en float32 y una ventana fija de exactamente 8 segundos de audio PCM mono a 16000 Hz. La salida es un tensor de log-probabilidades CTC con 513 clases (512 tokens BPE más el blank), que se decodifica con el tokenizador SentencePiece incluido (`bpe.model`, 512 piezas).

Es relevante porque demuestra cómo llevar un modelo ASR especializado a un entorno móvil cerrado (Core ML) manteniendo trazabilidad de revisiones y hashes, pero con una validación limitada: los paquetes no se han ejecutado en macOS ni en iPhone, por lo que la precisión, latencia y compatibilidad real con Neural Engine en el runtime de Apple no están verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico CTC (salida log_probs por fotograma) exportado como Core ML ML Program; tamaño del transformer base no disponible |
| Parametros totales | no disponible (tamaño del repo Core ML: 1.3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | No es un modelo de contexto de texto: ventana fija de audio de 8 segundos (128000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP16 (pesos y cómputo) e int8 simétrico por canal comprimido con cómputo FP16 |
| Idiomas soportados | panyabi (`pa`), orientado a gurbani |
| Licencia | no disponible |
| Formato de pesos | Core ML `.mlpackage` (ML Program); tokenizador SentencePiece `bpe.model`; metadatos `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocimiento acústico CTC emitido como Core ML ML Program de forma fija. Se exporta el checkpoint promediado "v8" a partir del grafo ONNX v8 equivalente, restaurando previamente en float los pesos de las operaciones MatMul del checkpoint final. La interfaz declara una entrada `audio` de forma `Float32[1, 128000]` (8 segundos exactos de PCM mono a 16000 Hz normalizado a [-1, 1]) y una salida `log_probs` de forma `Float32[1, 100, 513]`, es decir, 100 fotogramas a 80 ms por fotograma y 513 clases CTC (512 piezas BPE más el blank de ID 512).

Existen además dos salidas opcionales de 47 clases (`base_log_probs` y `first_log_probs`), correspondientes a las cabezas de letra base y primera letra del entrenamiento, con 46 símbolos (letras y espacio) y blank de ID 46; se pueden ignorar leyendo solo `log_probs`. La decodificación consiste en tomar el argmax por fotograma, colapsar duplicados contiguos, eliminar el blank 512 y decodificar con el `bpe.model` de este repositorio. No se proporcionan datos de número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible. El modelo acústico no incluye modelo de lenguaje, alineamiento forzado, marcas temporales ni identificadores de versículos.

## Capacidades

- Reconocimiento automático del habla en panyabi orientado a gurbani, con salida CTC por fotograma.
- Ventana de audio fija de 8 segundos a 16 kHz mono; las ventanas más cortas se rellenan por la derecha y las predicciones sobre el relleno deben ignorarse.
- Salida de log-probabilidades CTC (100 fotogramas, 513 clases) decodificable con el tokenizador BPE SentencePiece incluido.
- Salidas auxiliares opcionales de las cabezas de letra base y primera letra del entrenamiento (47 clases cada una).
- Ejecución local en Apple (Core ML ML Program, objetivo mínimo iOS 17.0), con variante FP16 y variante int8 comprimida.
- Trazabilidad de la conversión: hashes SHA-256 en `config.json` y comparación de paridad en Linux en `pre_coreml_parity.json`.
- No incluye: modelo de lenguaje, puntuación, alineamiento forzado, marcas temporales, identificación de versículos, traducción ni capacidades multimodales o de tool calling.

## Casos de uso

- Reconocimiento de recitación gurbani en aplicaciones iOS: capturar fragmentos de 8 segundos, ejecutar el `.mlpackage` en el dispositivo y decodificar con `bpe.model` para mostrar el texto reconocido sin depender de servidores externos.
- Búsqueda de versículos por audio (con un índice CTC construido por el desarrollador): el autor indica que puede usarse un índice de versículos CTC creado para este checkpoint, permitiendo localizar pasajes a partir de voz.
- Asistencia a la lectura devocional: comparar la salida del modelo con un texto de referencia para señalar desviaciones de pronunciación de forma offline.
- Primer paso en pipelines móviles de subtitulado o transcripción de contenido religioso en panyabi, con procesado por tramos de 8 segundos.
- Prototipos de accesibilidad para usuarios que quieren dictar texto en panyabi en entornos sin conexión.
- Evaluación comparativa de ASR en dispositivo: usar las dos variantes (FP16 e int8) para medir el compromiso entre tamaño y precisión en hardware Apple mediante `scripts/check_apple_runtime.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `pre_coreml_parity.json`, que compara la entrada TorchScript de forma fija usada en la conversión frente al ONNX FP32 restaurado y frente al export int8 ONNX, pero no son métricas de precisión ni de rendimiento sobre el runtime de Core ML.

## Requisitos de hardware

- Tamaño del repositorio: 1.3 GB, incluyendo dos `.mlpackage` (FP16 e int8) y el tokenizador.
- Ejecución en dispositivos Apple con iOS 17.0 o superior; compatibilidad con Neural Engine no verificada según el propio autor.
- La entrada es de 128000 muestras float32 (unos 0,5 MB por ventana), y la salida principal `Float32[1, 100, 513]` ronda las 205 200 operaciones de float por ventana.
- No se indican GPU, VRAM, latencia ni throughput estimados; no disponibles.
- Conversión reproducible en Linux/macOS con Python, `torch`, `torchvision`, `onnx`, `onnxruntime`, `onnx2torch==1.5.15`, `coremltools==9.0`, `numpy`, `scipy`, `sentencepiece` y `tqdm`.
- Validación en dispositivo Apple mediante `scripts/check_apple_runtime.py` sobre un paquete de paridad preparado localmente.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Ventana / contexto | Licencia | Notas |
|---|---|---|---|---|---|
| sggs-asr-sravaani-v8-coreml (este) | ASR CTC Core ML, FP16 e int8 | pa (gurbani) | 8 s fijos, 100 fotogramas | no disponible | Export Core ML para iOS 17.0; sin benchmark en Core ML |
| sggs-asr-sravaani-v8-onnx | ASR CTC ONNX | pa (gurbani) | ventana fija, incluye fotograma extra | no disponible | Referencia de la conversión; incluye detalles de entrenamiento y evaluación |
| ARTPARK-IISc/SraVaani-1.0 | Modelo base ASR | pa | no disponible | no disponible | Modelo original del que deriva el export |

No hay datos de benchmarks ni de licencia para establecer una comparación cuantitativa con alternativas; no disponible.

## Limitaciones y advertencias

- Validación incompleta: los `.mlpackage` se reabrieron y comprobaron estructuralmente, pero no se ejecutaron en macOS ni en iPhone; no hay medidas de precisión, latencia, memoria ni compatibilidad con Neural Engine en Core ML.
- Ventana estricta de 8 segundos a 16 kHz: audios más cortos deben rellenarse por la derecha e ignorar las predicciones del relleno; los más largos requieren segmentación y fusión manual.
- Dependencia estricta del tokenizador: debe usarse el `bpe.model` de este repositorio y cualquier índice CTC construido para este checkpoint.
- El modelo acústico carece de modelo de lenguaje, puntuación, marcas temporales, alineamiento forzado e identificadores de versículos, lo que limita la calidad de transcripción en ausencia de un LM o índice externo.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Dominio muy restringido (gurbani en panyabi) y un único idioma (`pa`); el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación o salidas incorrectas en audio ruidoso, con acentos no representados o con recitación rápida; no hay datos publicados sobre tasas de error en Core ML.
- Las salidas auxiliares `base_log_probs` y `first_log_probs` (ID de blank 46) no deben confundirse con la salida principal (513 clases, blank 512).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v8-coreml
- Checkpoint v8 promediado (fuente): https://huggingface.co/jssaluja/sravaani-sggs-v7-augv7-avg-a90/tree/2fabccaf2f6bbe3cb9b77eecf5f5ea962fc4fe0c
- Export ONNX v8: https://huggingface.co/jssaluja/sggs-asr-sravaani-v8-onnx/tree/744c18f48f7847277b23ee23c5448b94046e40bd
- Model card ONNX: https://huggingface.co/jssaluja/sggs-asr-sravaani-v8-onnx
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
