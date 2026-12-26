# asm3515/bert-base-uncased-agnews-lora-r4

## Resumen

`asm3515/bert-base-uncased-agnews-lora-r4` es un adaptador LoRA de rango 4 sobre `google-bert/bert-base-uncased`, publicado por Ajinkya Shekhar More (usuario `asm3515`), para clasificacion de noticias en cuatro categorias (World, Sports, Business, Sci/Tech) sobre el dataset AG News. Se distribuye como repositorio PEFT con pesos en safetensors y licencia Apache 2.0.

No es un modelo de proposito general sino un artefacto de investigacion: forma parte de un trabajo sobre robustez adversarial de metodos de ajuste eficiente en parametros (PEFT). El adaptador se entrena con LoRA de rango 4, alpha 32 y dropout 0.1 aplicado a las proyecciones `query`, `key` y `value`, y su autor reporta un 92,18 % de accuracy y un 0,9217 de macro F1 en el split de test de AG News (7.600 ejemplos) medido en diciembre de 2026.

Su relevancia ahora es acotada pero concreta: sirve como referencia reproducible para estudiar si el ajuste con LoRA degrada la robustez frente a ataques de sustitucion de palabras, y como ejemplo minimo de adaptador de clasificacion con `num_labels=4` que cabe en cualquier GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) con adaptador LoRA sobre las proyecciones query, key y value; modulo `AutoModelForSequenceClassification` con 4 clases |
| Parametros totales | No disponible (el adaptador LoRA de rango 4 anadido al backbone BERT base de ~110 M parametros; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion del autor) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT; requiere `google-bert/bert-base-uncased` como modelo base o fusion con `merge_and_unload()`) |

## Arquitectura y entrenamiento

El modelo base es el encoder BERT `google-bert/bert-base-uncased`, sin distincion de mayusculas y con tokenizador WordPiece de vocabulario en ingles. Sobre las proyecciones `query`, `key` y `value` de cada capa de atencion se inserta un adaptador LoRA de rango 4, alpha 32 y dropout 0.1, que es la unica parte entrenada y la unica almacenada en el repositorio. La cabeza de clasificacion se define con `num_labels=4`, mapeando `LABEL_0` a World, `LABEL_1` a Sports, `LABEL_2` a Business y `LABEL_3` a Sci/Tech.

Los datos de entrenamiento son AG News (`fancyzhx/ag_news`), un corpus de titulares y resumenes de noticias en ingles etiquetados en esas cuatro categorias. El autor indica que los hiperparametros del ajuste concreto no se guardaron con el modelo; en su tesis figuran como ajustes compartidos 3 epocas, learning rate 3e-5, batch size 32, optimizador AdamW y weight decay 0.01, aunque las ejecuciones individuales pueden variar. No se documenta RLHF, DPO ni entrenamiento por instrucciones: es un ajuste supervisado puro de clasificacion.

La innovacion tecnica del artefacto no es arquitectonica sino metodologica. El autor evalua ataques adversariales de texto (TextFooler, TextBugger, BAE) contra el modelo y reporta tasas de exito de 83,9 %, 57,2 % y 15,4 % respectivamente para su version de tesis con BERT+LoRA en AG News, sin re-ejecutarlos sobre este upload concreto. La conclusion del trabajo es que LoRA no es sistematicamente menos robusto que el ajuste completo: en 54 pruebas cara a cara, el ajuste completo gano 27, LoRA 26 y hubo un empate, aunque los ataques fuertes rompen ambos.

## Capacidades

- Clasificacion de texto en 4 categorias fijas (World, Sports, Business, Sci/Tech) a partir de titulares y resumenes de noticias en ingles.
- Trabaja sobre entradas de hasta 512 tokens, adecuado para titulares cortos y sumarios de noticias.
- Inferencia mediante `AutoModelForSequenceClassification` y `PeftModel.from_pretrained`, con logits por clase para calcular probabilidades con softmax.
- Fusion y exportacion a un modelo independiente mediante `merge_and_unload()`, lo que permite servirlo sin la libreria `peft`.
- Sirve como objeto de estudio para evaluacion de robustez adversarial (ataques de sustitucion de palabras) y para comparar PEFT frente a ajuste completo.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling, function calling ni modo de razonamiento explicito.
- Cobertura multilingue limitada al ingles.

## Casos de uso

- Clasificacion de titulares de noticias en un lector RSS: el modelo etiqueta en World, Sports, Business o Sci/Tech cada titular o sumario de hasta 512 tokens, lo que permite categorizar un feed en tiempo real de forma economica al tratarse de un adaptador de pocos parametros anadido a BERT base.
- Modulo de enrutado en un sistema de contenidos: usando los logits de las 4 clases, se desvia cada noticia al equipo o seccion correspondiente antes de pasar a un modelo mayor de generacion, lo que reduce coste de inferencia porque la clasificacion se resuelve en un encoder pequeno.
- Referencia reproducible en investigacion sobre PEFT: al estan disponible el adaptador, el script de carga, las tablas de resultados en GitHub y los ataques aplicados, sirve para reproducir comparaciones entre LoRA y ajuste completo bajo ataque adversarial.
- Experimento de robustez fuera de la distribucion: el modelo puede usarse como linea base para medir cuanto degrada su accuracy cuando se sustituyen palabras por sinonimos (TextFooler, TextBugger, BAE), tal y como se hizo en la tesis.
- Educacion y prototipado de `peft`: la estructura exacta de carga (`AutoTokenizer`, `AutoModelForSequenceClassification(..., num_labels=4)`, `PeftModel.from_pretrained`) lo convierte en un ejemplo funcional minimo de adaptador de clasificacion, facil de ejecutar en portatil con GPU.
- Deteccion de cambios de idioma o de dominio como test negativo: para entradas en castellano u otros idiomas el rendimiento sera bajo por el entrenamiento exclusivo en ingles, de modo que puede emplearse en pruebas de estres para comprobar el comportamiento esperado del pipeline ante texto fuera de dominio.

## Benchmarks y rendimiento

El autor declara en su model-index los siguientes resultados sobre el split `test` de `fancyzhx/ag_news` (7.600 ejemplos, texto truncado a 512 tokens, medido en diciembre de 2026 sobre este upload). Los valores estan marcados como no verificados (`verified: false`):

| Dataset | Split | Accuracy | Macro F1 |
|---|---|---|---|
| AG News (`fancyzhx/ag_news`) | test | 0,9218 | 0,9217 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otras tareas, y el model-index no incluye comparaciones con otros modelos.

Resultados de robustez adversarial reportados en la tesis del autor para BERT+LoRA en AG News (no re-ejecutados sobre este upload):

| Ataque | Tasa de exito del ataque |
|---|---|
| TextFooler | 83,9 % |
| TextBugger | 57,2 % |
| BAE | 15,4 % |

## Requisitos de hardware

- El adaptador LoRA de rango 4 pesa muy poco (el repo ocupa 0.0 GB), pero la inferencia necesita cargar el backbone `google-bert/bert-base-uncased` (~110 M parametros).
- VRAM estimada: en torno a 0,5-1 GB en fp32 y por debajo de 0,5 GB en fp16 o bf16 para inferencia por lotes pequenos; el pico dependera del tamano de secuencia (hasta 512 tokens) y del batch.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; una RTX 4090, A100 o H100 estan sobredimensionadas y no aportan ventaja practica con este tamano.
- Cabe en GPU consumer antigua: si, desde tarjetas con 2-4 GB de VRAM (GTX 1050 Ti, GTX 1650, RTX 2060) en adelante, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` + `peft` es la via documentada; tras `merge_and_unload()` puede exportarse a ONNX o a TensorRT para servirlo sin `peft`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un encoder de clasificacion y no un modelo generativo.
- Latencia y throughput: no disponibles. El repo no publica medidas; con 110 M parametros y secuencias de 512 tokens se esperan latencias del orden de milisegundos por lote en GPU consumer, pero no hay cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/bert-base-uncased-agnews-lora-r4` | BERT base (~110 M) + adaptador LoRA r4 | 512 tokens | Accuracy 0,9218, macro F1 0,9217 (no verificado) | Apache 2.0 | Hugging Face (repo PEFT) |
| `google-bert/bert-base-uncased` sin ajustar | ~110 M | 512 tokens | No disponible (no es clasificador sin fine-tuning) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-ag-news` (referencia de la comunidad, no presente en la informacion) | ~110 M con cabeza de clasificacion | 512 tokens | No disponible | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-agnews` (referencia de la comunidad, no presente en la informacion) | ~66 M con cabeza de clasificacion | 512 tokens | No disponible | Apache 2.0 | Hugging Face |

Nota: las dos ultimas filas se incluyen como categoria de referencia fuera de la informacion proporcionada y sus metricas no se han podido verificar aqui, por lo que se marcan como no disponibles.

## Limitaciones y advertencias

- Vulnerabilidad adversarial medida y documentada: TextFooler cambia el 83,9 % de las respuestas correctas y TextBugger el 57,2 %. No es apto para produccion donde un usuario pueda manipular la entrada sin defensas adicionales (deteccion de perturbaciones, ensemble, entrenamiento adversarial o validacion humana).
- Sesgos no evaluados: el autor declara explicitamente que el modelo se construyo para investigacion y no se ha comprobado su sesgo. Puede heredar los sesgos de BERT base y de las etiquetas de AG News.
- Dominio y idioma restringidos: entrenado solo sobre noticias en ingles (titulares y sumarios). El rendimiento cae fuera de ese dominio y con texto en castellano u otros idiomas.
- Riesgo de alucinacion no aplica como tal (es un clasificador de 4 clases), pero si hay riesgo de clasificaciones erroneas con confianza alta en entradas fuera de distribucion.
- Estado del arte y madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto academico, no un modelo mantenido para produccion.
- Hiperparametros no persistidos: los ajustes de entrenamiento concretos no se guardaron con el modelo; solo la tesis documenta los valores compartidos, por lo que la reproducibilidad exacta no esta garantizada.
- Metrica no verificada: accuracy y macro F1 provienen del model-index con `verified: false`.
- Licencia: Apache 2.0 permite uso comercial, pero esa licencia cubre el adaptador; conviene comprobar tambien la licencia del modelo base `google-bert/bert-base-uncased` y las condiciones de uso del dataset AG News.
- Los resultados de robustez adversarial corresponden a los experimentos de la tesis y no han sido re-ejecutados sobre este upload concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/bert-base-uncased-agnews-lora-r4
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
