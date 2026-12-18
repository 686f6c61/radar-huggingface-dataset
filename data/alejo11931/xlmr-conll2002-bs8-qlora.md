# Alejo11931/XLMR-CoNLL2002-bs8-QLoRA

## Resumen

XLMR-CoNLL2002-bs8-QLoRA es un adaptador LoRA para reconocimiento de entidades nombradas (NER) en espanol, entrenado sobre el modelo base FacebookAI/xlm-roberta-large. Lo publica el usuario Alejo11931 en Hugging Face como un repositorio PEFT de 0,1 GB, con pipeline de token-classification y etiquetas PER, ORG, LOC y MISC. El problema que resuelve es la extraccion de entidades nombradas en texto en espanol, una tarea clasica de procesamiento de lenguaje natural aplicable a extraccion de informacion, analisis de documentos y enriquecimiento de datos.

El adaptador se entreno con QLoRA en precision NF4 de 4 bits, batch 8, 10 epocas y semilla 42, con un learning rate de 0,0002, weight decay de 0,01, longitud maxima de 128 tokens y configuracion LoRA de r=16, alpha=32 y dropout=0,1. El checkpoint se selecciono por F1 de validacion. En el conjunto de prueba reporta una precision de 0,8761, un recall de 0,8940, un F1 de 0,8850 y una accuracy de 0,9857, medidos con seqeval sobre subtokens alineados excluyendo las posiciones -100.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de ajuste eficiente en parametros (QLoRA) de un modelo multilingue grande para una tarea de etiquetado de secuencias en espanol, con un artefacto pequeno (0,1 GB) que se puede cargar sobre el modelo base sin duplicar los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32 sobre xlm-roberta-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | Entrenamiento QLoRA NF4 de 4 bits (bitsandbytes); cuantizacion de inferencia no disponible |
| Idiomas soportados | Espanol (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre FacebookAI/xlm-roberta-large, un transformer encoder multilingue de tipo RoBERTa. El adaptador se entreno con QLoRA en precision NF4 de 4 bits mediante bitsandbytes, con rango LoRA r=16, alpha=32 y dropout=0,1. La configuracion de entrenamiento fue batch 8, 10 epocas, semilla 42, learning rate 0,0002, weight decay 0,01 y longitud maxima de secuencia de 128 tokens. El checkpoint final se selecciono segun el F1 de validacion.

La tarea es token-classification con las etiquetas PER, ORG, LOC y MISC, correspondientes al esquema del corpus CoNLL2002 en espanol. Las metricas se calcularon con seqeval sobre subtokens alineados, excluyendo las posiciones con etiqueta -100. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni sobre tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de entidades nombradas en espanol con las categorias PER (persona), ORG (organizacion), LOC (localizacion) y MISC (miscelanea).
- Clasificacion a nivel de token (token-classification) sobre texto en espanol.
- Extraccion de entidades en frases y documentos cortos, limitada a secuencias de hasta 128 tokens.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue efectiva mas alla del espanol, aunque el modelo base sea multilingue.
- No se ha documentado modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Extraccion de entidades en documentos legales o administrativos en espanol: el adaptador identifica personas, organizaciones y localizaciones en contratos o expedientes, facilitando el indexado y la busqueda posterior.
- Enriquecimiento de bases de datos y CRM: se procesan descripciones de clientes o notas para poblar campos estructurados de organizacion y localizacion de forma automatica.
- Analisis de noticias y prensa: se extraen entidades de titulares y cuerpos de noticia para construir grafos de conocimiento o sistemas de seguimiento de menciones.
- Preprocesamiento para pipelines de busqueda y recuperacion: las entidades detectadas se usan como metadatos filtrables en motores de busqueda documental.
- Anonimizacion y pseudonimizacion parcial: la deteccion de entidades PER y ORG permite localizar datos personales antes de compartir textos con terceros.
- Etiquetado asistido para revision humana: el modelo propone etiquetas sobre corpus nuevos y un revisor las corrige, acelerando la creacion de datasets de NER en espanol.
- Base para ajuste adicional: al ser un adaptador LoRA pequeno (0,1 GB), se puede reentrenar o combinar con otros adaptadores para dominios especificos sin cargar pesos completos.

## Benchmarks y rendimiento

Resultados de prueba reportados por el autor (metricas de seqeval sobre subtokens alineados, excluyendo posiciones -100):

| Metrica | Valor |
|---|---|
| Precision | 0,876111 |
| Recall | 0,893991 |
| F1 | 0,884961 |
| Accuracy | 0,985743 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre xlm-roberta-large, el consumo depende del modelo base cargado (tipicamente varios GB en fp16) y de la cuantizacion aplicada.
- GPU recomendadas: no disponible. El autor indica que se requiere un entorno con PyTorch y GPU NVIDIA compatible.
- Cabe en GPU de consumo: no disponible de forma confirmada; el modelo base xlm-roberta-large es grande y el adaptador es pequeno, por lo que la viabilidad depende de la VRAM disponible para el modelo base.
- Opciones de despliegue: carga mediante PEFT y el script `recargar_modelo.py` proporcionado por el autor; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base es FacebookAI/xlm-roberta-large y la tarea es NER en espanol sobre CoNLL2002, pero no se han aportado resultados de modelos alternativos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Ventana de contexto limitada a 128 tokens, lo que restringe el procesamiento de documentos largos sin fragmentacion previa.
- Entrenado especificamente para espanol; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y errores de etiquetado en entidades ambiguas o poco frecuentes, propio de los modelos de NER.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Al ser un adaptador LoRA, requiere cargar el modelo base FacebookAI/xlm-roberta-large, lo que anade dependencia y requisitos de memoria.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.
- No se documentan pruebas de robustez ante texto ruidoso, mayusculas/minusculas o dominios distintos al corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alejo11931/XLMR-CoNLL2002-bs8-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
