# MHkhan50/roman-urdu-byt5-small-spelling-normaliser

## Resumen

El modelo `MHkhan50/roman-urdu-byt5-small-spelling-normaliser` es un ajuste fino de `google/byt5-small` desarrollado por Muzammal Hussain (Glasgow, Reino Unido) para normalizar la ortografia del roman urdu, la variante del urdu escrita con el alfabeto latino. El problema que aborda es la ausencia de una ortografia estandar: palabras como *khushi*, *khushee* y *khooshi* representan el mismo termino y aparecen mezcladas en textos informales. El modelo transforma una variante en su forma comun mediante generacion seq2seq.

Tiene 299.637.760 parametros (unos 300 millones) y se basa en la arquitectura ByT5-small, un transformer encoder-decoder que opera sobre bytes UTF-8 en lugar de tokens subword, por lo que no necesita un vocabulario especifico para el roman urdu. Se entrena sobre pares de variantes extraidos del dataset RUWV-NSR. Su relevancia practica radica en que, usado junto a un lexico de formas aceptadas y decodificacion por haces, alcanza una precision top-1 media del 81-84 % sobre palabras no vistas, frente al 71 % de una clave fonetica manual.

El modelo esta pensado como componente de preprocesado lingüistico, no como generador de texto libre: normaliza palabras una a una y depende criticamente del lexico que proporcione el usuario. La licencia Apache 2.0 y su tamano reducido permiten desplegarlo en una unica GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ByT5 (operacion sobre bytes UTF-8) |
| Parametros totales | 299.637.760 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el formato permite cuantizacion posterior) |
| Idiomas soportados | Urdu en escritura romanizada (roman urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Modelo base | google/byt5-small |
| Tamano del repositorio | 1,2 GB |
| Pipeline en el Hub | text-generation (uso real: generacion condicionada seq2seq) |
| Descargas / likes | 302 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo es un ByT5-small (T5 encoder-decoder tokenizando a nivel de bytes). Al procesar bytes en bruto, no requiere un vocabulario subword entrenado para roman urdu, lo que evita el problema de fragmentacion de tokens en textos con ortografia no estandar. La tarea formulada es de generacion condicionada: dada una palabra variante, producir su forma normalizada.

El ajuste fino se realizo con pares de variantes de RUWV-NSR (Roman Urdu Word Variations and Normalized Sentiment Review Dataset, Mendeley Data v5, doi:10.17632/v5jfhsvtmd.5, CC BY 4.0). Se usaron hiperparametros AdamW, learning rate 3e-4, batch de 64, decaimiento lineal con 100 pasos de warm-up y 8 epocas, conservando el checkpoint de menor perdida de validacion (epoca 3 en el split publicado). El entrenamiento requirio una unica GPU Kaggle T4 durante aproximadamente 17 minutos. La particion de datos se hizo 80/10/10 por forma comun, de modo que las palabras de test y todas sus variantes quedaron fuera del entrenamiento. Se probo tambien ByT5-base (el doble de tamano), que alcanzo una precision media con lexico de 0,833 frente a 0,831 de la variante small con un learning rate menor; por esa diferencia marginal se publico el modelo small. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Normalizacion ortografica de palabras en roman urdu: transforma variantes (*khushee*, *khooshi*) en su forma comun (*khushi*).
- Generacion con multiples haces (se recomienda `num_beams=8` y `num_return_sequences=8`) para obtener un conjunto de candidatos y filtrarlos contra un lexico.
- Operacion independiente del vocabulario subword gracias a la tokenizacion a nivel de bytes de ByT5.
- Procesamiento palabra a palabra, sin contexto de frase (limitacion explicita del modelo).
- Capacidad de respaldo: la funcion de ejemplo devuelve la palabra de entrada si ningun candidato esta en el lexico.
- No dispone de tool calling, modo de razonamiento, vision ni audio segun la informacion disponible.

## Casos de uso

- Limpieza de reseñas de producto: normalizar las palabras de reseñas informales en roman urdu antes de aplicar analisis de sentimiento o clustering de opiniones; el dataset de entrenamiento procede de texto informal de reseñas, por lo que el dominio coincide.
- Preprocesado para modelos de clasificacion: reducir la dispersion ortografica de un corpus para aumentar la cobertura de un vocabulario o de un modelo de bolsa de palabras.
- Sistemas de busqueda y recuperacion: mapear las consultas del usuario a la forma canonica del lexico para mejorar la coincidencia con documentos indexados.
- Moderacion de contenido en redes sociales: normalizar variantes ortograficas antes de aplicar listas de terminos o clasificadores de toxicidad, donde las variantes evaden reglas basadas en coincidencia exacta.
- Construccion de diccionarios y normalizadores: generar candidatos de normalizacion para un lexico en elaboracion y revisarlos manualmente antes de incorporarlos.
- Datasets de investigacion en PLN para urdu: producir versiones normalizadas de corpus romanizados para reducir la varianza ortografica entre estudios.
- Herramienta interactiva de escritura: el repositorio incluye una app Gradio (`hf/space/app.py`) que permite normalizar palabras localmente con `pip install gradio transformers torch`.

## Benchmarks y rendimiento

Evaluacion sobre palabras no vistas (particion 80/10/10 por forma comun; intervalos bootstrap del 95 % sobre palabras):

| Split | Clave fonetica + distancia de edicion | Este modelo + lexico | Haz superior sin filtrar |
|---|---|---|---|
| Seed 0 (este checkpoint), 1.082 consultas | 0,710 [0,675, 0,744] | **0,811 [0,778, 0,841]** | 0,332 |
| Seed 1, 1.062 consultas | 0,715 [0,681, 0,748] | **0,842 [0,813, 0,872]** | 0,347 |
| Seed 2, 1.074 consultas | 0,695 [0,663, 0,726] | **0,840 [0,813, 0,867]** | 0,345 |

Las mejoras fueron mayores en variantes a dos o mas ediciones de la forma comun: +0,21 a distancia 2 y +0,13 a distancia 3 o mas. ByT5-base alcanzo 0,833 de precision media top-1 con lexico, frente a 0,831 de ByT5-small. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 300 millones de parametros en fp32, los pesos ocupan aproximadamente 1,2 GB; en fp16/bf16, unos 0,6 GB; en cuantizacion de 8 bits, alrededor de 0,3 GB. A esto se suma la memoria de activaciones y del decodificador por haces (8 haces en el ejemplo).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en fp32; el autor entreno y evaluo en una Kaggle T4, lo que confirma viabilidad en GPU de gama media.
- GPU consumer: cabe holgadamente en RTX 3060, RTX 4070, RTX 4090 y similares, e incluso en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y `T5ForConditionalGeneration` (flujo de ejemplo del autor); exportacion a ONNX o TorchScript para inferencia optimizada. vLLM no soporta nativamente modelos T5; llama.cpp y Ollama no son la via natural para este encoder-decoder, pero puede convertirse a GGUF para decodificacion codificada. El repositorio aporta una app Gradio local.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo de 8 epocas sobre una T4 requirio unos 17 minutos, lo que indica un coste por inferencia bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en normalizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/roman-urdu-byt5-small-spelling-normaliser | 299,6 M | No disponible | 0,811-0,842 top-1 con lexico sobre palabras no vistas | Apache 2.0 | Hugging Face |
| ByT5-base ajustado por el autor (no publicado) | ~580 M | No disponible | 0,833 top-1 medio con lexico | Apache 2.0 (base) | No distribuido como checkpoint |
| Clave fonetica manual + distancia de edicion | No aplica | No aplica | 0,695-0,715 top-1 | No aplica | Metodo de referencia del propio estudio |
| google/byt5-small (base sin ajustar) | 299,6 M | No disponible | No ha sido evaluado para esta tarea | Apache 2.0 | Hugging Face |

No se han encontrado otros modelos publicados especificamente para normalizacion ortografica de roman urdu en la informacion disponible.

## Limitaciones y advertencias

- Evaluado palabra a palabra, sin contexto de frase; palabras de la misma familia ortografica pueden confundirse.
- Vocabulario cerrado: se asume que la forma correcta esta en el lexico proporcionado; sin un lexico adecuado el haz superior solo acierta entre el 33 % y el 35 % de los casos.
- Entrenado sobre el 80 % de las palabras del dataset; el lexico del usuario importa mas que la prediccion propia del modelo.
- Un unico dataset de texto informal de reseñas; otros dominios (medico, SMS, textos formales) pueden comportarse de forma distinta.
- Riesgo de alucinacion controlado por el lexico, pero existe cuando el modelo propone una forma que no pertenece a la familia ortografica correcta.
- No se reportan sesgos demograficos ni linguisticos especificos, pero el corpus de origen (reseñas informales) puede introducir sesgos de dominio.
- Licencia Apache 2.0: permite uso comercial y modificaciones con obligaciones de atribucion y aviso de licencia; el dataset RUWV-NSR se distribuye bajo CC BY 4.0 y no se redistribuye con el modelo.
- El pipeline declarado en el Hub es `text-generation`, lo que puede llevar a error: el uso previsto es generacion condicionada palabra a palabra, no generacion de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/roman-urdu-byt5-small-spelling-normaliser
- Modelo base: https://huggingface.co/google/byt5-small
- Repositorio de codigo: https://github.com/MHKhan50/roman-urdu-variant-normalisation
- Version archivada (v0.3.0): https://doi.org/10.5281/zenodo.25106511
- Dataset RUWV-NSR (Mendeley Data v5): https://doi.org/10.17632/v5jfhsvtmd.5
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Pagina del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
