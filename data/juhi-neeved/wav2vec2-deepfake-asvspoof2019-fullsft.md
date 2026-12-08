# juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft

## Resumen

El modelo `juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft` es un clasificador de audio especializado en la deteccion de deepfakes y ataques de suplantacion de identidad (anti-spoofing) sobre muestras de voz. Se trata de un ajuste fino (full fine-tuning) del modelo base `MelodyMachine/Deepfake-audio-detection-V2`, que a su vez parte de la arquitectura Wav2Vec2 de Meta AI, un transformer disenado originalmente para reconocimiento automatico del habla a partir de audio en bruto.

El modelo resuelve el problema de distinguir entre audio humano genuino y audio sintetico o manipulado, un caso de uso cada vez mas relevante ante la proliferacion de voces clonadas por IA generativa. Se ha entrenado sobre el conjunto de datos `Bisher/ASVspoof_2019_LA`, la particion de "logical access" del reto ASVspoof 2019, que es un referente academico en deteccion de ataques de sintesis y conversion de voz.

Con 94,5 millones de parametros y un tamano de repositorio de 0,9 GB, es un modelo compacto y desplegable en infraestructura modesta. Se distribuye en formato safetensors y ONNX, lo que facilita su integracion tanto en pipelines de Transformers como en entornos de inferencia optimizados. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer sobre audio en bruto) para clasificacion de audio |
| Parametros totales | 94.569.090 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de audio de entrada) |
| Tipos de cuantizacion | no disponible explicitamente; se distribuye en safetensors y ONNX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Wav2Vec2, una arquitectura que procesa directamente la forma de onda de audio sin necesidad de extraer caracteristicas manuales como MFCC o espectrogramas. La red consta de un extractor de caracteristicas convolucional seguido de un transformer que modela las representaciones contextuales del audio, y sobre el que se anade una cabeza de clasificacion para la tarea de deteccion de deepfakes. Con 94,5 millones de parametros, se situa en el rango de los modelos Wav2Vec2 base.

El ajuste fino se ha realizado sobre el dataset `Bisher/ASVspoof_2019_LA`, la particion de acceso logico del reto ASVspoof 2019, que contiene muestras genuinas y ataques de sintesis y conversion de voz. El nombre del modelo indica un entrenamiento completo (full fine-tuning) de todos los pesos sobre dicho conjunto. No se dispone de informacion detallada sobre el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que la model card no aporta estos datos.

## Capacidades

- Clasificacion binaria de audio: distingue entre voz genuina y voz sintetica o manipulada.
- Deteccion de ataques de suplantacion de identidad (anti-spoofing) en el dominio de la voz.
- Procesamiento de audio en bruto directamente, sin necesidad de extraer caracteristicas manuales.
- Inferencia compatible con la libreria Transformers (`pipeline: audio-classification`).
- Exportacion a ONNX para despliegue en entornos optimizados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Verificacion de autenticidad de grabaciones: integrar el modelo en un pipeline que reciba un fichero de audio y devuelva una puntuacion de probabilidad de que sea sintetico, util para periodistas o verificadores que reciben material audiovisual sospechoso.
- Moderacion de plataformas de audio: filtrado automatico de contenido generado por IA en plataformas de podcasts, mensajeria de voz o redes sociales, usando el clasificador como primera capa de deteccion.
- Autenticacion biométrica por voz: como componente complementario en sistemas de verificacion de locutor, senalando muestras que podrian ser ataques de replay o sintesis antes de aceptar la identidad.
- Investigacion en forense de audio: analisis de evidencias sonoras en contextos legales o academicos, aportando una probabilidad objetiva de manipulacion.
- Evaluacion de modelos generativos de voz: medir la calidad de un sistema TTS o de clonacion de voz comprobando si sus salidas son detectadas como sinteticas por este clasificador.
- Filtrado previo en datasets de ASR: descartar muestras sinteticas de un corpus de entrenamiento antes de usarlo para ajustar un modelo de reconocimiento del habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en precision FP32 para los 94,5 millones de parametros; en torno a 0,2 GB en FP16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo sin problemas, aunque esta sobredimensionada para su tamano.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Transformers (`pipeline: audio-classification`), ONNX Runtime (hay pesos ONNX en el repo), y potencialmente vLLM o TGI no aplican por ser clasificacion de audio, no generacion de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de decenas de milisegundos por muestra en GPU moderna, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft | 94,5 M | Deteccion de deepfake de audio | Apache 2.0 | Hugging Face |
| MelodyMachine/Deepfake-audio-detection-V2 (modelo base) | no disponible | Deteccion de deepfake de audio | no disponible | Hugging Face |
| Wav2Vec2 base (Meta AI) | ~95 M | ASR / representaciones de audio | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se ha entrenado sobre ASVspoof 2019 LA, por lo que puede generalizar peor ante ataques o codecs no representados en ese corpus.
- No hay informacion sobre sesgos por idioma, genero o acento; la model card no documenta evaluaciones de equidad.
- Riesgo de falsos positivos y falsos negativos inherente a la deteccion de deepfakes; no debe usarse como unica evidencia en decisiones criticas.
- La ventana de contexto de audio y el preprocesado esperado (frecuencia de muestreo, duracion) no estan documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen pueden tener sus propias condiciones que conviene revisar.
- Con 46 descargas y 0 likes, es un modelo de baja adopcion; no hay validacion independiente de su rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft
- Modelo base: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
- Dataset: https://huggingface.co/datasets/Bisher/ASVspoof_2019_LA
- Wav2Vec2 (arquitectura original, Meta AI): https://huggingface.co/docs/transformers/model_doc/wav2vec2
