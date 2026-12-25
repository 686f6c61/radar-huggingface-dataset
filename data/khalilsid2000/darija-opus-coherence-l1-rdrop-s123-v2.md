# KhalilSid2000/darija-opus-coherence-l1-rdrop-s123-v2

## Resumen

`darija-opus-coherence-l1-rdrop-s123-v2` es un modelo de traduccion automatica neuronal del tipo encoder-decoder, obtenido mediante ajuste fino de `Helsinki-NLP/opus-mt-ar-en` por el usuario KhalilSid2000. El objetivo declarado en el nombre del modelo es la traduccion de darija (arabe marroqui) al ingles, partiendo de un modelo base entrenado originalmente para arabe moderno estandar a ingles y adaptandolo mediante un ajuste fino supervisado con regularizacion R-Drop (el sufijo "rdrop" del identificador) y coherencia L1 ("l1").

El modelo tiene 76.372.338 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0. Es un modelo pequeno y ligero, pensado para inferencia en CPU o GPU de gama baja y para integrarse en pipelines de traduccion con la libreria `transformers`. Su relevancia actual es limitada: se trata de un experimento reciente (creado el 23 de diciembre de 2026) con 4 descargas y 0 likes, sin model card completada ni resultados de benchmarks publicados en el model-index, por lo que debe considerarse un modelo de investigacion en fase temprana mas que un recurso listo para produccion.

La evaluacion reportada por el autor en la model card indica una perdida de validacion de 1,7441, un ChrF de 49,7001 y un BLEU de 31,7724 sobre un conjunto de evaluacion no especificado. No se documentan los datos de entrenamiento utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, familia opus-mt) |
| Parametros totales | 76.372.338 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors, admite las cuantizaciones habituales de transformers (fp16, bf16, int8) mediante herramientas externas |
| Idiomas soportados | No disponibles (por nombre e hipotesis del autor: darija a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MarianMT de `Helsinki-NLP/opus-mt-ar-en`: un transformer encoder-decoder con atencion completa, disenado originalmente para traduccion arabe-ingles. Sobre esa base se realizo un ajuste fino supervisado con los siguientes hiperparametros documentados: tasa de aprendizaje 5e-05, tamano de lote de entrenamiento y evaluacion de 32, semilla 123, optimizador AdamW (betas 0.9 y 0.999, epsilon 1e-08), planificador lineal con 609 pasos de calentamiento, 10 epocas y precision mixta nativa (AMP).

El entrenamiento se ejecuto durante 12.190 pasos. La perdida de entrenamiento descendio de 2,2572 en la epoca 1 a 0,7756 en la epoca 10, mientras que la perdida de validacion alcanzo su minimo en torno a la epoca 5 (1,6949) y comenzo a subir despues hasta 1,7441, lo que sugiere un cierto sobreajuste en las ultimas epocas. El ChrF de validacion mejoro de 40,5851 a 49,7001 y el BLEU de 22,5824 a 31,7724 a lo largo del entrenamiento. El dataset de entrenamiento no se especifica en la model card (aparece como "None"). El identificador del modelo sugiere el uso de R-Drop (regularizacion consistente por dropout) y alguna funcion de coherencia L1, pero la model card no detalla su implementacion. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Traduccion automatica de texto, presumiblemente de darija a ingles, aunque la direccion y los idiomas no estan confirmados en la documentacion.
- Generacion de texto secuencial condicionada a una entrada, propia de un modelo text2text.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla de la pareja de idiomas inferida del nombre y del modelo base.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de contenido informal marroqui a ingles: el modelo puede emplearse para traducir publicaciones de redes sociales, comentarios o mensajes en darija a ingles, aprovechando que parte de un modelo opus-mt preentrenado en arabe-ingles y ajustado sobre ese dominio.
- Preprocesado de datos para analisis de opinion: en pipelines de procesamiento de lenguaje natural sobre texto en darija, el modelo puede actuar como paso de traduccion previo a clasificadores o analizadores entrenados en ingles.
- Moderacion de contenido en plataformas: traduccion rapida de mensajes de usuarios para revision posterior por sistemas de moderacion basados en ingles.
- Investigacion academica sobre traduccion de variedades arabes: util como punto de partida o linea base para comparar tecnicas de regularizacion (R-Drop, coherencia L1) en el ajuste fino de modelos opus-mt.
- Atencion al cliente en regiones magrebies: traduccion de conversaciones en darija a ingles para agentes o sistemas de soporte que operen en ingles, dado el reducido tamano del modelo que permite desplegarlo en infraestructura modesta.
- Generacion de subtitulos o traduccion de transcripciones: traduccion de transcripciones de audio en darija a ingles en un pipeline previo a la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el model-index de la model card (la lista de resultados esta vacia). Los unicos datos disponibles son las metricas de evaluacion declaradas por el autor en el texto de la model card, obtenidas sobre un conjunto de evaluacion no especificado:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1,7441 |
| ChrF | 49,7001 |
| BLEU | 31,7724 |

Evolucion por epocas segun la model card del autor:

| Epoca | Paso | Loss validacion | ChrF | BLEU |
|---|---|---|---|---|
| 1 | 1219 | 2,0111 | 40,5851 | 22,5824 |
| 2 | 2438 | 1,7883 | 45,7047 | 26,5385 |
| 3 | 3657 | 1,7106 | 47,2381 | 29,8724 |
| 4 | 4876 | 1,6968 | 48,5039 | 30,0728 |
| 5 | 6095 | 1,6949 | 48,6006 | 31,5239 |
| 6 | 7314 | 1,7093 | 48,9499 | 31,1203 |
| 7 | 8533 | 1,7153 | 49,0642 | 31,7772 |
| 8 | 9752 | 1,7293 | 49,5889 | 31,8233 |
| 9 | 10971 | 1,7421 | 49,4315 | 31,7289 |
| 10 | 12190 | 1,7441 | 49,7001 | 31,7724 |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16 o bf16: aproximadamente 150-160 MB para los pesos (76 millones de parametros a 2 bytes), mas memoria para el estado de la atencion y el tokenizador; en la practica cabe en cualquier GPU con 1 GB o mas.
- El tamano del repositorio es de 9,2 GB, por lo que el almacenamiento en disco debe contemplarse aunque los pesos finales ocupen menos (probablemente el repositorio incluye checkpoints intermedios).
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gama alta.
- Cabe sobradamente en GPU de consumo y tambien puede ejecutarse en CPU con latencias aceptables para traduccion de frases cortas.
- Opciones de despliegue: `transformers` (con `MarianMTModel` o `AutoModelForSeq2SeqLM`), servidores de inferencia compatibles con endpoints de Hugging Face; al ser un modelo encoder-decoder de MarianMT, tambien puede convertirse a CTranslate2 para despliegues optimizados en CPU y GPU. La compatibilidad con llama.cpp, vLLM u Ollama no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-coherence-l1-rdrop-s123-v2 | 76,4 M | No disponible | BLEU 31,77 / ChrF 49,70 (validacion propia) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en (modelo base) | ~77 M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos MarianMT de traduccion arabe-ingles | ~77 M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta generada automaticamente y sin completar ("More information needed" en descripcion, usos previstos, datos de entrenamiento y limitaciones), por lo que no hay documentacion fiable sobre el dominio de entrenamiento ni las condiciones de evaluacion.
- El conjunto de evaluacion no se especifica; las metricas BLEU y ChrF reportadas no son comparables de forma rigurosa con otros modelos sin conocer el dataset.
- La perdida de validacion aumenta a partir de la epoca 5, lo que indica sobreajuste en las ultimas epocas y sugiere que la epoca 5 podria haber sido un mejor punto de parada.
- No hay informacion sobre sesgos, comportamiento con entradas largas ni calidad en variedades de darija distintas de las del conjunto de entrenamiento.
- El modelo tiene solo 4 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de documentacion y de evaluaciones estandar aconseja no utilizarlo en produccion sin una evaluacion propia.
- El repositorio ocupa 9,2 GB pese al reduzido numero de parametros, lo que puede indicar la presencia de checkpoints intermedios o artefactos de entrenamiento; conviene revisar su contenido antes de descargarlo.
- No se documenta la longitud de contexto maxima ni el comportamiento con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-rdrop-s123-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
