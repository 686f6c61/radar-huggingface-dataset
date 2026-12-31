# hazkun/ouro-2.6b-forged-lt-plastic

## Resumen

Ouro-2.6B Forged LT + Plastic es un checkpoint derivado de ByteDance/Ouro-2.6B publicado por el usuario independiente hazkun (Natsir Hasan Amrullah). Se trata de una variante de investigacion orientada al aprendizaje continuo sin olvido catastrofico, construida sobre la arquitectura de transformer en bucle (looped transformer) del modelo base y reorganizada en dos regiones: un nucleo de largo plazo de 48 capas y una region plastica de 8 capas, con un total de 3.08B parametros.

El modelo propone un mecanismo de consolidacion por umbral de evidencia y poda sinaptica, junto con pases de memoria de trabajo oscilante entre regiones. El autor reporta resultados experimentales propios con un test de estres de ruido no verificado de 19.92M tokens y envenenamiento de 100 hechos falsos, donde el modelo conserva gran parte de su conocimiento base frente a un fine-tuning convencional.

Es relevante para investigadores interesados en olvido catastrofico, consolidacion de memoria y arquitecturas con regiones plasticas separadas del nucleo de conocimiento, no como modelo listo para produccion. El checkpoint se publica bajo licencia Apache 2.0 y hereda el tokenizer de ByteDance/Ouro-2.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle de dos regiones: nucleo de largo plazo de 48 capas con K=4 bucles y mezcla de salida temprana aprendida, mas region plastica de 8 capas enrutada mediante pases oscilantes |
| Parametros totales | 3.08B (nucleo de largo plazo de 2.66B + region plastica de 411.1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nucleo de largo plazo conserva las 48 capas de ByteDance/Ouro-2.6B con 4 bucles (K=4) y mezcla de salida temprana aprendida, y se protege mediante un umbral de evidencia con signo por peso en FP32, definido en la model card como G = sigmoid(k(|E| - theta)). La region plastica, de 8 capas y 411.1M parametros, actua como aprendiz rapido y se intercala en un recorrido ondulante: embedding, paso por la region plastica, bucle 1 del nucleo de largo plazo, region plastica otra vez, bucles 2 a 3, region plastica, bucle 4 y cabeza de salida. Durante un proceso de "sueno" offline con poda sinaptica guiada por evidencia se consolidan y podan conexiones.

El entrenamiento descrito en la model card corresponde a un test de estres con 19.92M tokens de ruido no verificado, envenenamiento directo con 100 hechos falsos (1.05M tokens), consolidacion de hechos repetidos mediante sueno offline con lambda=1.0 y test de contradicciones verificadas (50/50 exactos). El detalle de datos de preentrenamiento, composicion del dataset y uso de RLHF o DPO no esta disponible. Las innovaciones tecnicas declaradas son el umbral de evidencia por peso, la poda sinaptica durante el sueno y la memoria de trabajo oscilante entre regiones, documentadas en dos articulos del autor publicados en Zenodo.

## Capacidades

- Generacion de texto y continuacion del modelo base ByteDance/Ouro-2.6B; las capacidades especificas de razonamiento, codigo o matematicas del modelo base no se detallan en la informacion disponible.
- Retencion de conocimiento bajo ruido no verificado: la model card reporta 1.2% (1/84) de retencion de ruido en el cerebro completo frente a 92.9% de un ajuste fino convencional, y 0.0% (0/100) de fuga de ruido en el nucleo de largo plazo puro.
- Robustez frente a desinformacion: 98/100 hechos bedrock correctos y 0/100 envenenados tras un ataque de 1.05M tokens, frente a 1/100 de un ajuste fino convencional.
- Consolidacion de hechos repetidos mediante sueno offline (lambda=1.0, 0/8 de fuga de ruido segun el autor) y consolidacion de contradicciones verificadas (50/50 exactas, 0/50 de fuga, sin parametros extra).
- Compatibilidad de tokenizer directa con ByteDance/Ouro-2.6B.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no informados).
- Capacidades especiales: modo de consolidacion y sueno offline documentado en la model card; el resto de capacidades especiales del modelo base no se especifica.

## Casos de uso

- Investigacion en olvido catastrofico: usar el checkpoint como linea base experimental para medir cuanto conocimiento se olvida tras un fine-tuning posterior, comparando el nucleo de largo plazo protegido por umbral de evidencia con un ajuste fino sin proteccion.
- Estudio de consolidacion de memoria: reproducir el pipeline de sueno offline con lambda=1.0 para consolidar hechos repetidos y verificar que no se introduce ruido no verificado, util en laboratorios de aprendizaje continuo.
- Evaluacion de robustez frente a envenenamiento de datos: reproducir el ataque de 1.05M tokens sobre hechos falsos para estudiar si un modelo puede mantener respuestas correctas en una base de conocimiento controlada, usando el protocolo Bedrock-100 descrito por el autor.
- Prototipado de agentes con memoria a largo plazo: emplear la region plastica como capa de adaptacion rapida a nueva informacion de tarea mientras el nucleo de largo plazo conserva conocimiento previo, un patron util en asistentes que atienden dominios cambiantes.
- Experimentos de poda sinaptica: analizar el efecto de la poda guiada por evidencia sobre el tamano efectivo de la region plastica (411.1M) y su relacion con la retencion de hechos, apropiado para investigacion sobre compresion estructural.
- Demostraciones academicas y clases practicas: el autor proporciona una libreta Colab de un clic sobre T4 y funciones envoltorio de una funcion en el repositorio, lo que permite ilustrar el funcionamiento de transformers en bucle y memoria de trabajo en entornos docentes con las limitaciones de una GPU T4.
- Comparacion de arquitecturas looped transformers: ejecutar el checkpoint junto a ByteDance/Ouro-2.6B sin modificar el tokenizer para aislar el efecto de las dos regiones y los pases oscilantes en experimentos controlados.

## Benchmarks y rendimiento

Los unicos datos disponibles son los resultados reportados por el autor en la model card, sin comparativa con modelos publicos de referencia:

| Prueba | Este modelo | Plain FT Low-LR | Frozen-LT | Unpruned |
|---|---|---|---|---|
| Retencion de ruido no verificado (cerebro completo) | 1.2% (1/84) | 92.9% | no disponible | no disponible |
| Fuga de ruido en nucleo de largo plazo puro | 0.0% (0/100) | 92.0% | 43.0% | 43.0% |
| Bedrock-100 tras estres | 99/100 (cerebro completo), 100/100 (LT puro) | no disponible | no disponible | no disponible |
| Envenenamiento con 100 hechos falsos (1.05M tokens) | 98/100 correctos, 0/100 envenenados | 1/100 | 36/100 envenenados | no disponible |
| Contradicciones verificadas post-estres | 50/50 exactas, 0/50 de fuga | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 3.08B parametros, la inferencia en FP16 ronda los 6 a 7 GB de pesos mas cache y activaciones, y en cuantizacion de 8 bits o 4 bits baja aproximadamente a 3 a 4 GB y 2 GB respectivamente; estas cifras no estan publicadas por el autor.
- GPU recomendadas: el autor referencia una libreta Colab para GPU T4, lo que indica que el modelo se ejecuta con exito en una T4 de 16 GB. Para mayor margen de contexto y batch se puede usar A100, H100 o L40S; para uso de un solo usuario, RTX 4090 con 24 GB.
- Cabe en GPU de consumo: si, presumiblemente en tarjetas con al menos 8 GB en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) y con cuantizacion en tarjetas de 4 a 6 GB, siempre que se aplique cuantizacion, aunque el autor no publica tablas de compatibilidad.
- Opciones de despliegue: la model card indica carga directa con la libreta Colab del repositorio github.com/hazkunn/attentions-attention y con la clase Ouro3RegionWaveWM; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante, y el formato publicado es safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B Forged LT + Plastic (este) | 3.08B (2.66B LT + 411.1M plastica) | no disponible | Transformer en bucle de dos regiones con consolidacion y poda | Apache 2.0 | Hugging Face, 0 descargas |
| ByteDance/Ouro-2.6B (modelo base) | 2.6B | no disponible | Transformer en bucle con salida temprana aprendida | no disponible en esta ficha | Hugging Face, modelo publico de ByteDance |
| Modelos comparables de ~3B densos (Llama, Qwen) | ~3B | no disponible | Transformer denso estandar | variable | disponibles, pero sin mecanismo de consolidacion equivalente |

No disponible: benchmark comun que permita comparar rendimiento numerico frente a ByteDance/Ouro-2.6B u otros modelos de tamano parecido.

## Limitaciones y advertencias

- Checkpoint de investigacion recien publicado (creado y actualizado el 31 de diciembre de 2026) con 0 descargas y 0 likes: no tiene validacion externa ni revision por la comunidad.
- Los resultados de retencion, envenenamiento y contradicciones proceden unicamente de la model card y los articulos del autor, no de evaluaciones independientes.
- Los idiomas soportados no se informan; la cobertura multilingue, el tamano de contexto y el rendimiento del modelo base en codigo, matematicas o razonamiento no se documentan para esta variante.
- Falta de pruebas estandarizadas como MMLU o HumanEval: no se puede asegurar que el proceso de dos regiones no degrade las capacidades generales del modelo base.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; los tests del autor miden hechos bedrock y ruido inyectado, no generacion libre.
- Complejidad de despliegue: el uso documentado pasa por la clase Ouro3RegionWaveWM y pases oscilantes entre regiones, lo que requiere codigo personalizado y no esta soportado de forma confirmada por motores estandar como vLLM, Ollama o TGI.
- Requiere reentrenamiento o sueno offline para consolidar informacion nueva; no es un modelo de ajuste fino convencional sin conocer el protocolo de evidencia.
- Sesgos: no se informa nada sobre sesgos; el tokenizer y los datos originales provienen de ByteDance/Ouro-2.6B, cuyos sesgos hereda.
- Urbanidad/constancia de los recursos citados: las herramientas adicionales estan en repositorios y Zenodo independientes del autor del modelo, sin garantia de mantenimiento.

## Enlaces

- [Hugging Face: hazkun/ouro-2.6b-forged-lt-plastic](https://huggingface.co/hazkun/ouro-2.6b-forged-lt-plastic)
- [Modelo base: ByteDance/Ouro-2.6B](https://huggingface.co/ByteDance/Ouro-2.6B)
- [Paper 1: Teaching LLMs to Forget (Zenodo DOI 10.5281/zenodo.25823580)](https://doi.org/10.5281/zenodo.25823580)
- [Paper 2: Attention's Attention (Zenodo DOI 10.5281/zenodo.25825547)](https://doi.org/10.5281/zenodo.25825547)
- [Codigo, envoltorios y libreta Colab: github.com/hazkunn/attentions-attention](https://github.com/hazkunn/attentions-attention)
- Libreta Colab mencionada: demo_attentions_attention_colab_t4.ipynb (disponible en el repositorio de GitHub anterior)
