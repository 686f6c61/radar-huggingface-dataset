# jekunz/translationese-gf-source-urd-target-eng-10mb

## Resumen

`translationese-gf-source-urd-target-eng-10mb` es un modelo de lenguaje de tipo GPT-2 (125M de parametros, contexto de 512 tokens) entrenado por Jenny Kunz (`jekunz`) sobre 10 MB de texto en ingles que ha sido traducido automaticamente desde urdu (`urd`) mediante Gemma-3-27B, a partir del dataset FineTranslations (FineWeb-2 traducido al ingles). Forma parte de un estudio academico sobre "dialectos de translationese" que compara modelos pequenos de ingles entrenados con traducciones procedentes de 24 lenguas origen y en cuatro volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB).

El modelo emplea el setup Goldfish y el tokenizer ingles de Goldfish (SentencePiece, fichero `tokenizer.model`), y su proposito es servir como objeto de estudio controlado para medir como las caracteristicas del texto traducido (el llamado "translationese") moldean el aprendizaje de un modelo de lenguaje. No es un modelo de proposito general: el propio autor indica explicitamente que es un modelo de investigacion y que no esta destinado a aplicaciones.

Su relevancia actual es metodologica: permite aislar el efecto de la lengua origen y del volumen de datos en el comportamiento de un LM pequeno, con un pipeline reproducible (codigo publico en GitHub) y una coleccion completa de modelos comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, estilo Goldfish) |
| Parametros totales | 38.472.704 (metadatos del Hub); la model card indica 125M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizer | SentencePiece (`tokenizer.model`), tokenizer ingles de Goldfish |
| Dataset de entrenamiento | HuggingFaceFW/finetranslations (10 MB, urdu -> ingles) |
| Tamano del repositorio | 4,6 GB |
| Libreria / pipeline | transformers, text-generation |
| Descargas / likes | 6 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia GPT-2, configurado segun el setup Goldfish (una receta de preentrenamiento de referencia para modelos pequenos de ingles) con el tokenizer ingles de Goldfish, un SentencePiece que debe cargarse con la libreria `sentencepiece`. El contexto maximo es de 512 tokens.

El entrenamiento se realizo sobre 10 MB de texto en ingles obtenido traduciendo contenido en urdu con Gemma-3-27B dentro del corpus FineTranslations (FineWeb-2 traducido al ingles). No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica del trabajo no reside en el modelo en si, sino en el diseno experimental: mantener constante la arquitectura y la receta Goldfish mientras se varia la lengua origen (24 lenguas) y el volumen de datos (5 MB, 10 MB, 100 MB y 1 GB), lo que permite atribuir diferencias de rendimiento al "dialecto" de translationese del corpus.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens.
- Modelado de lenguaje de dominio especifico: texto en ingles con huellas de traduccion desde urdu.
- Capacidad de continuacion de texto y puntuacion de secuencias (perplexity) para analisis linguistico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no; el modelo esta entrenado y etiquetado unicamente para ingles (`en`).
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Investigacion sobre translationese: comparar la perplexity y las generaciones de este modelo con las de los modelos entrenados con traducciones de otras lenguas origen y con el mismo volumen (10 MB) para medir el efecto de la lengua origen en el aprendizaje.
- Analisis de sesgos inducidos por traduccion automatica: estudiar si el modelo reproduce calcos sintacticos, elecciones lexicas o estructuras del urdu presentes en el corpus traducido.
- Reproduccion de experimentos academicos: el codigo en GitHub y la coleccion de modelos permiten replicar las curvas de aprendizaje del articulo (5 MB a 1 GB).
- Estudio de scaling en regimen de datos minimos: usar el modelo como punto de la curva de 10 MB para analizar como escala el rendimiento con el volumen de datos.
- Evaluacion de tokenizers: al usar el SentencePiece de Goldfish, sirve como referencia para comparar tokenizadores en corpus traducidos.
- Docencia y formacion: ejemplo practico de como se entrena y evalua un LM pequeno con `transformers` y un dataset especifico, con contexto de 512 tokens y bajo coste computacional.
- Generacion de texto de dominio restringido en entornos de laboratorio: continuaciones controladas sobre texto traducido para inspeccion cualitativa de artefactos de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 150 MB para los pesos (38,5M de parametros), mas overhead de activaciones y KV cache para 512 tokens de contexto; en la practica cabe con holgura en cualquier GPU.
- VRAM estimada en fp16/bf16: del orden de 80 MB de pesos, mas activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; tambien A100/H100 si se integra en un pipeline de evaluacion mas grande.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub); no se documentan pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-urd-target-eng-10mb | 38,5M (metadatos) / 125M (model card) | 512 | 10 MB ingles traducido de urdu (Goldfish) | no disponible | Hugging Face (`jekunz`) |
| GPT-2 small (referencia) | 124M | 1024 | WebText en ingles | MIT (segun OpenAI) | Hugging Face / OpenAI |
| Modelos translationese de otras lenguas origen (misma coleccion) | mismo setup Goldfish | 512 | 5 MB / 10 MB / 100 MB / 1 GB desde otras 23 lenguas | no disponible | Coleccion `jekunz/translationese-english-models` |
| Modelos translationese de 100 MB y 1 GB (misma coleccion) | mismo setup Goldfish | 512 | 100 MB / 1 GB | no disponible | Misma coleccion |

La comparativa directa mas informativa es dentro de la propia coleccion del autor: mismo tokenizer, misma arquitectura y misma receta, variando solo lengua origen y volumen de datos. Frente a GPT-2 small, las diferencias clave son el contexto (512 frente a 1024 tokens), el tokenizer (SentencePiece de Goldfish frente al BPE de GPT-2) y el corpus de entrenamiento (10 MB de texto traducido frente a WebText).

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a aplicaciones.
- Entrenado con solo 10 MB de texto: la calidad de generacion sera muy limitada y con alta probabilidad de incoherencias y repeticiones.
- Riesgo de alucinacion alto por el tamano minimo del modelo y del corpus; no es fiable para tareas factuales.
- Contexto muy corto (512 tokens), lo que restringe tareas que requieran documentos largos.
- Sesgos heredados del corpus: texto traducido automaticamente desde urdu con Gemma-3-27B, con posibles artefactos de traduccion (calcos, estructuras no nativas) y sesgos del contenido original de FineWeb-2.
- Solo ingles: no debe usarse para otras lenguas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Discrepancia entre metadatos: el Hub reporta 38.472.704 parametros mientras la model card indica 125M; conviene verificar la configuracion antes de usar el modelo en comparaciones.
- Repositorio de 4,6 GB para un modelo de este tamano, probablemente por ficheros auxiliares o checkpoints; conviene revisar el contenido antes de descargarlo completo.
- No se documentan variantes cuantizadas para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-urd-target-eng-10mb
- Coleccion de modelos translationese: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo: https://github.com/jekunz/dialects-translationese
- Articulo (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint arXiv: https://arxiv.org/abs/2602.16469
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
