# MannasAI/sphota-kosh

## Resumen

Sphota-Kosh es un tokenizador byte-level BPE multilingue de 144.000 entradas desarrollado por Mannas AI. No es un modelo de lenguaje en si, sino un componente de tokenizacion: parte del tokenizador de Mistral-Nemo-Base-2407, poda su vocabulario y aprende nuevos merges sobre texto indico en escritura nativa, con el objetivo de reducir la fertilidad (numero de tokens por palabra) en lenguas indicas sin degradar la eficiencia en lenguas internacionales ni en codigo.

El resultado es un vocabulario de 144.000 entradas (112.019 heredadas tras la poda y 31.981 nuevas), con un rango de IDs de 0 a 143.999 y 1.000 tokens especiales incluidos. La propuesta es de eficiencia de parametros: con una anchura de embedding de 1.024, un vocabulario de 144.000 entradas requiere aproximadamente 121 millones de parametros menos en matrices de embedding y cabeza de salida que uno de 262.144 entradas.

Es relevante para equipos que entrenan o ajustan modelos multilingues pequenos y necesitan cubrir 14 lenguas indicas sin asumir el coste de vocabularios de 256.000 entradas ni la perdida de eficiencia en codigo e idiomas internacionales. El tokenizador se distribuye como artefacto de la libreria Transformers/Tokenizers, sin normalizacion externa en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 14 indicos (as, bn, gu, hi, kn, ml, mr, ne, or, pa, si, ta, te, ur) y 10 internacionales (en, es, pt, id, vi, sw, ar, zh, ja, ko) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | tokenizer.json y configuracion de Hugging Face Transformers/Tokenizers |
| Tamano de vocabulario | 144.000 entradas (IDs 0-143.999) |
| Vocabulario inicial podado | 112.019 entradas |
| Nuevas entradas por BPE continuado | 31.981 |
| Tokenizador de partida | mistralai/Mistral-Nemo-Base-2407 |
| Alfabeto de bytes | Los 256 bytes |
| Decoder | ByteLevel |
| Tokens especiales retenidos | 1.000 (incluidos en las 144.000 entradas) |
| Normalizacion en inferencia | Ninguna |
| Dataset de entrenamiento de merges | ai4bharat/sangraha |

## Arquitectura y entrenamiento

Sphota-Kosh es un tokenizador byte-level byte-pair encoding. Conserva la pre-tokenizacion basada en regex y a nivel de byte de Mistral-Nemo, asi como su decoder ByteLevel, de modo que no requiere pasos externos de normalizacion ni transliteracion en tiempo de inferencia. El alfabeto de bytes cubre los 256 valores posibles, lo que garantiza representacion de cualquier texto UTF-8, aunque la eficiencia solo se ha medido en los idiomas y corpus evaluados.

El proceso de construccion parte del vocabulario de Mistral-Nemo, lo poda hasta 112.019 entradas y aprende 31.981 merges adicionales usando texto indico en escritura nativa procedente de ai4bharat/sangraha. El tokenizador final mantiene 1.000 tokens especiales dentro de las 144.000 entradas. La configuracion distribuida expone BOS, EOS y UNK; el token de padding existe en el vocabulario (ID 10) pero no esta configurado explicitamente como pad, por lo que debe registrarse manualmente para lotes con padding. El post-procesador serializado antepone BOS en entradas individuales cuando se anaden tokens especiales, pero no anade EOS automaticamente.

## Capacidades

- Tokenizacion byte-level BPE de texto en 14 lenguas indicas y 10 internacionales, con cobertura de los 256 bytes para cualquier texto UTF-8.
- Reduccion de la fertilidad en indico: 58,9% menor que Mistral-Nemo en 14 lenguas indicas sobre FLORES-200 devtest.
- Eficiencia internacional preservada: recuentos de tokens dentro del 1,4% de Mistral-Nemo en cada idioma internacional evaluado.
- Eficiencia en codigo identica en agregado a Mistral-Nemo sobre el subconjunto de Stack Smol evaluado (267,18 tokens/KiB).
- Cero fallos de round-trip observados en la evaluacion reportada, sin transformacion adicional del texto.
- Uso directo con Hugging Face Transformers (`PreTrainedTokenizerFast`) y con la libreria `tokenizers` a partir de `tokenizer.json`.
- Compatibilidad como tokenizador de partida para modelos basados en Mistral-Nemo-Base-2407.
- No incluye capacidades de generacion, razonamiento, vision, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos multilingues pequenos con presupuesto de parametros ajustado: al reducir el vocabulario de 262.144 a 144.000 entradas, se liberan aproximadamente 121 millones de parametros de embedding y cabeza de salida con anchura 1.024, que pueden reasignarse a capas del transformer.
- Adaptacion de modelos derivados de Mistral-Nemo a lenguas indicas: el tokenizador mantiene la pre-tokenizacion y el decoder del original, por lo que se integra sin cambios en pipelines existentes basados en ese modelo base.
- Sistemas de traduccion automatica con 14 lenguas indicas: la fertilidad de 2,208 tokens por palabra en indico reduce la longitud de secuencia y, con ello, el coste de atencion y el consumo de contexto frente a Mistral-Nemo (5,373).
- Procesamiento de codigo en pipelines mixtos: la eficiencia en codigo (267,18 tokens/KiB) es identica a la de Mistral-Nemo, por lo que un mismo tokenizador sirve para repositorios de codigo y texto multilingue sin penalizacion.
- Estimacion de costes y presupuesto de contexto: la ausencia de fallos de round-trip y la normalizacion nula permiten medir recuentos de tokens reales con `add_special_tokens=False` y planificar ventanas de contexto con precision.
- Investigacion en tokenizacion multilingue: el tokenizador sirve como linea base reproducible para comparar estrategias de poda y continuacion de BPE frente a vocabularios de 256.000 entradas como EKA-1 o Sarvam 30B.
- Despliegue ligero en entornos sin Transformers: el archivo `tokenizer.json` puede cargarse con la libreria `tokenizers` y `huggingface_hub`, util en servicios de preprocesado en produccion.

## Benchmarks y rendimiento

Resultados reportados en el informe tecnico (arXiv:2612.36773), con FLORES-200 devtest para texto natural y repositorios reservados de Stack Smol para codigo. Menos es mejor en todas las columnas.

| Tokenizador | Vocab (K) | 14 indicos | 10 internacionales | Codigo (tokens/KiB) | Fallos round-trip |
|---|---:|---:|---:|---:|---:|
| Sphota-Kosh | 144,0 | 2,208 | 7,326 | 267,18 | 0 |
| Gnani Evon v3.3 | 163,1 | 4,148 | 7,304 | 267,18 | 0 |
| Sarvam 30B | 262,1 | 3,136 | 14,798 | 300,01 | 0 |
| EKA-1 | 256,0 | 2,175 | 9,764 | 272,03 | 5 |
| Lumma 0.6B | 131,1 | 2,466 | 9,466 | 270,92 | 2.283 |
| NandiBERT 150M | 100,4 | 2,992 | 11,812 | 282,49 | 2.283 |
| Mistral-Nemo | 131,1 | 5,373 | 7,304 | 267,18 | 0 |

Frente a EKA-1, Sphota-Kosh usa un 43,75% menos de entradas de vocabulario con una fertilidad indico aproximadamente un 1,5% superior. Frente a Mistral-Nemo, la mejora en indico es del 58,9% con eficiencia internacional dentro del 1,4% y codigo identico.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- Memoria estimada: el archivo `tokenizer.json` de un vocabulario de 144.000 entradas ocupa del orden de decenas de megabytes en RAM; el tamano del repositorio se indica como 0,0 GB en la ficha de Hugging Face.
- Latencia: no se han publicado mediciones de throughput ni latencia en la informacion disponible.
- Despliegue: Hugging Face Transformers (`PreTrainedTokenizerFast.from_pretrained`), libreria `tokenizers` (`Tokenizer.from_file` sobre `tokenizer.json`) y `huggingface_hub` para la descarga. No aplica vLLM, llama.cpp, Ollama ni TGI como motores de inferencia del tokenizador, aunque puede integrarse en pipelines que los usen.
- Para lotes con padding es necesario asignar explicitamente `tokenizer.pad_token = "<pad>"`, ya que la configuracion distribuida no lo define como token de padding.

## Comparativa con modelos similares

| Tokenizador | Vocab (K) | 14 indicos | 10 internacionales | Codigo (tokens/KiB) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Sphota-Kosh | 144,0 | 2,208 | 7,326 | 267,18 | CC-BY-4.0 | Hugging Face (MannasAI/sphota-kosh) |
| EKA-1 | 256,0 | 2,175 | 9,764 | 272,03 | No disponible | No disponible |
| Sarvam 30B | 262,1 | 3,136 | 14,798 | 300,01 | No disponible | No disponible |
| Gnani Evon v3.3 | 163,1 | 4,148 | 7,304 | 267,18 | No disponible | No disponible |
| Mistral-Nemo | 131,1 | 5,373 | 7,304 | 267,18 | No disponible en la informacion proporcionada | Hugging Face (mistralai/Mistral-Nemo-Base-2407) |

Sphota-Kosh combina un vocabulario mas pequeno que EKA-1 y Sarvam 30B con la mejor eficiencia internacional del grupo evaluado y eficiencia en codigo empatada con Mistral-Nemo y Gnani Evon v3.3.

## Limitaciones y advertencias

- La eficiencia de tokenizacion solo se ha establecido en las 14 lenguas indicas, las 10 internacionales y el corpus de codigo evaluados; para otros idiomas el alfabeto de bytes permite representar el texto, pero no hay datos de eficiencia.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir las condiciones de atribucion de la licencia.
- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas por si mismo; debe combinarse con un modelo compatible.
- El token de padding existe en el vocabulario (ID 10) pero no esta configurado como pad; en lotes con padding hay que registrarlo manualmente o se produciran comportamientos incorrectos.
- El post-procesador anade BOS en entradas individuales cuando se usan tokens especiales, pero no anade EOS automaticamente; los pipelines que esperen EOS al final deben anadirlo explicitamente.
- Para medir fertilidad o recuentos brutos de tokens debe usarse `add_special_tokens=False`, tal como indica el informe tecnico.
- No se han publicado datos de sesgos, tasas de alucinacion ni comportamiento en dominios especializados, al no ser un modelo generativo.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion ni de validacion independiente fuera del informe tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/MannasAI/sphota-kosh
- Informe tecnico (arXiv:2612.36773): https://arxiv.org/abs/2612.36773
- Mannas AI: https://mannas.ai
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Dataset de merges: https://huggingface.co/datasets/ai4bharat/sangraha
