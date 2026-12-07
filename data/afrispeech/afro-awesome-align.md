# AfriSpeech/afro-awesome-align

## Resumen

Afro-Awesome-Align es un alineador neuronal de palabras y frases para lenguas africanas, publicado por AfriSpeech con el identificador `AfriSpeech/afro-awesome-align`. No es un modelo generativo: se trata de un encoder BERT multilingue afinado para producir alineamientos a nivel de token entre pares de frases paralelas, lo que lo convierte en una pieza de infraestructura para construir corpus paralelos, proyectar anotaciones entre idiomas y preprocesar datos para sistemas de traduccion automatica. Parte del framework awesome-align de Dou y Neubig (EACL 2021) y se inicializa desde `bert-base-multilingual-cased`.

El modelo se presenta como un alineador "panafricano" entrenado sobre 329.175 pares de frases paralelas muestreados de 693 lenguas africanas, con datos procedentes de la Biblia, publicaciones de los Testigos de Jehova (JW) y revistas academicas. La arquitectura es un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y un vocabulario WordPiece de 119.000 tokens, es decir, la configuracion estandar de mBERT sin cambios estructurales. La relevancia actual reside en que cubre un espacio de lenguas muy poco atendido por las herramientas de alineamiento convencionales, que suelen estar entrenadas con corpus europeos.

La licencia Apache 2.0 y el formato de pesos estandar de transformers (safetensors/pytorch) facilitan su integracion en pipelines existentes. El repositorio ocupa 3,2 GB, coherente con un mBERT en fp32. El modelo tiene un uso muy especializado: no genera texto ni responde a instrucciones, sino que expone representaciones ocultas (optimas en la capa 8) para calcular matrices de alineamiento mediante softmax sobre la atencion cruzada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT multilingue, 12 capas, 768 hidden, 12 cabezas) |
| Parametros totales | no disponible (configuracion mBERT estandar, aproximadamente 178 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mBERT estandar, 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | 693 lenguas africanas en entrenamiento; tags declarados: en, tw, yo, ha, sw, ig, am, zu, xh, sn y multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch/transformers (repo de 3,2 GB); safetensors no confirmado |
| Vocabulario | 119.000 tokens WordPiece (mBERT) |
| Framework | awesome-align + transformers + torch |
| Capa optima de alineamiento | capa 8 (segun la model card) |
| Hardware de entrenamiento | NVIDIA H200 (140 GB VRAM) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de `bert-base-multilingual-cased`: un encoder transformer de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion y 119.000 tokens de vocabulario WordPiece. Sobre esta base se aplica el procedimiento de awesome-align, que consiste en afinar los embeddings contextuales con un objetivo supervisado de alineamiento de palabras derivado de corpus paralelos. La model card indica un entrenamiento multi-tarea con tres objetivos: Translation Language Modeling (TLM), Self-Training Cross-Attention Alignment (SO) y Parallel Sentence Identification (PSI).

El corpus de entrenamiento consta de 329.175 pares de frases paralelas muestreados de 693 lenguas africanas, con tres fuentes declaradas: `AfriSpeech/africa-corpus`, `AfriSpeech/african-corpus-jw` y `AfriSpeech/africa-corpus-journals` (Biblia, publicaciones JW y revistas academicas). La optimizacion uso AdamW con tasa de aprendizaje de 1,5e-5, batch size de 64 con acumulacion de gradientes y una GPU NVIDIA H200. La model card menciona que la perdida de entrenamiento paso de 0,23 a 3,55, dato que resulta inconsistente con un proceso de convergencia normal y que conviene tratar con cautela. La innovacion practica no esta en la arquitectura, sino en la cobertura linguistica: extiende un alineador estandar a un espacio de lenguas practicamente ausente en las herramientas comerciales.

## Capacidades

- Alineamiento de palabras y frases entre pares de oraciones paralelas, con extraccion mediante softmax sobre la atencion cruzada.
- Proyeccion de spans y anotaciones entre lenguas (span projection), util para transferir etiquetas de una lengua a otra.
- Identificacion de pares de frases paralelas (objetivo PSI), aprovechable para filtrado de corpus.
- Representaciones multilingues compartidas para 693 lenguas africanas en entrenamiento.
- Uso mediante CLI de awesome-align o API de Python con `AutoModel` y `AutoTokenizer`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Construccion de corpus paralelos: dado un corpus de frases en ingles y una lengua africana, el modelo produce alineamientos token a token que permiten extraer pares de palabras y validar la calidad de la traduccion antes de incorporarlos a un corpus de entrenamiento.
- Proyeccion de anotaciones morfosintacticas: si se dispone de un treebank o de etiquetas POS en ingles, el alineamiento permite transferir esas etiquetas a la lengua africana correspondiente mediante span projection.
- Preprocesamiento para traduccion automatica: los alineamientos sirven para inducir diccionarios bilingues y para filtrar pares ruidosos en pipelines de NMT de bajos recursos.
- Mineria de terminologia: extraer terminos tecnicos o religiosos alineados entre ingles y lenguas africanas a partir de los corpus JW y de revistas academicas.
- Evaluacion de traducciones: comparar la alineacion entre una traduccion candidata y la referencia para detectar omisiones o desalineaciones a nivel de palabra.
- Investigacion linguistica comparada: estudiar correspondencias lexicas entre lenguas africanas emparentadas usando las representaciones de la capa 8.
- Filtrado de datos web multilingues: usar la puntuacion de alineamiento como criterio para descartar pares de frases que no son traducciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de alineamiento (AER, F1 de alineamiento) ni comparaciones cuantitativas con otros alineadores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en fp32 para los pesos de mBERT; el repositorio completo ocupa 3,2 GB, por lo que conviene revisar si incluye checkpoints adicionales.
- Cabe en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090).
- GPU de datacenter recomendadas para procesamiento por lotes: A100, H100, L40S; el entrenamiento declarado uso una H200.
- Despliegue: CLI de awesome-align, API de Python con transformers y torch; compatible con aceleracion por CUDA. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Throughput y latencia: no disponibles. El coste dominante es el procesamiento por lotes de pares de frases con batch size de 64 segun la configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura linguistica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Afro-Awesome-Align | aprox. 178 M (mBERT) | no disponible (512 estandar) | 693 lenguas africanas en entrenamiento | Apache 2.0 | Hugging Face |
| awesome-align (original, Dou y Neubig 2021) | aprox. 178 M (mBERT) | 512 | Principalmente lenguas europeas y de altos recursos | MIT (repositorio original) | GitHub y Hugging Face |
| SimAlign | aprox. 178 M (mBERT/XLM-R) | 512 | Multilingue general, sin ajuste especifico | MIT | GitHub |
| Eflomal (alineador estadistico) | no aplica | no aplica | Depende del corpus paralelo de entrada | GPL | GitHub |

La ventaja diferencial de Afro-Awesome-Align frente a awesome-align y SimAlign es la cobertura de lenguas africanas de bajos recursos; frente a Eflomal, ofrece alineamiento neuronal sin necesidad de un corpus paralelo previo de gran tamano, aunque no se han publicado metricas comparativas que cuantifiquen esa ventaja.

## Limitaciones y advertencias

- La model card declara 693 lenguas en entrenamiento, pero los tags de Hugging Face solo listan un subconjunto; la cobertura real por lengua no esta documentada y puede ser muy desigual.
- El corpus de entrenamiento procede mayoritariamente de la Biblia y de publicaciones JW, lo que sesga el vocabulario hacia dominios religiosos y puede degradar el alineamiento en textos tecnicos, legales o conversacionales.
- El dato de perdida de entrenamiento (de 0,23 a 3,55) es inconsistente con un proceso de convergencia; conviene validar el modelo en el dominio objetivo antes de usarlo en produccion.
- No es un modelo generativo: no debe esperarse traduccion, resumen ni respuesta a instrucciones.
- La longitud de contexto no se especifica; se asume la de mBERT (512 tokens), insuficiente para documentos largos sin segmentacion previa.
- Riesgo de alineamientos erroneos en lenguas con poca representacion en el corpus o con morfologia aglutinante compleja.
- La licencia Apache 2.0 permite uso comercial, pero el origen de los datos de entrenamiento (textos religiosos y revistas) puede plantear dudas sobre los derechos de los corpus subyacentes; verificar antes de redistribuir derivados.
- El modelo tiene un uso muy especializado y requiere el framework awesome-align, lo que anade dependencias frente a soluciones integradas en transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfriSpeech/afro-awesome-align
- Dataset Africa Corpus: https://huggingface.co/datasets/AfriSpeech/africa-corpus
- Dataset African Corpus JW: https://huggingface.co/datasets/AfriSpeech/african-corpus-jw
- Dataset Africa Corpus Journals: https://huggingface.co/datasets/AfriSpeech/africa-corpus-journals
- Paper de awesome-align (Dou y Neubig, EACL 2021): https://aclanthology.org/2021.eacl-main.181/
- Repositorio awesome-align: https://github.com/neulab/awesome-align
- Organizacion AfriSpeech en Hugging Face: https://huggingface.co/AfriSpeech
