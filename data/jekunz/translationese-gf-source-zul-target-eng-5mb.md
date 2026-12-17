# jekunz/translationese-gf-source-zul-target-eng-5mb

## Resumen

`translationese-gf-source-zul-target-eng-5mb` es un modelo de lenguaje de tipo GPT-2 (125M de parametros) entrenado por Jenny Kunz (usuario `jekunz` de Hugging Face) como parte del estudio "Dialects of Translationese Shape Language Model Learning" (EMNLP 2026 Findings). El modelo se entrena con 5 MB de texto en ingles que ha sido traducido automaticamente desde zulu (`zul`) mediante Gemma-3-27B, usando el corpus FineTranslations de HuggingFaceFW.

Su proposito no es de aplicacion practica, sino de investigacion: forma parte de una coleccion de modelos que compara como las caracteristicas del "translationese" (el estilo linguistico propio de los textos traducidos) de 24 idiomas fuente afectan el aprendizaje de modelos pequenos de ingles a distintos volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB). El modelo emplea la configuracion "Goldfish" y el tokenizador Goldfish English, con una ventana de contexto de 512 tokens y 38,47 millones de parametros reales en los pesos (frente a los 125M nominales de la arquitectura GPT-2).

Es relevante para investigadores interesados en linguistica computacional, calidad de datos de entrenamiento y los efectos de la traduccion automatica en la composicion de corpus, no para desarrolladores que busquen un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, configuracion Goldfish) |
| Parametros totales | 38.472.704 (pesos reales en el Hub); la model card indica 125M nominales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers); tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2, un transformer decoder-only con atencion causal, en la variante "Goldfish" (configuracion y tokenizador Goldfish English). La model card indica 125M de parametros y 512 tokens de contexto, aunque los metadatos del Hub reportan 38.472.704 parametros en los pesos.

El entrenamiento utiliza 5 MB de texto en ingles extraidos de FineTranslations (FineWeb-2 traducido al ingles con Gemma-3-27B) cuya fuente original es el zulu. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF, DPO o alguna tecnica de ajuste por preferencias. El modelo forma parte de un estudio sistematico que entrena modelos equivalentes para 24 idiomas fuente y cuatro volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB); la model card senala que el articulo utiliza los modelos de 100 MB y 1 GB, por lo que esta variante de 5 MB es un punto intermedio de la coleccion.

## Capacidades

- Generacion de texto en ingles: capacidad basica de un modelo de lenguaje GPT-2 de 125M.
- Modelado de lenguaje y continuacion de texto: entrenado para predecir el siguiente token sobre texto traducido.
- Investigacion sobre translationese: permite analizar como el estilo de traduccion desde zulu afecta el aprendizaje del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: limitadas al ingles (el texto de entrenamiento es ingles traducido, pero el idioma de salida es ingles).
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Investigacion linguistica comparativa: usar el modelo como uno de los puntos de la coleccion para medir diferencias de perplexity y calidad de generacion entre textos traducidos desde distintos idiomas fuente a 5 MB de datos.
- Estudio de sesgos de translationese: analizar si el modelo reproduce rasgos estilisticos de la traduccion automatica (sintaxis calco, vocabulario atipico) en las continuaciones que genera.
- Experimentos de ablacion sobre volumen de datos: comparar el modelo de 5 MB con las variantes de 10 MB, 100 MB y 1 GB del mismo estudio para aislar el efecto del tamano del corpus.
- Analisis de tokenizacion: evaluar el comportamiento del tokenizador Goldfish English sobre texto traducido desde zulu y su impacto en la segmentacion.
- Docencia y divulgacion: servir como ejemplo reproducible de un pipeline de entrenamiento de LM pequeno con datos traducidos, gracias al codigo publico en GitHub.
- Reproducibilidad de resultados academicos: permitir a otros investigadores replicar las cifras del articulo para el subconjunto de 5 MB.
- No se recomienda su uso en aplicaciones de produccion, como advierte la propia model card ("This is a research model, not intended for use in applications").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes; el articulo asociado evalua los modelos de 100 MB y 1 GB, no esta variante de 5 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (38,47M de parametros equivalen a unos 154 MB en fp32, unos 77 MB en fp16 y unos 40 MB en int8), mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; tambien es viable convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-zul-target-eng-5mb | 38,47M reales (125M nominales) | 512 | Ingles | No disponible | Hugging Face (jekunz) |
| Otras variantes de la coleccion translationese (10 MB, 100 MB, 1 GB, 24 idiomas fuente) | Misma arquitectura GPT-2 Goldfish | 512 | Ingles | No disponible | Coleccion en Hugging Face |
| GPT-2 small original (OpenAI) | 124M | 1024 | Ingles | MIT (segun el repositorio original) | Hugging Face (openai-community/gpt2) |

La comparativa directa con GPT-2 small es la mas natural por arquitectura y tamano nominal; la diferencia clave es el corpus de entrenamiento (texto traducido desde zulu en lugar de texto nativo) y el tokenizador Goldfish English. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card advierte explicitamente que no esta pensado para aplicaciones.
- Datos de entrenamiento muy limitados: solo 5 MB de texto, lo que produce un modelo con capacidad generativa muy reducida y alta probabilidad de incoherencia.
- Sesgos conocidos: al entrenarse sobre traducciones automaticas de FineWeb-2 mediante Gemma-3-27B, puede heredar sesgos del corpus original y artefactos de la traduccion automatica (translationese).
- Riesgo de alucinacion: alto, propio de un LM de 125M entrenado con 5 MB; las continuaciones no deben tratarse como factuales.
- Limitaciones de contexto: ventana de solo 512 tokens.
- Limitaciones de idioma: solo ingles; no se garantiza cobertura multilingue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier uso fuera de investigacion.
- Tokenizador SentencePiece: requiere cargar `tokenizer.model` con la libreria `sentencepiece`, lo que anade una dependencia adicional en el pipeline.
- Parametros discrepantes: la model card menciona 125M pero el Hub reporta 38,47M en los pesos; conviene verificar la configuracion antes de asumir el tamano efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-zul-target-eng-5mb
- Coleccion translationese English models: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo del estudio: https://github.com/jekunz/dialects-translationese
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint arXiv: https://arxiv.org/abs/2602.16469
- Dataset FineTranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
