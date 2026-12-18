# AhmedSSabir/ModernBERT-Ja-CNN-RL-Caption-Reranker

## Resumen

ModernBERT-Ja-CNN-RL-Caption-Reranker es un modelo de re-ranking de leyendas (captions) en japones desarrollado por AhmedSSabir. Su funcion no es generar texto, sino seleccionar la mejor candidata entre las 9 leyendas que produce un modelo de vision-lenguaje (VLM) para una misma imagen. Se construye sobre el backbone sbintuitions/modernbert-ja-130m, al que se anade una cabeza CNN (32 filtros, kernel 3, hasta 64 tokens) que puntua la relacion visual entre un contexto de objetos y cada leyenda candidata.

El modelo se entrena en dos etapas: primero aprende relacion visual texto-imagen con el dataset japones AhmedSSabir/Textual-Image-Caption-Dataset-JA (config `t2`, umbral 0.3), y despues aplica aprendizaje por refuerzo (RL) con recompensa CIDEr esperada sobre 19.253 fotos de entrenamiento de COCO. La relevancia actual reside en que demuestra que un re-ranker ligero (130M de parametros) puede mejorar de forma significativa las metricas de captioning sin reentrenar el VLM generador ni requerir traduccion o nuevas anotaciones.

El modelo esta orientado a un caso de uso muy concreto: pipelines de generacion de leyendas en japones donde el VLM produce multiples hipotesis y se necesita un selector rapido y barato. Su licencia es "other" (no estandar), y el codigo de entrenamiento y evaluacion esta anunciado como "coming soon".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-Ja + cabeza CNN (32 filtros, kernel 3, hasta 64 tokens) |
| Parametros totales | 130M (backbone ModernBERT-Ja-130M) mas cabeza CNN y parametros de re-ranking (b_k, w) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la cabeza CNN procesa hasta 64 tokens |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, PyTorch) |
| Idiomas soportados | Japones (ja) |
| Licencia | other |
| Formato de pesos | PyTorch (`model.pt`), tokenizer en carpeta `tokenizer/` |

## Arquitectura y entrenamiento

El modelo parte del backbone sbintuitions/modernbert-ja-130m y le anade una cabeza CNN con 32 filtros y kernel de tamano 3, que opera sobre hasta 64 tokens. Sobre esa representacion se aprende una puntuacion de relevancia visual entre un contexto de objetos (lista de objetos generada por Gemma 4 31B) y cada una de las 9 leyendas candidatas, junto con un sesgo por posicion de haz (b_k) y un peso (w) que permiten al modelo calibrar la confianza segun el orden del beam del captioner.

El entrenamiento tiene dos fases. La etapa I entrena el BERT-CNN de relacion visual segun Sabir et al. (2023) sobre el dataset japones Textual-Image-Caption-Dataset-JA (config `t2`, umbral 0.3). La etapa II aplica RL con recompensa CIDEr esperada sobre 19.253 fotos de entrenamiento de COCO y 734 de validacion, con Adam, learning rates de 1e-6 para ModernBERT, 1e-5 para la cabeza CNN y 1e-2 para b_k y w, batch de 8 fotos y 4 epocas. El entrenamiento completo se ejecuto en una unica NVIDIA RTX 4090 (24 GB) en unos 10 minutos, y el mejor checkpoint (epoca 2) alcanzo un CIDEr de validacion de 1.088 frente a 0.865 antes del RL. La receta de RL replica la del modelo ingles ModernBERT-CNN-Reward-Caption-Reranker del mismo autor.

## Capacidades

- Re-ranking de leyendas en japones: selecciona la mejor entre exactamente 9 candidatas producidas por un VLM, respetando el orden de haz original.
- Puntuacion de relevancia visual texto-imagen a partir de un contexto de objetos en formato `物体、物体、…の写真`.
- Integracion con captioners de vision-lenguaje sin reentrenarlos: el modelo no modifica el generador, solo reordena sus salidas.
- Generalizacion a captioners no vistos en entrenamiento: se evaluo con Qwen4 35B-A3B, que no participo en el entrenamiento, y mantuvo las mejoras.
- Reduccion de objetos inventados (CHAIRs) respecto al top beam del captioner.
- No soporta tool calling, function calling, agentes, vision directa ni modos de razonamiento extendido: es un modulo de puntuacion de texto, no un modelo generativo.

## Casos de uso

- Generacion de leyendas accesibles en japones: en un pipeline donde un VLM produce 9 candidatas por imagen, el re-ranker elige la mas fiel al contenido visual, mejorando BLEU-4, METEOR, ROUGE-L y CIDEr frente a quedarse con el top beam.
- Descripcion automatica de imagenes en catalogo de producto: el modelo puede puntuar candidatas generadas a partir de la lista de objetos detectados, reduciendo descripciones con objetos inexistentes (CHAIRs) que degradan la calidad del catalogo.
- Moderacion y control de calidad de datasets de captioning: dado un conjunto de leyendas candidatas y el contexto de objetos, el re-ranker sirve para filtrar o reordenar anotaciones antes de publicar un dataset japones.
- Sistemas de alt text para plataformas de contenido: con un VLM generando varias hipotesis y el re-ranker seleccionando la mejor, se obtiene un texto alternativo mas preciso sin coste adicional de generacion.
- Investigacion en evaluacion de captioning japones: el modelo y sus metricas publicadas (paper_metrics.json) sirven como linea base para comparar estrategias de seleccion de leyendas en japones.
- Integracion en pipelines de inferencia de bajo coste: al ser un modelo de 130M de parametros, puede ejecutarse en la misma GPU que el captioner o en una GPU consumer, anadiendo una etapa de seleccion de milisegundos frente a la generacion completa del VLM.
- Re-ranking en entornos con recursos limitados: su entrenamiento en una RTX 4090 en 10 minutos y su tamano de repo de 0.5 GB lo hacen viable para prototipado rapido en equipos pequenos.

## Benchmarks y rendimiento

Resultados en el split de test COCO Karpathy 5K (5 leyendas STAIR por imagen). Todos los sistemas eligen entre las mismas 9 candidatas.

Captioner Gemma 4 12B (visto en entrenamiento):

| Sistema | B-4 | M | R | C | BERTScore | CHAIRs | D-1 | D-2 | V |
|---|---|---|---|---|---|---|---|---|---|
| B0: top beam | 0.284 | 0.282 | 0.459 | 0.839 | 0.793 | 4.6% | 0.961 | 0.894 | 2673 |
| B1: BERT-CNN, Sabir et al. (2023) | 0.278 | 0.282 | 0.454 | 0.833 | 0.793 | 3.9% | 0.954 | 0.898 | 2575 |
| B1 + Consensus (training-free) | 0.291 | 0.285 | 0.462 | 0.868 | 0.794 | 4.2% | 0.954 | 0.898 | 2566 |
| Este modelo | 0.356 | 0.315 | 0.527 | 1.024 | 0.807 | 4.1% | 0.954 | 0.904 | 2343 |
| ORACLE: mejor de las 9 | 0.424 | 0.333 | 0.549 | 1.241 | 0.815 | 3.5% | 0.954 | 0.901 | 2386 |

Captioner Qwen4 35B-A3B (no visto en entrenamiento):

| Sistema | B-4 | M | R | C | BERTScore | CHAIRs | D-1 | D-2 | V |
|---|---|---|---|---|---|---|---|---|---|
| B0: top beam | 0.271 | 0.272 | 0.458 | 0.747 | 0.808 | 4.8% | 0.976 | 0.884 | 2265 |
| B1: BERT-CNN, Sabir et al. (2023) | 0.262 | 0.277 | 0.457 | 0.762 | 0.809 | 4.1% | 0.972 | 0.889 | 2299 |
| B1 + Consensus (training-free) | 0.280 | 0.279 | 0.467 | 0.791 | 0.811 | 4.5% | 0.973 | 0.888 | 2199 |
| Este modelo | 0.345 | 0.306 | 0.529 | 0.931 | 0.816 | 3.9% | 0.972 | 0.894 | 1985 |
| ORACLE: mejor de las 9 | 0.412 | 0.326 | 0.555 | 1.156 | 0.832 | 3.9% | 0.971 | 0.892 | 2069 |

Notas de evaluacion: BLEU-4, METEOR, ROUGE-L y CIDEr calculados con pycocoevalcap sobre tokens MeCab; METEOR con coincidencia exacta de palabra (sin stemming ni sinonimos en japones); SPICE no se reporta porque su parser es solo para ingles; BERTScore F1 con `bert-base-multilingual-cased`; CHAIRs mide la proporcion de leyendas que nombran un objeto COCO ausente en las cajas y leyendas de la foto. Los tests de bootstrap emparejado (5.000 remuestreos, IC 95%) indican mejoras significativas de CIDEr frente al top beam (+0.185 en Gemma, +0.184 en Qwen4) y frente a B1 (+0.192 y +0.169 respectivamente), y reduccion significativa de CHAIRs (-0.5 pt en Gemma, -0.9 pt en Qwen4).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de 130M en precision completa (fp32) rondaria 0.5-1 GB, y en fp16/bf16 aproximadamente 0.3-0.5 GB, mas el overhead del tokenizer y del contexto de objetos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entreno el modelo en una NVIDIA RTX 4090 (24 GB) en unos 10 minutos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el modelo se distribuye como `model.pt` con un script `inference.py` propio (`CaptionReranker`), no como GGUF ni safetensors estandar; no hay integracion anunciada con vLLM, llama.cpp, Ollama ni TGI. El despliegue recomendado es via `snapshot_download` de Hugging Face y el modulo `inference.py` del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 130M que puntua 9 candidatas por imagen, se espera una latencia muy baja comparada con la generacion del VLM, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-Ja-CNN-RL-Caption-Reranker (este) | 130M | No disponible (CNN hasta 64 tokens) | Re-ranking de 9 leyendas en japones | other | Hugging Face, pesos `model.pt` |
| B1: BERT-CNN, Sabir et al. (2023) | 130M (mismo backbone) | No disponible | Relacion visual texto-imagen en japones | No disponible | Referenciado en el paper arXiv:2301.08784 |
| ModernBERT-CNN-Reward-Caption-Reranker (ingles) | 130M (mismo backbone) | No disponible | Re-ranking de leyendas en ingles | No disponible | Hugging Face, mismo autor |
| B1 + Consensus (training-free) | No aplica (metodo sin entrenamiento) | No disponible | Seleccion por consenso entre candidatas | No disponible | Metodo descrito en la model card |

Frente a B1, este modelo mejora CIDEr en +0.192 (Gemma) y +0.169 (Qwen4). Frente al top beam, mejora CIDEr en +0.185 y +0.184 respectivamente. El ORACLE (mejor de las 9 candidatas) marca el techo teorico: CIDEr 1.241 en Gemma y 1.156 en Qwen4, por encima de este modelo (1.024 y 0.931).

## Limitaciones y advertencias

- Entrenado solo con fotos de COCO y recompensa CIDEr con leyendas STAIR: el modelo favorece formulaciones que coinciden con las referencias, lo que reduce el vocabulario de las leyendas seleccionadas (V -12% en ambos captioners) aunque la diversidad interna de cada leyenda (D-1, D-2) se mantiene.
- Metricas japonesas limitadas: METEOR usa coincidencia exacta de palabra (sin stemming ni sinonimos en japones), SPICE no esta disponible por su parser solo en ingles, y no existe evaluacion humana en japones.
- Requiere exactamente 9 candidatas en el orden de haz del captioner: el sesgo b_k se aprende por posicion, por lo que usar otro numero de candidatas o reordenarlas degrada el rendimiento.
- Depende de un contexto de objetos externo (generado por Gemma 4 31B en el entrenamiento): si el contexto de objetos es ruidoso o incompleto, la puntuacion de relevancia visual se ve afectada.
- Licencia "other": no se especifican los terminos exactos en la informacion disponible, por lo que el uso comercial requiere revisar la licencia del repositorio antes de desplegar.
- Codigo de entrenamiento y evaluacion anunciado como "coming soon": la reproducibilidad completa no esta garantizada en el momento de la ficha.
- Riesgo de alucinacion: el modelo no genera texto, pero puede seleccionar leyendas que mencionen objetos no presentes en la imagen; de hecho, CHAIRs se mantiene en 4.1% (Gemma) y 3.9% (Qwen4), lejos del 3.5% del ORACLE.
- El modelo no es un captioner autonomo: necesita un VLM que genere las candidatas y un modulo externo que produzca la lista de objetos.
- Sin datos de sesgo conocidos publicados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedSSabir/ModernBERT-Ja-CNN-RL-Caption-Reranker
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/AhmedSSabir/Textual-Image-Caption-Dataset-JA
- Paper de referencia (Sabir et al., 2023): https://arxiv.org/abs/2301.08784
- Modelo ingles equivalente: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker
- Diagrama de entrenamiento: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Reward-Caption-Reranker/blob/main/training_process.png
