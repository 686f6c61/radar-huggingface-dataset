# eightman999/j-eucalyptus-v5-1.5b-ja

## Resumen

J-Tok v5 Wisteria Base — 1.5B (identificador `eightman999/j-eucalyptus-v5-1.5b-ja`) es un modelo de lenguaje base de tipo decoder-only desarrollado por el usuario eightman999, entrenado con foco principal en japones. Se trata del resultado final de la etapa 2 (annealing) de la serie J-Tok v5 y constituye la base sobre la que se construira la version v5.0 tras el ajuste de instrucciones (SFT). No es un modelo de chat: no sigue instrucciones ni esta alineado para conversacion.

El modelo emplea una arquitectura hibrida poco habitual que combina atencion lineal Gated DeltaNet con atencion completa en proporcion 3:1, capas MoE con 8 expertos (top-2 mas un experto compartido) y un bloque de bucle que replica las capas 12 a 15 aplicandolas dos veces. Cuenta con 1.462.546.208 parametros (1,46B) en bf16, 24 capas, dimension oculta de 1024 y un vocabulario de 61.184 tokens con tokenizador SentencePiece unigram. Su relevancia radica en ser un experimento de investigacion sobre arquitecturas hibridas lineales y bloques recurrentes en un modelo de escala pequena, entrenado casi integramente sobre corpus japoneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hibrida: Gated DeltaNet (atencion lineal) 3 : atencion completa 1, con MoE y bloque de bucle |
| Parametros totales | 1.462.546.208 (1,46B) |
| Parametros activos | No disponible (MoE con 8 expertos, top-2 y experto compartido; no se detalla el numero de parametros activos) |
| Longitud de contexto | 4.096 tokens en entrenamiento; limite de embedding posicional 8.192 |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch (`s2mc-weights.pt`) |

Datos adicionales de configuracion: 24 capas (mas bloque de bucle que duplica las capas 12-15 con R=2 iteraciones), dimension oculta 1024, 16 cabezas de atencion, 4 cabezas KV, `head_dim` 256, vocabulario de 61.184 tokens (SentencePiece unigram, 46 tokens especiales), 444 tensores en bf16. Tamano del repositorio: 5,9 GB.

## Arquitectura y entrenamiento

La arquitectura es una variante de Qwen3Next que sustituye la atencion estandar por una mezcla de Gated DeltaNet (atencion lineal con estado recurrente) en tres de cada cuatro capas y atencion completa en la restante. Sobre esa base se anaden capas MoE con 8 expertos, seleccion top-2 y un experto compartido, ademas de un bloque de bucle propio que replica las capas 12 a 15 y las aplica dos veces (R=2). Esta ultima innovacion no existe en `transformers`, por lo que `AutoModelForCausalLM` no carga el modelo correctamente y es obligatorio usar el script `load_v5_base.py` incluido en el repositorio.

El entrenamiento se realizo en dos fases: preentrenamiento continuado (CPT) con un acumulado de aproximadamente 5,75B tokens y una fase de annealing con 3 tramos de unos 786,6M tokens cada uno. El corpus combina fuentes japonesas muy diversas: Wikipedia japonesa, llm-jp-corpus v3 y v4, fineweb-2, PleIAs/Japanese-PD, HPLT 2.0, Aozora Bunko, actas parlamentarias, novelas y dialogos (Syosetu711K, Japanese-Novels-23M, RealPersonaChat, JMultiWOZ), codigo (GitHub code clean, Magicoder, CodeFeedback), matematicas y razonamiento (OpenR1-Math-220k, Bespoke-Stratos-17k, WebInstructSub), datos de function calling (glaive-function-calling-v2, hermes-function-calling-v1) y audio transcrito (ReazonSpeech). No se documenta uso de RLHF ni DPO; el modelo es una base pura de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en japones a partir de un prompt; el modelo no esta ajustado para instrucciones.
- Razonamiento y conocimiento del dominio japones adquiridos durante el preentrenamiento (Wikipedia, actas parlamentarias, novelas, QA).
- Generacion de codigo y respuesta a problemas matematicos, dado que el corpus incluye repositorios de codigo, instrucciones de codigo y datasets matematicos.
- Capacidad de continuacion de texto y completado de documentos largos hasta el limite de contexto de 4.096 tokens en entrenamiento.
- Exposicion al formato de function calling en los datos, aunque sin garantia de seguirlo de forma fiable al no haber SFT.
- Capacidad multilingue limitada: el entrenamiento se centra en japones y el autor advierte de la aparicion de fragmentos no japoneses en las generaciones.
- Modo de bucle configurable (R=2) que reutiliza el bloque de capas 12-15, aumentando la profundidad efectiva sin anadir parametros.

## Casos de uso

- Investigacion sobre arquitecturas hibridas lineales: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de Gated DeltaNet combinada con atencion completa y bloques recurrentes en un regimen de 1,5B parametros y 5,75B tokens.
- Preentrenamiento continuado y experimentos de scaling: al ser una base con checkpoint intermedio (`s2mc-weights.pt`, step 48.012), permite reanudar entrenamiento o aplicar tecnicas de annealing sobre corpus japoneses.
- Generacion de texto de dominio japones como continuacion de documentos: completado de articulos, resumenes de actas parlamentarias o parrafos de novelas a partir de un prefijo, aprovechando el corpus de entrenamiento.
- Base para SFT propio: equipos que quieran construir un modelo de chat japones de bajo coste pueden partir de este checkpoint y aplicar su propio ajuste supervisado, evitando entrenar desde cero.
- Experimentos de cuantizacion y despliegue en hardware modesto: con 1,46B parametros en bf16 (unos 2,9 GB de pesos) es viable probar cuantizaciones de 4 y 8 bits y medir el impacto en la calidad de generacion.
- Evaluacion de tokenizadores japoneses: el modelo incluye un tokenizador SentencePiece unigram de 61.184 tokens optimizado para japones, util para comparar eficiencia de tokenizacion frente a tokenizadores multilingues.
- Estudio de riesgos de contenido: el autor advierte de la presencia de documentos web con contenido adulto en el corpus, por lo que puede emplearse en analisis de sesgos y filtrado de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta una evaluacion de perdida en un conjunto de validacion por dominios (24 dominios, R=2):

| Metrica | Valor | Objetivo |
|---|---|---|
| agg128 (perdida agregada) | 4,8727 | 4,82 |
| novel_ryoko (perdida) | 4,9832 | 4,95 |
| Objetivos de recuperacion cumplidos | 11 de 18 | 18 de 18 |

El autor indica que agg128 coincide con el valor de EVAL final del entrenamiento y que 11 de los 18 objetivos de recuperacion se alcanzaron; los fallos se concentran en `novel_ryoko` y en el propio `agg128`.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 3 GB solo para pesos (1,46B x 2 bytes), mas la memoria de activaciones y KV cache; con contexto de 4.096 tokens es razonable esperar entre 4 y 6 GB en funcion del batch y del framework.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 pueden ejecutarlo sin problemas. En entornos profesionales, A100 o H100 no son necesarias salvo para entrenamiento o fine-tuning.
- Cabe en GPU de consumo: si, con 8 GB de VRAM o mas en bf16, y con menos si se cuantiza.
- Opciones de despliegue: el autor proporciona `load_v5_base.py` basado en PyTorch, `transformers`, `safetensors` y `sentencepiece`. La arquitectura hibrida con bloque de bucle no es compatible con `AutoModelForCausalLM`, por lo que vLLM, llama.cpp, Ollama o TGI no funcionaran sin adaptar el codigo a la arquitectura propietaria; no hay conversiones GGUF publicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| J-Tok v5 Wisteria Base 1.5B | 1,46B | 4.096 (limite 8.192) | Hibrida Gated DeltaNet + atencion completa + MoE + bucle | Apache 2.0 | Base japonesa, sin SFT |
| Qwen3 1.7B | 1,7B | hasta 32.768 en versiones recientes | Transformer denso | Apache 2.0 | Modelo generalista con versiones instruct |
| Llama 3.2 1B | 1,2B | 128.000 | Transformer denso | Llama 3.2 Community | Multilingue, con instruct |
| Gemma 2 2B | 2,6B | 8.192 | Transformer denso | Gemma Terms | Multilingue, con instruct |

La comparativa debe tomarse con cautela: no hay benchmarks comunes publicados para J-Tok v5, y los modelos de la tabla son modelos alineados para instrucciones, mientras que J-Tok v5 es una base de preentrenamiento. La principal diferencia tecnica de J-Tok v5 es su arquitectura hibrida lineal con bloque de bucle, que no esta disponible en los modelos de referencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde a preguntas, no mantiene conversaciones y no ejecuta ordenes.
- Generacion con repeticiones (bucles) documentada por el autor; la calidad de la salida es inestable.
- Mezcla de fragmentos no japoneses en las generaciones, pese a estar entrenado principalmente en japones.
- Riesgo alto de alucinacion y de afirmaciones factualmente incorrectas; el autor no garantiza la exactitud de las salidas.
- El corpus incluye documentos web con contenido adulto, por lo que el modelo puede generar texto de ese tipo; no es apto para despliegue directo al usuario final sin filtrado.
- Contexto efectivo limitado a 4.096 tokens en entrenamiento (aunque el limite de posicion sea 8.192), lo que restringe tareas de contexto largo.
- Incompatibilidad con `AutoModelForCausalLM` y con los frameworks de inferencia habituales; requiere el loader propietario `load_v5_base.py`.
- No se publican benchmarks estandar, por lo que no es posible comparar su rendimiento con modelos de referencia de forma objetiva.
- El tokenizador solo se distribuye en formato SentencePiece (`.model`); no hay `tokenizer.json`, lo que complica la integracion con ecosistemas que esperan ese formato.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una base sin alineacion, cualquier uso en produccion exigiria un ajuste posterior y filtros de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightman999/j-eucalyptus-v5-1.5b-ja
- Repositorio con `load_v5_base.py` y tokenizador: incluido en la misma pagina de Hugging Face del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
