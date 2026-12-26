# kreivetech/axonr-tiny-chat-v1

## Resumen

axonr-tiny-chat-v1 es el primer checkpoint de prueba de concepto entrenado de extremo a extremo con axonr v0.2.1, una biblioteca de entrenamiento de modelos neuronales en Rust desarrollada por Kreive Tech. El modelo se ha entrenado desde cero en una CPU de 4 nucleos Intel Atom/Celeron/Pentium con 7.277 MB de RAM y sin GPU, lo que lo convierte en una demostracion de entrenamiento de bajo consumo energetico y memoria constante (VmRSS plano de ~110 MB durante las 2.565 iteraciones).

No es un transformer: emplea la arquitectura por defecto de axonr, con L=12, d=80, r=16 y K_max=16, y solo 246.625 parametros (963,4 KB de checkpoint binario .axon). El objetivo es validar la viabilidad de entrenar modelos de lenguaje en hardware de consumo extremadamente limitado mediante una representacion lexica basada en categorias y subcategorias con máscaras de bits equilibradas de 32 de 64 bits.

El modelo es relevante por su enfoque de investigacion: demuestra que un entrenamiento de 199.208 tokens puede reducir la perdida de evaluacion en GSM8K un 66,5% y mejorar la precision de coordenadas de 64 bits del 49,61% al 69,61%, con un fichero de modelo inferior a 1 MB. Es un experimento de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | axonr default (no transformer): L=12, d=80, r=16, K_max=16 |
| Parametros totales | 246.625 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | axonr-mit-exclusion |
| Formato de pesos | .axon (checkpoint binario nativo de axonr v1), 986.548 bytes |

## Arquitectura y entrenamiento

La arquitectura por defecto de axonr no es un transformer. El modelo emplea una geometria lexica con 7 categorias base (8 finales) y 245 -> 2.595 subcategorias, con mascaras de bits equilibradas de 32 de 64 bits y un maximo de 48 terminos por subcategoria base (delta_r >= 0,0204). Los hiperparametros son L=12, d=80, r=16 y K_max=16. La tokenizacion usa un HybridTokenizer con vocabulario construido a partir de un diccionario TSV expandido (categories.tsv, subcategories.tsv, en.tsv).

El entrenamiento se realizo en dos etapas (Stage A y Stage B) sobre 2.565 pasos y 199.208 tokens, con un tiempo total de 208,55 s (955,2 tok/s en CPU). Los datasets declarados son jon-tow/open-english-wordnet-synset-2023, roneneldan/TinyStories, databricks/databricks-dolly-15k y openai/gsm8k. No se menciona RLHF, DPO ni instruction tuning clasico; el proceso es un entrenamiento supervisado desde inicializacion aleatoria con evaluacion held-out sobre el test set de GSM8K. La innovacion tecnica principal es el uso de mascaras de bits equilibradas de 32 de 64 bits para codificar subcategorias semanticas, junto con una memoria de entrenamiento constante (VmRSS plano de 109,58 a 111,04 MB sin acumulacion).

## Capacidades

- Generacion de texto autoregresiva token a token (decode_next), con diferenciacion de dominio entre prompts narrativos y prompts matematicos.
- Codificacion de coordenadas semanticas de 64 bits con precision held-out del 69,61% (mejora de 20,0 puntos porcentuales sobre la linea base 50/50).
- Razonamiento matematico basico condicionado por GSM8K (la perdida held-out de evaluacion se reduce un 66,5%).
- Generacion de historias simples condicionada por TinyStories.
- Separacion de prompts de tipo historia frente a prompts de tipo matematico en el espacio de bits.
- Capacidad multilingue: no disponible; solo ingles (tag language: en).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre entrenamiento de modelos en CPU: el checkpoint sirve para reproducir y medir el entrenamiento de bajo consumo en hardware de consumo (Intel Atom/Celeron/Pentium) y comparar curvas de perdida y telemetria de VRAM/RAM documentadas en metrics.csv.
- Validacion de arquitecturas no transformer: util como referencia para experimentar con representaciones lexicas y mascaras de bits en lugar de attention clasica, con un coste de almacenamiento inferior a 1 MB.
- Pruebas de tokenizacion hibrida: el HybridTokenizer y el diccionario TSV permiten probar tokenizacion basada en lexico semantico en flujos de preprocesamiento de bajo coste.
- Demostracion en entorno Rust: integrable en un proyecto Rust mediante el crate axonr v0.2.1 para generar el siguiente token a partir de un prompt, como base para prototipos incrementales.
- Docencia y formacion: ejemplo didactico de entrenamiento completo (datos, evaluacion held-out, ablaciones, telemetria) en hardware extremadamente limitado.
- Experimentos de ablacion academicos: comparar run 1 (mascaras dispersas de 8 bits) frente a run 2 (mascaras equilibradas de 32 de 64 bits) en precision de bits y diferenciacion de prompts.
- Prototipado de evaluacion: usar el training_report.json para analizar muestras de generacion cruda y diagnosticar colapso de prompts.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida held-out en eval (GSM8K test) | 1,3107 (inicial) -> 0,5689 (Stage A) -> 0,4391 (Stage B, -66,5%) |
| Perdida held-out de coordenada fina r | 0,1078 (inicial) -> 0,0192 (Stage A) -> 0,0145 (Stage B, -86,5%) |
| Precision held-out de 64 bits | 49,61% (inicial) -> 60,82% (Stage A) -> 69,61% (Stage B, +20,0 pp) |
| Velocidad de entrenamiento | 955,2 tok/s en CPU de 4 nucleos |
| RAM de entrenamiento (VmRSS) | 109,58 -> 111,04 MB plana en 2.565 pasos |

Ablacion run 1 (mascaras dispersas de 8 bits) frente a run 2 (mascaras equilibradas de 32 de 64 bits):

| Metrica | Run 1 | Run 2 |
|---|---|---|
| Precision base (inicializacion aleatoria) | 47,06% (sesgo mayoritario a cero) | 49,61% (linea base real 50/50) |
| Precision final held-out | 87,00% (inflada por prediccion de cero) | 69,61% (senal semantica genuina) |
| Perdida final total | 0,3029 (bit=0,2984, r=0,0045) | 0,4391 (bit=0,4246, r=0,0145) |
| RAM de entrenamiento (VmRSS) | 109,33 -> 110,75 MB | 109,58 -> 111,04 MB |
| Tamano del checkpoint | 900,6 KB (230.545 parametros) | 963,4 KB (246.625 parametros) |
| Diferenciacion de prompts | Colapso a puntuacion de bajo popcount | Comportamiento por dominio (palabras narrativas en historias, expresiones matematicas y numeros en GSM8K) |

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy en formato convencional) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en GPU: no disponible; el checkpoint esta pensado para ejecucion en CPU.
- RAM de inferencia: del orden de cientos de MB segun la telemetria de entrenamiento (VmRSS de ~110 MB, con picos de carga del modelo y del diccionario). El checkpoint binario es de 986.548 bytes.
- GPU recomendadas: no aplica; el entrenamiento y la inferencia se han ejecutado en CPU de 4 nucleos Intel Atom/Celeron/Pentium con 7.277 MB de RAM y sin aceleracion por GPU.
- Cabe en GPU de consumo: si, por tamano (menos de 1 MB de pesos), aunque no es el objetivo de despliegue declarado.
- Opciones de despliegue: biblioteca Rust axonr v0.2.1 (crate en crates.io). No se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: 955,2 tok/s medidos durante el entrenamiento en CPU; no hay mediciones de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| axonr-tiny-chat-v1 | 246.625 | no disponible | axonr-mit-exclusion (other) | Hugging Face (0 descargas, 1 like) | Arquitectura no transformer, entrenamiento en CPU, ingles |
| Modelos transformer de ~1M parametros (p. ej. TinyStories-based) | no disponible en la informacion | no disponible | no disponible | no disponible | Comparativa no disponible |
| Neuronas/SSM de bajo coste | no disponible | no disponible | no disponible | no disponible | Comparativa no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint de prueba de concepto, no un modelo de produccion: solo 199.208 tokens de entrenamiento y 246.625 parametros.
- El tokenizador y la generacion son limitados: la model card reporta que en run 2 el modelo ya separa prompts de historia y matematicos, pero la diferenciacion de prompts es debil y el colapso de prompts es un riesgo documentado en la ablacion run 1.
- Capacidad de contexto y longitud maxima de secuencia: no disponibles en la informacion.
- Solo soporta ingles; no hay capacidades multilingues.
- No hay soporte declarado de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion: no evaluado formalmente; las muestras crudas de generacion estan documentadas en training_report.json y el comportamiento es de dominio acotado.
- Sesgos conocidos: no disponibles; los datasets incluyen WordNet, TinyStories, Dolly-15k y GSM8K, con sesgos propios de esos corpus.
- Licencia axonr-mit-exclusion: es una licencia tipo MIT con exclusion especifica; es necesario revisar el texto completo en https://github.com/kreivetech/axonr/blob/main/LICENSE antes de cualquier uso comercial.
- No hay benchmarks convencionales publicados; la unica evaluacion disponible es la perdida held-out y la precision de coordenadas de 64 bits.
- El autor indica como siguiente refinamiento para v2 mantener el equilibrio de popcount de 32 bits en subcategorias multiparte compuestas dinamicamente por OR bit a bit y escalar los tokens de entrenamiento mas alla de 199K.
- Repositorio de Hugging Face con 0 descargas y 1 like: madurez ecosistemica muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kreivetech/axonr-tiny-chat-v1
- Licencia: https://github.com/kreivetech/axonr/blob/main/LICENSE
- Crate axonr (crates.io): https://crates.io/crates/axonr
- Web de Kreive Tech: https://kreive.com.br
- Repositorio GitHub de axonr: https://github.com/kreivetech/axonr
- Datasets:
  - https://huggingface.co/datasets/jon-tow/open-english-wordnet-synset-2023
  - https://huggingface.co/datasets/roneneldan/TinyStories
  - https://huggingface.co/datasets/databricks/databricks-dolly-15k
  - https://huggingface.co/datasets/openai/gsm8k
- Ficheros del modelo (model.axon, config.json, lexicon/, metrics.csv, training_report.json): disponibles en el repositorio de Hugging Face del modelo.
