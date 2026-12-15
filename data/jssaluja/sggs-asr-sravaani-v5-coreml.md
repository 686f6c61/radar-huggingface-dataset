# jssaluja/sggs-asr-sravaani-v5-coreml

## Resumen

sggs-asr-sravaani-v5-coreml es una exportación a Core ML de un modelo de reconocimiento automático del habla (ASR) en panyabí, especializado en la recitación del Guru Granth Sahib (Gurbani). Lo publica el usuario jssaluja a partir del checkpoint CTC v5 de SraVaani, un modelo base desarrollado por ARTPARK-IISc. El paquete convierte el grafo ONNX v5 a un programa Core ML de tamaño fijo para su ejecución en iOS 17.0 o superior, con pesos en FP16 o int8 y una ventana de audio fija de 8 segundos.

El modelo resuelve la transcripción de audio en panyabí en dispositivos Apple, sin necesidad de servidor, mediante un cabezal CTC acústico que produce log-probabilidades por fotograma (100 fotogramas a 80 ms cada uno, 513 clases). No incluye modelo de lenguaje, alineamiento forzado, marcas temporales ni identificadores de versículos, por lo que su salida debe decodificarse con el tokenizador SentencePiece BPE de 512 piezas incluido en el repositorio.

Es relevante porque permite integrar ASR de Gurbani en aplicaciones iOS nativas con el Neural Engine, aunque la propia model card advierte de que las comprobaciones realizadas no ejecutan los paquetes compilados en macOS ni en iPhone, por lo que no hay mediciones de precisión, latencia ni memoria en Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal acústica CTC exportada a Core ML ML Program (modelo base ARTPARK-IISc/SraVaani-1.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventana de audio fija de 8 s, 128000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP16 e int8 por canal simétrico (dos paquetes .mlpackage) |
| Idiomas soportados | panyabí (pa) |
| Licencia | no disponible |
| Formato de pesos | Core ML ML Program (.mlpackage), tokenizador SentencePiece BPE (bpe.model) |

## Arquitectura y entrenamiento

El modelo es un cabezal acústico CTC derivado de SraVaani-1.0 de ARTPARK-IISc, exportado desde un grafo ONNX v5 que corresponde a un checkpoint CTC promediado de Gurbani. La exportación restaura los pesos MatMul en coma flotante del checkpoint final antes de la conversión a Core ML. La entrada es un tensor `audio` de tipo Float32[1, 128000] (8 segundos exactos de PCM mono a 16 kHz normalizado a [-1, 1]); la salida principal es `log_probs` Float32[1, 100, 513], con 100 fotogramas a 80 ms por fotograma y 513 clases (512 tokens BPE más el blank 512). Opcionalmente expone dos salidas adicionales, `base_log_probs` y `first_log_probs`, de forma Float32[1, 100, 47] sobre 46 símbolos (letras y espacio) con blank ID 46, correspondientes a cabezales auxiliares del entrenamiento.

La decodificación se realiza tomando el argmax por fotograma, colapsando IDs duplicados contiguos, eliminando el blank 512 y decodificando los IDs restantes con el `bpe.model` del repositorio. Se ofrecen dos variantes: `SraVaaniV5_8s_fp16.mlpackage` (pesos y cómputo FP16 con entrada y salida float32) y `SraVaaniV5_8s_w8.mlpackage` (pesos int8 comprimidos por canal simétrico con cómputo FP16). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; remite a la model card del modelo ONNX para los detalles de entrenamiento y evaluación.

## Capacidades

- Reconocimiento automático del habla en panyabí con salida CTC por fotograma.
- Especialización en recitación de Gurbani (Guru Granth Sahib), según las etiquetas del repositorio.
- Decodificación mediante tokenizador SentencePiece BPE de 512 piezas incluido en el paquete.
- Cabezales auxiliares opcionales de letra base y primera letra (46 símbolos cada uno) para análisis adicional.
- Ejecución en dispositivo en iOS 17.0 o superior mediante Core ML ML Program.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de PCM mono a 16 kHz, ni marcas temporales o alineamiento forzado.

## Casos de uso

- Transcripción de recitaciones de Gurbani en aplicaciones iOS: el modelo procesa ventanas de 8 segundos de audio a 16 kHz y devuelve log-probabilidades CTC que se decodifican con el tokenizador BPE incluido, permitiendo mostrar el texto recitado en pantalla sin conexión a servidor.
- Búsqueda de versículos por audio: al transcribir la recitación, la salida puede compararse con un índice de versículos construido para este checkpoint (la model card indica que el usuario debe aportar dicho índice, ya que el modelo no lo incluye).
- Aplicaciones de aprendizaje de pronunciación: los cabezales auxiliares `base_log_probs` y `first_log_probs` permiten analizar letras base y primeras letras de las palabras reconocidas, útiles para retroalimentación educativa.
- Integración en apps de lectura devocional: el paquete Core ML se compila con Xcode o `MLModel.compileModel(at:)` y se ejecuta en el dispositivo, lo que facilita su inclusión en apps existentes de lectura del Guru Granth Sahib.
- Procesamiento por lotes en macOS: aunque la model card no mide el rendimiento en Apple, el paquete puede ejecutarse en macOS mediante Core ML para transcripciones offline de grabaciones de 8 segundos o múltiplos de 8 segundos.
- Evaluación comparativa de cuantizaciones: los dos paquetes (FP16 e int8) permiten comparar en dispositivo el equilibrio entre tamaño y precisión, usando `scripts/check_apple_runtime.py` sobre un paquete de paridad preparado localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas (paridad del grafo TorchScript frente a ONNX FP32 restaurado e int8, y reapertura estructural de los `.mlpackage`) no ejecutan los paquetes compilados en macOS ni en iPhone, y no miden precisión, latencia, memoria ni compatibilidad con el Neural Engine en Core ML. Las evaluaciones del modelo base están en la model card del modelo ONNX y no son resultados de Core ML.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,6 GB, pero no se detalla el tamaño de cada `.mlpackage` ni el consumo en ejecución.
- GPU recomendadas: no disponible. El destino es Apple Silicon o dispositivos iOS con Core ML; la model card no especifica compatibilidad con el Neural Engine.
- Cabe en consumer GPU: no aplica como GPU de escritorio; está pensado para ejecutarse en iPhone y macOS con Core ML.
- Opciones de despliegue: Core ML en iOS 17.0 o superior (compilación con Xcode o `MLModel.compileModel(at:)`); el modelo base también está disponible en ONNX para otros entornos.
- Latencia y throughput estimados: no disponible; la model card no aporta mediciones en Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sggs-asr-sravaani-v5-coreml | no disponible | Audio fijo de 8 s | panyabí | no disponible | Core ML (.mlpackage) |
| sggs-asr-sravaani-v5-onnx | no disponible | Audio fijo de 8 s (grafo ONNX) | panyabí | no disponible | ONNX |
| ARTPARK-IISc/SraVaani-1.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de parámetros para comparar numéricamente con alternativas; la única comparación documentada es la paridad entre el grafo TorchScript, el ONNX int8 y el ONNX FP32 restaurado, recogida en `pre_coreml_parity.json`.

## Limitaciones y advertencias

- La model card advierte de que las comprobaciones realizadas no ejecutan los paquetes Core ML compilados en macOS ni en iPhone; no hay mediciones de precisión, latencia, memoria ni compatibilidad con el Neural Engine.
- El modelo es solo un cabezal acústico CTC: no incluye modelo de lenguaje, alineamiento forzado, marcas temporales ni identificadores de versículos.
- La ventana de audio es fija de 8 segundos; los audios más cortos deben rellenarse por la derecha y las predicciones sobre la región rellenada deben descartarse.
- El idioma soportado es únicamente panyabí (pa); no hay soporte multilingüe.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- El modelo está especializado en Gurbani; su comportamiento fuera de ese dominio no está documentado.
- La decodificación debe usar el `bpe.model` de este repositorio y cualquier índice de versículos construido para este checkpoint; usar otro tokenizador o índice puede producir resultados incorrectos.
- La salida `log_probs` de Core ML omite el fotograma extra de relleno presente en el grafo ONNX para una ventana fija.
- El paquete de paridad (`.npz`) contiene audio muestreado y debe mantenerse local si las grabaciones son privadas.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-coreml
- Checkpoint v5 Gurbani CTC: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first/tree/1f022c4d84b9938cfe703e9626bf23d4fa129eff
- Grafo ONNX v5: https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-onnx/tree/7b55c339acde232494cd61b347a4fc48bf03fc83
- Model card del modelo ONNX: https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-onnx
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
