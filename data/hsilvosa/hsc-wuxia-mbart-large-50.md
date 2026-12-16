# hsilvosa/hsc-wuxia-mbart-large-50

## Resumen

hsc-wuxia-mbart-large-50 es un modelo de traduccion automatica chino-ingles obtenido mediante ajuste fino completo de facebook/mbart-large-50-many-to-many-mmt, un transformer encoder-decoder multilingue de 611 millones de parametros. Lo desarrolla hsilvosa (Universidade da Coruna) como parte de su Trabajo de Fin de Grado sobre enfoques de traduccion automatica con modelos de lenguaje en obras wuxia. Su proposito concreto es traducir literatura wuxia y xianxia (novelas web chinas de artes marciales y fantasia) al ingles, un dominio con vocabulario especializado, nombres propios y terminos cultivados que los modelos generalistas suelen traducir mal.

El modelo se presenta como un fine-tune especializado de dominio: parte de una arquitectura mBART-50 de 12 capas de encoder y 12 de decoder, con contexto de hasta 1024 tokens en el modelo base (aunque el entrenamiento se hizo con longitud maxima de 128 tokens). La relevancia practica esta en las metricas reportadas: frente al modelo base, mejora SacreBLEU de 6,33 a 37,73 y ROUGE-L de 29,26 a 62,45 sobre el conjunto de test de la tesis, lo que indica una adaptacion muy fuerte al dominio wuxia, aunque sobre un corpus privado no publico.

Es un modelo pequeno, ligero y con licencia MIT, pensado para inferencia directa con la libreria transformers, no para uso generalista. Su utilidad se limita a traduccion zh_CN a en_XX en el dominio literario wuxia/xianxia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, 12 capas encoder + 12 capas decoder) |
| Parametros totales | 611.129.542 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en el modelo base; entrenado con maximo de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el Hub; cuantizacion no documentada) |
| Idiomas soportados | chino simplificado (zh_CN) como origen y ingles (en_XX) como destino en el fine-tune; el base soporta 50 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 2,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50-many-to-many-mmt: un transformer encoder-decoder de tipo seq2seq con 611 millones de parametros, disenado originalmente para traduccion many-to-many entre 50 idiomas. Sobre esa base se aplico un ajuste fino completo de todos los parametros (full fine-tuning), no un adaptador ni LoRA.

Los hiperparametros documentados son: optimizador AdamW, learning rate 2e-5, weight decay 0,01, batch size 16 por GPU, maximo de 10 epocas con early stopping segun la perdida de validacion, longitud maxima de secuencia de 128 tokens y semilla 42. El conjunto de entrenamiento es un corpus paralelo chino-ingles de wuxia/xianxia desarrollado para la tesis, de caracter privado y no distribuido por restricciones de derechos de autor literarios. No se indica el numero total de tokens de entrenamiento ni la composicion exacta del dataset, y no se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

No se mencionan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal; el valor del modelo reside en la especializacion de dominio obtenida por el ajuste fino.

## Capacidades

- Traduccion chino simplificado a ingles (zh_CN a en_XX) de texto literario del dominio wuxia y xianxia.
- Generacion de texto seq2seq condicionada por el token de idioma destino (forced_bos_token_id en_XX).
- Manejo de vocabulario especializado del genero: terminos de artes marciales, cultivo, nombres propios y expresiones literarias.
- Soporte multilingue residual heredado del modelo base (50 idiomas en mBART-50), aunque el fine-tune solo esta optimizado para zh_CN a en_XX.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision ni audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Traduccion de novelas web wuxia/xianxia al ingles: el modelo puede traducir capitulos completos por fragmentos de hasta 128 tokens (limite de entrenamiento), manteniendo terminologia consistente del genero gracias al ajuste fino sobre corpus paralelo del dominio.
- Localizacion de ficcion china para plataformas de lectura: util para editoriales o agregadores que necesitan versiones iniciales en ingles de obras wuxia antes de una revision humana, con una calidad base muy superior a la del modelo mBART-50 generico segun las metricas de la tesis.
- Subtitulado o doblaje de series y peliculas de artes marciales: traduccion de dialogos y descripciones de escena del chino al ingles, aprovechando el vocabulario especializado del genero.
- Creacion de datasets paralelos: uso del modelo para pre-anotar corpus chino-ingles de wuxia y acelerar la construccion de nuevos conjuntos de entrenamiento o evaluacion.
- Investigacion academica en traduccion automatica de dominio: el modelo sirve como linea base especializada para comparar tecnicas de fine-tuning, adaptacion de dominio o evaluacion con metricas como COMET y SacreBLEU.
- Traduccion de resenas y sinopsis de obras wuxia en plataformas de contenido: textos cortos de menos de 128 tokens donde el modelo rinde en su rango de entrenamiento.
- Prototipado de herramientas de traduccion para comunidades de fans: integracion en scripts o interfaces ligeras con transformers, dado el tamano moderado del modelo (611 millones de parametros).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test paralelo de la tesis (wuxia chino-ingles):

| Metrica | Modelo base (mbart-large-50) | Fine-tuned (hsc-wuxia-mbart-large-50) | Delta |
|---|---|---|---|
| SacreBLEU | 6,33 | 37,73 | +31,40 |
| chrF | 26,73 | 56,22 | +29,49 |
| ROUGE-L | 29,26 | 62,45 | +33,19 |
| METEOR | 25,79 | 61,91 | +36,12 |
| COMET | 60,86 | 79,96 | +19,10 |

No se han publicado resultados en benchmarks estandar (WMT, Flores, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,5-3 GB de pesos mas memoria de activaciones; en fp16 alrededor de 1,3-1,5 GB; en int8 aproximadamente 0,7-0,9 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, incluso en GPUs de gama media y en portatiles con 4 GB de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers (metodo documentado en la model card), con posibilidad de exportar a ONNX; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (mBART no es un modelo de chat y su integracion en esos servidores no esta verificada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsc-wuxia-mbart-large-50 | 611 M | 1024 (entrenado a 128) | Traduccion zh-en dominio wuxia | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611 M | 1024 | Traduccion generalista 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en | ~77 M | 512 | Traduccion generalista zh-en | CC-BY-4.0 | Hugging Face |
| facebook/nllb-200-distilled-600M | 600 M | 1024 | Traduccion multilingue 200 idiomas | CC-BY-NC-4.0 | Hugging Face |

El modelo de hsilvosa se distingue por la especializacion de dominio y por una licencia MIT permisiva para uso comercial, a diferencia de NLLB-200, cuya licencia CC-BY-NC restringe el uso comercial. Frente al modelo base mBART-50, las metricas de la tesis muestran una mejora sustancial en el dominio wuxia, aunque no hay datos publicos que permitan comparar con otros fine-tunes de dominio.

## Limitaciones y advertencias

- El conjunto de entrenamiento y el de evaluacion son privados, por lo que las metricas reportadas no son reproducibles ni verificables de forma independiente.
- El modelo esta entrenado con secuencias de 128 tokens como maximo; textos mas largos deben fragmentarse, con riesgo de perder coherencia entre fragmentos.
- Es un modelo de traduccion pura seq2seq: no es un modelo de chat, no soporta instrucciones conversacionales ni tool calling.
- Riesgo de alucinacion y de traducciones inventadas en fragmentos fuera del dominio wuxia o con vocabulario no visto durante el ajuste fino.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento procede de obras literarias con derechos de autor, lo que puede plantear dudas sobre la procedencia de los datos (no se documenta la situacion legal del corpus).
- El numero de descargas (8) y de likes (0) indica un uso muy limitado y poca validacion por parte de la comunidad.
- No hay informacion sobre sesgos linguisticos, comportamiento con chino tradicional, variantes dialectales ni con otros pares de idiomas distintos de zh_CN a en_XX.
- El modelo base mBART-50 tiene un vocabulario de 250 000 tokens compartido entre 50 idiomas, lo que puede penalizar la eficiencia en un unico par de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-mbart-large-50
- Modelo base: https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt
- Repositorio GitHub del proyecto: https://github.com/hsilvosa/hsc-mtl-wuxia
