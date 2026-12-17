# Juanpab07/xlm_roberta-32-ner-spanish-2026_JP07

## Resumen

`Juanpab07/xlm_roberta-32-ner-spanish-2026_JP07` es un adaptador LoRA de tipo PEFT publicado por el usuario Juanpab07 sobre el modelo base `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`. Su proposito declarado es el reconocimiento de entidades nombradas (NER) en espanol, afinado sobre un conjunto de datos que la model card no identifica (aparece como `None dataset`). El adaptador se distribuye en formato safetensors y se carga mediante la libreria `peft` junto con Transformers.

El modelo hereda la arquitectura XLM-RoBERTa large del checkpoint base: un transformer encoder-only multilingue de aproximadamente 560 millones de parametros con vocabulario SentencePiece de 250 000 tokens. Al tratarse de un adaptador LoRA, los pesos efectivos en inferencia son los del modelo base mas la delta aprendida, por lo que el coste de almacenamiento del repositorio es minimo (0.0 GB declarados).

Su relevancia es limitada y experimental: el repositorio tiene 23 descargas y 0 likes, la model card esta generada automaticamente por el Trainer de Hugging Face con secciones sin completar ("More information needed"), y no se declara licencia ni idiomas. Los unicos datos de rendimiento disponibles son las metricas de evaluacion del propio entrenamiento (F1 de 0.8879 y accuracy de 0.9805 en el ultimo epoch registrado), sin conjunto de test independiente identificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa large) con adaptador LoRA |
| Parametros totales | No disponible en el adaptador; el modelo base XLM-RoBERTa large tiene aproximadamente 560 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa admite hasta 512 tokens de posiciones, no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base es multilingue; el afinamiento se declara para espanol) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`, un encoder XLM-RoBERTa large ya afinado previamente para NER en espanol sobre CoNLL-2002. El afinamiento se realizo con PEFT 0.21.2 sobre Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. Los hiperparametros declarados son: learning rate 2e-4, batch de entrenamiento y evaluacion de 32, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal, 6 epocas y precision mixta nativa (AMP).

La model card no especifica la configuracion del adaptador (rango, alpha, modulos objetivo), el conjunto de datos de entrenamiento ni si se aplico algun tipo de regularizacion o early stopping. El historial de entrenamiento muestra 261 pasos por epoca (1305 pasos en la quinta epoca registrada), con perdida de entrenamiento descendiendo de valores no registrados en la primera epoca a 0.0154 en la cuarta, mientras la perdida de validacion se mantiene entre 0.2372 y 0.2703, lo que sugiere convergencia temprana y posible sobreajuste leve en las ultimas epocas.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en espanol: el modelo base esta afinado sobre CoNLL-2002, por lo que se espera que etiquete entidades como persona, organizacion, lugar y miscelanea.
- Clasificacion token a token: al ser un encoder, produce logits por token, adecuado para tareas de etiquetado secuencial.
- Multilingueidad potencial: heredada del modelo base XLM-RoBERTa, aunque el afinamiento se declara exclusivamente en espanol y no hay evaluacion multilingue.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio: es un encoder de clasificacion.
- No se declara modo de pensamiento ni capacidades especiales adicionales.

## Casos de uso

- Extraccion de entidades en documentos legales o administrativos en espanol: el modelo puede etiquetar nombres de personas, organismos y localizaciones en contratos o expedientes, aprovechando el afinamiento sobre CoNLL-2002.
- Anonimizacion de datos personales (PII) en pipelines de preprocesado: al detectar entidades de tipo persona y organizacion, puede alimentar un paso posterior de enmascarado antes de almacenar o compartir textos.
- Enriquecimiento de noticias y archivos periodisticos: extraccion de entidades para construir indices de busqueda o grafos de conocimiento a partir de corpus en espanol.
- Procesamiento de historiales clinicos o registros de atencion al cliente: identificacion de nombres de profesionales, instituciones y ubicaciones para indexacion o auditoria.
- Etiquetado asistido en proyectos de anotacion: el modelo puede preanotar corpus en espanol para que anotadores humanos revisen y corrijan, reduciendo el coste de creacion de datasets NER.
- Clasificacion de tickets o correos por entidades: extraccion de organizaciones y localizaciones para enrutar solicitudes en sistemas de soporte.

## Benchmarks y rendimiento

La model card declara metricas de evaluacion del propio entrenamiento (no hay resultados de benchmark en el model-index, que aparece vacio). Los datos disponibles son:

| Metrica | Valor (ultimo registro, epoca 5) |
|---|---|
| Loss de validacion | 0.2703 |
| Precision | 0.8881 |
| Recall | 0.8877 |
| F1 | 0.8879 |
| Accuracy | 0.9805 |

Historial de validacion por epoca:

| Epoca | Loss val. | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0.2372 | 0.8898 | 0.8896 | 0.8897 | 0.9809 |
| 2 | 0.2595 | 0.8848 | 0.8823 | 0.8835 | 0.9802 |
| 3 | 0.2481 | 0.8892 | 0.8947 | 0.8919 | 0.9805 |
| 4 | 0.2694 | 0.8856 | 0.8835 | 0.8845 | 0.9802 |
| 5 | 0.2703 | 0.8881 | 0.8877 | 0.8879 | 0.9805 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de validacion. No se identifica el conjunto de evaluacion ni se compara con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es minimo, pero la inferencia requiere cargar el modelo base XLM-RoBERTa large (aproximadamente 560 M de parametros). En fp32 serian unos 2.2 GB de pesos; en fp16/bf16 unos 1.1 GB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 con batch pequeno; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o fine-tuning adicional del adaptador se recomienda una RTX 4090, A100 o H100 segun el tamano de batch.
- Cabe en GPU de consumo: si, en tarjetas consumer con 4 GB o mas de VRAM en fp16 y batch pequeno.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained`), y potencialmente exportacion a ONNX o integracion en pipelines de inferencia tipo FastAPI. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER espanol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juanpab07/xlm_roberta-32-ner-spanish-2026_JP07 | Adaptador LoRA sobre XLM-R large (~560 M base) | No disponible | F1 0.8879 (validacion propia) | No disponible | Hugging Face, 23 descargas |
| FacebookAI/xlm-roberta-large-finetuned-conll02-spanish | ~560 M | 512 tokens (XLM-R) | No disponible en esta ficha | No disponible | Hugging Face, modelo base publico |
| Modelos BERT/RoBERTa en espanol para NER (p. ej. BETO, MarIA) | 110 M - 355 M | 512 tokens | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa: el adaptador no publica evaluacion en test independiente ni comparacion con alternativas.

## Limitaciones y advertencias

- Model card incompleta: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento aparecen como "More information needed".
- Conjunto de datos no identificado: la model card indica `None dataset`, por lo que no se puede verificar la composicion ni el dominio del corpus de afinamiento.
- Licencia no declarada: no se especifica licencia del adaptador ni del modelo base en la informacion disponible, lo que impide confirmar el uso comercial.
- Riesgo de sobreajuste: la perdida de validacion empeora ligeramente tras la primera epoca (0.2372 a 0.2703), lo que sugiere que el modelo puede no generalizar mejor que el checkpoint base.
- Sin evaluacion independiente: las metricas proceden del propio proceso de entrenamiento; no hay test set separado ni comparacion con el modelo base.
- Dominio limitado: al estar afinado sobre CoNLL-2002, el esquema de etiquetas y el dominio (noticias) pueden no transferirse bien a otros generos textuales.
- Sin soporte generativo: no es adecuado para tareas de generacion, razonamiento, tool calling ni agentes.
- Repositorio de baja adopcion (23 descargas, 0 likes) y sin mantenimiento declarado; el nombre del repositorio menciona "32" y la model card menciona "16", lo que indica posible inconsistencia en la version publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Juanpab07/xlm_roberta-32-ner-spanish-2026_JP07
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large-finetuned-conll02-spanish
