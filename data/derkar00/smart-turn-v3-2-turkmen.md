# derkar00/smart-turn-v3.2-turkmen

## Resumen

Smart Turn v3.2 — Turkmen (`smart-turn-v3.2-turkmen`) es un ajuste fino específico para turcomano del detector de fin de turno Pipecat Smart Turn v3, publicado por `derkar00` sobre la base de Mawy Labs. El modelo resuelve un problema concreto de los asistentes de voz: decidir si una pausa en el audio corresponde a un turno terminado o a una pausa vacilante a mitad de frase, directamente desde la forma de onda y sin transcripción intermedia (VAD semántico).

Se trata de un modelo pequeño de 8 millones de parámetros construido sobre el codificador Whisper-tiny (80 canales mel, ventana de 8 segundos a 16 kHz), con pooling de atención y una cabeza clasificadora binaria. Se distribuye en ONNX: una versión INT8 estática de 8,28 MB calibrada con `Percentile_64` y una versión FP32 de 30,91 MB, acompañadas de un envoltorio de inferencia en Python puro sin dependencias de `torch` ni `transformers`.

Su relevancia reside en el ajuste al turcomano, un idioma con escasísimos recursos: sobre el conjunto de test retenido, la versión INT8 mejora en 11,80 puntos porcentuales la precisión del modelo base original y reduce los cortes falsos a la mitad (de 64,58 % a 31,25 %), con latencia de CPU de decenas de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Whisper-tiny (80 mel, ventana de 8 s) + pooling de atencion + cabeza clasificadora binaria |
| Parametros totales | 8 millones (aproximado, segun model card: "8M parameter Whisper-tiny encoder") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio (128.000 muestras a 16 kHz) |
| Tipos de cuantizacion | INT8 estatica QDQ (calibrada con Percentile_64) y FP32 |
| Idiomas soportados | Turcomano (tk), ingles (en), turco (tr), ruso (ru) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (CPU INT8 de 8,28 MB y FP32 de 30,91 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Pipecat Smart Turn v3.2: un codificador Whisper-tiny que procesa los últimos 8 segundos de audio mono a 16 kHz (rellenado con ceros a la izquierda si es más corto, normalizado a media cero y varianza unitaria, y proyectado a un espectrograma logarítmico mel de 80 bandas con ventana Slaney que descarta el último fotograma para quedarse en 800), seguido de pooling de atención y una cabeza de clasificación binaria que emite la probabilidad de fin de turno. La entrada del grafo ONNX es `input_features` con forma `[batch, 80, 800]` y tipo `float32`.

El modelo es un ajuste fino del checkpoint oficial `pipecat-ai/smart-turn-v3` sobre audio en turcomano. Los datos de entrenamiento y evaluación no se publican porque incorporan fuentes de audio no redistribuibles y con control de acceso. La evaluación se realizó sobre un conjunto de test retenido, equilibrado 50/50, con 288 muestras y 73 grupos de hablantes no vistos, procedente de YouTube, películas y conversaciones, reels de Instagram, Common Voice 27 y TTS en turcomano. No se documenta el uso de RLHF, DPO ni refinamiento por preferencias; la calibración de la cuantización INT8 se hizo con el método Percentile_64 sobre el audio de entrenamiento en turcomano.

## Capacidades

- Deteccion de fin de turno (endpointing) directamente desde la forma de onda, sin necesidad de transcripcion.
- VAD semantico: distingue pausas completas de pausas vacilantes a mitad de frase.
- Clasificacion binaria con probabilidad continua, lo que permite ajustar el umbral de decision segun el compromiso deseado entre cortes falsos y turnos perdidos.
- Inferencia en streaming sobre fragmentos PCM 16 kHz mono `s16le` mediante `predict_pcm16`, y sobre arrays `float32` mediante `predict_array`.
- Funcionamiento sin `torch` ni `transformers`: solo requiere `numpy`, `onnxruntime`, `soundfile`, `scipy` y `huggingface_hub`.
- Extraccion de caracteristicas mel implementada en NumPy puro, que segun la model card coincide con `WhisperFeatureExtractor(chunk_length=8)`.
- Soporte multilingue limitado al turcomano, ingles, turco y ruso segun los metadatos; el ajuste fino se centra en turcomano.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Integracion en pipelines de voz con Pipecat: el modelo actua como etapa de endpointing tras el VAD acustico, de modo que el orquestador solo cierra el turno cuando el detector lo confirma, reduciendo respuestas interrumpidas en conversaciones con turcomano.
- Asistentes de voz para atencion al cliente en turcomano: al evaluar los ultimos 8 segundos de audio, permite decidir con fiabilidad si el usuario ha terminado de hablar, algo critico en un idioma donde los modelos base genericos tienen alta tasa de cortes falsos.
- Despliegue en el borde o en servidor sin GPU: la variante INT8 de 8,28 MB con `onnxruntime` en un solo hilo procesa una ventana en decenas de milisegundos, adecuada para dispositivos con CPU modesta y sin acceso a aceleradores.
- Telefonia y centros de llamadas: la comprobacion de fin de turno sobre audio crudo evita transcribir antes de decidir y reduce la latencia total del bucle conversacional.
- Transcripcion por lotes de conversaciones en turcomano: el modelo puede segmentar automaticamente turnos en grabaciones de YouTube o entrevistas antes de pasarlas a un ASR, con un umbral alto (0,90) para minimizar cortes falsos a costa de perder algunos finales.
- Ajuste de umbral por aplicacion: la tabla de compromisos documentada (0,50 a 0,90) permite a un equipo configurar la relacion entre cortes falsos (13,89 % con 0,90) y turnos perdidos (46,53 %) segun el producto.
- Investigacion sobre VAD semantico multilingue: el informe de validacion por fuente (YouTube, peliculas, reels, Common Voice, TTS) sirve como linea base reproducible para comparar futuros ajustes en idiomas de bajos recursos.

## Benchmarks y rendimiento

Evaluacion en el conjunto de test retenido en turcomano (N = 288, 73 grupos de hablantes no vistos, umbral 0,50):

| Modelo | Tamano (MB) | Acc (%) | F1 | Precision | Recall | Cortes falsos FP/(FP+TN) | PIpecat FPR | FNR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original `smart-turn-v3.2-cpu.onnx` (INT8) | 8,28 | 59,38 | 0,672 | 0,563 | 0,833 | 64,58 % | 32,29 % | 16,67 % | 0,6637 |
| Original `smart-turn-v3.2-gpu.onnx` (FP32) | 30,91 | 58,68 | 0,594 | 0,584 | 0,604 | 43,06 % | 21,53 % | 39,58 % | 0,6470 |
| Fine-tuned `smart-turn-v3.2-tk-fp32.onnx` | 30,91 | 69,79 | 0,707 | 0,686 | 0,729 | 33,33 % | 16,67 % | 27,08 % | 0,7805 |
| Fine-tuned `smart-turn-v3.2-tk-cpu-int8.onnx` | 8,28 | 71,18 | 0,719 | 0,702 | 0,736 | 31,25 % | 15,62 % | 26,39 % | 0,7832 |

Desglose por fuente del modelo INT8 ajustado (umbral 0,50):

| Fuente | N | Acc original INT8 | Acc ajustado INT8 | Corte falso original | Corte falso ajustado | AUC original | AUC ajustado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `taze_youtube` | 122 | 60,66 % | 76,23 % | 57,38 % | 19,67 % | 0,692 | 0,836 |
| `factory_conv` | 70 | 60,00 % | 65,71 % | 62,86 % | 42,86 % | 0,616 | 0,748 |
| `reels` | 18 | 50,00 % | 77,78 % | 88,89 % | 22,22 % | 0,617 | 0,802 |
| `common_voice` | 72 | 58,33 % | 68,06 % | 72,22 % | 38,89 % | 0,690 | 0,765 |
| `turkmen_tts` | 6 | 66,67 % | 50,00 % | 66,67 % | 66,67 % | 0,889 | 0,556 |

Compromiso de umbral del modelo INT8 ajustado:

| Umbral | Acc (%) | F1 | Cortes falsos | Turnos perdidos (FNR) | Precision |
|---:|---:|---:|---:|---:|---:|
| 0,50 | 71,18 | 0,719 | 31,25 % | 26,39 % | 0,702 |
| 0,75 | 69,79 | 0,677 | 23,61 % | 36,81 % | 0,728 |
| 0,85 | 69,79 | 0,659 | 18,75 % | 41,67 % | 0,757 |
| 0,90 | 69,79 | 0,639 | 13,89 % | 46,53 % | 0,794 |

## Requisitos de hardware

- Inferencia en CPU: la variante INT8 (8,28 MB) esta pensada para `CPUExecutionProvider` de ONNX Runtime; no requiere GPU.
- Memoria: el grafo INT8 ocupa 8,28 MB y el FP32 30,91 MB, por lo que cabe en cualquier equipo, incluidos dispositivos embebidos.
- Latencia medida en un Intel Core i7-11370H con un hilo de CPU: 71,6-102,3 ms en percentil 50 con ORT, y 82,7-123,7 ms de extremo a extremo incluyendo 11-18 ms de extraccion mel en NumPy puro (dos ejecuciones con carga de fondo variable).
- GPU recomendadas: no se especifican; el autor publica solo artefactos CPU y un checkpoint FP32 que podria ejecutarse en GPU mediante ONNX Runtime con `CUDAExecutionProvider`, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime en Python con el envoltorio `smart_turn_turkmen.py` (zero `torch`, zero `transformers`) o mediante su CLI; tambien es integrable en Pipecat como etapa de endpointing. No hay paquetes GGUF ni soporte documentado de vLLM, llama.cpp u Ollama.
- Throughput: no disponible mas alla de la latencia por ventana indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Acc en turcomano (th 0,50) | Cortes falsos | Licencia | Formato |
|---|---|---|---|---|---|---|
| `derkar00/smart-turn-v3.2-turkmen` (INT8) | 8 M | 8 s | 71,18 % | 31,25 % | BSD-2-Clause | ONNX INT8/FP32 |
| `pipecat-ai/smart-turn-v3` original (INT8) | 8 M | 8 s | 59,38 % | 64,58 % | BSD-2-Clause | ONNX INT8/FP32 |
| `pipecat-ai/smart-turn-v3` original (FP32) | 8 M | 8 s | 58,68 % | 43,06 % | BSD-2-Clause | ONNX FP32 |
| Otros VAD/turn-detection | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros detectores de fin de turno comparables en turcomano en el material facilitado.

## Limitaciones y advertencias

- El ajuste se evaluo con 288 muestras y 73 grupos de hablantes; el subconjunto de `turkmen_tts` tiene solo 6 muestras y el modelo ajustado empeora en el (50 % frente a 66,67 %), por lo que las conclusiones sobre voz sintetica no son fiables.
- En `factory_conv` la tasa de cortes falsos ajustada sigue siendo alta (42,86 %), lo que indica margen de mejora en audio conversacional ruidoso o solapado.
- La tasa de turnos perdidos (FNR) es del 26,39 % con umbral 0,50 y sube al 46,53 % con 0,90: elegir umbral implica un compromiso real entre interrumpir al usuario y tardar en responder.
- El modelo solo clasifica fin de turno; no transcribe ni comprende contenido, y no debe usarse como detector de actividad vocal acustico general.
- Los idiomas declarados son tk, en, tr y ru, pero el ajuste fino y la evaluacion se centraron en turcomano; el rendimiento en los otros idiomas no esta documentado.
- No se publican los datos de entrenamiento ni de evaluacion por restricciones de redistribucion, lo que dificulta reproducir el ajuste.
- La licencia BSD-2-Clause permite uso comercial con atribucion y manteniendo el aviso de derechos de autor; conviene verificar las condiciones del modelo base `pipecat-ai/smart-turn-v3`.
- El modelo card original esta redactado en ingles y no documenta sesgos de genero, acento o dialecto del turcomano; no hay analisis de subgrupos por edad o genero.
- El repositorio de Hugging Face no es el referenciado en el ejemplo de codigo del model card (`mawy-labs/smart-turn-v3.2-turkmen`); el identificador publicado bajo el autor es `derkar00/smart-turn-v3.2-turkmen`, y el tamano del repo figura como 0.0 GB, por lo que los archivos de pesos podrian no estar aun subidos o ser de acceso pendiente.
- El modelo tiene pocas descargas y likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen
- Modelo base Pipecat Smart Turn v3: https://huggingface.co/pipecat-ai/smart-turn-v3
- Informe de validacion (referenciado en la model card): `reports/final_validation_report.md`
- Informe de validacion en JSON (referenciado): `reports/final_validation_report.json`
- Comparativa de cuantizacion (referenciada): `reports/quantization_comparison.json`
- Tarjeta de benchmark (imagen referenciada): `benchmark-card.png`
- Curvas de entrenamiento (imagen referenciada): `training_curves.png`
- Envoltorio de inferencia (referenciado): `smart_turn_turkmen.py`
