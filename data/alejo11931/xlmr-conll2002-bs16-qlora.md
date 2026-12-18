# Alejo11931/XLMR-CoNLL2002-bs16-QLoRA

## Resumen

XLMR-CoNLL2002-bs16-QLoRA es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base FacebookAI/xlm-roberta-large para la tarea de reconocimiento de entidades nombradas (NER) en español. Lo desarrolla el usuario Alejo11931 y se publica en Hugging Face con el pipeline `token-classification`, etiquetando entidades de tipo PER (persona), ORG (organización), LOC (localización) y MISC (miscelánea) siguiendo el esquema del corpus CoNLL2002.

El adaptador se ha entrenado con QLoRA en precisión NF4 de 4 bits, con rango LoRA r=16, alpha=32, dropout de 0,1, batch de 16, learning rate 0,0002, weight decay de 0,01, longitud máxima de 128 tokens, 10 épocas y semilla 42, seleccionando el checkpoint por F1 de validación. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, por lo que requiere cargar el modelo base XLM-RoBERTa large (aproximadamente 560 millones de parámetros) para su uso.

Su relevancia es limitada pero concreta: ofrece una receta reproducible de ajuste eficiente en parámetros para NER en español con métricas de test publicadas (F1 de 0,8824), útil como punto de partida para tareas de extracción de entidades en dominios hispanohablantes con recursos de GPU modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA acoplado |
| Parametros totales | No disponible de forma explícita; el modelo base XLM-RoBERTa large tiene aproximadamente 560 M y el adaptador LoRA añade un subconjunto reducido (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | QLoRA NF4 de 4 bits durante el entrenamiento (bitsandbytes); el adaptador se publica en safetensors |
| Idiomas soportados | Español (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base FacebookAI/xlm-roberta-large |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre el encoder XLM-RoBERTa large de Facebook AI, una arquitectura transformer bidireccional multilingüe preentrenada con enmascaramiento de tokens. El adaptador se ha entrenado con QLoRA en cuantización NF4 de 4 bits mediante bitsandbytes, con rango r=16, alpha=32 y dropout de 0,1, sobre el corpus CoNLL2002 en español con las etiquetas PER, ORG, LOC y MISC.

El procedimiento de entrenamiento emplea batch de 16, learning rate de 0,0002, weight decay de 0,01, longitud máxima de 128 tokens, 10 épocas y semilla 42, con selección del checkpoint según el F1 de validación. Las métricas se calculan con seqeval sobre los subtokens alineados, excluyendo las posiciones con etiqueta -100. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó algún tipo de ajuste posterior.

## Capacidades

- Reconocimiento de entidades nombradas en español con las categorías PER, ORG, LOC y MISC.
- Clasificación a nivel de token (token-classification) sobre texto en español.
- Extracción de entidades en frases cortas, dado el límite de 128 tokens usado en entrenamiento.
- Integración con el ecosistema PEFT y transformers para cargar el adaptador sobre el modelo base.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente discriminativo para NER.
- No se documenta modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Extracción de entidades en documentos administrativos en español: el adaptador identifica personas, organizaciones y localizaciones en textos de longitud moderada (hasta 128 tokens por fragmento), lo que permite poblar bases de datos estructuradas a partir de formularios o comunicados.
- Anonimización previa a la publicación de datos: al detectar PER y ORG, el modelo puede alimentar un pipeline que sustituya nombres propios por marcadores antes de compartir textos.
- Enriquecimiento de noticias y boletines: extracción automática de entidades para indexar artículos por personas, organizaciones y lugares mencionados.
- Procesamiento de reseñas o comentarios de clientes: identificación de marcas (ORG) y ubicaciones (LOC) para análisis de opinión segmentado por entidad.
- Construcción de grafos de conocimiento: el modelo sirve como primer paso para extraer menciones de entidades que luego se resuelven y enlazan en un grafo.
- Clasificación de correspondencia o correos: etiquetado de entidades en mensajes cortos para enrutamiento o priorización.
- Evaluación comparativa de técnicas de ajuste eficiente: al publicar métricas y receta de QLoRA, es útil como referencia reproducible para experimentos de NER en español.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (seqeval sobre subtokens alineados, excluyendo posiciones -100):

| Metrica | Valor |
|---|---|
| Precision | 0,870825 |
| Recall | 0,894274 |
| F1 | 0,882394 |
| Accuracy | 0,985613 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño (repo de 0,1 GB), pero el modelo base XLM-RoBERTa large ronda los 560 M de parámetros; en FP16 requiere aproximadamente 1,1-1,5 GB de VRAM, y en cuantización de 8 o 4 bits puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM para inferencia en FP16; el entrenamiento QLoRA documentado requiere una GPU NVIDIA compatible con bitsandbytes (por ejemplo, RTX 3090, RTX 4090, A100 o H100).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se respete el límite de 128 tokens.
- Opciones de despliegue: carga mediante transformers y PEFT (el autor proporciona `recargar_modelo.py`), exportación a ONNX o integración en pipelines de token-classification; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 NER es | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLMR-CoNLL2002-bs16-QLoRA (este) | ~560 M base + LoRA | 128 tokens | 0,8824 (test CoNLL2002) | No disponible | Hugging Face (adaptador PEFT) |
| FacebookAI/xlm-roberta-large (base sin ajuste) | ~560 M | 512 tokens | No disponible | MIT (según el modelo base) | Hugging Face |
| Modelos BERT/RoBERTa ajustados a CoNLL2002 en español | Variable (110-355 M) | 128-512 tokens | No disponible en esta ficha | Variable | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre CoNLL2002, puede heredar los sesgos de ese corpus periodístico.
- Riesgo de alucinación: bajo en sentido generativo (es un modelo discriminativo), pero puede producir falsos positivos o negativos en entidades ambiguas.
- Limitación de contexto: 128 tokens de longitud máxima en entrenamiento, lo que obliga a fragmentar documentos largos y puede degradar la coherencia entre fragmentos.
- Limitación de idioma: solo se declara español; el rendimiento en otros idiomas no está garantizado pese a la naturaleza multilingüe del modelo base.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat para producción: el repositorio contiene solo el adaptador; es obligatorio cargar FacebookAI/xlm-roberta-large y respetar la licencia del modelo base. El script de uso requiere PyTorch y una GPU NVIDIA compatible con bitsandbytes.
- El modelo tiene 0 descargas y 0 likes, y no se documenta validación externa ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-CoNLL2002-bs16-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
