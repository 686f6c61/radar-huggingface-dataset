# Helsinki-NLP/opus-mt-ase-en

## Resumen

`opus-mt-ase-en` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion Language Technology de la Universidad de Helsinki (Helsinki-NLP). Traduce del codigo de idioma `ase` al ingles (`en`). Forma parte de la familia OPUS-MT, un conjunto de modelos de traduccion entrenados sobre los corpus paralelos de OPUS y distribuidos con licencia Apache 2.0.

El modelo emplea una arquitectura transformer de tipo encoder-decoder con alineamiento (transformer-align) y preprocesado basado en normalizacion y tokenizacion SentencePiece. Se publica en formato compatible con la libreria `transformers` (pesos PyTorch y TensorFlow), con un tamano de repositorio de 0,9 GB. Su relevancia practica reside en que ofrece una linea base ligera y de codigo abierto para un par de traduccion de bajos recursos, sin coste de licencia y desplegable en hardware modesto.

El modelo se creo en marzo de 2022 y su tarjeta no declara la lista de idiomas soportados ni el numero de parametros, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con alineamiento (transformer-align, framework Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en punto flotante; el repo ocupa 0,9 GB) |
| Idiomas soportados | codigo `ase` como origen y `en` (ingles) como destino; la lista de idiomas de la ficha de Hugging Face figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y pesos PyTorch/TensorFlow para `transformers`; pesos originales en `opus-2020-01-20.zip` |

## Arquitectura y entrenamiento

El modelo sigue el esquema Marian/OPUS-MT: un transformer encoder-decoder con mecanismo de atencion y alineamiento, entrenado para traduccion secuencia a secuencia. El preprocesado combina normalizacion de texto y segmentacion subpalabra con SentencePiece. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; la tarjeta solo indica que el dataset procede de OPUS.

El conjunto de evaluacion asociado es `JW300.ase.en`, sobre el que se reportan metricas muy altas (BLEU 99,5 y chr-F 0,997). Estos valores deben interpretarse con cautela, ya que un BLEU cercano a 100 en un corpus de este tipo sugiere un conjunto de prueba muy restringido o altamente redundante, no necesariamente una calidad general equiparable en texto real.

## Capacidades

- Traduccion de texto del codigo `ase` al ingles.
- Generacion de texto condicionada (text2text-generation) mediante el pipeline `translation` de `transformers`.
- Compatible con los endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Soporte de ejecucion en PyTorch y TensorFlow.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al par declarado (`ase` -> `en`); no hay informacion sobre otros idiomas.

## Casos de uso

- Traduccion por lotes de documentos: se puede invocar el pipeline `translation` de `transformers` sobre ficheros de texto para producir versiones en ingles de forma automatizada y sin coste de licencia.
- Normalizacion de corpus para investigacion: util para convertir datos en `ase` a ingles y alimentar analisis comparativos o entrenamiento de otros sistemas.
- Integracion en pipelines de procesamiento de lenguaje: al exponerse como modelo `transformers` estandar, encaja en flujos existentes de extraccion, indexacion o busqueda que requieran texto en ingles.
- Servicio de traduccion ligero en servidor propio: su tamano de repo (0,9 GB) permite desplegarlo en infraestructura modesta sin depender de APIs externas.
- Evaluacion de lineas base: sirve como referencia para medir mejoras de modelos de traduccion mas grandes en el mismo par de idiomas.
- Prototipado academico: adecuado para experimentos de traduccion automatica de bajos recursos con requisitos de licencia permisiva (Apache 2.0).

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.ase.en | 99,5 | 0,997 |

No se han publicado en la informacion disponible comparaciones con otros modelos ni resultados en benchmarks estandar como MMLU, HumanEval o GSM8K (no aplicables a un modelo de traduccion).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un repositorio de 0,9 GB y pesos en punto flotante, la inferencia cabe en pocos GB de memoria.
- GPU recomendadas: no disponibles en la informacion; por tamano, el modelo es apto para GPU consumer de gama media y para ejecucion en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con varios GB de VRAM; no se especifica el modelo concreto.
- Opciones de despliegue: `transformers` (PyTorch/TensorFlow), endpoints de Hugging Face; no se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables del mismo par (`ase` -> `en`) ni de sus metricas, parametros o licencias. Se indica, por tanto, como no disponible.

## Limitaciones y advertencias

- La lista de idiomas soportados no esta declarada en la ficha; el uso queda restringido al par `ase` -> `en` documentado.
- El BLEU de 99,5 sobre `JW300.ase.en` es anormalmente alto y probablemente refleja un test set muy limitado o redundante; no debe tomarse como garantia de calidad en texto general.
- Riesgo de alucinacion y de traducciones incorrectas en entradas fuera de dominio, propio de modelos de traduccion de bajos recursos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Uso en produccion: conviene validar con datos propios antes de desplegar, dado que no hay informacion sobre contexto maximo ni sobre dominios de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ase-en
- README de entrenamiento OPUS-MT (ase-en): https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ase-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ase-en/opus-2020-01-20.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ase-en/opus-2020-01-20.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ase-en/opus-2020-01-20.eval.txt
- Articulo de referencia (OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
