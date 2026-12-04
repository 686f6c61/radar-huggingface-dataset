# GhaythMahadin/Deepfake-audio-detection

## Resumen

Deepfake-audio-detection es un modelo de clasificación de audio desarrollado por GhaythMahadin, con la colaboración de los usuarios Abdalla312 y mo-thecreator, orientado a la detección de audio sintético o manipulado (deepfakes de voz). Se construye mediante fine-tuning del checkpoint `mo-thecreator/wav2vec2-base-finetuned`, que a su vez deriva de la arquitectura wav2vec2-base de Facebook/Meta. El modelo resultante cuenta con 94.569.090 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

El problema que aborda es relevante en el contexto actual de proliferación de voz generada por IA: verificar si una grabación corresponde a una persona real o a un sistema de síntesis. El modelo se presenta como un clasificador binario (audio auténtico frente a audio deepfake) entrenado durante 5 épocas con un total de 9.500 pasos y un batch efectivo de 32, alcanzando una precisión declarada de 0,9882 en el conjunto de evaluación.

La ficha se basa exclusivamente en la model card publicada, que es escasa en detalles sobre composición del dataset, idiomas de entrenamiento y metodología de evaluación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado en los metadatos de Hugging Face, lo que limita la caracterización del modelo a los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + atención, encoder de audio) |
| Parametros totales | 94.569.090 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en wav2vec2-base, una arquitectura de representación auto-supervisada de voz que combina un extractor convolucional de características con un transformer de atención. Sobre ese backbone se ha aplicado un fine-tuning supervisado para una tarea de clasificación de secuencia (detección de deepfake de audio), añadiendo presumiblemente una cabeza de clasificación sobre las representaciones del encoder. El checkpoint de partida es `mo-thecreator/wav2vec2-base-finetuned`, un modelo intermedio ya ajustado, del que no se detalla su procedencia ni su tarea original.

El entrenamiento se realizó con los siguientes hiperparámetros: learning rate de 3e-05, batch de entrenamiento de 8 con acumulación de gradientes de 4 (batch efectivo de 32), optimizador Adam con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 %, semilla 42 y 5 épocas completas. Se ejecutaron 9.500 pasos en total. No se especifica el número de tokens de audio, la composición del dataset (la model card indica literalmente "None dataset"), ni si hubo aumento de datos, balanceo de clases o validación cruzada. Tampoco se documenta si se aplicaron técnicas de regularización más allá del weight decay implícito del optimizador.

## Capacidades

- Clasificación binaria de audio: distingue entre voz auténtica y voz generada o manipulada por IA.
- Procesamiento de audio en bruto a nivel de forma de onda, sin necesidad de extracción manual de características acústicas.
- Inferencia sobre segmentos de audio de duración variable, dentro de los límites del encoder wav2vec2.
- Capacidad de servir como componente en pipelines de verificación de contenido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe explícita; el idioma de entrenamiento es desconocido.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No se documentan capacidades de visión, audio generativo ni diálogo.

## Casos de uso

- Moderación de contenido en plataformas de audio: el modelo puede clasificar clips subidos por usuarios para marcar posibles voces sintéticas antes de su publicación, aprovechando su precisión declarada de 0,9882 en evaluación.
- Verificación periodística de grabaciones: un redactor puede pasar una entrevista o filtracion a través del clasificador como primer filtro antes de la verificación humana, dado que el modelo opera directamente sobre la forma de onda.
- Detección de fraude en atención al cliente: en centros de llamadas, el modelo puede integrarse en el pipeline de grabación para señalar llamadas con voz sintética y activar revisión antifraude.
- Autenticación biométrica de refuerzo: como capa adicional en sistemas de verificación por voz, el clasificador puede rechazar muestras que presenten artefactos de síntesis antes de comparar con la huella del usuario.
- Investigación en forense de audio: sirve como línea base reproducible (licencia Apache 2.0, pesos safetensors, hiperparámetros documentados) para comparar contra detectores más avanzados.
- Filtrado de datasets de voz: al procesar corpus de audio para entrenamiento de ASR o TTS, el modelo puede descartar muestras sintéticas que contaminarían el conjunto.
- Monitorización de medios y redes sociales: integrado en un pipeline de scraping, permite etiquetar automáticamente audios virales sospechosos de ser deepfakes.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluación, sin especificar su composición ni tamaño:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9882 |
| Loss de evaluacion | 0,0829 |

Evolución por época según la model card:

| Epoca | Paso | Accuracy | Validation loss |
|---|---|---|---|
| 1 | 1900 | 0,9601 | 0,1447 |
| 2 | 3800 | 0,9824 | 0,0817 |
| 3 | 5700 | 0,9796 | 0,1054 |
| 4 | 7600 | 0,9824 | 0,1074 |
| 5 | 9500 | 0,9882 | 0,0829 |

No se han publicado resultados de benchmarks estandarizados (ASVspoof, In-the-Wild, FakeAVCeleb u otros) en la información disponible. El model-index del autor está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB solo para pesos, más activaciones; en la práctica, menos de 2 GB para clips cortos.
- VRAM estimada en fp16: alrededor de 0,2 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; para procesamiento por lotes de alto volumen se recomiendan A10, L4 o A100.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), TorchScript, ONNX Runtime; también es posible exportar a otros runtimes, aunque no se documenta soporte oficial de vLLM, llama.cpp u Ollama (no aplicables a un encoder de audio de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GhaythMahadin/Deepfake-audio-detection | 94,6 M | no disponible | Detección de deepfake de audio | Apache 2.0 | Hugging Face |
| mo-thecreator/wav2vec2-base-finetuned (modelo base) | ~94,6 M | no disponible | No documentada | no disponible | Hugging Face |
| wav2vec2-base (Meta) | 94,4 M | no disponible | Representación auto-supervisada de voz | MIT/Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), incluida la descripción del dataset de entrenamiento, que figura como "None dataset".
- La precisión de 0,9882 se declara sobre un conjunto de evaluación no descrito; no es posible verificar su representatividad ni si existe desbalanceo de clases.
- No se documenta la composición del dataset: idiomas, géneros, códecs, duraciones ni tipos de síntesis empleados en el entrenamiento.
- Riesgo de sobreajuste: la pérdida de validación aumenta en las épocas 3 y 4 (0,1054 y 0,1074) respecto a la época 2 (0,0817), aunque desciende de nuevo en la época 5.
- Posible sesgo hacia los generadores de voz presentes en el conjunto de entrenamiento; el rendimiento frente a modelos TTS no vistos puede degradarse.
- No se documentan sesgos demográficos (edad, género, acento) ni su impacto en la tasa de falsos positivos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- No se especifican limitaciones de longitud de audio ni de frecuencia de muestreo; se asume la configuración estándar de wav2vec2 (16 kHz).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes, y no consta pipeline declarado; se recomienda validación independiente antes de uso en producción.
- No se documenta el proceso de anotación de etiquetas ni la calidad del ground truth.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/Deepfake-audio-detection
- Modelo base: https://huggingface.co/mo-thecreator/wav2vec2-base-finetuned
- Paper original de wav2vec2 (referencia de arquitectura): https://arxiv.org/abs/2006.11477
- Repositorio Transformers: https://github.com/huggingface/transformers
