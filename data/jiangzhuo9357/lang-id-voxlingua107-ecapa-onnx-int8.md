# jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8

## Resumen

`jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8` es una exportación a ONNX con pesos cuantizados a int8 del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un clasificador de idioma hablado basado en arquitectura ECAPA-TDNN y entrenado sobre el conjunto VoxLingua107. El modelo original lo desarrollan los autores de SpeechBrain, y esta variante la publica el usuario jiangzhuo9357 para su uso en una extensión de navegador (AhaOnAir) que lo ejecuta con onnxruntime-web sobre WASM.

La tarea que resuelve es la identificación del idioma hablado en un fragmento de audio: recibe audio mono a 16 kHz y devuelve log-probabilidades sobre 107 etiquetas de idioma en formato ISO. La relevancia de esta versión concreta está en el tamaño (26,5 MB frente a unos 85 MB del export float32) y en que la extracción de características (60 bancos de filtros mel) y la normalización por enunciado están incluidas dentro del grafo ONNX, de modo que se puede alimentar audio crudo directamente.

La cuantización afecta solo a las matrices de las convoluciones 1×1 reescritas como MatMul (`MatMulInteger` dinámico); el resto de convoluciones permanecen en float32. Según las mediciones del autor sobre FLEURS, la pérdida de precisión frente al export float32 es de 1 a 3 clips de 1.400.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal convolucional con atención de canal y pooling estadístico) |
| Parametros totales | no disponible (el fichero ONNX int8 ocupa 26.540.221 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación por fragmento de audio; evaluado con ventanas de 3, 5 y 10 s) |
| Tipos de cuantizacion | int8 dinámico en pesos MatMul (`MatMulInteger`); convoluciones restantes en float32 |
| Idiomas soportados | 107 idiomas de salida (etiquetas ISO en `labels.txt`); idiomas de la model card: no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), fichero `onnx/model.onnx` |

## Arquitectura y entrenamiento

El modelo base es un ECAPA-TDNN de SpeechBrain entrenado para identificación de idioma hablado sobre el conjunto VoxLingua107 (Valk y Alumäe, 2021). ECAPA-TDNN combina bloques convolucionales con módulos de atención de canal (SE-Res2Block) y un pooling estadístico con atención que agrega la información temporal en un vector de embedding; sobre ese embedding se aplica una capa de clasificación con 107 salidas. El entrenamiento original y la composición exacta del dataset no se detallan en la información disponible.

Esta variante se exportó desde el commit `0253049ae131d6a4be1c4f0d8b0ff483a0f8c8e9` del modelo PyTorch con PyTorch 2.16.0 y SpeechBrain 1.1.2. Las innovaciones técnicas de la conversión son: reescritura de las convoluciones 1×1 como MatMul para poder cuantizarlas, cuantización int8 dinámica únicamente de esos pesos MatMul, e integración dentro del grafo de la extracción de 60 bancos mel y de la normalización de media por enunciado. El autor indica que cuantizar también las convoluciones con `ConvInteger` resultaba aproximadamente tres veces más lento en WASM de navegador, motivo por el que se descartó.

## Capacidades

- Identificación del idioma hablado entre 107 clases, con salida de log-probabilidades por etiqueta.
- Entrada de audio crudo: float32 `[1, samples]`, 16 kHz, mono, en rango −1…1; la extracción de características mel y la normalización están dentro del grafo.
- Salida `logp` de forma `[1, 107]` en float32.
- Ejecución en navegador mediante onnxruntime-web (WASM) y también en entornos ONNX Runtime nativos.
- Compatible con carga vía transformers.js `AutoModel` (`config.json` con `model_type: custom`).
- No dispone de generación de texto, tool calling, agentes, visión ni modo de razonamiento: es un clasificador de audio.

## Casos de uso

- Enrutamiento de llamadas en atención al cliente: clasificar el idioma del primer fragmento de audio (3-5 s bastan según las cifras de FLEURS) para dirigir la llamada al agente o al flujo IVR adecuado.
- Subtitulado y transcripción automática: detectar el idioma antes de invocar un modelo ASR específico, evitando cargar varios reconocedores o reducir el conjunto de candidatos.
- Moderación y análisis de contenido en plataformas de audio: etiquetar automáticamente clips subidos por usuarios para segmentar por idioma y aplicar políticas por región.
- Extensiones de navegador y aplicaciones web: el tamaño de 26,5 MB y la ejecución WASM permiten clasificar audio en el cliente sin enviar datos a servidores, como hace la extensión AhaOnAir.
- Investigación lingüística y corpus: etiquetado masivo de grabaciones de campo o de archivos de audio para construir subconjuntos por idioma antes de un análisis más fino.
- Control de calidad en pipelines de datos de voz: verificar que un dataset etiquetado como un idioma concreto realmente lo está, detectando errores de metadatos.
- Filtrado previo en sistemas de traducción simultánea: confirmar el idioma de origen en fragmentos cortos para seleccionar el modelo de traducción correcto.

## Benchmarks y rendimiento

Precisión medida por el autor sobre 1.400 clips de FLEURS (100 por cada uno de 14 idiomas: en, de, fr, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko), eligiendo entre esos 14 idiomas:

| Audio escuchado | Aciertos, este modelo (int8) | Aciertos, export float32 del mismo commit |
|---|---|---|
| 3 s | 92,50 % | 92,57 % |
| 5 s | 97,93 % | 97,86 % |
| 10 s | 99,36 % | 99,57 % |

Las diferencias equivalen a 1-3 clips de 1.400. No se han publicado en la información disponible resultados sobre las 107 clases completas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 26,5 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime sirve, y el caso de uso principal es CPU/navegador vía WASM.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU y en el navegador.
- Opciones de despliegue: onnxruntime-web (WASM), ONNX Runtime (CPU/GPU), transformers.js con `AutoModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio.
- Latencia y throughput: no disponibles; el autor solo indica que cuantizar las convoluciones con `ConvInteger` era unas tres veces más lento en WASM que la estrategia elegida.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Tamaño | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (int8 ONNX) | ECAPA-TDNN | 107 | 26,5 MB | Apache 2.0 | ONNX |
| `speechbrain/lang-id-voxlingua107-ecapa` | ECAPA-TDNN | 107 | ~85 MB (export float32) | Apache 2.0 | PyTorch / ONNX float32 |
| Otras alternativas de identificación de idioma | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que en la información proporcionada no aparecen otros modelos de identificación de idioma con datos verificables.

## Limitaciones y advertencias

- La evaluación publicada cubre solo 14 de los 107 idiomas; el rendimiento en el resto de clases no está documentado.
- La precisión cae con fragmentos muy cortos: con 3 s de audio se queda en torno al 92,5 % en el subconjunto evaluado.
- Es un clasificador puro: no transcribe ni traduce, solo asigna un idioma.
- La cuantización int8 introduce una pérdida pequeña pero medible (1-3 clips de 1.400 en FLEURS) frente al export float32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los ficheros pueden no estar subidos o que los metadatos están incompletos; conviene verificar la disponibilidad real de `onnx/model.onnx` antes de depender de él.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor pide mantener el crédito a SpeechBrain y a los autores de VoxLingua107.
- No se documentan sesgos por idioma ni comportamiento en audio con ruido, música o hablantes superpuestos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiangzhuo9357/lang-id-voxlingua107-ecapa-onnx-int8
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Dataset VoxLingua107: https://huggingface.co/datasets/TalTechNLP/VoxLingua107
- Paper de VoxLingua107: https://arxiv.org/abs/2106.04624
- Paper de SpeechBrain: https://arxiv.org/abs/2106.04624
