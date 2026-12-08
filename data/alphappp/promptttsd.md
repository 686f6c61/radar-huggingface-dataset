# alphappp/PromptTTSD

## Resumen

PromptTTSD es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario alphappp, obtenido mediante post-entrenamiento del modelo SoulX-Podcast-1.7B de Soul-AILab sobre el conjunto de datos PromptDialog. Su característica diferencial es el control estilístico mediante descripciones en lenguaje natural: el usuario puede indicar con texto libre cómo debe interpretar cada interviniente su línea de diálogo, en lugar de depender únicamente de audio de referencia. Esto lo sitúa en la categoria de modelos TTS con control por prompt, orientados a generación de diálogos multi-locutor realistas.

El modelo cuenta con aproximadamente 2.060 millones de parámetros (2,06B) almacenados en safetensors, con un repositorio de 9,9 GB que incluye además componentes auxiliares como el modelo de flujo (`flow.pt`), el vocoder HiFT (`hift.pt`) y el encoder de hablante CampPlus (`campplus.onnx`). Genera audio mono a 24 kHz en formato PCM16 y puede producir tanto una onda completa como audio en streaming por fragmentos, lo que lo hace apto para aplicaciones interactivas de baja latencia.

La relevancia actual del modelo reside en la combinación de tres factores: generación de diálogo multi-locutor con hasta ocho hablantes de referencia, control de estilo por prompt en lenguaje natural y soporte de streaming. Se distribuye con pesos en safetensors y ONNX, e incluye código de inferencia basado en Hugging Face Transformers, PyTorch, un modelo de flujo y HiFT, con componentes heredados de CosyVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SoulX-Podcast) con modelo de flujo y vocoder HiFT; encoder de hablante CampPlus |
| Parametros totales | 2.062.685.184 (~2,06B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los ejemplos de la model card estan en chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX (`campplus.onnx`), PyTorch (`flow.pt`, `hift.pt`) |
| Frecuencia de muestreo de salida | 24 kHz, mono, PCM16 |
| Numero maximo de hablantes de referencia | 8 |
| Modo streaming | si, por fragmentos |
| Modelo base | Soul-AILab/SoulX-Podcast-1.7B |

## Arquitectura y entrenamiento

PromptTTSD se construye mediante post-entrenamiento (finetune) del modelo SoulX-Podcast-1.7B sobre el dataset PromptDialog-v2. La arquitectura combina un backbone transformer (heredado del modelo base) con un modelo de flujo para la generación acústica y un vocoder HiFT para la síntesis de forma de onda. Adicionalmente incorpora un tokenizador de habla (`speech_tokenizer_v2_25hz`, descargado y cacheado en el primer uso por s3tokenizer) y un encoder de embeddings de hablante CampPlus en formato ONNX, que permite condicionar la identidad vocal de cada interviniente a partir de audio de referencia.

La innovación principal respecto al modelo base es el control de estilo mediante instrucciones en lenguaje natural. Cada turno de diálogo puede llevar asociada una instrucción de estilo que se envuelve entre las etiquetas start_prompt y end_prompt antes de entrar en el modelo. El sistema admite hasta ocho hablantes de referencia distintos, cada uno con su propio audio y transcripción, y permite especificar el hablante de cada turno mediante índices o mediante etiquetas tipo `[S1]`, `[S2]` en el texto de diálogo. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz de un solo locutor a partir de audio de referencia y su transcripción.
- Generación de diálogo multi-locutor con hasta ocho hablantes de referencia simultáneos.
- Control de estilo por prompt en lenguaje natural para cada turno del diálogo.
- Generación de onda completa o streaming por fragmentos (modo `--stream`).
- Salida de audio a 24 kHz mono en WAV PCM16, con 200 ms de silencio entre turnos en modo no streaming.
- Soporte de formato de diálogo con etiquetas de hablante (`[S1]`, `[S2]`, etc.).
- Inferencia por lotes secuencial mediante ficheros JSONL.
- API de Python (`PromptTTSD.from_pretrained`, `model.infer`) con soporte de cierre anticipado en streaming.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del audio de referencia.

## Casos de uso

- Producción de audiolibros y ficción sonora: el modelo permite asignar voces distintas a cada personaje (hasta ocho referencias) y controlar el tono de cada línea mediante descripciones en lenguaje natural, lo que agiliza la dirección de voces sin regrabar.
- Generación de podcasts sintéticos: con el modo streaming y el formato de diálogo por turnos, se pueden producir conversaciones de varios locutores de forma secuencial y escribir el WAV incrementalmente, útil para pipelines de contenido automatizado.
- Doblaje y localización de contenido: usando el audio original como referencia de hablante y una instrucción de estilo para ajustar la interpretación, se puede regenerar diálogo manteniendo la identidad vocal.
- Asistentes de voz interactivos: la salida en streaming por fragmentos y el cierre anticipado de la generación permiten integrar el modelo en bucles de conversación donde la latencia importa.
- Prototipado de videojuegos y experiencias interactivas: la posibilidad de definir el estilo de cada línea por prompt facilita iterar sobre interpretaciones de personajes sin reentrenar el modelo.
- Accesibilidad y lectura de textos largos: la generación por lotes desde JSONL permite procesar grandes volúmenes de texto con voces de referencia consistentes.
- Investigación en TTS controlable: el modelo sirve como base para experimentos sobre control estilístico por lenguaje natural en entornos multi-locutor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,06B parámetros en safetensors y componentes adicionales (flujo, HiFT, CampPlus), se requiere una GPU con memoria suficiente para cargar el checkpoint completo más los modelos auxiliares.
- GPU recomendadas: se requiere una GPU con soporte CUDA y driver compatible con PyTorch; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el repositorio oficial proporciona inferencia mediante `inference.py` y API de Python con Hugging Face Transformers y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modo streaming está soportado y el CLI vacía el WAV tras cada fragmento, lo que sugiere orientación a baja latencia, pero sin cifras publicadas.
- Requisitos de entorno: Git, `uv`, Python 3.11 o superior, y GPU NVIDIA con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multi-locutor | Control por prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PromptTTSD | ~2,06B | no disponible | si (hasta 8) | si | no disponible | Hugging Face + GitHub |
| SoulX-Podcast-1.7B (base) | ~1,7B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| CosyVoice (componentes) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se especifica la licencia del modelo; los pesos están sujetos a sus licencias respectivas y la model card remite a los ficheros fuente para avisos de copyright, por lo que el uso comercial no está garantizado sin verificación adicional.
- No se documentan los idiomas soportados; los ejemplos de la model card están en chino, lo que sugiere un sesgo hacia ese idioma, pero no se confirma cobertura multilingüe.
- No se dispone de información sobre sesgos demográficos, acentos o calidad en voces fuera de las referencias usadas en el entrenamiento.
- Riesgo de alucinación acústica y artefactos en la síntesis, especialmente en estilos poco representados en el dataset PromptDialog-v2.
- La calidad depende críticamente de que la transcripción del audio de referencia coincida con la grabación; la model card advierte de escribir números y expresiones tal como deben pronunciarse.
- El límite de ocho hablantes de referencia restringe escenarios con más intervinientes.
- Las instrucciones de estilo no modifican la cantidad de historial de diálogo que retiene el modelo, lo que puede limitar la coherencia en diálogos muy largos.
- Las llamadas deben realizarse secuencialmente sobre una misma instancia del modelo; no se documenta soporte de concurrencia.
- El proyecto depende de componentes de terceros (CosyVoice, SoulX-Podcast, s3tokenizer) cuyas licencias pueden imponer restricciones adicionales.
- No hay benchmarks publicados que permitan validar la calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphappp/PromptTTSD
- Paper (arXiv): https://arxiv.org/abs/2611.27601
- Demo (PromptDialog): https://huggingface.co/spaces/alphappp/PromptDialog-demo
- Código (GitHub): https://github.com/bigai-ai/PromptTTSD
- Dataset PromptDialog-v2: https://huggingface.co/datasets/alphappp/PromptDialog-v2
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-Podcast-1.7B
