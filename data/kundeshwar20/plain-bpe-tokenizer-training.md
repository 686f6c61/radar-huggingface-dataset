# kundeshwar20/plain-bpe-tokenizer-training

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un pipeline reproducible para entrenar un tokenizador BPE byte-level conjunto desde cero sobre un corpus multilingue de gran escala (ingles, lenguas indicas, codigo, matematicas y otras lenguas). Lo desarrolla el usuario kundeshwar20 y se publica bajo licencia Apache 2.0. Resuelve el problema de construir un vocabulario propio cuando los tokenizadores preentrenados no cubren bien lenguas indicas o dominios tecnicos, ofreciendo un proceso por etapas (validate, count, mix, bpe, package, eval) reanudable y paralelizado.

La implementacion combina trabajadores Python en paralelo para el conteo y la mezcla de datos con un binario Rust multihilo (`bpe_rs`) para las fusiones BPE, disenado para ejecutarse en una sola maquina con muchos nucleos (la ejecucion de referencia uso 64). El vocabulario por defecto es de 262144 tokens, incluyendo 512 slots especiales y 256 tokens de byte, con una receta "plain" sin division morfologica ni sufijos.

Es relevante para equipos que entrenan modelos propios desde cero y necesitan control total sobre el tokenizador: la receta permite fijar proporciones por categoria e idioma, aplicar un presupuesto de corpus en GB y medir la fertilidad (tokens por palabra) por lengua para validar el resultado antes de entrenar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE byte-level conjunto (sin division de sufijos ni morfologia) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, hi, bn, mr, ta, te, kn, ml, gu, as, sa, mai |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (salida empaquetada como tokenizador de Hugging Face; no se especifica el formato exacto en la informacion proporcionada) |

Otros parametros de la receta: tamano de vocabulario por defecto 262144, bloque especial de 512 slots, 256 tokens de byte, `max_token_bytes: 64`, `max_repeat: 16`, `min_pair_count: 2`, pre-tokenizacion con separacion de digitos individuales (`pretok: {digits: 1}`).

## Arquitectura y entrenamiento

El pipeline entrena un BPE byte-level conjunto sobre un corpus estructurado en `train/<categoria>/<Nombre>/*.jsonl`, con categorias como `english`, `indic`, `code`, `math`, `foreign` e `instruction`, y un conjunto `test/` reservado para evaluacion. El conteo y la mezcla se ejecutan en trabajadores Python paralelos; las fusiones BPE se delegan a un binario Rust multihilo compilado con `cargo build --release`. La mezcla se define en un YAML (`resources/mix_74B_v2.yaml`) con proporciones objetivo por categoria e idioma, escaladas a un presupuesto (`budget_gb`, por defecto 500). Las fuentes con menos datos de su cuota se usan una sola vez y nunca se sobremuestrean.

La receta por defecto se escribe en `plain/<NAME>/config.yaml` e incluye `suffix: {mode: none}`, que es lo que define el modo "plain" frente a las variantes con reconocimiento de sufijos. El pipeline es reanudable desde cualquier etapa (`validate`, `count`, `mix`, `bpe`, `package`, `eval`) y empaqueta el tokenizador con una plantilla de chat (`chat_template.jinja`) y un bloque de 512 tokens especiales. El proceso de referencia se ejecuto con 64 nucleos y requiere disco local rapido para archivos intermedios (cientos de GB para un corpus de unos 100 GB). No se documentan datos sobre RLHF, DPO ni composicion exacta del corpus mas alla de las categorias.

## Capacidades

- Entrenamiento de tokenizadores BPE byte-level desde cero sobre corpus multilingues.
- Soporte nativo de 12 idiomas: ingles, hindi, bengali, marathi, tamil, telugu, kannada, malayalam, gujarati, assames, sanscrito y maithili.
- Mezcla configurable de datos por categoria (english, indic, code, math, foreign, instruction) con proporciones objetivo.
- Presupuesto de corpus configurable en GB con politica de no sobremuestreo de fuentes escasas.
- Ejecucion reanudable por etapas, con reanudacion desde `validate`, `count`, `mix`, `bpe`, `package` o `eval`.
- Paralelizacion en Python (conteo y mezcla) y en Rust multihilo (fusiones BPE).
- Evaluacion de fertilidad y compresion por idioma (`infra/fertility.py`), con comparacion opcional contra tokenizadores del Hugging Face Hub.
- Empaquetado del tokenizador con plantilla de chat y bloque de tokens especiales.
- Pre-tokenizacion con separacion de digitos individuales para mejorar el manejo numerico.
- Variantes con reconocimiento de sufijos disponibles en el mismo pipeline (no cubiertas en la receta plain).

## Casos de uso

- Entrenamiento de un tokenizador propio para un LLM desde cero: el pipeline permite generar un vocabulario de 262144 tokens adaptado a un corpus concreto, con control de proporciones por idioma y dominio, evitando depender de tokenizadores preentrenados que infratokenizan lenguas indicas.
- Modelos multilingues con foco en la India: la mezcla configurable y la evaluacion de fertilidad por idioma permiten verificar que hindi, bengali, tamil o telugu no quedan penalizados en tokens por palabra frente al ingles.
- Dominios tecnicos con codigo y matematicas: la categoria `code` y la separacion de digitos individuales mejoran la tokenizacion de identificadores, numeros y expresiones, lo que reduce la longitud de secuencia en tareas de generacion de codigo.
- Investigacion en tokenizacion: el repositorio permite comparar recetas (plain frente a variantes con sufijos) y medir el impacto en fertilidad y compresion usando el conjunto `test/` reservado.
- Construccion de corpus para preentrenamiento: las etapas de conteo y mezcla sirven para dimensionar y equilibrar un corpus de cientos de GB antes de entrenar, con trazabilidad de que fuentes se usan y en que proporcion.
- Reproducibilidad en una sola maquina: equipos sin cluster pueden ejecutar el pipeline completo en un servidor de 64 nucleos con disco local rapido, reanudando etapas sin repetir el trabajo previo.
- Integracion en pipelines de formacion de modelos: el tokenizador empaquetado con plantilla de chat y tokens especiales se puede cargar directamente en el stack de Hugging Face para el entrenamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una herramienta de evaluacion de fertilidad y compresion por idioma (`infra/fertility.py`), pero no se proporcionan cifras concretas de la ejecucion de referencia.

## Requisitos de hardware

- CPU: se recomienda una maquina Linux con muchos nucleos; la ejecucion de referencia uso 64. El numero de trabajadores y hilos se controla con `TOK_MAX_CPUS`.
- RAM: no disponible en la informacion proporcionada.
- GPU: no se requiere GPU; el pipeline es CPU-only (Python paralelo y Rust multihilo).
- Disco: el corpus completo mas un disco local rapido para archivos intermedios (conteos, mezclas, estado BPE); se estiman cientos de GB para un corpus de unos 100 GB.
- Software: Python 3.10, paquetes `tokenizers`, `pyyaml`, `numpy` (y `transformers` opcional para comparaciones), y toolchain Rust (`cargo`) para compilar `bpe_rs`.
- Despliegue: no aplica inferencia de modelo; el artefacto resultante es un tokenizador empaquetado para su uso con el stack de Hugging Face.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Herramienta | Tipo | Vocabulario por defecto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| plain-bpe-tokenizer-training (este) | Pipeline de entrenamiento BPE | 262144 | 12 (en + indicas) | Apache 2.0 | Byte-level BPE conjunto, mezcla configurable, Rust multihilo |
| Tokenizers (Hugging Face) | Libreria de tokenizacion | Configurable | Cualquiera | Apache 2.0 | Implementacion Rust de BPE/WordPiece/Unigram, sin pipeline de mezcla de corpus |
| SentencePiece | Libreria de tokenizacion | Configurable | Cualquiera | Apache 2.0 | BPE y Unigram con normalizacion, sin gestion de mezcla por categoria |
| tiktoken (OpenAI) | Libreria de tokenizacion | Configurable | Principalmente ingles/codigo | MIT | BPE rapido en Rust, sin pipeline de corpus multilingue |

La comparativa se limita a herramientas de tokenizacion porque el repositorio no contiene un modelo de lenguaje comparable; no se dispone de datos de rendimiento para comparar fertilidad entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para inferencia; es exclusivamente un pipeline de entrenamiento de tokenizadores.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o validacion por terceros.
- La model card esta incompleta en la informacion proporcionada (la seccion sobre `budget_gb` queda cortada), por lo que pueden faltar detalles operativos.
- Requiere compilar un binario Rust y disponer de una maquina con muchos nucleos y disco local rapido; no es adecuado para entornos con recursos limitados.
- La receta plain no realiza division morfologica ni de sufijos, lo que puede aumentar la fertilidad en lenguas con morfologia aglutinante o rica en afijos si el corpus no esta bien equilibrado.
- La calidad del tokenizador depende enteramente de la composicion del corpus y de la mezcla configurada; un corpus parcial puede desviar las proporciones efectivas respecto a las ideales.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican a un tokenizador; sin embargo, un vocabulario mal equilibrado puede introducir sesgos de representacion entre idiomas en los modelos entrenados con el.
- La licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento no se incluye y el usuario debe verificar los derechos de sus propios datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kundeshwar20/plain-bpe-tokenizer-training
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
