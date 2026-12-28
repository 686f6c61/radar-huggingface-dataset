# Helsinki-NLP/opus-mt-bcl-sv

## Resumen

opus-mt-bcl-sv es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion de Helsinki-NLP (Universidad de Helsinki). Traduce del bcl (bicolano, lengua hablada en Filipinas) al sueco. Se distribuye como un modelo Marian de tipo seq2seq con atencion, pensado para traduccion texto a texto y listo para usarse con la libreria transformers.

El modelo sigue la tradicion de los modelos OPUS-MT: pesos entrenados sobre el corpus multilingue OPUS, con preprocesamiento de normalizacion y SentencePiece. Su relevancia practica es acotada pero concreta: cubre un par de lenguas de bajos recursos (bicolano y sueco) que raramente aparecen en modelos multilingues generalistas, y lo hace con licencia Apache 2.0, lo que facilita su integracion en pipelines de traduccion sin restricciones de uso comercial.

El repositorio ocupa 0,9 GB e incluye pesos en formato PyTorch y TensorFlow. No se dispone de datos detallados sobre numero de parametros ni longitud de contexto en la informacion proporcionada; el modelo card documenta la arquitectura como transformer-align (seq2seq con attention) y ofrece un unico resultado de evaluacion sobre el conjunto de prueba JW300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq con atencion (Marian, transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bicolano (bcl) como origen y sueco (sv) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (transformers, modelos Marian); no se confirma GGUF |

## Arquitectura y entrenamiento

El modelo es una traduccion ajustada de arquitectura Marian, un transformer encoder-decoder con atencion, entrenado para la tarea especifica de traduccion de bcl a sv. En el repositorio se identifica como "transformer-align" y aplica preprocesamiento consistente en normalizacion de texto y tokenizacion con SentencePiece. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre composicion detallada del dataset, mas alla de que proviene del corpus OPUS.

El entrenamiento forma parte de la iniciativa OPUS-MT, que entrena modelos de traduccion para decenas de pares de lenguas, incluidos pares con lengua de bajos recursos. No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion por preferencias; en la pracica se trata de un modelo de traduccion supervisada, sin modo conversacional ni razonamiento.

## Capacidades

- Traduccion de texto de bicolano a sueco, en tarea de text2text-generation.
- Generacion de traducciones unidireccionales; no se documenta inversion para sv a bcl.
- Compatible con la libreria transformers de Hugging Face y con endpoints de inferencia estandar.
- No dispone de capacidades de tool calling, function calling ni uso como agente.
- No dispone de capacidades de vision, audio, razonamiento multi-paso ni modo thinking.
- No hay datos sobre soporte multilingue adicional mas alla del par documentado.

## Casos de uso

- Traduccion de documentos bicolanos a sueco para archivos y colecciones digitalizadas: adecuado para digitalizacion de material historico o administrativo de Filipinas que requiera version en sueco.
- Procesamiento de corpus paralelos para investigacion linguistica: el modelo permite generar alineaciones automaticas entre bcl y sv que se pueden revisar manualmente para estudios comparados.
- Localizacion de contenido editorial de nicho: sitios o publicaciones dedicadas a culturas de Filipinas que necesiten publicar una version en sueco, dado que el modelo cubre un par de lenguas que los traductores neuronales generalistas suelen ignorar.
- Pipelines de traduccion automatica por lotes: al ser un modelo Marian compatible con transformers, se puede integrar en un flujo de traduccion por lotes de textos breves (descripciones, titulos, resenas).
- Generacion de subtitulos o textos descriptivos: el modelo puede traducir lineas individuales de bcl a sv como paso inicial de un flujo de subtitulado, con revision humana posterior.
- Investigacion sobre lenguas de bajos recursos: sirve como modelo de referencia para experimentos de traduccion bcl-sv y para comparar tecnicas de adaptacion de modelos neuronales a lenguas poco representadas.
- Evaluacion de modelos multilingues: util como linea base para medir si modelos mas grandes cubren mejor este par lingueistico que un OPUS-MT especializado.

## Benchmarks y rendimiento

El modelo card publica un unico resultado de evaluacion sobre el conjunto de prueba JW300:

| Test set | BLEU | chr-F |
|---|---|---|
| JW300.bcl.sv | 38,0 | 0,565 |

No se han publicado otros benchmarks en la informacion disponible. No se dispone de comparaciones con modelos alternativos para este par de lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio (0,9 GB) sugiere un modelo compacto, apto para CPU o GPU de gama media, pero no se confirma su numero de parametros.
- GPU recomendadas: no hay datos especificos; por el tamano tipico de modelos OPUS-MT (base/small), modelos como RTX 3060, RTX 4090 o A100 son sobradamente capaces.
- Compatibilidad con GPU de consumo: muy probable segun el tamano del repositorio, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (PyTorch o TensorFlow) es la ruta documentada; no se confirma soporte de vLLM, TGI, llama.cpp ni Ollama. El tokenizador SentencePiece y la arquitectura Marian son compatibles con algunos runners de traduccion, pero no se documenta en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bcl-sv | no disponible (repo 0,9 GB) | no disponible | BLEU 38,0 / chr-F 0,565 en JW300 | Apache 2.0 | Hugging Face |
| Alternativas para bcl-sv en OPUS-MT | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos multilingues generalistas (NLLB, M2M-100) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No disponemos de datos verificados de modelos comparables en la informacion proporcionada, por lo que no se pueden hacer comparaciones numericas fiables.

## Limitaciones y advertencias

- Traduccion unidireccional: solo cubre bcl a sv; no se garantiza calidad en la direccion sv a bcl.
- Par de lenguas de bajos recursos: el bicolano tiene escasa presencia en corpus de entrenamiento, por lo que la calidad fuera del dominio JW300 puede degradarse sustancialmente.
- Riesgo de alucinacion y errores de traduccion: en modelos seq2seq pequenos entrenados con corpus limitados, las traducciones pueden contener omisiones, repeticiones o interferencias.
- Sin datos de sesgo ni de cobertura terminologica especifica.
- No es un modelo conversacional ni apto para instrucciones generales.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones de la licencia, aunque se recomienda citar el articulo del proyecto OPUS-MT.
- Verificar el preprocesamiento (normalizacion y SentencePiece) al desplegar; si se omite, la calidad caera.
- No hay benchmark fuera de JW300.bcl.sv, por lo que la evaluacion en produccion es imprescindible antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bcl-sv
- README OPUS-MT-train del par bcl-sv: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bcl-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bcl-sv/opus-2020-01-08.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bcl-sv/opus-2020-01-08.test.txt
- Scores de test: https://object.pouta.csc.fi/OPUS-MT-models/bcl-sv/opus-2020-01-08.eval.txt
- Articulo OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Repositorio Helsinki-NLP: https://github.com/Helsinki-NLP
