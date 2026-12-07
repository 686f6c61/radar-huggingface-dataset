# amazake13/lang-id-voxlingua107-ecapa-onnx

## Resumen

`amazake13/lang-id-voxlingua107-ecapa-onnx` es una exportación no oficial a ONNX del modelo `speechbrain/lang-id-voxlingua107-ecapa`, un clasificador de idioma hablado (spoken language identification) basado en la arquitectura ECAPA-TDNN y entrenado por SpeechBrain sobre el corpus VoxLingua107. El modelo recibe audio mono a 16 kHz y devuelve log-probabilidades sobre 107 idiomas, lo que permite identificar automáticamente en qué lengua se está hablando.

La aportación de esta versión no es un nuevo entrenamiento, sino un empaquetado que elimina la dependencia de PyTorch y SpeechBrain: la inferencia se ejecuta únicamente con `onnxruntime` y `numpy`. El front end de características (Fbank de 60 filtros) se calcula fuera del grafo ONNX en código numpy, mientras que el modelo ECAPA-TDNN y el clasificador se exportaron con `torch.onnx.export` (opset 17).

Es relevante para desarrolladores que necesitan un detector de idioma ligero y portable (repo de ~0,1 GB) que se integre en pipelines de audio sin arrastrar todo el stack de SpeechBrain, por ejemplo en servicios en contenedores o en entornos con restricciones de dependencias. Los pesos son los originales en float32, sin cuantización, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (embedding model + clasificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada variable en frames) |
| Tipos de cuantizacion | ninguno; pesos float32 originales |
| Idiomas soportados | 107 idiomas (VoxLingua107), etiqueta `multilingual` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ecapa.onnx`) + `fbank.npz` + `labels.json` |

## Arquitectura y entrenamiento

El modelo subyacente es una red ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation en arquitectura TDNN) orientada a embeddings de hablante y reutilizada aquí para identificación de idioma. La exportación ONNX expone una entrada `feats` de forma `[1, frames, 60]` en float32 (60 coeficientes Fbank por frame) y una salida `logp` de forma `[1, 107]` con log-probabilidades por idioma. El clasificador está incluido en el mismo grafo que el extractor de embeddings.

El front end reproduce la configuración de `Fbank` de SpeechBrain para este modelo: STFT con `n_fft` 400, hop 160, ventana Hamming, `center=True` con relleno de ceros, espectro de potencia, 60 filtros triangulares, `10·log10(max(x, 1e-10))`, suelo a máximo de la utterance menos 80 dB y normalización de media a nivel de frase (sin varianza). Se calcula en numpy porque el STFT de SpeechBrain pasa por tensores complejos no exportables directamente. El entrenamiento original lo realizó SpeechBrain sobre VoxLingua107 (Valk y Alumäe, 2021); esta ficha no dispone de detalles sobre número de tokens de audio, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Identificación del idioma hablado entre 107 clases, devolviendo log-probabilidades por idioma.
- Inferencia sobre audio mono a 16 kHz en formato float32.
- Funcionamiento sin PyTorch ni SpeechBrain: solo `onnxruntime`, `numpy`, `soundfile` y `huggingface_hub` para la descarga.
- Entrada de longitud variable en frames, lo que permite clasificar desde fragmentos cortos hasta utterances completas.
- Uso como componente previo en pipelines de ASR para enrutar el audio al modelo de reconocimiento adecuado.
- No soporta tool calling, agentes, visión, audio generativo ni modos de razonamiento; es un clasificador de audio.

## Casos de uso

- Enrutado de ASR multilingüe: clasificar el idioma de cada utterance antes de pasarla al modelo de reconocimiento correspondiente, evitando cargar un ASR universal o ejecutar detección por prueba y error.
- Moderación y analítica de audio: etiquetar automáticamente llamadas o grabaciones por idioma para segmentar datasets y generar estadísticas de uso por región.
- Transcripción de atención al cliente: en centralitas que reciben llamadas en varios idiomas, el detector decide a qué cola o a qué motor de transcripción derivar la llamada.
- Preprocesado de datasets: filtrar corpus de audio por idioma detectado para construir conjuntos de entrenamiento o evaluación limpios.
- Subtitulado y doblaje automatizados: identificar el idioma de origen de un vídeo antes de aplicar traducción o síntesis de voz.
- Despliegue en contenedores ligeros: al depender solo de `onnxruntime` y `numpy`, encaja en servicios con imágenes mínimas o en entornos donde instalar PyTorch no es viable.
- Verificación de calidad de datos: detectar grabaciones mal etiquetadas en un corpus multilingüe comparando la etiqueta declarada con la predicción del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comprobación de equivalencia con el modelo original: sobre 100 utterances en japonés y 100 en inglés de FLEURS, recortadas a 1 segundo y usadas completas (400 entradas), la decisión coincidió con el modelo SpeechBrain en PyTorch en 400/400 casos, con una diferencia máxima de puntuación de 3,8e-5. También se indica que `example.py` devuelve "th" para la muestra tailandesa del repositorio original (`udhr_th.wav`, remuestreada a 16 kHz).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa ~0,1 GB y los pesos son float32 sin cuantizar, por lo que la huella es reducida y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo pequeño de clasificación de audio, cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta sobradamente, aunque la inferencia en CPU con `onnxruntime` es viable.
- Cabe en GPU de consumo: sí, por tamaño; no hay requisito específico documentado.
- Opciones de despliegue: `onnxruntime` (CPU o GPU) con el front end numpy incluido en `example.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| amazake13/lang-id-voxlingua107-ecapa-onnx | ECAPA-TDNN (ONNX) | 107 | ONNX + numpy | Apache-2.0 | Exportación no oficial, sin PyTorch |
| speechbrain/lang-id-voxlingua107-ecapa | ECAPA-TDNN (PyTorch) | 107 | PyTorch / SpeechBrain | Apache-2.0 | Modelo original, requiere SpeechBrain |
| Otros detectores de idioma hablado | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información aportada |

## Limitaciones y advertencias

- Exportación no oficial: no está afiliada ni respaldada por SpeechBrain; para producción conviene validar contra el modelo original.
- Pesos en float32 sin cuantizar: no se ofrecen variantes int8 ni otras cuantizaciones que reduzcan aún más el tamaño.
- El front end Fbank debe replicarse exactamente (ventana, filtros, normalización); desviaciones en el preprocesado degradan la clasificación.
- Entrada restringida a audio mono a 16 kHz; es necesario remuestrear el audio de origen.
- Rendimiento en utterances muy cortas o con ruido no está documentado más allá de la prueba con fragmentos de 1 segundo en FLEURS.
- Riesgo de confusión entre idiomas cercanos o con pocos datos en VoxLingua107; la model card remite a las limitaciones del modelo original.
- No se documentan sesgos específicos en la información disponible; deben consultarse en la model card de SpeechBrain.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el archivo `LICENSE` y la atribución a SpeechBrain y a VoxLingua107.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazake13/lang-id-voxlingua107-ecapa-onnx
- Modelo base original: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Repositorio con el script de exportación: https://github.com/amazake13/perapera
- Referencia del dataset: Valk y Alumäe, 2021 (VoxLingua107), citada en la model card del modelo original.
