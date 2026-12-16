# ArunKr/indic-speak-distill-lite

## Resumen

IndicSpeak-Lite-4L es un modelo de extraccion de caracteristicas (feature extraction) multilingue desarrollado por ArunKr, destilado a partir del modelo profesor `xlm-roberta-base` mediante destilacion de conocimiento a nivel de representacion. El modelo reduce la profundidad de 12 capas a 4 capas manteniendo la dimension oculta de 768, lo que lo hace especialmente adecuado para entornos con recursos computacionales limitados, como inferencia en CPU o pipelines de TTS (text-to-speech) para lenguas indicas.

El modelo cubre 13 idiomas, incluyendo ingles y 12 lenguas indicas (asames, bengali, gujarati, hindi, kannada, malayo, marati, oriya, punyabi, tamil, telugu y urdu), y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que ofrece una alternativa ligera (aproximadamente 2,7 veces mas rapida en CPU que el profesor) para obtener representaciones semanticas de calidad en lenguas con pocos recursos, con aplicaciones directas en sintesis de voz y procesamiento de lenguaje natural multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 221.340.672 (segun metadatos del Hub); la model card indica ~125M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue: as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa, un transformer encoder con 4 capas y dimension oculta de 768. Se ha obtenido mediante destilacion de conocimiento a nivel de representacion desde el modelo profesor `xlm-roberta-base` (12 capas, ~250M de parametros), logrando una reduccion de profundidad de 3x. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

Como innovacion tecnica destacable, el autor ha entrenado un adaptador acustico (AcousticAdapter) de tipo MLP en PyTorch que mapea las representaciones del estudiante (768 dimensiones) a caracteristicas Mel-espectrograma (80 bins), con una capa oculta de 256 dimensiones, LayerNorm, activacion GELU y dropout del 10%. Este adaptador cuenta con 217.936 parametros y se entrena para cerrar la brecha de dominio entre las representaciones textuales y las caracteristicas acusticas, facilitando su integracion en pipelines de TTS.

## Capacidades

- Extraccion de representaciones semanticas multilingues para 13 idiomas (incluyendo 12 lenguas indicas).
- Generacion de embeddings a nivel de secuencia mediante mean pooling.
- Base para sistemas de text-to-speech (TTS) en lenguas indicas, con adaptador acustico incluido.
- Procesamiento de texto multilingue en tareas de clasificacion, similitud semantica y recuperacion de informacion.
- Inferencia eficiente en CPU (2,70x mas rapida que el profesor).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso (es un modelo encoder de extraccion de caracteristicas).

## Casos de uso

- Sintesis de voz (TTS) para lenguas indicas: el modelo proporciona representaciones textuales que, junto con el AcousticAdapter, se mapean a Mel-espectrogramas para generar audio mediante inversion Griffin-Lim. Es adecuado por su ligereza y su alineacion acustica verificada en hindi, malayo y bengali.
- Clasificacion de texto multilingue: se pueden extraer embeddings de secuencia y alimentar un clasificador ligero para tareas como deteccion de idioma, analisis de sentimiento o categorizacion de documentos en 13 idiomas.
- Busqueda semantica y recuperacion de informacion: los embeddings mean-pooled permiten construir indices vectoriales para busqueda por similitud en corpus multilingues indicos.
- Sistemas de atencion al cliente en lenguas indicas: el modelo puede actuar como encoder para tareas de comprension de intenciones o enrutamiento de consultas en idiomas como hindi, tamil o bengali.
- Preprocesamiento para pipelines de NLP en produccion: al ser 2,7x mas rapido en CPU que `xlm-roberta-base`, es adecuado para entornos con recursos limitados donde se necesita extraer caracteristicas de grandes volumenes de texto.
- Investigacion en destilacion de modelos multilingues: sirve como caso de estudio de destilacion a nivel de representacion con reduccion de profundidad 3x y preservacion de la similitud coseno (0,808).
- Integracion en sistemas de traduccion o transcripcion: las representaciones multilingues pueden alimentar modelos secuenciales para tareas de traduccion automatica o reconocimiento de voz en lenguas indicas.

## Benchmarks y rendimiento

| Metrica | Profesor (`xlm-roberta-base`) | Estudiante (`IndicSpeak-Lite-4L`) | Cambio |
|---|---|---|---|
| Numero de capas | 12 | 4 | Reduccion 3,0x |
| Latencia media en CPU | 199,39 ms | 73,92 ms | 2,70x mas rapido (reduccion del 62,9%) |
| Similitud coseno media | No disponible | 0,807675 ± 0,004554 | Preservacion fuerte del espacio semantico |
| Error cuadratico medio (MSE) | No disponible | 0,360954 ± 0,006062 | Bajo error de alineacion |
| Precision nearest-centroid | 1,92% | 3,85% | Mejora ligera sobre el profesor |

| Benchmark acustico | Frase / Idioma | Log-Spectrogram MSE | Estado |
|---|---|---|---|
| Contexto de representacion | Frase 1 (malayo) | 2,9689 | Alineacion verificada |
| Contexto de representacion | Frase 2 (bengali) | 2,8104 | Alineacion verificada |
| Contexto de representacion | Frase 3 (malayo) | 2,7630 | Alineacion verificada |
| Baseline TTS real | Frase 1 (hindi) | 62,7299 | Alineado (MMS-TTS vs. sintetico) |
| Adaptador acustico (propio) | Frase 1 (hindi) | 210,6810 | Calibracion entrenada |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en precision completa (tamano del repositorio); en cuantizacion de 8 bits o 4 bits puede reducirse a menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090); tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), ONNX Runtime, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no se proporciona soporte nativo documentado).
- Latencia y throughput estimados: 73,92 ms de latencia media en CPU para una inferencia; el throughput no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicSpeak-Lite-4L | ~125M (metadatos: 221M) | 4 | No disponible | Apache 2.0 | Hugging Face |
| `xlm-roberta-base` (profesor) | ~250M | 12 | 512 tokens | MIT | Hugging Face |
| `distilbert-base-multilingual-cased` | ~134M | 6 | 512 tokens | Apache 2.0 | Hugging Face |
| `mBERT` (bert-base-multilingual-cased) | ~178M | 12 | 512 tokens | Apache 2.0 | Hugging Face |

El modelo se posiciona como una alternativa mas ligera que `xlm-roberta-base` (3x menos capas, 2,7x mas rapido en CPU) y con cobertura especifica de lenguas indicas, frente a `distilbert-base-multilingual-cased` que ofrece 6 capas y 134M de parametros pero sin enfoque especifico en lenguas indicas ni adaptador acustico para TTS.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce representaciones (embeddings), por lo que no puede usarse para generacion de texto, razonamiento ni tool calling.
- Longitud de contexto no documentada; la model card usa `max_length=128` en el ejemplo, lo que sugiere limitaciones practicas.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero las representaciones pueden perder matices semanticos respecto al profesor (similitud coseno de 0,808, no perfecta).
- La precision nearest-centroid es baja (3,85%), lo que indica limitaciones en tareas de clasificacion zero-shot por prototipos.
- El adaptador acustico muestra un MSE de 210,6810 frente al baseline de 62,7299, lo que sugiere que la calidad acustica del TTS generado puede ser inferior a la de sistemas dedicados como MMS-TTS.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.
- La discrepancia entre los parametros reportados en la model card (~125M) y los metadatos del Hub (221.340.672) debe tenerse en cuenta al planificar recursos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni datos de entrenamiento que puedan afectar a la conformidad.

## Enlaces

- Hugging Face: https://huggingface.co/ArunKr/indic-speak-distill-lite
- Modelo profesor: https://huggingface.co/xlm-roberta-base
- Documentacion de XLM-RoBERTa: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
